"""Build the local V6.4 proof, gallery and optional single-file reading copy."""
import argparse
from base64 import b64encode
from hashlib import sha256
from html import escape
from pathlib import Path
import re
import subprocess

from lxml import etree, html

here = Path(__file__).resolve().parent.parent
g = here.parent
ms = g.parent / "v3" / "AI-WORK-AUTOPSY-V3.1-READER-DRAFT-v6.4.md"
cover = "../cover/AI-Work-Autopsy-Cover-Proof-02.png"
placements = [
    (1, "The weekend timeline", "We killed the answer we already thought we had fixed."),
    (2, "The working loop", "I can tell you who typed the message."),
    (4, "Short prompts, long replies", "ADAM 3 showed the same basic shape."),
    (5, "What the handoff missed", "Brain Swap exposed two different state problems"),
    (6, "What broke the sequence?", "We fired the org chart."),
    (7, "Better at what, exactly?", "Even an average for a single population"),
    (3, "The source migration", "The software had passed. The proposal had lost."),
    (8, "What we measured", "If I repeated the project,"),
    (10, "Five questions", "You do not need an elaborate protocol"),
    (9, "From paper to manuscript", "Testing a deployment locally"),
]
# Plain-text alternatives for narrow displays. The same explanations are available offline.
alternatives = {
    1: [
        ("September 4–6", "The repository began on Friday at 23:18 Eastern. The five-stage sequence was retired on Saturday at 17:57. On Sunday came the handoff at 11:21–11:37, migration audit at 12:57, experiment merge at 17:50 and evidence intake at 19:09."),
        ("September 7–11", "The SQLite prototype arrived on Monday, September 7. John rejected V2 that week and the reconstruction began."),
        ("December 13–15", "John accepted V5, then approved V6.2 and the cover on December 15. A reader asked John about the wording in Chapter 7. The dates mark events. Total labor hours are unknown.")],
    2: [
        ("John", "Asks a question, sets a constraint, makes a correction or brings back a result."),
        ("ADAM", "Checks the current Git record and breaks down the task. It can work directly or give John a job for Astra to run locally."),
        ("The next turn", "ADAM interprets the result. Git records what changed or why it stayed the same. John can accept, reject or redirect the work.")],
    4: [
        ("ADAM 2", "In 32 pairs the median prompt was 58 words and the median reply was 757. Twelve prompts were 25 words or fewer."),
        ("ADAM 3", "In 36 pairs the medians were 37.5 and 566 words. Fourteen prompts were 25 words or fewer."),
        ("ADAM 1", "Gaps and ordering issues limit comparisons. Word counts do not measure intellectual effort.")],
    5: [
        ("11:21", "The project saved review results after the first chat had described the next step."),
        ("11:33", "ADAM 2 checked the newer Git record and assessed the findings."),
        ("11:37", "ADAM 2 revised and accepted DEC-0011. John still had to explain the division of local work. All times are Eastern, September 6.")],
    6: [
        ("Choose and Collaborate", "Collaboration was one way to divide up a task."),
        ("Ground and Compound", "Both dealt with information that has to stay current."),
        ("Compound", "Keeping a result and deciding what to change were different jobs."),
        ("Verify", "The project checked sources, prompts and claims at different times. The September 5 decision retired the sequence and left its successor open.")],
    7: [
        ("Consulting", "GPT-4 users took 25.1% less time on selected tasks. On a different task they were less likely to be right."),
        ("Development", "Experienced developers using familiar repositories took 19% longer when early-2025 AI tools were available."),
        ("Math, standard GPT", "Against the control group, practice grades rose 48%. Unaided exam grades fell 17%."),
        ("Math, GPT tutor", "Against the same control, practice grades rose 127%. There was no statistically significant exam gain."),
        ("Radiology", "In a study of 227 radiologists, displaying AI predictions did not improve average diagnostic quality."),
        ("People working with AI", "On average the combination outperformed people alone but fell short of the stronger solo performer, human or AI.")],
    3: [
        ("28 of 77", "The dry run produced a mapping for all five fields. The mappings still needed approval."),
        ("49 of 77", "At least one field needed judgment. No source files changed during the September 6 audit."),
        ("30 of those 49", "Rights and at least one other field were unresolved. The other 19 had open questions only on other fields. Dropping rights would leave all 49 unresolved.")],
    8: [
        ("$3.79", "John’s reported September 6–7 API usage covered 235,624 input tokens and 136,366 output tokens."),
        ("$1.48", "Estimated list price of the two planned calls within that usage period."),
        ("$20 per month", "Separate ChatGPT subscription including a limited Codex allowance. John bought no extra credits."),
        ("Unknown", "Total human time spent setting up, checking, interpreting and fixing the work.")],
    10: [
        ("Who does what?", "Who can reject the work?"),
        ("Which information is in control?", "When the chat and the record disagree, which one wins?"),
        ("What does each check establish?", "An open link and a supported claim are different things."),
        ("What outcome are we calling success?", "Time to a draft or time to an approved result?"),
        ("What would make us change the setup or conclusion?", "How much review time would wipe out the gain?")],
    9: [
        ("Source", "Dell’Acqua and colleagues studied 758 knowledge workers."),
        ("EVD-0001", "On selected consulting tasks, GPT-4 users completed 12.2% more tasks in 25.1% less time on average."),
        ("EVD-0002", "On another task, GPT-4 users were less likely to be correct. These findings belong to the same study."),
        ("CLM-0005", "These records and other studies led the project to question whether gains would carry over to a different setting. The local test was the author’s recommendation.")],
}

