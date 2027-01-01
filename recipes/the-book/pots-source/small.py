import asyncio
from lib import *
scene=front().replace('<svg class="full" viewBox="0 0 550 850">','<svg x="0" y="88" width="352" height="277" viewBox="0 229 550 432" preserveAspectRatio="xMidYMin slice">',1)
cover=f'''<svg class="cv" viewBox="0 0 352 408"><rect width="352" height="408" fill="{NAVY}"/>{scene}<rect y="364" width="352" height="44" fill="{RED}"/>
<text x="176" y="44" text-anchor="middle" font-family="Bowlby One" font-size="40" fill="{GOLD}" stroke="{K}" stroke-width="8" paint-order="stroke" stroke-linejoin="round">Not yet.</text>
<text x="176" y="78" text-anchor="middle" font-family="Overpass" font-weight="600" font-size="16.5" fill="#FFF9EC">This is a pot of dirt. Give it a minute.</text>
<text x="176" y="389" text-anchor="middle" font-family="Grenze Gotisch" font-weight="700" font-size="21" fill="{GOLD}">The Traditional Growing of Things in Pots</text></svg>'''
def box(i):
    g='#BDB9C6'; st=f'stroke="{g}" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"'
    def leg(x,f): return f'<path d="M{x-6} 88V122L{x-7*f} 128C{x-8*f} 135 {x+22*f} 135 {x+21*f} 128C{x+21*f} 121 {x+10*f} 121 {x+6*f} 115V88" {st}/>'
    p=f'<svg class="po" viewBox="-80 -12 160 148"><path d="M-54 14L-42 88H42L54 14" {st}/><rect x="-60" y="0" width="120" height="15" rx="3" {st}/><path d="M-52 0Q0 -9 52 0" {st}/>{leg(-18,-1)}{leg(18,1)}</svg>'
    return f'<div class="bxp"><div class="l"><b class="num">{i}</b>In here:<i></i></div><div class="l s">Planted<i></i>Food by<i></i></div>{p}</div>'
