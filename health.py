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
    assert f"/labs/{day})" in page, "Latest project link missing"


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
    from daily_pick import HISTORY, SITE, read
    import time
    row = json.loads(HISTORY.read_text())[0]
    expected = today if now.hour >= 15 else today - timedelta(days=1)
    assert row[4] >= expected.isoformat(), "Missing daily pick after retry grace"
    profile = Path("README.md").read_text()
    assert row[3] in profile and SITE + "/" in profile
    rows = json.loads(Path("section-updates.json").read_text())
    # Cloudflare may cache the upstream feed for five minutes.
    cutoff = now - timedelta(minutes=20)
    def settled(r):
        return datetime.fromisoformat(r[4]+"T"+r[5]).replace(tzinfo=now.tzinfo) <= cutoff
    relevant = [r for r in rows if settled(r) and r[4] >= expected.isoformat()]
    if now.hour >= 15:
        assert any(r[4] == today.isoformat() for r in rows), "Missing today's section feed"
    for attempt in range(3):
        state = json.loads(read(SITE + "/api/health"))
        live = json.loads(read(SITE + "/api/updates"))
        shown = {r[3] for r in live["items"]}
        groups = {r[0] for r in relevant}
        visible = {r[0] for r in relevant if r[3] in shown}
        if state.get("storage") == "connected" and live.get("source") != "fallback" and groups <= visible and (not settled(row) or row[3] in shown):
            print("Cloudflare health connected; verified content groups:", sorted(visible))
            return
        if attempt < 2:time.sleep(10)
    raise RuntimeError("Cloudflare missing feed groups or latest daily pick")


if __name__ == "__main__":
    check("Cloudflare public daily and section updates", dashboard)
    check("Weekly lab, repository marker and profile link", weekly)
    for repo in TOOLS:
        check(repo + " release and SHA-256", lambda: package(repo))
    check("Tech on Weekends Cloudflare RSS", articles)
    if errors:
        raise SystemExit("Review GitHub Actions: " + ", ".join(errors))
