"""Select a public engineering resource once per IST date. No model or publisher key."""
from datetime import datetime, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo
from xml.etree import ElementTree
import html, json, re

IST = ZoneInfo("Asia/Kolkata")
HISTORY = Path("daily-picks.json")
JOURNAL = "https://tech-on-weekends-journal.daringblanket128.chatgpt.site"
SITE = "https://techonweekends.pages.dev"
FEEDS = [
    ("GitHub", "https://github.blog/changelog/feed/", "github.blog"),
    (".NET", "https://devblogs.microsoft.com/dotnet/feed/", "devblogs.microsoft.com"),
    ("Python", "https://blog.python.org/feeds/posts/default?alt=rss", "blog.python.org"),
    ("Azure", "https://azure.microsoft.com/en-us/blog/feed/", "azure.microsoft.com"),
    ("AI", "https://devblogs.microsoft.com/foundry/feed/", "devblogs.microsoft.com"),
    ("Cloudflare", "https://blog.cloudflare.com/rss/", "blog.cloudflare.com"),
]
PATTERNS = [
    ("bulkhead","Keep slow exports from blocking checkout",
     "An export backlog can occupy every worker before a checkout request arrives. Give exports and checkout separate concurrency limits. Try slowing exports by ten seconds and measure checkout latency and queue depth. Dedicated capacity protects checkout but can sit idle when demand shifts."),
    ("competing-consumers","What happens when two workers share a queue?",
     "Run two consumers against a queue of jobs. Stop one between saving a result and acknowledging the message. On redelivery, use the job ID to avoid saving a second result. Compare throughput and ordering with a single worker."),
    ("claim-check","Pass a reference instead of a large attachment",
     "Store a large document separately and put its identifier in the queue. Try expiring the document before the worker fetches it. Decide how to handle missing content, access checks and cleanup after successful processing."),
]
QUESTIONS = [
    ("Why does a second enumeration repeat the query?", "A deferred LINQ query executes when enumerated. For a stable local snapshot, materialize once. Example in C#\nvar snapshot = orders.Where(o => o.Paid).ToList();\nFollow-up — how much memory could that list require?", "https://learn.microsoft.com/en-us/dotnet/standard/linq/deferred-execution-lazy-evaluation"),
    ("What happens if two customers share a lookup key?", "ToDictionary rejects duplicate keys. Group the records first when duplicates are meaningful. Example in C#\nvar counts = orders.GroupBy(o => o.CustomerId).ToDictionary(g => g.Key, g => g.Count());\nFollow-up — when would you keep the original rows?", "https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.groupby"),
]


def read(url):
    with urlopen(Request(url,headers={"User-Agent":"TechOnWeekends-PublicFeed/1.0"}),timeout=9) as response:
        return response.read(2500000)


def candidates(now):
    day = now.weekday()
    if day == 5:
        for slug, title, detail in PATTERNS:
            yield ["System Design", title, detail, "https://learn.microsoft.com/en-us/azure/architecture/patterns/"+slug]
    if day == 1:
        for question in QUESTIONS:
            yield ["Interview Prep", *question]
    if day in (0,3):
        for group,title,body,url in [
            ("GitHub Discovery","Compare JSON files by structure with Difftastic","Reorder a pair of JSON properties and change one value. Compare the structural diff with a line diff to see what each highlights. Large inputs may fall back to a text diff.","https://github.com/Wilfred/difftastic"),
            ("Free Alternatives","Draw a system diagram locally with diagrams.net","Try the free draw.io desktop app as an alternative to Visio for a simple architecture diagram. Export an SVG and check labels. Desktop editing does not provide live multi-user collaboration.","https://github.com/jgraph/drawio-desktop")]:
            if day == (0 if group=="GitHub Discovery" else 3):
                yield [group,title,body,url]
    start=[0,1,1,5,4,3,0][day]
    stories=[]
    for brand,feed,host in FEEDS[start:]+FEEDS[:start]:
        try:
            items=ElementTree.fromstring(read(feed)).findall("./channel/item")
        except (OSError,ValueError,ElementTree.ParseError):
            continue
        for item in items[:12]:
            try:
                stamp=parsedate_to_datetime(item.findtext("pubDate") or "").astimezone(IST)
                url=item.findtext("link","").split("?")[0].split("#")[0].strip()
                title=" ".join(html.unescape(item.findtext("title","")).split())
                if urlsplit(url).netloc!=host or not 4<len(title)<120 or not timedelta(0)<=now-stamp<=timedelta(days=28):
                    continue
                if day==4 and brand=="AI":
                    group="AI & MCP"
                elif day==2:
                    group="Learning Resources"
                elif now-stamp<=timedelta(days=7):
                    group="Tech Radar"
                else:
                    group="Learning Resources"
                exercise={"AI":"Identify which model or API is needed. Try one synthetic input and record one limitation.",
                          ".NET":"Check the required SDK version. Reproduce one example in a temporary project and record what changed.",
                          "GitHub":"Check which accounts or repositories are eligible and whether the change requires an opt-in.",
                          "Azure":"Check regional availability and prerequisites before trying the feature. Review possible charges.",
                          "Cloudflare":"Sketch the request path and identify which part of the system the article discusses.",
                          "Python":"Check the supported Python versions and identify one compatibility consideration."}[brand]
                stories.append((stamp,[group,title,f"{brand} · Published {stamp.date()}. {exercise}",url]))
            except (TypeError,ValueError,OverflowError):
                continue
        if len(stories)>3:
            break
    for _,story in sorted(stories, reverse=True):
        yield story


def choose(now, history, previous):
    today=str(now.date())
    if any(row[4]==today for row in history):
        return history
    keys={x[3].rstrip("/").lower() for x in history+previous}
    titles={x[1].casefold() for x in history+previous}
    for group,title,summary,url in candidates(now):
        if title.casefold() in titles or url.rstrip("/").lower() in keys:
            continue
        if not re.fullmatch(r"https://[a-zA-Z0-9.-]+/[-a-zA-Z0-9_./%+~]+",url) or any(x in title for x in "<>"):
            continue
        try:
            if not read(url): continue
        except OSError:
            continue
        return [[group,title,summary,url,today,now.strftime("%H:%M")]]+history[:89]
    raise RuntimeError("No new verified item. Keep all earlier entries and retry.")


if __name__=="__main__":
    now=datetime.now(IST)
    history=json.loads(HISTORY.read_text()) if HISTORY.exists() else []
    try:
        previous=json.loads(read(JOURNAL+"/updates.json"))
    except (OSError,ValueError):
        previous=[]
    rows=choose(now,history,previous)
    assert rows==choose(now,rows,previous)
    HISTORY.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
    safe=html.escape(rows[0][1]).replace("[","&#91;").replace("]","&#93;").replace("@","&#64;")
    line=f"**Daily pick** · [{safe}]({rows[0][3]}) · {rows[0][4]} · [Tech on Weekends]({SITE}/)"
    path=Path("README.md")
    md=path.read_text()
    if "**Daily pick** · " in md:
        md=re.sub(r"^\*\*Daily pick\*\* · .*?$",lambda _:line,md,flags=re.M)
    else:
        assert "**Latest project**" in md
        md=md.replace("**Latest project**",line+"\n\n**Latest project**",1)
    path.write_text(md)
    print("Verified daily selection",rows[0][0],rows[0][4])
