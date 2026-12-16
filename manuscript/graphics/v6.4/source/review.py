"""Export the changed illustrations side by side from the two private proofs."""
from base64 import b64encode
from html import escape
from pathlib import Path
import sys
from lxml import html

here = Path(__file__).resolve().parent.parent
old = here.parent / "v6.3"
changes = {
    1: ("When did the weekend end?",
        "The SQLite prototype arrived on Monday, September 7. The timeline now separates it from Sunday’s investigation and shows why the manuscript went back into review after approval."),
    7: ("Would dropping the rights field fix it?",
        "All 30 sources with unresolved rights had another open field. The remaining 19 had other open fields only. The new key shows why all 49 would still need a decision."),
    8: ("What did the clock miss?",
        "The $1.48 estimate falls within the $3.79 usage period. A commit has a timestamp. The record gives no total for the human time behind those decisions."),
}
heading = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Work Autopsy · V6.4 · Figure review</title>
<style>
*{box-sizing:border-box}
body{margin:0 auto;padding:0 4vw 60px;max-width:1440px;background:#faf9f5;color:#161512;font:18px/1.5 Arial,Helvetica,sans-serif}
header{padding:38px 0 22px;border-top:6px solid #141310}
small,nav,.step,figcaption,summary,label,footer{font:14px/1.45 "DejaVu Sans Mono",Consolas,monospace}
small{display:block;border-left:7px solid #aa242b;color:#54504a;padding-left:10px;letter-spacing:.05em}
h1,h2{line-height:1.06;margin:12px 0;letter-spacing:-.045em}h1{font-size:clamp(41px,5.4vw,78px)}
h2{font-size:clamp(29px,3.2vw,43px)}p{max-width:67ch;margin:8px 0 16px}
a{color:inherit;text-decoration-color:#aa242b;text-underline-offset:4px}
a:hover,summary:hover,label:hover,.step{color:#aa242b}
:focus-visible{outline:3px solid #aa242b;outline-offset:4px}
nav{display:flex;flex-wrap:wrap;align-items:center;margin:0}
nav a{margin:6px 20px 6px 0}
section{border-top:2px solid #151412;padding:24px 0 42px;scroll-margin-top:10px}
.step{display:flex;justify-content:space-between;font-weight:bold}
.step a{font-weight:400;color:#54504a}
.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px;align-items:start}
figure{margin:15px 0 0;min-width:0}
figcaption{font-weight:bold;margin:0 0 7px;color:#aa242b}
figure+figure figcaption{color:#55524c;font-weight:normal}
img{display:block;width:100%;height:auto;outline:1px solid #ccc7bd}
input{accent-color:#aa242b;height:17px;width:17px;vertical-align:middle;margin:0 7px 0 0}
label,summary{cursor:pointer;display:inline-block;padding:8px 0}
summary{display:list-item;font-weight:bold}details{border-top:1px solid #c9c5bb;margin-top:15px}
dt{font-weight:bold}dd{margin:2px 0 12px}
input:checked ~ .pair{display:block;max-width:960px;margin:auto}
input:checked ~ .pair figure+figure{display:none}
footer{border-top:1px solid #161512;padding-top:16px;color:#54504a}
@media(max-width:920px){.pair{display:block}figure+figure{margin-top:28px}}
@media(max-width:540px){small,nav,.step,figcaption,summary,label,footer{font-size:12px}body{font-size:16px}header{padding-top:26px}}
@media print{header,nav,details,input,label,.step a,footer{display:none}section{break-after:page;break-inside:avoid}.pair{display:grid}figure+figure{margin-top:15px}}
</style></head><body id="top">
<header><small>AI WORK AUTOPSY &nbsp;/&nbsp; JOHN CRAFTS</small>
<h1>Figure review</h1>
<p>Three illustrations changed in V6.4. Each proposed revision appears first, followed by the previous proof. The other seven figures and the cover are unchanged.</p>
<nav aria-label="Compare figures"><a href="#fig01">01 &nbsp; Timeline</a><a href="#fig07">07 &nbsp; Source migration</a><a href="#fig08">08 &nbsp; Time and cost</a></nav>
</header>"""

def build(path):
    docs = [html.parse(str(base / "reading-proof.html")) for base in (here, old)]
    parts = [heading]
    for i in range(1, 11):
        num = f"{i:02d}"
        fig = [doc.getroot().get_element_by_id("fig-" + num) for doc in docs]
        images = [f.find(".//img") for f in fig]
        data = [(base / im.get("src")).read_bytes() for base, im in zip((here, old), images)]
        assert (data[0] != data[1]) == (i in changes)
        if i not in changes:
            continue
        title, text = changes[i]
        parts.append(f"""<section id="fig{num}">
<div class="step">FIG. {num}<a href="#top">Index ↑</a></div>
<h2>{escape(title)}</h2><p>{escape(text)}</p>
<input type="checkbox" id="only{num}"><label for="only{num}">Show V6.4 alone at full width</label>
<div class="pair">""")
        for im, raw, caption in zip(images, data, ["V6.4 / PROPOSED", "V6.3 / PREVIOUS"]):
            im.set('src', 'data:image/svg+xml;base64,' + b64encode(raw).decode())
            parts.append(f'<figure><figcaption>{caption}</figcaption>' +
                         html.tostring(im, encoding="unicode", with_tail=False) + '</figure>')
        parts.append('</div>')
        desc = fig[0].find('.//details')
        desc.find('summary').text = "Read the revised figure as text"
        parts.append(html.tostring(desc, encoding="unicode", with_tail=False) + '</section>')
    parts.append('<footer>AI WORK AUTOPSY &nbsp; / &nbsp; V6.4 &nbsp; / &nbsp; PRIVATE REVIEW</footer></body></html>')
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
