"""Render public portfolio sections. No dates or commits unless sources change."""
import html
import notebook
import json
import os
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen

OWNER = "santoshteknur"
TOOLS = {
    "dotnet-agent-budget": ("Agent Budget · .NET", "Share a token limit across concurrent AI calls.", "SantoshTeknur.AgentBudget.{version}.nupkg"),
    "mcp-csharp-tool-contracts": ("MCP Contracts · .NET", "Check whether an MCP result contains displayable text.", "SantoshTeknur.McpContracts.{version}.nupkg"),
    "azure-rag-evaluation": ("RAG Evaluator · Python", "Check answers and citations against local policy examples.", "santoshteknur_rag_eval-{version}-py3-none-any.whl"),
}
HUB = "techbeyond-engineering-hub"
BASE = f"https://github.com/{OWNER}"
SITE = "https://tech-on-weekends-journal.daringblanket128.chatgpt.site"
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
    # Use the journal's displayed editions. Its RSS endpoint redirects elsewhere.
    page = get(SITE + "/").decode()
    match = re.search(r'<script id="data" type="application/json">(.*?)</script>', page, re.S)
    if not match:
        raise ValueError("Missing journal dashboard")
    rows = {}
    for item in json.loads(match[1])["editions"]:
        day = item.get("date", "")
        title = item.get("title", "").strip()
        if title and re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            rows[day] = f"[{clean(title)}]({SITE}/week-{day}.html)"
    if not rows:
        raise ValueError("No published journal editions")
    return [rows[day] for day in sorted(rows, reverse=True)[:6]]


def labs():
    index = get(f"https://raw.githubusercontent.com/{OWNER}/{HUB}/main/LABS.md").decode()
    result = {}
    for date, title in re.findall(r"^\| (\d{4}-\d\d-\d\d) \| \[([^\]]+)\]\(labs/\1/README.md\)", index, re.M):
        result[date] = html.unescape(title)
    if not result:
        raise ValueError("Empty lab index")
    return sorted(result.items(), reverse=True)


def releases(repos):
    from datetime import datetime, timezone, timedelta
    cache = Path("releases.json")
    previous = json.loads(cache.read_text()) if cache.exists() else {}
    cutoff = (datetime.now(timezone.utc)-timedelta(hours=24)).isoformat()[:19]
    all_versions = {}
    docs = ["# Public projects", "", "Public, non-fork repositories by latest push. Each project links to its current documentation.", ""]
    for project in repos:
        name = project["name"]
        root = f"{BASE}/{name}"
        pushed = project["pushed_at"] or project["created_at"]
        docs.append(f"- [{clean(name)}]({root}) · {clean(project['language'] or 'Resources')} · {pushed[:10]} · [Docs]({root}#readme)")
        stamp = max(pushed,project["updated_at"])
        old = previous.get(name,{})
        if (os.getenv("FULL_SCAN") != "true" and name not in TOOLS and stamp < cutoff
                and old.get("stamp") == stamp):
            all_versions[name] = old
            continue
        rows = []
        try:
            for page in range(1,101):
                batch = json.loads(get(f"https://api.github.com/repos/{OWNER}/{name}/releases?per_page=100&page={page}"))
                for item in batch:
                    if item["draft"] or not item.get("published_at"):
                        continue
                    if not item["html_url"].startswith(root+"/releases/tag/"):
                        continue
                    rows.append(dict(tag=item["tag_name"], date=item["published_at"], url=item["html_url"]))
                if len(batch)<100:
                    break
            all_versions[name] = dict(stamp=stamp, releases=sorted(rows,key=lambda x:x["date"],reverse=True))
        except (ValueError, OSError):
            print("::warning::Using cached releases for "+name)
            if old:
                all_versions[name] = old
    latest, items = [], []
    for name, info in all_versions.items():
        for i, row in enumerate(info["releases"]):
            title = TOOLS[name][0].split(" · ")[0] if name in TOOLS else name
            url = row["url"].replace("(", "%28").replace(")", "%29")
            line = f"[{clean(title)} {clean(row['tag'])}]({url}) · {row['date'][:10]}"
            items.append((row["date"],line))
            if not i:
                latest.append((row["date"],line))
    if not latest:
        raise RuntimeError("No public releases retrieved. Preserving the previous index.")
    cache.write_text(json.dumps(all_versions, sort_keys=True, indent=2)+"\n")
    Path("PROJECTS.md").write_text("\n".join(docs)+"\n")
    archive = ["# Software releases", "", f"{len(items)} releases across {len(latest)} projects.", ""]
    for name,(title,purpose,_) in TOOLS.items():
        if name in all_versions:
            slug = OWNER + "/" + name
            archive.extend([f"## [{title}]({BASE}/{name})", "", purpose, "",
                            f"[Download]({BASE}/{name}/releases/latest) · [Installation guide]({BASE}/{name}#readme)", "",
                            f"[![Downloads](https://img.shields.io/github/downloads/{slug}/total)]({BASE}/{name}/releases) "
                            f"[![Stars](https://img.shields.io/github/stars/{slug}?style=flat)]({BASE}/{name}/stargazers)", ""])
    archive.extend(["## Version history",""]+["- "+line for _,line in sorted(items,reverse=True)])
    Path("releases.md").write_text("\n".join(archive)+"\n")
    return [line for _,line in sorted(latest,reverse=True)[:8]]


def render(readme):
    repos = projects()
    history = labs()
    names = {r["name"] for r in repos}
    packages = releases(repos)
    notes = notebook.build(history, get)
    til = [f"[{clean(n['title'])}]({notebook.URL}#{n['id']}) · {n['date']}" for n in notes[:6]]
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
    try:
        posts = articles()
        news = "<!-- articles -->\n" + "\n\n".join(posts) + "\n<!-- /articles -->"
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        print("::warning::Article feed unavailable. Keeping previous article links.")
        previous = re.search(r"<!-- articles -->.*?<!-- /articles -->", readme, re.S)
        news = previous[0] if previous else f"[Browse articles]({SITE}/)"
    columns = [
        ("Recent releases", "\n\n".join(packages), "[All releases](releases.md)"),
        ("On my blog", news, f"[Tech on Weekends]({SITE}/)"),
        ("Today I Learned", "\n\n".join(til), f"[Search all notes]({notebook.URL})"),
    ]
    block = START + "\n<table><tr>"
    for heading, body, footer in columns:
        block += f'<td valign="top" width="33%">\n\n### {heading}\n\n{body}\n\n{footer}\n\n</td>'
    block += "</tr></table>\n" + END
    if START not in readme and END not in readme:
        readme = readme.rstrip() + "\n\n" + block + "\n"
    else:
        if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
            raise ValueError("Invalid portfolio markers")
        readme = readme.split(START)[0] + block + readme.split(END)[1]
    return readme


if __name__ == "__main__":
    page = Path("README.md")
    updated = render(page.read_text())
    page.write_text(updated)
