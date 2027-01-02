"""Exercise the static notebook in Chrome without sending data to another service."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
import json
import subprocess

page = Path("_site/index.html").read_text()
count = len(ET.parse("_site/feed.xml").findall("./channel/item"))
assert count >= 6
with TemporaryDirectory() as tmp:
    check = Path(tmp) / "check.html"
    check.write_text("""<!doctype html><meta charset="utf-8"><body>
    <iframe id="phone" width="360" height="740"></iframe>
    <iframe id="desktop" width="1280" height="880"></iframe>
    <script>
    const verify=(test, msg)=>{if(!test)throw Error(msg)};
    for (const box of document.querySelectorAll('iframe')){
      box.onload=()=>{
        let doc=box.contentDocument;
        if(!doc.querySelector('main'))return;
        const visible=()=>doc.querySelectorAll('article:not([hidden])').length;
        const q=doc.querySelector('input'), topic=doc.querySelector('select');
        verify(visible()===COUNT, 'Initial note count');
        verify(doc.documentElement.scrollWidth<=doc.documentElement.clientWidth,'Horizontal overflow');
        q.value='tokens parallel';q.dispatchEvent(new Event('input'));
        verify(!doc.getElementById('reserve-before-dispatch').hidden,'Search result');
        topic.value='Queues';topic.dispatchEvent(new Event('change'));
        verify(doc.getElementById('reserve-before-dispatch').hidden,'Combined filter');
        q.value='';q.dispatchEvent(new Event('input'));
        verify(!doc.getElementById('bounded-retries').hidden,'Topic result');
        topic.value='';topic.dispatchEvent(new Event('change'));
        verify(visible()===COUNT,'Reset');
        for(const a of doc.querySelectorAll('h2 a'))verify(doc.getElementById(a.hash.slice(1)),'Anchor');
        box.setAttribute('data-pass',box.id);
      };
      box.srcdoc = SOURCE;
    }
    </script>""".replace('COUNT', str(count)).replace('SOURCE', json.dumps(page).replace('</','<\\/')))
    result = subprocess.run(["google-chrome","--headless","--disable-gpu","--disable-background-networking",
                             "--user-data-dir="+tmp+"/browser","--virtual-time-budget=4000",
                             "--dump-dom",check.as_uri()], capture_output=True,text=True,timeout=45)
    for view in ("phone","desktop"):
        if f'data-pass="{view}"' not in result.stdout:
            raise RuntimeError(view+" check failed: "+result.stderr[-450:])
        print(view,"passed: layout, filters, search, note count and deep links")
