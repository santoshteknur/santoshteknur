"""Audit only public data. Keep credentials limited to GitHub API reads."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import json
from pathlib import Path
import re
from refresh import TOOLS, OWNER, BASE, HUB, articles, get, labs

now = datetime.now(ZoneInfo("Asia/Kolkata"))
today = now.date()
errors = []


def check(title, fn):
    try:
        fn()
        print(f"OK: {title}")
    except Exception as exc:
        print(f"::error::{title} failed ({type(exc).__name__}).")
        errors.append(title)


def weekly():
    # Allow the entire Saturday and a delayed Sunday retry.
    due = today - timedelta(days=(today.weekday() - 5) % 7)
    if (today - due).days < 2:
        due -= timedelta(days=7)
    day, title = labs()[0]
    assert due.isoformat() <= day <= today.isoformat()
    raw = f"https://raw.githubusercontent.com/{OWNER}"
    meta = json.loads(get(f"{raw}/{HUB}/main/labs/{day}/meta.json"))
    assert meta["day"] == day and meta["title"] == title
    if day == today.isoformat():
        return
    page = Path("README.md").read_text()
    assert f"/labs/{day})" in page
    slug = re.sub("[^a-z0-9]+", "-", title.lower()).strip("-")[:65].rstrip("-")
    for candidate in [slug, slug + "-python", slug + "-example"]:
        try:
            marker = json.loads(get(f"{raw}/{candidate}/HEAD/PROJECT.json"))
        except (OSError, ValueError):
            continue
        if (marker.get("origin") == HUB and marker.get("day") == day
                and marker.get("sha256") == meta["sha256"]):
            assert BASE + "/" + candidate + ")" in page
            return
    raise RuntimeError("Check separate project publisher and PROJECT_REPO_TOKEN")


def package(repo):
    release = json.loads(get(f"https://api.github.com/repos/{OWNER}/{repo}/releases/latest"))
    tag = release["tag_name"]
    assert re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag)
    filename = TOOLS[repo][2].format(version=tag[1:])
    url = f"{BASE}/{repo}/releases/download/{tag}/{filename}"
    asset = next(a for a in release["assets"] if a["browser_download_url"] == url)
    digest = asset["digest"].removeprefix("sha256:")
    assert asset["size"] > 0 and re.fullmatch("[a-f0-9]{64}", digest)
    assert digest + "  " + filename in release["body"]


def dashboard():
    from daily_pick import HISTORY, JOURNAL, SITE, read
    row = json.loads(HISTORY.read_text())[0]
    assert row[4] == today.isoformat(), "Missing today's pick"
    assert row[3] in Path("README.md").read_text()
    assert row in json.loads(read(JOURNAL + "/updates.json"))
    print("Profile and journal match", row[4])
    page = read(SITE + "/").decode()
    state = json.loads(read(SITE + "/api/health"))
    print("Reader health", state.get("daily"), state.get("publication", {}).get("latestDaily"), "link present", row[3] in page)
    assert row[3] in page or row[1] in page, "Public homepage missing pick"


if __name__ == "__main__":
    check("Daily pick on profile, journal and public homepage", dashboard)
    check("Weekly lab, repository marker and profile link", weekly)
    for repo in TOOLS:
        check(repo + " release and SHA-256", lambda: package(repo))
    check("Tech on Weekends public article feed", articles)
    if errors:
        raise SystemExit("Review GitHub Actions: " + ", ".join(errors))
