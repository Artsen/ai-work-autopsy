"""Typeset layout.html and export ordinary SVG groups, live text and paths.
Uses PyMuPDF Story for HTML text flow. The small grid adapter covers the tracks,
gaps, alignment, margins and borders used in this document. No browser or network.
"""
import os, io, sys, math, re, json
from pathlib import Path
from lxml import html, etree as E
import pymupdf as mu
from fontTools.ttLib import TTFont

here = Path(__file__).resolve().parent
base = here.parent
out = base/'figures'
out.mkdir(exist_ok=True)
src = html.parse(str(here/'layout.html'))
rules = {}
def declarations(s):
    return {k.strip(): v.strip() for d in s.split(';') if ':' in d
            for k,v in [d.split(':',1)]}

for selector,body in re.findall(r'([^{}]+)\{([^{}]+)\}',src.findtext('.//style').split('@media')[0]):
    for k in selector.split(','):
        rules[k.strip()] = declarations(body)
def styles(node):
    s = {**rules.get(node.tag,{})}
    for c in node.get('class','').split():
        assert '.'+c in rules, c
        s.update(rules['.'+c])
    s.update(declarations(node.get('style','')))
    return s

root = Path(os.environ.get('FIGURE_FONTS','/usr/share/fonts/truetype'))
archive = mu.Archive(str(root))
faces = {'Reserve':'dejavu/DejaVuSans.ttf','ReserveBold':'dejavu/DejaVuSans-Bold.ttf',
         'Body':'liberation/LiberationSans-Regular.ttf', 'BodyBold':'liberation/LiberationSans-Bold.ttf',
         'Mono':'dejavu/DejaVuSansMono.ttf','MonoBold':'dejavu/DejaVuSansMono-Bold.ttf'}
fonts = {k:mu.Font(fontfile=str(root/v)) for k,v in faces.items()}
metrics={k:TTFont(str(root/v),lazy=True) for k,v in faces.items()}
def inset(face,initial,size):
    # Reserve the leading overhang of letters such as J in the wider test font.
    def bearing(key):
        font=metrics[key]
        glyph=font.getBestCmap().get(ord(initial))
        if not glyph:return 0.
        return size*font['hmtx'][glyph][1]/font['head'].unitsPerEm
    return max(0.,-bearing(face),-bearing(face.replace('Body','Reserve')))
fontcss = '\n'.join('@font-face{font-family:'+k+';src:url('+v+')}' for k,v in faces.items())
def num(s):
    return float(str(s).replace('px',''))
def fmt(n):
    return f'{n:.3f}'.rstrip('0').rstrip('.') if isinstance(n,(int,float)) else str(n)
def edges(s):
    a = [num(x) for x in s.split()]
    return {1:a*4,2:a*2,3:a+a[1:2],4:a}[len(a)]
def add(p,tag,**kw):
    return E.SubElement(p,tag,{k.replace('_','-'):fmt(v) for k,v in kw.items()})

def typeset(node,style,width):
    mono='Mono' in style.get('font-family','')
    bold=style.get('font-weight')=='700'
    face=('Mono' if mono else 'Body') + ('Bold' if bold else '')
    size=num(style['font-size'])
    tracking=num(style.get('letter-spacing',0))
    leading=float(style['line-height'])
    raw=html.tostring(node,encoding='unicode',with_tail=False,method='html')
    css=fontcss+('html,body,p,h1,h2,h3{padding:0;margin:0;font-family:%s;font-size:%spx;'
                'font-weight:normal;line-height:%s;text-align:left;}' % (face.replace('Body','Reserve'),size,leading))
    # Flow with the wider DejaVu Sans so that common font substitutions have room.
    story=mu.Story(html=raw,user_css=css,archive=archive)
    # Reserve room for tracking and rounding. Narrow cells can grow downwards.
    line_width=(width-3)/(1+max(0,tracking)/(size*(0.6 if mono else 0.5)))
    more,r=story.place(mu.Rect(0,0,line_width,5000))
    assert not more, raw
    stream=io.BytesIO()
    writer=mu.DocumentWriter(stream)
    dev=writer.begin_page(mu.Rect(0,0,width+100,r[3]+30))
    story.draw(dev)
    writer.end_page()
    writer.close()
    with mu.open(stream=stream.getvalue(),filetype='pdf') as doc:
        blocks=doc[0].get_text('dict',flags=mu.TEXT_PRESERVE_WHITESPACE)['blocks']
    lines=[]
    for block in blocks:
        for row in block['lines']:
            text=''.join(sp['text'] for sp in row['spans']).strip()
            if not text: continue
            f=fonts[face]
            advance=f.text_length(text,fontsize=size)+tracking*len(text)
            assert advance <= width+1, (face, text, advance, width)
            lines.append((text,row['spans'][0]['origin'][1],advance))
    actual=''.join(w for w,_,_ in lines)
    intended=node.text_content()
    squash=lambda t: ''.join(t.split())
    assert squash(actual)==squash(intended), (actual,intended)
    assert lines
    return r[3], (face,size,tracking,lines)

