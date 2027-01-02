"""Hourly discoveries plus daily or weekly study items. No paid AI API."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlsplit, quote
from xml.etree import ElementTree
import json, re, html
from daily_pick import read, IST, JOURNAL, SITE, FEEDS
from section_catalog import CATALOG
from watch_releases import WATCH, GROUPS

PATH=Path("section-updates.json")
EXTRA=[
    ("OpenAI","https://openai.com/news/rss.xml","openai.com"),
    ("Anthropic","https://www.anthropic.com/news/rss.xml","www.anthropic.com"),
    ("Google AI","https://blog.google/technology/ai/rss/","blog.google"),
    ("AWS","https://aws.amazon.com/blogs/aws/feed/","aws.amazon.com"),
    ("Google Cloud","https://cloud.google.com/blog/rss/","cloud.google.com"),
]
AI={"AI","OpenAI","Anthropic","Google AI"}
def key(url): return url.rstrip("/").lower().split("#")[0]
def valid(url):
    p=urlsplit(url)
    return p.scheme=="https" and bool(p.hostname) and not p.username and not p.password and bool(re.fullmatch(r"[a-zA-Z0-9.-]+",p.netloc)) and not re.search(r"[\s<>\"']",url)
def rss(source,now):
    brand,feed,host=source
    try: items=ElementTree.fromstring(read(feed)).findall("./channel/item")
    except (OSError,ValueError,ElementTree.ParseError):
        print(f"Source unavailable: {brand}")
        return []
    rows=[]
    for x in items[:15]:
        try:
            stamp=parsedate_to_datetime(x.findtext("pubDate") or "").astimezone(IST)
            link=x.findtext("link","").split("?")[0].split("#")[0]
            title=" ".join(html.unescape(x.findtext("title","")).split())
            if urlsplit(link).hostname not in {host, "www."+host, host.removeprefix("www.")} or not valid(link) or not 5<len(title)<120 or not timedelta(0)<=now-stamp<=timedelta(days=14):continue
            # Exclude consumer promotions and generic annual roundups.
            if re.search(r"resolutions|biggest announcements|holiday gift|year in review|shopping",title,re.I):continue
            if brand in AI and not re.search(r"AI|model|agent|LLM|Gemini|Claude|GPT|reasoning|inference|tool|SDK|evaluation|API|research",title,re.I):continue
            group="AI & MCP" if brand in AI else "Tech Radar"
            rows.append((stamp,group,title,f"{brand} · Source published {stamp.date()}. Read the original announcement for availability, compatibility and prerequisites.",link))
        except (TypeError,ValueError,OverflowError):continue
    return rows
def compose(now,history,previous,upstream,fetch_rss=rss,verify=read):
    day=now.date().isoformat(); clock=now.strftime("%H:%M")
    seen={key(r[3]) for r in history+previous}
    titles={r[1].casefold() for r in history+previous}
    fresh=[]
    def add(group,title,detail,link,check=False):
        if key(link) in seen or title.casefold() in titles or not valid(link) or not 4<len(title)<120 or len(detail)>850:return False
        if check:
            try:
                if not verify(link):return False
            except (OSError,ValueError):return False
        fresh.append([group,title,detail,link,day,clock]);seen.add(key(link));titles.add(title.casefold());return True
    for group,entries in CATALOG.items():
        if group=="Career Roadmaps":
            if any(r[0]==group and (now.date()-datetime.fromisoformat(r[4]).date()).days<7 for r in history):continue
        elif any(r[0]==group and r[4]==day for r in history):continue
        for title,detail,link in entries:
            if add(group,title,detail,link,True):break
    with ThreadPoolExecutor(max_workers=6) as pool:
        stories=[row for batch in pool.map(lambda src:fetch_rss(src,now),FEEDS+EXTRA) for row in batch]
    # At most two genuine new announcements from each stream per run.
    for group in ("Tech Radar","AI & MCP","Article recommendations"):
        if group=="Article recommendations" and any(r[0]==group and r[4]==day for r in history):continue
        added=0
        for stamp,kind,title,detail,link in sorted(stories,reverse=True):
            if kind!=group and group!="Article recommendations":continue
            if group=="Article recommendations":
                if not re.search(r"\.NET|Azure|Python|GitHub|Cloudflare|AWS|Google Cloud|SDK|developer|agent|model|architecture|API|security",detail+" "+title,re.I):continue
                detail="Recommended technical reading. "+detail
            if add(group,title,detail,link,True):added+=1
            if added>=(1 if group=="Article recommendations" else 2):break
    releases=[]
    for name,(stamp,tag) in upstream.items():
        if name not in WATCH:continue
        date=datetime.fromisoformat(stamp.replace("Z","+00:00")).astimezone(IST)
        if timedelta(0)<=now-date<=timedelta(days=21):
            link=f"https://github.com/{name}/releases/tag/{quote(tag,safe='/.+-')}" if "/" in name else f"https://pypi.org/project/{name}/{tag}/"
            releases.append((date,name,tag,link))
    for date,name,tag,link in sorted(releases,reverse=True):
        if add("GitHub Discovery",f"{name} {tag}",f"{WATCH[name]}. Stable release published {date.date()}; open the maintainer's notes for changes.",link): 
            if sum(r[0]=="GitHub Discovery" for r in fresh)>=3:break
    # Retain an archive, limiting each group independently.
    counts={};rows=[]
    for r in fresh+history:
        n=counts.get(r[0],0)
        if n<12:rows.append(r);counts[r[0]]=n+1
    return rows,fresh

if __name__=="__main__":
    now=datetime.now(IST)
    history=json.loads(PATH.read_text()) if PATH.exists() else []
    initial=history
    # Correct two editorial selections that were general-interest roundups.
    history=[r for r in history if not re.search(r"resolutions with Search|biggest announcements in 2026",r[1],re.I)]
    # Include existing daily feed to avoid re-publishing the same source.
    previous=json.loads(Path("daily-picks.json").read_text()) if Path("daily-picks.json").exists() else []
    try:previous+=json.loads(read(JOURNAL+"/updates.json"))
    except (OSError,ValueError):pass
    upstream=json.loads(Path("upstream.json").read_text())
    rows,fresh=compose(now,history,previous,upstream)
    if rows!=initial:
        PATH.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
        print("New section rows:", {g:sum(r[0]==g for r in fresh) for g in sorted({r[0] for r in fresh})})
    if rows:
        page=Path("README.md")
        before=page.read_text()
        latest=rows[0][4]
        groups=len({r[0] for r in rows if r[4]==latest})
        line=f"**Website updates** · {groups} sections updated on {latest} · [Explore Tech on Weekends]({SITE}/#history)"
        if "**Website updates**" in before:
            after=re.sub(r"^\*\*Website updates\*\*.*$",lambda _:line,before,flags=re.M)
        else:
            after=before.replace("**Daily pick**",line+"\n\n**Daily pick**",1)
        if before!=after:page.write_text(after)
    if not fresh:print("No new qualifying content; preserving archive.")
