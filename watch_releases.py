"""Publish upstream releases without contacting the portfolio website."""
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote

WATCH = {
    "dotnet/runtime": "Run C# services and background jobs",
    "dotnet/aspnetcore": "Build HTTP APIs and web apps",
    "dotnet/efcore": "Map C# objects to database tables",
    "microsoft/azure-pipelines-agent": "Run Azure Pipelines on your own machines",
    "Azure/azure-cli": "Automate Azure deployments",
    "Azure/bicep": "Describe Azure resources as code",
    "angular/angular": "Build TypeScript web apps",
    "microsoft/playwright": "Test browser workflows",
    "astral-sh/uv": "Manage Python environments and packages",
    "ollama/ollama": "Run language models locally",
    "open-webui/open-webui": "Chat with models in a browser",
    "run-llama/llama_index": "Connect documents to AI applications",
    "microsoft/semantic-kernel": "Integrate AI functions into applications",
    "BurntSushi/ripgrep": "Search large codebases from a terminal",
    "immich-app/immich": "Back up photos on your own server",
    "jellyfin/jellyfin": "Stream a personal media library",
    "syncthing/syncthing": "Synchronize folders between devices",
    "home-assistant/core": "Automate smart home devices",
}
START, END = "<!-- upstream starts -->", "<!-- upstream ends -->"


def fetch(repo):
    try:
        req = Request(f"https://api.github.com/repos/{repo}/releases/latest",
                      headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                               "User-Agent": "Santosh-Release-Watch"})
        with urlopen(req, timeout=12) as res:
            item = json.load(res)
        stamp, tag = item["published_at"], item["tag_name"]
        if (item["prerelease"] or item["draft"] or
                not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9./+_-]{0,99}", tag) or
                ".." in tag or datetime.fromisoformat(stamp.replace("Z","+00:00")) > datetime.now(timezone.utc)):
            raise ValueError()
        return [stamp, tag]
    except (OSError, KeyError, ValueError, TypeError, AttributeError):
        print(f"::warning::No verified release for {repo}. Retaining any previous entry.")
        return None


def build(rows, page):
    ordered = sorted(rows, key=lambda name: (rows[name][0], name), reverse=True)
    lines = []
    for name in ordered:
        stamp, tag = rows[name]
        link = f"https://github.com/{name}/releases/tag/{quote(tag, safe='/.+-')}"
        lines.append(f"| [{name} {tag}]({link}) | {WATCH[name]} | {stamp[:10]} |")
    header = "| Project and release notes | Use it to | Published (UTC) |\n|---|---|---|\n"
    intro = "Stable releases from other teams, checked hourly on GitHub."
    block = (START + "\n## Open-source releases I follow\n\n" + intro + "\n\n" + header +
             "\n".join(lines[:5]) + "\n\n[See all tracked projects](UPSTREAM.md)\n" + END)
    if START not in page and END not in page:
        page = page.rstrip() + "\n\n" + block + "\n"
    else:
        if page.count(START)!=1 or page.count(END)!=1 or page.index(START)>page.index(END):
            raise ValueError("Unexpected profile markers")
        page = page.split(START)[0] + block + page.split(END)[1]
    return page, "# Open-source releases I follow\n\n" + intro + " Each link opens the maintainer’s release notes. If a check fails, the previous release stays visible.\n\n" + header + "\n".join(lines) + "\n"


if __name__ == "__main__":
    cache = Path("upstream.json")
    old = json.loads(cache.read_text()) if cache.exists() else {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = dict(zip(WATCH, pool.map(fetch, WATCH)))
    count = sum(bool(v) for v in results.values())
    print(f"Verified {count} of {len(WATCH)} upstream releases")
    if not count:
        raise SystemExit("Upstream unavailable. Preserving existing files.")
    rows = {k:v or old.get(k) for k,v in results.items() if v or old.get(k)}
    path = Path("README.md")
    page, index = build(rows, path.read_text())
    assert build(rows, page) == (page, index)
    path.write_text(page)
    Path("UPSTREAM.md").write_text(index)
    cache.write_text(json.dumps(rows, sort_keys=True, indent=2)+"\n")
