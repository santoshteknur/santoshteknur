"""Render public portfolio sections. No dates or commits unless sources change."""
import html
import json
import os
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
from xml.etree import ElementTree

OWNER = "santoshteknur"
TOOLS = {
    "dotnet-agent-budget": ("Agent Budget · .NET", "Share a token limit across concurrent AI calls.", "SantoshTeknur.AgentBudget.{version}.nupkg"),
    "mcp-csharp-tool-contracts": ("MCP Contracts · .NET", "Check whether an MCP result contains displayable text.", "SantoshTeknur.McpContracts.{version}.nupkg"),
    "azure-rag-evaluation": ("RAG Evaluator · Python", "Check answers and citations against local policy examples.", "santoshteknur_rag_eval-{version}-py3-none-any.whl"),
}
HUB = "techbeyond-engineering-hub"
BASE = f"https://github.com/{OWNER}"
SITE = "https://techonweekends.pages.dev"
START = "<!-- portfolio starts -->"
END = "<!-- portfolio ends -->"


def get(url):
    headers = {"User-Agent": "public-portfolio"}
    if url.startswith("https://api.github.com/"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers=headers), timeout=12) as response:
                return response.read(3000000)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def clean(title):
    text = html.escape(" ".join(title.split()))[:130]
    return re.sub(r"([\\\[\]*_`|])", r"\\\1", text).replace("@", "&#64;")


def projects():
    repos = {}
    for page in range(1, 101):
        batch = json.loads(get(f"https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}"))
        for r in batch:
            if (r["owner"]["login"] == OWNER and r["visibility"] == "public"
                    and not r["fork"] and r["name"] != OWNER and not r["disabled"]
                    and re.fullmatch(r"[A-Za-z0-9_.-]+", r["name"])):
                repos[r["name"]] = r
        if len(batch) < 100:
            break
    if HUB not in repos:
        raise RuntimeError("Incomplete public listing")
    return sorted(repos.values(), key=lambda r: (r["pushed_at"] or "", r["name"]), reverse=True)


def articles():
    xml = ElementTree.fromstring(get(SITE + "/feed.xml"))
    rows = {}
    for item in xml.findall("./channel/item"):
        link = item.findtext("link", "").strip()
        title = item.findtext("title", "").strip()
        if title and link.startswith(SITE + "/") and re.fullmatch(r"/[A-Za-z0-9_./-]+", urlsplit(link).path) and link == SITE + urlsplit(link).path:
            rows[link] = f"[{clean(title)}]({link})"
    if not rows:
        raise ValueError("Empty feed")
    return list(rows.values())[:5]


def labs():
    index = get(f"https://raw.githubusercontent.com/{OWNER}/{HUB}/main/LABS.md").decode()
    result = {}
    for date, title in re.findall(r"^\| (\d{4}-\d\d-\d\d) \| \[([^\]]+)\]\(labs/\1/README.md\)", index, re.M):
        result[date] = html.unescape(title)
    if not result:
        raise ValueError("Empty lab index")
    return sorted(result.items(), reverse=True)


def render(readme):
    repos = projects()
    history = labs()
    names = {r["name"] for r in repos}
    weekly = set()
    lessons = []
    for date, title in history:
        slug = re.sub("[^a-z0-9]+", "-", title.lower()).strip("-")[:65].rstrip("-")
        weekly.update([slug, slug + "-python", slug + "-example"])
        lessons.append(f"[{clean(title)}]({BASE}/{HUB}/tree/main/labs/{date}) · {date}")
    day, title = history[0]
    slug = re.sub("[^a-z0-9]+", "-", title.lower()).strip("-")[:65].rstrip("-")
    link = f"**Latest project** · [{clean(title)} ↗]({BASE}/{HUB}/tree/main/labs/{day})"
    for name in (slug, slug + "-python", slug + "-example"):
        if name not in names:
            continue
        raw = f"https://raw.githubusercontent.com/{OWNER}"
        record = json.loads(get(f"{raw}/{HUB}/main/labs/{day}/meta.json"))
        try:
            marker = json.loads(get(f"{raw}/{name}/HEAD/PROJECT.json"))
        except (ValueError, OSError):
            print("::warning::Separate project not confirmed. Using the verified hub lab.")
            continue
        if (marker.get("origin") == HUB and marker.get("day") == day and marker.get("title") == title
                and record["sha256"] == marker.get("sha256")):
            link = f"**Latest project** · [{clean(title)} ↗]({BASE}/{name})"
            break
    readme = re.sub(r"^\*\*Latest project\*\* .*?$", lambda _:link, readme, count=1, flags=re.M)
    archive = ["# Public projects", "", "Original repositories sorted by latest push. Forks are excluded.", ""]
    recent = []
    for r in repos:
        name = r["name"]
        language = clean(r["language"] or "Resources")
        date = (r["pushed_at"] or r["created_at"])[:10]
        label = f"[{clean(name)}]({BASE}/{name})"
        archive.append(f"- {label} · {language} · {date}")
        if name not in weekly and name != HUB and r["language"] and not r["archived"]:
            recent.append(f"{label} · {language}")
    try:
        posts = articles()
        news = "<!-- articles -->\n" + "\n\n".join(posts) + "\n<!-- /articles -->"
    except (OSError, ValueError, ElementTree.ParseError):
        print("::warning::Article feed unavailable. Keeping previous article links.")
        previous = re.search(r"<!-- articles -->.*?<!-- /articles -->", readme, re.S)
        news = previous[0] if previous else f"[Browse articles]({SITE}/)"
    columns = [
        ("Recent projects", "\n\n".join(recent[:5]), "[All projects](PROJECTS.md)"),
        ("Tech on Weekends", news, f"[More articles]({SITE}/)"),
        ("Weekly labs", "\n\n".join(lessons[:5]), f"[AI-assisted lab archive]({BASE}/{HUB}/blob/main/LABS.md)"),
    ]
    block = START + "\n"
    block += "\n### Installable tools\n\n"
    block += "| Package | What it does | GitHub release | Downloads | Stars |\n|---|---|---|---|---|\n"
    for name, (tool, purpose, _) in TOOLS.items():
        if name not in names:
            continue
        project = f"{BASE}/{name}"
        badge = "https://img.shields.io/github"
        slug = f"{OWNER}/{name}"
        block += (
            f"| [{tool}]({project}) | {purpose} "
            f"| [![Latest release]({badge}/v/release/{slug})]({project}/releases/latest) "
            f"| [![Release downloads]({badge}/downloads/{slug}/total)]({project}/releases) "
            f"| [![Stars]({badge}/stars/{slug}?style=flat)]({project}/stargazers) |\n"
        )
    block += "\n"
    block += "<table><tr>"
    for heading, body, footer in columns:
        block += f'<td valign="top" width="33%">\n\n### {heading}\n\n{body}\n\n{footer}\n\n</td>'
    block += "</tr></table>\n" + END
    if START not in readme and END not in readme:
        readme = readme.rstrip() + "\n\n" + block + "\n"
    else:
        if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
            raise ValueError("Invalid portfolio markers")
        readme = readme.split(START)[0] + block + readme.split(END)[1]
    return readme, "\n".join(archive) + "\n"


if __name__ == "__main__":
    page = Path("README.md")
    updated, archive = render(page.read_text())
    page.write_text(updated)
    Path("PROJECTS.md").write_text(archive)