css = """
.dates{font:16px/1.5 var(--sans);color:var(--label);margin:.45rem 0 0}
.by{margin-bottom:0}
article p,article li{text-wrap:pretty}
article>h1,article>h2,article>h3{text-wrap:balance}
article>p,article>li{hyphens:manual}
article>blockquote>p{max-width:100%}
article .sourceCode{max-width:100%;white-space:pre-wrap;overflow-wrap:anywhere}
article>div.sourceCode{max-width:665px}
article pre.sourceCode{padding:1em}
article code.sourceCode{font-size:1em}
article li>p{margin:0}
article figure{font:16px/1.45 var(--sans)}
.art{overscroll-behavior-x:contain}
figure details{color:var(--label);font:13px/1.5 var(--mono);margin-right:auto;min-width:0}
figure details[open]{flex-basis:100%}
figure details summary{width:fit-content}
figure dl{font:17px/1.48 var(--sans);color:var(--ink);margin-top:14px;border-left:3px solid var(--accent);padding:0 1em;max-width:44em}
figure dt{font-weight:700;margin:.66em 0 .1em}
figure dd{margin:0}
.actions,figcaption{column-gap:0}
.actions a,figcaption a{margin-left:19px}
.actions label,.actions a,figcaption summary,figcaption a,figcaption label{display:inline-block;padding-block:6px}
figcaption summary{display:list-item}
figcaption{gap:10px 0}
.zoom:checked ~ .art img{width:1100px}
@media(max-width:705px){
    .dates{font-size:15px}
    .zoom:checked ~ .art img{width:850px}
    article h1{letter-spacing:-.045em}
    article blockquote{padding-left:.78em}
    figcaption{font-size:12px;column-gap:0;justify-content:space-between}
    .actions a,figcaption a{margin-left:14px}
    .hide-extra{display:none}
    figure details{font-size:12px}
    figcaption label,figcaption a,figcaption summary{padding:6px 0}
}
@media print{
    .front-cover img{max-height:216mm;object-fit:contain}
    figure,.art{break-inside:avoid}
    figure img,.zoom:checked~.art img{width:100%;max-height:218mm;object-fit:contain}
    h1,h2,h3{break-after:avoid}
    .art{outline:none}
    article p,article li{widows:2;orphans:2}
}
"""
def serial(elem):
    return html.tostring(elem, encoding="unicode", with_tail=False)

def convert():
    cmd = ["pandoc", "-f", "gfm-tex_math_dollars", "-t", "html5", "--wrap=none", str(ms)]
    return html.fragment_fromstring(subprocess.check_output(cmd).decode(), create_parent="article")