def n(*k): return '<span class="ns">'+''.join(f'<b class="n">{i}</b>' for i in k)+'</span>'
css=f'''{faces}
@page{{size:11in 8.5in;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font:400 11.9pt/1.27 Overpass,sans-serif;color:#1C1530;background:#fff}}b,strong{{font-weight:750}}p{{margin:0 0 5px}}
.pg{{width:1056px;height:816px;position:relative;page-break-after:always;overflow:hidden}}.pg:last-child{{page-break-after:auto}}
.a{{position:absolute;padding:20px 22px 14px}}.cv{{width:352px;height:408px;display:block}}
h1{{font:400 19pt/1.1 'Bowlby One';color:{RED}}}h2{{font:400 12.5pt/1.15 'Bowlby One';color:{NAVY};margin:9px 0 1px}}h3{{font:400 12.5pt/1.1 'Bowlby One'}}
.pls{{display:grid;grid-template-columns:308px 308px;gap:8px 44px;margin-top:5px}}.pl{{display:grid;grid-template-columns:58px 1fr;gap:9px;border-top:2px solid #D0CED6;padding-top:6px}}.pl h3{{display:inline}}.k{{color:{RED};font-weight:750}}.pl p{{margin:1px 0 0;line-height:1.24}}
.n{{display:inline-block;width:16px;height:16px;border-radius:50%;background:{NAVY};color:#fff;font:800 10px/17px Overpass;text-align:center;margin-left:3px;vertical-align:2px}}
ol{{list-style:none;counter-reset:s}}ol li{{counter-increment:s;position:relative;padding-left:20px;margin-bottom:4px}}ol li:before{{content:counter(s)'.';position:absolute;left:0;font-weight:700}}
ul{{list-style:none}}ul li{{position:relative;padding-left:15px;margin-bottom:3px}}ul li:before{{content:'';position:absolute;left:0;top:5px;width:8px;height:8px;border-radius:50%;background:{ORG}}}
.kid{{background:{GOLD};border-radius:4px;padding:1px 5px 0;font-weight:800}}.jf{{width:106px;float:right;margin:0 0 0 8px}}
.red{{border:3.5px solid {RED};border-radius:9px;padding:6px 11px 2px;margin-bottom:8px}}.red h3{{color:{RED}}}
.bxp{{position:absolute;width:352px;height:408px;padding:20px 24px}}.l{{display:flex;gap:7px;align-items:flex-end;font-weight:750;font-size:13pt;white-space:nowrap}}.l i{{flex:1;border-bottom:1.6px solid #1C1530;height:24px}}.l.s{{font-size:10.5pt;margin-top:7px}}.num{{width:32px;height:32px;border-radius:50%;background:{NAVY};color:#fff;font:400 15px/32px 'Bowlby One';text-align:center}}
.po{{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);width:150px}}
.fv{{position:absolute;top:0;bottom:0;border-left:1.5px dashed #9A95A6}}.fh{{position:absolute;left:0;right:0;border-top:1.5px dashed #9A95A6}}
.cols{{position:absolute;inset:26px 0 22px;columns:3;column-gap:44px;padding:0 22px;column-fill:auto}}
.note{{border-top:2px solid #D0CED6;padding:8px 0 5px}}.note h3{{color:{NAVY};margin-bottom:3px;break-after:avoid}}.note h3 b{{display:inline-block;width:24px;height:24px;border-radius:50%;background:{NAVY};color:#fff;font:400 12px/24px 'Bowlby One';text-align:center;margin-right:7px}}.cols p,.cols li{{break-inside:avoid}}.bi{{break-inside:avoid}}
.src p{{font-size:10.4pt;line-height:1.27;color:#3A3046;margin-bottom:5px}}.c{{position:absolute;top:24px;width:308px}}.note h3{{font-size:12.3pt}}.fd{{display:flex;gap:10px;justify-content:space-between;margin:8px 0 4px}}'''
def pl(k,t,ns,b): return f'<div class="pl">{ico(k,58)}<div><h3>{t}</h3>{n(*ns)}<p>{b}</p></div></div>'
plants=f'''<div class="a" style="left:0;top:0;width:704px;height:408px"><h1>Meet your plants</h1><p style="margin:0">The little numbers are notes on the other sheet.</p><div class="pls">
{pl('nut','Butternut',(1,2,3,4),'<span class="k">5 to 7 gallon pot. Eat in 3 to 4 months.</span> A small kind like Honeybaby fits best. It’s ready when it’s tan all over and your fingernail won’t dent it. It keeps for months.')}
{pl('tom','Tomato',(1,5),'<span class="k">5 gallon pot. Eat in 2 to 3 months,</span> if you start with a baby plant. Get one that says “bush” or “patio.” The tall kind needs 10 gallons.')}
{pl('swt','Sweet potato',(1,3,6),'<span class="k">5 gallons works. 10 is better.</span> A bigger pot grows more. You can eat the leaves in about 2 months and the potatoes in 3 to 4.')}
{pl('grn','Greens',(1,),'<span class="k">Any pot with 8 inches of dirt. Eat in about 2 months.</span> Pick the outside leaves and leave the middle, and it keeps growing. Kale and collards like it cool. Chard can take the summer.')}
</div></div>'''
j1=f'''<div class="a" style="left:0;top:408px;width:352px;height:408px"><h1>The Thirsty Jug</h1><p>Pots dry out fast in the sun. This waters one for you, slowly. <b>Make it before your seeds come up.</b></p>{jugfig()}<ol><li>Put the pot where it’s going to live.</li><li>Rinse out a gallon milk or juice jug. Never use one that had bleach or cleaner in it.</li><li>Tie it by the handle to the <b>inside</b> of the railing, so one bottom corner points into the pot.</li><li><span class="kid">Kids</span> Put a dot on that corner. Then take it down and draw a face on it.</li></ol></div>'''
j2=f'''<div class="a" style="left:352px;top:408px;width:352px;height:408px;padding-top:20px"><ol style="counter-reset:s 4"><li><b>Grown-ups:</b> poke a tiny hole in the dot with a needle, and another one in the lid.</li><li><span class="kid">Kids</span> Fill it over the sink, put the lid on, and time it. Too slow? Make the hole a little bigger.</li><li>When your plants are growing, fill it, put the lid on, and tie it back up.</li><li><span class="kid">Kids</span> Mark the water line every hour. How thirsty is it today?</li></ol><div class="red" style="margin-top:6px"><h3>It’s heavy</h3><p>A full gallon is more than 8 pounds. Tie it tight, and never hang it over the outside, where it could fall on somebody.</p></div><p><b>Is it thirsty?</b> Stick a finger in the dirt. If it’s dry, water it. If it’s still wet, skip a day.</p></div>'''
j3=f'''<div class="a" style="left:704px;top:408px;width:352px;height:408px;padding-top:18px"><div class="red"><h3>Never 1</h3><p>Never eat the leaves off a tomato or a regular potato. <b>Only a <u>sweet</u> potato.</b></p></div><div class="red"><h3>Never 2</h3><p>Never eat a bitter squash. Spit it out. Cooking won’t fix it.</p></div><p>Ate one and feel sick? Poison Control is free, day or night: <b style="white-space:nowrap">1-800-222-1222</b>.</p>
<h2>Which pot is it?</h2><p>Turn this over. There’s a box for every pot. Write the same number on the pot. <span class="kid">Kids</span> Draw what’s growing, and give it some socks. Got more than six? Print another one.</p>
<p style="position:absolute;bottom:8px;left:22px;right:22px;font-size:8pt;line-height:1.2;color:#4D4258;margin:0">Idea by SD Pixie Rapp. Written and drawn by Sextant, to go with Labcoat’s Squash Card. TamaHagane Seam Labs, 2027.</p></div>'''
src_s=open('big.py').read()
import re
def grab(a,b): i=src_s.index(a); return src_s[i:src_s.index(b,i)]
ns={}
def note(i,t,b): return f'<div class="note"><h3><b>{i}</b>{t}</h3>{b}</div>'
exec(grab("n1=f'''","s=f'''<div"),{**globals()},ns)
body=lambda h: re.sub(r'^<div class="h">(<h1>.*?</h1>)?\s*','',h.strip())[:-6]
n1,n2,n3=map(body,(ns['n1'],ns['n2'],ns['n3'])); src=ns['src']
n1=n1.replace('Read note 7 first.</p>','Read note 7 first.</p><p><b>When do I start?</b> Tomatoes, squash and sweet potatoes die in a frost. Look up your <b>last frost date</b>, and don’t put them outside till after it.</p>')
n2=n2.replace('or have a kid draw it. When','or have a kid draw it in the box for that pot. When')
parts=re.findall(r'<div class="note">.*?</div>',n1+n2+n3,re.S); assert len(parts)==7
def fig(w,h,inner): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
t=f'stroke="{K}" stroke-width="2"'
f1=fig(110,86,f'<rect x="2" y="2" width="106" height="82" fill="#fff" {t}/><rect x="73" y="2" width="35" height="41" fill="{RED}" {t}/><path d="M2 43H108" {t} stroke-dasharray="5 4"/>')
f2=fig(110,86,f'<rect x="2" y="22" width="106" height="42" fill="#fff" {t}/><rect x="73" y="22" width="35" height="42" fill="{RED}" {t}/><path d="M37.5 22V64M73 22V64" {t} stroke-dasharray="5 4"/>')
f3=fig(44,86,f'<path d="M6 18H42V60" fill="none" {t}/><rect x="2" y="22" width="36" height="42" fill="{RED}" {t}/>')
dies='<div class="red" style="margin-top:12px"><h3>If it dies</h3><p>Everybody kills some. It was probably too much water, or not enough. Plant another one.</p></div>'
fold=f'''<h1 style="font-size:16pt;margin-bottom:5px">How to fold this</h1><div class="fd">{f1}{f2}{f3}</div><ol><li>Print both sides of each sheet. Pick “flip on short edge.”</li><li>Put the notes on top of the page with the boxes.</li><li>Fold both in half, top to bottom, with the socks on the outside.</li><li>Fold that in thirds, like a letter, with the socks on the front.</li></ol><p style="margin-top:8px"><b>Only got one sheet of paper?</b> Print the first two pages. The notes can stay on your phone.</p>'''
srcs=f'''<div class="src"><h1 style="margin:0 0 6px;font-size:16pt">Where this came from</h1>{''.join(f'<p><b>{a}:</b> {b}</p>' for a,b in src)}</div>'''
def cols(*c): return ''.join(f'<div class="c" style="left:{22+352*i}px">{x}</div>' for i,x in enumerate(c))
notes=cols('<h1 style="margin-bottom:5px">The notes</h1>'+parts[0]+parts[1],parts[2]+parts[3],parts[4]+parts[5])
last=cols(parts[6]+dies,fold,srcs)
guide='<div class="fv" style="left:352px"></div><div class="fv" style="left:704px"></div><div class="fh" style="top:408px"></div>'
boxes=''.join(f'<div style="position:absolute;left:{(i%3)*352}px;top:{(i//3)*408}px">{box(i+1)}</div>' for i in range(6))
html=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Traditional Growing of Things in Pots</title><style>{css}</style></head><body><div class="pg">{plants}<div style="position:absolute;left:704px;top:0">{cover}</div>{j1}{j2}{j3}</div><div class="pg">{boxes}{guide}</div><div class="pg">{notes}</div><div class="pg">{last}</div></body></html>'
(R/'pots6.html').write_text(html)
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        g=await b.new_page(viewport={'width':1056,'height':816}); await g.goto((R/'pots6.html').as_uri()); await g.evaluate('document.fonts.ready')
        print(await g.evaluate('''[...document.querySelectorAll('.a,.c')].map(h=>{const r=h.getBoundingClientRect();if(h.className=='c')return 'c'+Math.round(r.bottom%816)+'/816 w'+h.scrollWidth;let m=0,x=0;h.querySelectorAll('p,li,h3,h1,.red').forEach(e=>{if(e.style.position=='absolute')return;const q=e.getBoundingClientRect();m=Math.max(m,q.bottom-r.top);x=Math.max(x,q.right-r.left)});return [Math.round(m),Math.round(r.height),Math.round(x),Math.round(r.width)].join('/')})'''))
        await g.pdf(path=str(R/'six.pdf'),prefer_css_page_size=True,print_background=True); await b.close()
asyncio.run(go())
