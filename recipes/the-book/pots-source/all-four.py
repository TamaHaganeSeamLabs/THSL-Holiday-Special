import re,asyncio,pathlib
from lib import *
R=pathlib.Path('.')
STEM={G2,'#E8C6D0','#F0CBD6','#A8783F',ORG}; DROP={'#FBE6C4','#FF9C8A','#EE9468','#8FB4E0','#FFE08A','#DB6A6A'}
def attr(t,k):
    m=re.search(r'(?<![\w-])'+k+r'="([^"]*)"',t); return m.group(1) if m else None
def put(t,k,v):
    return re.sub(r'(?<![\w-])'+k+r'="[^"]*"',f'{k}="{v}"',t,1) if attr(t,k) is not None else re.sub(r'\s*(/?)>$',lambda m:f' {k}="{v}"{m.group(1)}>',t,1)
def one(m):
    t=m.group(0); tag=m.group(1); st=attr(t,'stroke'); fi=attr(t,'fill'); w=float(attr(t,'stroke-width') or 1)
    if tag=='text':
        f=attr(t,'font-family'); z=float(attr(t,'font-size'))
        if f!='Bowlby One': return put(t,'fill','#000')
        t=put(put(t,'fill','#fff'),'stroke','#000'); t=put(t,'paint-order','stroke'); t=put(t,'stroke-linejoin','round'); return put(t,'stroke-width',{'Bowlby One':6 if z>36 else 4}.get(f,3.4 if z>30 else 2.2))
    if st in DROP: return ''
    if st in(None,'none'):
        if fi in(None,'none'): return t
        if fi==K: return put(t,'fill','#000')
        W=float(attr(t,'width') or 0) if tag=='rect' else 0
        t=put(t,'fill','#fff')
        if W>=352: return t
        small=tag=='rect' and W<=10
        return put(put(t,'stroke','#999' if small else '#000'),'stroke-width','1' if small else '1.7')
    if st==K:
        t=put(t,'stroke','#000')
        return put(t,'fill','#000' if fi==K else '#fff') if fi not in(None,'none') else t
    if st==CREAM: return put(t,'stroke','#fff')
    if st==G3: return put(put(t,'stroke','#000'),'stroke-width','1.1')
    if st=='#DFCB9A': return put(t,'stroke','#ccc')
    if st in STEM and w>=3:
        o=put(put(t,'stroke','#000'),'stroke-width',w+2.6); i=put(put(t,'stroke','#fff'),'stroke-width',max(w-1.4,1.8)); return o+i
    return put(put(t,'stroke','#000'),'stroke-width',min(w,1.8))
def bw(h):
    head,body=h.split('</style>',1); i=head.index('@page'); css=head[i:]
    for c in(RED,NAVY,'#1C1530','#3A3046','#4D4258'): css=css.replace(c,'#000')
    css=css.replace(GOLD,'#fff').replace(ORG,'#fff').replace('#D0CED6','#888')
    css+='.n,.num,.note>b,.note h3 b{background:#fff!important;color:#000!important;box-shadow:inset 0 0 0 1.7px #000}.kid{background:#fff;box-shadow:inset 0 0 0 1.6px #000}ul li:before{background:#000!important;transform:scale(.7)}'
    body=re.sub(r'style="([^"]*)"',lambda m:'style="'+m.group(1).replace(NAVY,'#000').replace(RED,'#000')+'"',body)
    body=re.sub(r'<(path|rect|circle|ellipse|text)\b[^>]*>',one,body)
    return head[:i]+css+'</style>'+body
big=(R/'pots.html').read_text(); small=(R/'pots6.html').read_text()
# kids' page for the big one
m=re.search(r'<div class="pg">(?:(?!<div class="pg">).)*?class="bxp".*?class="fh"[^>]*></div></div>',small,re.S); kids=m.group(0)
big=big.replace('</body>',kids.replace('class="pg"','class="pg" style="position:relative;width:1056px;height:816px"',1)+'</body>')
need=".bxp{position:absolute;width:352px;height:408px;padding:20px 24px}.l{display:flex;gap:7px;align-items:flex-end;font-weight:750;font-size:13pt;white-space:nowrap}.l i{flex:1;border-bottom:1.6px solid #1C1530;height:24px}.l.s{font-size:10.5pt;margin-top:7px}.po{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);width:150px}.fv{position:absolute;top:0;bottom:0;border-left:1.5px dashed #9A95A6}.fh{position:absolute;left:0;right:0;border-top:1.5px dashed #9A95A6}"
big=big.replace('</style>',need+'</style>')
def by(h,x,y,w,z,vb):  # "Colored by" line on the front
    add=f'<text x="{x}" y="{y}" font-family="Overpass" font-weight="700" font-size="{z}">Colored by</text><path d="M{x+z*5.1} {y+2}H{x+w}" stroke="#000" stroke-width="1.6"/>'
    k=h.index(vb); e=h.index('</svg>',h.index('Growing of Things in Pots<' if '352' in vb else 'of Things in Pots<',k)); return h[:e]+add+h[e:]
bb=by(bw(big),110,830,330,17,'viewBox="0 0 550 850"')
# small cover: lift the title a hair to make room for the line
sb=bw(small).replace('x="176" y="389"','x="176" y="382"'); sb=by(sb,78,402,196,11.5,'viewBox="0 0 352 408"')
out={'growing-things-in-pots-small.pdf':small,'growing-things-in-pots-small-coloring.pdf':sb,'growing-things-in-pots-big.pdf':big,'growing-things-in-pots-big-coloring.pdf':bb}
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for n,h in out.items():
            f=R/(n[:-4].replace(' ','_')+'.html'); f.write_text(h); g=await b.new_page(); await g.goto(f.resolve().as_uri()); await g.evaluate('document.fonts.ready')
            await g.pdf(path='../'+n,prefer_css_page_size=True,print_background=True); await g.close()
        await b.close()
asyncio.run(go())
