"""Build a static, searchable notebook from reviewed notes and published lab summaries."""
import html
import json
import re
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

URL = "https://santoshteknur.github.io/santoshteknur/"
BASE = "https://github.com/santoshteknur"
HUB = "techbeyond-engineering-hub"
escape = html.escape


def build(history, get):
    notes = json.loads(Path("notes.json").read_text())
    path = Path("lab-notes.json")
    cache = json.loads(path.read_text()) if path.exists() else {}
    for day, title in history:
        if day <= "2027-01-02" or day in cache:
            continue
        try:
            doc = get(f"https://raw.githubusercontent.com/santoshteknur/{HUB}/main/labs/{day}/README.md").decode()
        except OSError:
            print("::warning::Lab note unavailable. Retrying next refresh.")
            continue
        parts = re.split(r"^## ", doc, flags=re.M)
        details = []
        for part in parts[1:]:
            heading, _, body = part.partition("\n")
            if heading.strip().lower() in ("design", "design and limitations", "why it matters", "limitations"):
                details.append(" ".join(html.unescape(body).split())[:700])
        if details and details[0]:
            cache[day] = dict(id="lab-"+day, date=day, topic="Lab notes", title=title,
                              text=details[0], example=" ".join(details[1:]) or "See the worked example in the lab.",
                              source=f"{HUB}/tree/main/labs/{day}")
    path.write_text(json.dumps(cache, sort_keys=True, indent=2)+"\n")
    notes.extend(cache.values())
    notes.sort(key=lambda x:x["date"], reverse=True)
    assert len({n["id"] for n in notes}) == len(notes)
    cards = []
    index = ["# Today I Learned", "", f"[Search all notes]({URL}) · [RSS]({URL}feed.xml)", ""]
    channel = ET.Element("rss", version="2.0")
    feed = ET.SubElement(channel, "channel")
    for key,value in [("title","Santosh Teknur · Today I Learned"),("link",URL),("description","Short engineering notes and examples")]:
        ET.SubElement(feed,key).text=value
    for n in notes:
        slug = n["id"]
        assert re.fullmatch("[a-z0-9-]+",slug) and re.fullmatch("[A-Za-z0-9./_-]+",n["source"])
        day = date.fromisoformat(n["date"]).isoformat()
        url = URL+"#"+slug
        source = BASE+"/"+n["source"]
        title, topic, body, example = [escape(n[k]) for k in ("title","topic","text","example")]
        cards.append(f'''<article id="{slug}" data-topic="{topic}"><header>{topic} <time>{day}</time></header>
<h2><a href="#{slug}">{title}</a></h2><p>{body}</p><aside>{example}</aside>
<a class="link" href="{source}">View source ↗</a></article>''')
        index.append(f"- {day} · [{title}]({url}) · {topic}")
        item = ET.SubElement(feed,"item")
        for key,value in [("title",n["title"]),("link",url),("guid",url),("description",n["text"]+" "+n["example"])]:
            ET.SubElement(item,key).text=value
    Path("TIL.md").write_text("\n".join(index)+"\n")
    out = Path("_site")
    out.mkdir(exist_ok=True)
    page = Path("notebook.html").read_text().replace("<!--NOTES-->", "\n".join(cards))
    (out/"index.html").write_text(page)
    ET.ElementTree(channel).write(out/"feed.xml",encoding="utf-8",xml_declaration=True)
    return notes