class Flow:
    def __init__(self,n,w):
        s = styles(n)
        self.s,self.n,self.w,self.kids,self.text=s,n,w,[],None
        self.before=num(s.get('margin-top',0))
        self.after=num(s.get('margin-bottom',0))
        if n.tag=='article':
            self.before=self.after=0
        value=s.get('width',str(w))
        self.w=w=(float(value[:-1])*w/100 if value.endswith('%') else num(value))
        pad=edges(s.get('padding','0'))
        self.borders=[]
        for i,edge in enumerate(['top','right','bottom','left']):
            k=s.get('border-'+edge,s.get('border','0'))
            if k!='0':
                thickness,kind,color=k.split()
                pad[i]+=num(thickness)
                self.borders.append((i,num(thickness),color))
        if n.tag in ('p','h1','h2','h3'):
            self.h,self.text=typeset(n,s,w)
            return
        if n.tag in ('hr','svg') or len(n)==0:
            self.h=num(s['height'])
            return
        top,right,bottom,left = pad
        gap=num(s.get('gap',0))
        tracks=s.get('grid-template-columns','1fr').split()
        m=len(tracks)
        free=w-left-right-gap*(m-1)-sum(num(x) for x in tracks if x!='1fr')
        widths=[free/tracks.count('1fr') if x=='1fr' else num(x) for x in tracks]
        assert min(widths)>0 and len(n)%m==0,(n.attrib,widths)
        y=top
        for start in range(0,len(n),m):
            nodes=[Flow(q,ww) for q,ww in zip(n[start:start+m],widths)]
            ht=max(a.h+a.before+a.after for a in nodes)
            x=left
            for a,ww in zip(nodes,widths):
                off=ht-a.before-a.after-a.h
                center=s.get('align-items')=='center'
                if not center and a.n.tag in ('div','aside','section'):
                    a.h+=off
                self.kids.append((x,y+a.before+(off/2 if center else 0),a))
                x+=ww+gap
            y+=ht+gap
        self.h=max(y-gap+bottom,num(s.get('height',0)))
    def paint(self,parent,x,y):
        global serial
        serial+=1
        s,n,w,h=self.s,self.n,self.w,self.h
        name=n.get('class',n.tag).split()[0]+'-'+str(serial)
        if self.text:
            face,size,letter,lines=self.text
            family=("'DejaVu Sans Mono', 'Courier New', monospace" if face.startswith('Mono')
                    else "Arial, 'Liberation Sans', Helvetica, 'DejaVu Sans', sans-serif")
            align=s.get('text-align','left')
            anchor={'left':'start','right':'end','center':'middle'}[align]
            tx=x+{'left':0,'right':w,'center':w/2}[align]
            for i,(t,baseline,advance) in enumerate(lines):
                iden=name+'-'+str(i+1)
                start=tx+inset(face,t[0],size) if anchor=='start' else tx
                elem=add(parent,'text',id=iden,x=start,y=y+baseline,font_family=family,
                         font_size=size,fill=s.get('color','#111111'))
                if anchor!='start':elem.set('text-anchor',anchor)
                if 'Bold' in face:elem.set('font-weight','700')
                if letter:elem.set('letter-spacing',fmt(letter))
                elem.text=t
                zones[iden]=[x,y,x+w,y+h]
            return
        if n.tag=='svg':
            g=add(parent,'g',id=name,transform='translate('+fmt(x)+' '+fmt(y)+')')
            assert list(map(float,n.get('viewbox').split()))==[0,0,w,h]
            for path in n:
                assert path.tag=='path'
                E.SubElement(g,'path',dict(path.attrib))
            obstacles[name]=[x,y,x+w,y+h]
            return
        if n.tag=='article':
            g=parent
        else:
            g=add(parent,'g',id=name)
        if s.get('background'):
            add(g,'rect',x=x,y=y,width=w,height=h,fill=s['background'])
            if n.tag=='hr' or 'track' in name or 'flag' in name:
                obstacles[name]=[x,y,x+w,y+h]
        if len(self.borders)==4:
            _,sw,col=self.borders[0]
            add(g,'rect',x=x+sw/2,y=y+sw/2,width=w-sw,height=h-sw,fill='none',stroke=col,stroke_width=sw)
        for i,sw,col in self.borders:
            bx,by,bw,bh=[(x,y,w,sw),(x+w-sw,y,sw,h),(x,y+h-sw,w,sw),(x,y,sw,h)][i]
            if len(self.borders)!=4:
                add(g,'rect',x=bx,y=by,width=bw,height=bh,fill=col)
            obstacles[name+'-edge-'+str(i)]=[bx,by,bx+bw,by+bh]
        if n.get('data-words'):
            assert abs(float(s['width'].rstrip('%'))/100-float(n.get('data-words'))/800)<1e-8
            g.set('data-words',n.get('data-words'))
        for dx,dy,kid in self.kids:
            kid.paint(g,x+dx,y+dy)

for p in src.findall('.//article'):
    serial=0
    zones={};obstacles={}
    key=p.attrib['data-file']
    if len(sys.argv)>1 and key[:2] not in sys.argv[1:]:continue
    page=Flow(p,960)
    H=page.h=math.ceil(page.h)
    svg=E.Element('svg',{'xmlns':'http://www.w3.org/2000/svg','width':'960','height':str(H),
           'viewBox':f'0 0 960 {H}','role':'img','aria-labelledby':'title desc','lang':'en'})
    add(svg,'title',id='title').text=' '.join(p.find('.//h1').itertext())
    add(svg,'desc',id='desc').text=p.get('aria-label')
    page.paint(svg,0,0)
    destination=out/(key+'.svg')
    destination.write_bytes(E.tostring(svg,encoding='utf-8',pretty_print=True))
    if os.environ.get('CHECK_DIR'):
        Path(os.environ['CHECK_DIR'],key+'.json').write_text(json.dumps(dict(zones=zones,obstacles=obstacles,height=H)))
    print(destination.name,H,len(zones),'lines of live text')

