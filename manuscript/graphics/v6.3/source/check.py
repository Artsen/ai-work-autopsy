"""Rebuild and verify live SVG artwork with Inkscape using several font families."""
import os,sys,itertools,subprocess,json,tempfile,concurrent.futures
from pathlib import Path
from lxml import etree as E
here=Path(__file__).resolve().parent
base=here.parent
# The first pair leaves both original font stacks active.
modes=[('default',None,None),('DejaVu','DejaVu Sans','DejaVu Sans Mono'),
       ('Noto','Noto Sans','Noto Sans Mono'),('Nimbus','Nimbus Sans','Liberation Mono')]
def clearance(a,b):
    # Positive for separated rectangles, negative for intersecting rectangles.
    return max(b[0]-a[2],a[0]-b[2],b[1]-a[3],a[1]-b[3])
def run(item):
    svg,fonts,work=item
    label,sans,mono=fonts
    doc=E.parse(str(svg))
    alltext=doc.findall('.//{*}text')
    assert not doc.xpath('//*[local-name()="foreignObject" or local-name()="script" or local-name()="image" or local-name()="clipPath" or local-name()="mask"]')
    assert len(doc.findall('{*}title'))==len(doc.findall('{*}desc'))==1
    assert alltext and not doc.xpath('//*[@href]')
    data=json.loads((work/(svg.stem+'.json')).read_text())
    zones=data['zones'];obs=data['obstacles'];height=data['height']
    if sans:
        for t in alltext:
            t.set('font-family',mono if 'Mono' in t.get('font-family') else sans)
    test=work/(label+'-'+svg.name)
    doc.write(str(test),encoding='utf-8')
    rows=subprocess.run(['inkscape',str(test),'--query-all'],capture_output=True,text=True,check=True).stdout.splitlines()
    bboxes={}
    for line in rows:
        if line.split(',')[0] in zones:
            key,x,y,w,h=line.split(',')
            x,y,w,h=map(float,(x,y,w,h))
            bboxes[key]=(x,y,x+w,y+h)
    assert set(bboxes)==set(zones) and len(zones)==len(alltext)
    errors=[]
    gaps=[]
    for key,bb in bboxes.items():
        x,y,r,b=bb
        l,t,u,d=zones[key]
        if x<0 or y<0 or r>960 or b>height or x>=r or y>=b:
            errors.append((key,'artboard',bb))
        # Allow a small glyph overhang on the measured line box, never on its frame.
        if min(x-l,y-t,u-r,d-b)<-1.5:
            errors.append((key,'text cell',round(min(x-l,y-t,u-r,d-b),1)))
        for k,a in obs.items():
            space=clearance(a,bb)
            gaps.append(space)
            if space<3:errors.append((key,'object',k,round(space,1)))
    pgaps=[]
    for (ka,a),(kb,b) in itertools.combinations(bboxes.items(),2):
        space=clearance(a,b)
        pgaps.append(space)
        if space<2:errors.append((ka,'neighbor',kb,round(space,1)))
    return [svg.stem[:2],label,len(bboxes),round(min(pgaps),1),round(min(gaps),1),errors]
def main():
    with tempfile.TemporaryDirectory() as scratch:
        work=Path(scratch)
        # Isolate the render so a failed check cannot replace an approved file.
        import shutil
        shutil.copytree(here,work/'source',ignore=shutil.ignore_patterns('__pycache__'))
        subprocess.run([sys.executable,str(work/'source/render.py')],env={**os.environ,'CHECK_DIR':scratch},check=True)
        inputs=sorted((base/'figures').glob('0[4-9]-*.svg'))
        assert len(inputs)==6
        for svg in inputs:
            if (work/'figures'/svg.name).read_bytes()!=svg.read_bytes():
                raise SystemExit(f'Rebuilt {svg.name} differs from the approved master')
        jobs=[(a,b,work) for a,b in itertools.product(inputs,modes)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(run,jobs))
    print('ID font lines closest-text closest-graphic errors')
    for result in results: print(*result)
    if any(r[-1] for r in results):sys.exit(1)
    print(sum(r[2] for r in results),'rendered lines checked. All checks passed.')
if __name__=='__main__':main()