def prepare():
    book = convert()
    original = (g / "reading-proof.html").read_text(encoding="utf-8")
    first = original.split('<header class="mast">')[0].replace('V6.2','V6.4').replace('src="cover/','src="../cover/')
    styles=(here/"source/reading.css").read_text(encoding="utf-8")
    script=(here/"source/reading.js").read_text(encoding="utf-8")
    first = first.replace("</style>", css + styles + "</style>")
    title, subtitle, dates = book[:3]
    head = '<header class="mast"><div class="kicker">Private reading proof &nbsp; / &nbsp; V6.4</div>'
    head += serial(title)+serial(subtitle)+'<div class="by">John Crafts</div><div class="dates">'+serial(dates[0])+'</div></header>'
    for item in (title,subtitle,dates):
        book.remove(item)
    chapters = [book[0]] + book.xpath('./h1')
    assert len(chapters)==11
    toc='<nav aria-label="Contents" id="index"><div><p class="navname">Contents</p>'
    for i,elem in enumerate(chapters):
        name = 'Opening' if i==0 else re.sub(r'^\d+\. ','',elem.text_content())
        label = f'{i:02d}' if i<10 else 'REF'
        toc += f'<a href="#{elem.get("id")}"><span>{label}</span>{escape(name)}</a>'
    toc+='</div><div class="plate-index"><p class="navname">Figures</p>'
    gps=(g/'preview.html').read_text(encoding='utf-8').split('<header>')[0].replace('Figure proofs 01–10','V6.4 · Figures 01–10')
    gps=gps.replace('</style>','nav,figcaption{gap:8px 0}nav a,figcaption a{margin-right:16px}figcaption b{margin-right:20px}dl{margin:10px auto 25px}dt{font-weight:bold;margin-top:8px}dd{margin-left:0}</style>')
    gps+='''<header><div class="meta">AI WORK AUTOPSY / V6.4 / JOHN CRAFTS</div>
<h1>Figures in reading order</h1><p>Review copy. Each SVG has a reader number. The filenames retain the original artwork IDs.</p></header>
<nav aria-label="Jump to a figure">'''
    gallery=[]
    for num,(source,name,after) in enumerate(placements,1):
        fid=f"{num:02d}"
        live,=(here/"figures").glob(f'{source:02d}-*.svg')
        doc=etree.parse(str(live)).getroot()
        assert 'FIG. '+fid in ''.join(doc.itertext())
        width,height=doc.get("width"),doc.get("height")
        alt=(doc.find("{*}title").text or name).rstrip(".")
        alt+=(" " if alt.endswith('?') else ". ")+doc.find("{*}desc").text.strip()
        label=f'Figure {fid}. {name}'
        toc+=f'<a href="#fig-{fid}"><span>{fid}</span>{escape(name)}</a>'
        gps+=f'<a href="#fig{fid}" title="{escape(name)}">{fid}</a>\n'
        dl=''.join(f'<dt>{escape(k)}</dt><dd>{escape(v)}</dd>' for k,v in alternatives[source])
        details=f'<details><summary>Read as text</summary><dl>{dl}</dl></details>'
        img=f'<img width="{width}" height="{height}" src="outlined/{live.name}" alt="{escape(alt)}">'
        fig=f'''<figure id="fig-{fid}" aria-label="{escape(label)}">
<input type="checkbox" id="zoom-{fid}" class="check zoom" aria-label="Enlarge figure {fid}">
<div class="art" tabindex="0" role="region" aria-label="{escape(name)}">{img}</div>
<figcaption class="controls">{details}<label for="zoom-{fid}"><span class="enlarge">Enlarge<span class="hide-extra"> figure</span></span><span class="fit">Fit to width</span></label><a href="#index">Index ↑</a></figcaption></figure>'''
        anchor,=[x for x in book if x.tag=='p' and x.text_content().startswith(after)]
        anchor.addnext(html.fromstring(fig))
        gallery.append(f'''<figure id="fig{fid}"><div class="paper" tabindex="0" role="region" aria-label="{escape(label)}">{img}</div>
<figcaption><b>FIG. {fid}</b><a href="figures/{live.name}" download>Editable SVG</a>
<a href="outlined/{live.name}" download>Outlined SVG</a><a href="#top">Index ↑</a></figcaption>{details}</figure>''')
    gps+=f'<a href="reading-proof.html">Reading proof</a><a href="{cover}">Approved cover</a></nav><input type="checkbox" id="zoom"><label class="tools" for="zoom">Enlarge figures</label>\n'
    gps+='\n'.join(gallery)+'</main></body></html>\n'
    toc+='</div></nav>'
    footer='''<footer>AI WORK AUTOPSY &nbsp; / &nbsp; V6.4 &nbsp; / &nbsp; PRIVATE READING PROOF
<p>Prepared for author review. The approved V6.2 edition is preserved. Project links require private repository access.</p>
<a href="#top">Back to cover ↑</a></footer></main>
<aside id="reading-progress" class="reader-progress" aria-label="Reading position" hidden>
<div class="reader-inner">
<div class="reader-meta">
<span class="reader-chapter"></span><span class="reader-place"></span><span class="reader-section"></span>
<span class="reader-percent" role="progressbar" aria-label="Reading progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">0%</span>
</div>
<div class="reader-track" role="navigation" aria-label="Jump to a chapter"></div>
</div>
</aside>
<script>''' + script + '''</script>
</body></html>'''
    return '\n'.join((first,head,toc,serial(book),footer,'')),gps

def build(single_file=None):
    txt,gallery=prepare()
    (here/'reading-proof.html').write_text(txt,encoding='utf-8')
    (here/'preview.html').write_text(gallery,encoding='utf-8')
    if single_file:
        for src in html.fromstring(txt).xpath('//img/@src'):
            mime = 'image/png' if src.endswith('.png') else 'image/svg+xml'
            raw=(here/src).read_bytes()
            txt=txt.replace(f'src="{src}"',f'src="data:{mime};base64,{b64encode(raw).decode()}"')
        single_file.write_text(txt,encoding='utf-8')
    files = [x for sub in ("figures","outlined") for x in sorted((here/sub).glob("*.svg"))]
    files += [ms,here/"reading-proof.html",here/"preview.html",here/cover]
    files += [here/"source"/name for name in ("layout.html","reading.css","reading.js","build.py","render.py","check.py","review.py")]
    import os
    (here/"SHA256SUMS").write_text("".join(f"{sha256(f.read_bytes()).hexdigest()}  {os.path.relpath(f,here)}\n" for f in files),encoding="utf-8")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--standalone",type=Path)
    build(parser.parse_args().standalone)

