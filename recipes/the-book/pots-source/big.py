import base64, math, pathlib, asyncio
R = pathlib.Path(__file__).parent
def font(p): return base64.b64encode((R/'node_modules'/p).read_bytes()).decode()
F = {
 'Overpass': (font('@fontsource-variable/overpass/files/overpass-latin-wght-normal.woff2'), '100 900'),
 'Bowlby One': (font('@fontsource/bowlby-one/files/bowlby-one-latin-400-normal.woff2'), '400'),
 'Grenze Gotisch': (font('@fontsource-variable/grenze-gotisch/files/grenze-gotisch-latin-wght-normal.woff2'), '100 900'),
}
faces = ''.join(f"@font-face{{font-family:'{n}';src:url(data:font/woff2;base64,{b}) format('woff2');font-weight:{w}}}" for n,(b,w) in F.items())
K='#2A1512'; NAVY='#24305C'; RED='#A01A26'; GOLD='#FFD23F'; CREAM='#F2E2BB'; ORG='#F0892B'; G1='#2F7A4A'; G2='#1F5A38'; G3='#6DAF6A'; TAN='#EBC38A'; DIRT='#5B3A29'
S=f'stroke="{K}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'

def leaf(x,y,r,a,c=G1,sx=.55):
    return f'<g transform="translate({x},{y}) rotate({a})"><path d="M0 0C{r*sx} {-r*.25} {r*sx} {-r*.8} 0 {-r}C{-r*sx} {-r*.8} {-r*sx} {-r*.25} 0 0Z" fill="{c}" {S}/><path d="M0 {-r*.12}V{-r*.7}" stroke="{G3}" stroke-width="1.6" fill="none"/></g>'
def heart(x,y,r,a,c=G1):
    return f'<g transform="translate({x},{y}) rotate({a})"><path d="M0 0C{r*.35} {-r*.25} {r*.85} {-r*.1} {r*.62} {r*.35}C{r*.45} {r*.7} {r*.12} {r*.85} 0 {r*1.1}C{-r*.12} {r*.85} {-r*.45} {r*.7} {-r*.62} {r*.35}C{-r*.85} {-r*.1} {-r*.35} {-r*.25} 0 0Z" fill="{c}" {S}/><path d="M0 {r*.1}V{r*.7}" stroke="{G3}" stroke-width="1.6"/></g>'
def lobed(x,y,r,a,c=G1):
    return f'<g transform="translate({x},{y}) rotate({a})"><path d="M0 0C{r*.9} {r*.1} {r} {-r*.45} {r*.6} {-r*.6}C{r*.6} {-r} {r*.2} {-r*1.1} 0 {-r*.95}C{-r*.2} {-r*1.1} {-r*.6} {-r} {-r*.6} {-r*.6}C{-r} {-r*.45} {-r*.9} {r*.1} 0 0Z" fill="{c}" {S}/><path d="M0 -2V{-r*.7}M0 {-r*.25}L{r*.4} {-r*.5}M0 {-r*.25}L{-r*.4} {-r*.5}" stroke="{G3}" stroke-width="1.6" fill="none"/></g>'
def tom(x,y,r,c='#D9362B'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {S}/><path d="M{x-r*.55} {y-r*.75}L{x} {y-r*.5}L{x+r*.55} {y-r*.75}M{x} {y-r*1.25}V{y-r*.5}" stroke="{G2}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M{x-r*.5} {y-r*.05}A{r*.55} {r*.55} 0 0 1 {x-r*.2} {y-r*.42}" stroke="#FF9C8A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
def butternut(x,y,s,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-3.5 -8L-4 2H4.5L4 -8Z" fill="#A89360" {S}/><path d="M-9 1C-14 12 -11 22 -17 32C-25 46 -18 62 0 62C18 62 25 46 17 32C11 22 14 12 9 1C4 -3 -4 -3 -9 1Z" fill="{TAN}" {S}/><path d="M-5 8C-7 20 -8 26 -11 38" stroke="#FBE6C4" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
def blossom(x,y,r):
    p=''.join(f'<path transform="rotate({k*72})" d="M0 0C{r*.5} {-r*.3} {r*.4} {-r*.9} 0 {-r}C{-r*.4} {-r*.9} {-r*.5} {-r*.3} 0 0Z" fill="{GOLD}" {S}/>' for k in range(5))
    return f'<g transform="translate({x},{y})">{p}<circle r="{r*.2}" fill="{ORG}"/></g>'
def sweet(x,y,s,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-34 2C-24 -14 -8 -18 8 -15C24 -12 30 -4 38 0C30 8 18 15 2 15C-14 15 -24 10 -34 2Z" fill="#C4623A" {S}/><path d="M-12 -6l7 2M6 -7l8 1M-4 6l9 1M16 5l6 -1" stroke="#8E3F22" stroke-width="2" stroke-linecap="round"/></g>'

def legs(x,y,a,b,bare=False):
    o=''
    for d,f in((-13,-1),(13,1)):
        if bare:
            o+=f'<path d="M{x+d-5} {y}V{y+46}H{x+d+5}V{y}Z" fill="#E9B98F" {S}/><path d="M{x+d-5*f} {y+44}C{x+d+4*f} {y+42} {x+d+20*f} {y+48} {x+d+21*f} {y+55}C{x+d+21*f} {y+60} {x+d-6*f} {y+60} {x+d-7*f} {y+55}Z" fill="#E9B98F" {S}/><path d="M{x+d+9*f} {y+53}v5M{x+d+14*f} {y+53.5}v4.5" stroke="{K}" stroke-width="1.6"/>'
        else:
            o+=f'<path d="M{x+d-5.5} {y}V{y+46}H{x+d+5.5}V{y}Z" fill="{a}" {S}/>'
            for k in range(3): o+=f'<path d="M{x+d-5.5} {y+10+k*13}h11v6h-11Z" fill="{b}"/>'
            o+=f'<path d="M{x+d-5.5} {y}V{y+46}M{x+d+5.5} {y}V{y+46}" {S}/>'
            o+=f'<path d="M{x+d-6*f} {y+40}L{x+d+6*f} {y+40}C{x+d+12*f} {y+46} {x+d+21*f} {y+47} {x+d+21*f} {y+54}C{x+d+21*f} {y+60} {x+d-6*f} {y+60} {x+d-7*f} {y+55}Z" fill="{a}" {S}/><path d="M{x+d+14*f} {y+48}C{x+d+19*f} {y+49} {x+d+21*f} {y+51} {x+d+21*f} {y+54}C{x+d+21*f} {y+58} {x+d+17*f} {y+58.6} {x+d+13*f} {y+58.8}Z" fill="{b}"/>'
    return o
def pot(x,y,w,h,c,c2):
    t=w/2; b=w*.37
    return f'<path d="M{x-t+5} {y+12}L{x-b} {y+h}H{x+b}L{x+t-5} {y+12}Z" fill="{c}" {S}/><path d="M{x-t+15} {y+18}L{x-b+8} {y+h-8}" stroke="{c2}" stroke-width="4.5" stroke-linecap="round"/><ellipse cx="{x}" cy="{y}" rx="{t-4}" ry="5" fill="{DIRT}" {S}/><rect x="{x-t}" y="{y}" width="{w}" height="14" rx="3" fill="{c}" {S}/><path d="M{x-t+8} {y+5}h{w*.3}" stroke="{c2}" stroke-width="3" stroke-linecap="round"/>'

def jug(x,y,s,rot,face=True,water=True,flip=1):
    f=f'<circle cx="-9" cy="44" r="3.2" fill="{K}"/><circle cx="11" cy="44" r="3.2" fill="{K}"/><path d="M-8 54Q1 63 10 54" stroke="{K}" stroke-width="2.8" fill="none" stroke-linecap="round"/>' if face else ''
    w='<path d="M-25 36Q-12 31 0 36T25 36V72Q25 79 18 79H-18Q-25 79 -25 72Z" fill="#8CC7E8"/>' if water else ''
    return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s*flip},{s})"><path d="M-10 0V7C-10 14 -27 16 -27 30V72Q-27 81 -18 81H18Q27 81 27 72V30C27 16 10 14 10 7V0Z" fill="#F4F8FB" {S}/>{w}<path d="M-10 0V7C-10 14 -27 16 -27 30V72Q-27 81 -18 81H18Q27 81 27 72V30C27 16 10 14 10 7V0Z" fill="none" {S}/><path d="M13 17C23 19 21 31 14 33C8 34 8 20 13 17Z" fill="{CREAM}" {S}/><rect x="-12" y="-9" width="24" height="10" rx="2.5" fill="{RED}" {S}/>{f}</g>'''

# ---------- plants for the front (x = pot centre, y = soil line)
def p_tomato(x,y,s=1):
    o=''.join(f'<path d="M{x+a*s} {y}L{x+b*s} {y-118*s}" stroke="#A8783F" stroke-width="5" stroke-linecap="round"/>' for a,b in((-22,-20),(22,20)))
    o+=f'<path d="M{x} {y}C{x-6*s} {y-40*s} {x+6*s} {y-70*s} {x} {y-108*s}" stroke="{G2}" stroke-width="5" fill="none"/>'
    for yy in(34,66,98): o+=f'<path d="M{x-23*s} {y-yy*s}Q{x} {y-(yy-5)*s} {x+23*s} {y-yy*s}" stroke="{CREAM}" stroke-width="3" fill="none"/><path d="M{x-23*s} {y-yy*s}Q{x} {y-(yy-5)*s} {x+23*s} {y-yy*s}" stroke="{K}" stroke-width=".8" fill="none"/>'
    for lx,ly,a in((-4,30,-62),(5,42,58),(-3,62,-55),(4,78,52),(-1,98,-38),(0,104,24)): o+=leaf(x+lx*s,y-ly*s,27*s,a)
    for tx,ty,r in((-17,48,10),(19,26,11),(16,64,9),(-14,84,8)): o+=tom(x+tx*s,y-ty*s,r*s)
    return o
def p_greens(x,y,s=1):
    o=''
    for a,r,c in((-58,50,G2),(56,50,G2),(-34,60,G1),(33,61,G1),(-12,68,G2),(12,62,G1)):
        o+=f'<path d="M{x} {y}L{x+math.sin(math.radians(a))*r*.5*s} {y-math.cos(math.radians(a))*r*.5*s}" stroke="#E8C6D0" stroke-width="6" stroke-linecap="round"/>'+lobed(x+math.sin(math.radians(a))*r*.38*s,y-math.cos(math.radians(a))*r*.38*s,31*s,a,c)
    return o
def p_sweet(x,y,s=1):
    o=''
    for d in((-1),(1)): o+=f'<path d="M{x} {y-4}C{x+18*d*s} {y-34*s} {x+40*d*s} {y-22*s} {x+39*d*s} {y+8*s}S{x+33*d*s} {y+34*s} {x+38*d*s} {y+42*s}" stroke="{G2}" stroke-width="4" fill="none"/>'
    for lx,ly,a,c in((-8,30,20,G2),(10,32,-18,G1),(-24,24,40,G1),(25,23,-40,G2),(-38,2,25,G2),(39,0,-20,G1),(0,18,0,G1),(-37,-22,10,G1),(37,-24,-10,G2)): o+=heart(x+lx*s,y-ly*s,17*s,a,c)
    return o
def p_sprout(x,y): return f'<path d="M{x} {y}C{x-2} {y-8} {x+2} {y-12} {x} {y-18}" stroke="{G2}" stroke-width="4" fill="none" stroke-linecap="round"/>'+leaf(x,y-16,15,-58,G3)+leaf(x,y-16,15,58,G3)

def front():
    siding=''.join(f'<path d="M0 {y}H550" stroke="#DFCB9A" stroke-width="2"/>' for y in range(262,600,26))
    bulbs=''
    cols=[RED,GOLD,G1,ORG,'#3F6FB0']
    for seg in range(3):
        x0=seg*183.4; bulbs+=f'<path d="M{x0} 226Q{x0+91.7} 276 {x0+183.4} 226" stroke="{K}" stroke-width="2.6" fill="none"/>'
        for i in range(1,6):
            t=i/6; x=x0+183.4*t; y=226+100*t*(1-t); c=cols[(i+seg*2)%5]
            bulbs+=f'<rect x="{x-3.5}" y="{y-1}" width="7" height="6" fill="{K}"/><path d="M{x} {y+4}C{x+8} {y+9} {x+6} {y+19} {x} {y+22}C{x-6} {y+19} {x-8} {y+9} {x} {y+4}Z" fill="{c}" stroke="{K}" stroke-width="2.2"/>'
    rail=f'<rect x="-4" y="476" width="558" height="13" fill="#B97A3E" {S}/>'+''.join(f'<rect x="{x}" y="489" width="9" height="112" fill="#A96B33" {S}/>' for x in range(8,550,30))
    Y=538; xs=[62,168,275,382,488]
    sock=[(RED,CREAM),('#2F5FA8',GOLD),('#fff','#fff'),('#5B2A86','#F08AB0'),(G1,CREAM)]
    pc=[('#C8613A','#EE9468'),('#3F6FB0','#8FB4E0'),('#C8613A','#EE9468'),('#D9A21F','#FFE08A'),(RED,'#DB6A6A')]
    o=''
    for i,x in enumerate(xs): o+=legs(x,Y+56,*sock[i],bare=(i==2))
    vine=f'<path d="M488 {Y}C500 {Y-40} 470 {Y-52} 486 {Y-78}S452 {Y-104} 436 {Y-76}S404 {Y-82} 400 {Y-100}" stroke="{G2}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    nut=vine+butternut(522,Y-62,.82,-4)+f'<path d="M484 {Y-76}Q508 {Y-92} 521 {Y-69}" stroke="{G2}" stroke-width="4" fill="none"/>'+lobed(484,Y-16,22,-35)+lobed(498,Y-26,22,40,G2)+lobed(474,Y-62,21,-60,G2)+lobed(492,Y-82,23,12)+lobed(452,Y-96,20,-8,G2)+lobed(424,Y-80,19,10)+blossom(404,Y-104,15)
    plants=[p_tomato(62,Y),p_greens(168,Y),p_sprout(275,Y),p_sweet(382,Y),nut]
    order=[0,1,2,4,3]
    for i in order:
        x=xs[i]
        if i==3: o+=pot(x,Y,84,60,*pc[i])+plants[i]
        else: o+=plants[i]+pot(x,Y,84,60,*pc[i])
    jugg=f'<path d="M252 482C246 462 262 452 270 462" stroke="{CREAM}" stroke-width="6" fill="none"/>'
    jy=jug(248,426,.8,-24)
    rope=f'<path d="M273 444C292 449 300 462 299 484" stroke="{K}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M273 444C292 449 300 462 299 484" stroke="{CREAM}" stroke-width="3.6" fill="none" stroke-linecap="round"/><rect x="293" y="474" width="12" height="18" rx="3" fill="{CREAM}" stroke="{K}" stroke-width="2.2"/>'
    drops=''.join(f'<path d="M{x} {y}C{x+5} {y+7} {x+4} {y+12} {x} {y+12}C{x-4} {y+12} {x-5} {y+7} {x} {y}Z" fill="#5FAEDD" stroke="{K}" stroke-width="1.8"/>' for x,y in((274,501),))
    sign=f'<path d="M213 232V280M337 232V280" stroke="{K}" stroke-width="4"/><rect x="176" y="276" width="198" height="126" rx="10" fill="#1C1530" {S}/><text x="275" y="308" text-anchor="middle" font-family="Overpass" font-weight="800" font-size="19" letter-spacing="2.2" fill="{CREAM}">NOW GROWING</text><rect x="192" y="322" width="166" height="66" rx="5" fill="#3A0B12"/><text x="275" y="370" text-anchor="middle" font-family="Bowlby One" font-size="35" fill="#FF5A3C">DINNER</text>'
    sun=f'<g transform="translate(92,340)"><rect x="-50" y="-44" width="100" height="88" fill="#9FD3EE" {S}/>'+''.join(f'<path transform="rotate({k*30})" d="M0 -23V-31" stroke="{ORG}" stroke-width="4.5" stroke-linecap="round"/>' for k in range(12))+f'<circle r="17" fill="{GOLD}" {S}/><path d="M-50 -44H50V44H-50Z" fill="none" stroke="{CREAM}" stroke-width="7"/><path d="M-54 -48H54V48H-54ZM-46 -40H46V40H-46Z" fill="none" stroke="{K}" stroke-width="2.6"/></g>'
    cal=f'<circle cx="462" cy="286" r="5.5" fill="{RED}" {S}/><rect x="412" y="296" width="100" height="98" fill="#FFF9EC" {S}/><rect x="412" y="296" width="100" height="30" fill="#3468B0" {S}/><text x="462" y="318" text-anchor="middle" font-family="Overpass" font-weight="800" font-size="17" letter-spacing="1.5" fill="#FFF9EC">MAY</text>'+''.join(f'<rect x="{420+c*12.4}" y="{336+r*14}" width="9" height="9" fill="#E5D3A3"/>' for r in range(4) for c in range(7))+f'<circle cx="461.7" cy="368.5" r="9" fill="none" stroke="{RED}" stroke-width="3"/>'
    return f'''<svg class="full" viewBox="0 0 550 850"><rect width="550" height="850" fill="{NAVY}"/><rect y="230" width="550" height="372" fill="{CREAM}"/>{siding}<rect y="600" width="550" height="250" fill="{RED}"/>
<path d="M0 230H550M0 601H550" stroke="{K}" stroke-width="4"/>
<text x="275" y="110" text-anchor="middle" font-family="Bowlby One" font-size="78" fill="{GOLD}" stroke="{K}" stroke-width="11" paint-order="stroke" stroke-linejoin="round">Not yet.</text>
<text x="275" y="178" text-anchor="middle" font-family="Overpass" font-weight="600" font-size="26" fill="#FFF9EC">This is a pot of dirt. Give it a minute.</text>
{sun}{sign}{cal}{bulbs}{rail}{o}{jy}{rope}{drops}
<text text-anchor="middle" font-family="Grenze Gotisch" font-weight="700" font-size="44" fill="{GOLD}"><tspan x="275" y="745">The Traditional Growing</tspan><tspan x="275" y="793">of Things in Pots</tspan></text></svg>'''

def ico(kind,w=78):
    c={'nut':butternut(38,16,.92)+f'<path d="M38 10Q24 2 14 10" stroke="{G2}" stroke-width="3.6" fill="none"/>'+lobed(18,16,15,-50)+blossom(64,60,11),
       'tom':leaf(38,16,19,-70)+leaf(38,16,19,70,G2)+tom(38,45,24),
       'swt':sweet(39,58,.92,-8)+f'<path d="M30 46C28 32 38 30 38 18" stroke="{G2}" stroke-width="3.6" fill="none"/>'+heart(26,22,15,35,G2)+heart(46,14,16,-25),
       'grn':''.join(f'<path d="M39 78L{39+math.sin(math.radians(a))*26} {78-math.cos(math.radians(a))*26}" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="M39 78L{39+math.sin(math.radians(a))*26} {78-math.cos(math.radians(a))*26}" stroke="#F0CBD6" stroke-width="4.6" stroke-linecap="round"/>' for a in(-38,38,0))+''.join(lobed(39+math.sin(math.radians(a))*23,78-math.cos(math.radians(a))*26,r,a,c) for a,r,c in((-38,23,G2),(38,23,G2),(0,31,G1)))}[kind]
    return f'<svg width="{w}" height="{w}" viewBox="0 0 78 82">{c}</svg>'

def n(*k): return '<span class="ns">'+''.join(f'<b class="n">{i}</b>' for i in k)+'</span>'

def jugfig():
    rail=f'<rect x="0" y="22" width="150" height="11" fill="#B97A3E" {S}/>'+''.join(f'<rect x="{x}" y="33" width="8" height="150" fill="#A96B33" {S}/>' for x in(8,38,68,98,128))
    return f'''<svg class="jf" viewBox="-4 0 158 208"><g>{rail}{p_sprout(86,158)}{pot(86,158,84,46,'#C8613A','#EE9468')}{jug(64,38,.95,-24)}<path d="M93 60C106 56 110 46 108 33" stroke="{K}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M93 60C106 56 110 46 108 33" stroke="{CREAM}" stroke-width="3.6" fill="none" stroke-linecap="round"/><rect x="102" y="18" width="12" height="19" rx="3" fill="{CREAM}" stroke="{K}" stroke-width="2.2"/><path d="M81 124C86 131 85 136 81 136C77 136 76 131 81 124Z" fill="#5FAEDD" stroke="{K}" stroke-width="1.8"/></g></svg>'''

css=f'''{faces}
@page{{size:11in 8.5in;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font:400 12pt/1.3 Overpass,sans-serif;color:#1C1530;background:#fff}}
.pg{{width:11in;height:8.5in;display:flex;page-break-after:always;overflow:hidden}}.pg:last-child{{page-break-after:auto}}
.h{{width:5.5in;height:8.5in;padding:.42in .45in .38in;position:relative}}.h.f{{padding:0}}.full{{width:5.5in;height:8.5in;display:block}}
h1{{font:400 22pt/1.1 'Bowlby One';color:{RED};letter-spacing:.2px}}h2{{font:400 13pt/1.15 'Bowlby One';color:{NAVY};margin:10px 0 2px}}
.g{{font:700 19pt/1.05 'Grenze Gotisch';color:{NAVY};margin-bottom:4px}}
p{{margin:0 0 5px}}b,strong{{font-weight:750}}
.pl{{display:grid;grid-template-columns:78px 1fr;gap:12px;align-items:center;border-top:2px solid #D0CED6;padding:9px 0 8px}}.pl h3{{font:400 15pt/1.1 'Bowlby One';display:inline}}.pl .k{{color:{RED};font-weight:750}}.pl p{{margin:2px 0 0;font-size:12pt;line-height:1.28}}
.n{{display:inline-block;width:18px;height:18px;border-radius:50%;background:{NAVY};color:#fff;font:800 11px/19px Overpass;text-align:center;margin-left:4px;vertical-align:2px}}
ol{{list-style:none;counter-reset:s}}ol li{{counter-increment:s;position:relative;padding-left:22px;margin-bottom:3.5px}}ol li:before{{content:counter(s)'.';position:absolute;left:2px;font-weight:600}}
ul{{list-style:none}}ul li{{position:relative;padding-left:17px;margin-bottom:3px}}ul li:before{{content:'';position:absolute;left:0;top:5px;width:9px;height:9px;border-radius:50%;background:{ORG}}}
.kid{{background:{GOLD};border-radius:4px;padding:1px 6px 0;font-weight:800}}
.nv{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:8px}}.nv div{{border:4px solid {RED};border-radius:10px;padding:9px 11px 7px;font-size:12pt;line-height:1.27}}.nv h3{{font:400 12.5pt/1.1 'Bowlby One';color:{RED}}}
.note{{display:grid;grid-template-columns:34px 1fr;gap:10px;border-top:2px solid #D0CED6;padding:9px 0 5px}}.note>b{{width:32px;height:32px;border-radius:50%;background:{NAVY};color:#fff;font:400 15px/32px 'Bowlby One';text-align:center}}.note h3{{font:400 13.5pt/1.15 'Bowlby One';color:{NAVY};margin-bottom:2px}}
.note p,.note li{{font-size:11.6pt}}
.note:first-of-type{{margin-top:7px}}
.jf{{float:right;width:150px;margin:0 -4px 2px 10px}}
.src p{{font-size:10.3pt;line-height:1.3;color:#3A3046;margin-bottom:5.5px}}
.ck{{display:grid;grid-template-columns:26px 62px 1fr;gap:12px;align-items:center;margin-top:9px;font:400 15pt/1 'Bowlby One'}}.bx{{width:25px;height:25px;border:2.5px solid #1C1530;border-radius:5px}}
.ln{{display:flex;gap:8px;font-weight:700;align-items:flex-end;margin-top:15px;white-space:nowrap}}.ln i{{flex:1;border-bottom:1.5px solid #1C1530;height:18px}}
.ph{{border:3px solid {NAVY};border-radius:10px;height:2.95in;margin-top:16px;padding:7px 11px;position:relative}}.ph h3{{font:400 13pt/1.1 'Bowlby One';color:{NAVY}}}.ph p{{font-size:11.5pt}}
.cr{{position:absolute;bottom:.36in;left:.45in;right:.45in;font-size:8.6pt;color:#4D4258}}
.wt{{width:100%;border-collapse:collapse}}.wt th{{font-weight:750;font-size:11pt;text-align:left;padding:0 0 0 6px}}.wt td{{height:45px;border-bottom:1.6px solid #1C1530;border-left:8px solid #fff}}.wt td:first-child{{width:38px;border-bottom:0;border-left:0;vertical-align:bottom}}.wt th:nth-child(3),.wt th:nth-child(4){{width:88px}}.num{{display:block;width:31px;height:31px;border-radius:50%;background:{NAVY};color:#fff;font:400 15px/31px 'Bowlby One';text-align:center}}
.box{{border:4px solid {RED};border-radius:10px;padding:9px 13px 5px;margin:8px 0}}.box h2{{margin:0 0 2px;color:{RED}}}'''

back=f'''<div class="h"><h1>Which pot is it?</h1><p style="margin:3px 0 4px">Put the same number on the pot.</p>
<table class="wt"><tr><th></th><th>What’s in it</th><th>Planted</th><th>Food by</th></tr>{''.join(f'<tr><td><b class="num">{i}</b></td><td></td><td></td><td></td></tr>' for i in range(1,7))}</table>
<div class="ln" style="margin-top:17px">Who’s watering?<i></i></div>
<div class="ph" style="height:2.62in"><h3>Family photo</h3><p>Did your seeds come out of a squash? Draw it here.</p></div>
<p class="cr" style="margin:0">Idea by SD Pixie Rapp. Written and drawn by Sextant, to go with Labcoat’s Squash Card. TamaHagane Seam Labs, 2027.</p></div>'''
plants=f'''<div class="h"><h1>Meet your plants</h1><p style="margin:2px 0 8px">The little numbers are notes on the other sheet.</p>
<div class="pl">{ico('nut')}<div><h3>Butternut</h3>{n(1,2,3,4)}<p><span class="k">5 to 7 gallon pot. Eat in 3 to 4 months.</span> A small kind like Honeybaby fits best. It’s ready when it’s tan all over and your fingernail won’t dent it. It keeps for months.</p></div></div>
<div class="pl">{ico('tom')}<div><h3>Tomato</h3>{n(1,5)}<p><span class="k">5 gallon pot. Eat in 2 to 3 months,</span> if you start with a baby plant. Get one that says “bush” or “patio.” The tall kind needs 10 gallons.</p></div></div>
<div class="pl">{ico('swt')}<div><h3>Sweet potato</h3>{n(1,3,6)}<p><span class="k">5 gallons works. 10 is better.</span> A bigger pot grows more. You can eat the leaves in about 2 months and the potatoes in 3 to 4.</p></div></div>
<div class="pl">{ico('grn')}<div><h3>Greens</h3>{n(1)}<p><span class="k">Any pot with 8 inches of dirt. Eat in about 2 months.</span> Pick the outside leaves and leave the middle, and it keeps growing. Kale and collards like it cool. Chard can take the summer.</p></div></div>
<div class="nv"><div><h3>Never 1</h3>Never eat the leaves off a tomato or a regular potato. <b>Only a <u>sweet</u> potato.</b></div><div><h3>Never 2</h3>Never eat a bitter squash. Spit it out. Cooking won’t fix it.</div></div>
<p style="font-size:11pt;margin:9px 0 0">Ate one and feel sick? Poison Control is free, day or night: <b style="white-space:nowrap">1-800-222-1222</b>.</p></div>'''

jugp=f'''<div class="h"><h1>The Thirsty Jug</h1><p>Pots dry out fast on a sunny balcony. This waters one for you, slowly. <b>Make it before your seeds come up.</b></p>
{jugfig()}<ol><li>Put the pot where it’s going to live.</li>
<li>Rinse out a gallon milk or juice jug. Never use one that had bleach or cleaner in it.</li>
<li>Tie it by the handle to the <b>inside</b> of the railing, so one bottom corner points into the pot.</li>
<li><span class="kid">Kids</span> Put a dot on that corner. Then take it down and draw a face on it.</li>
<li><b>Grown-ups:</b> poke a tiny hole in the dot with a needle, and another one in the lid.</li>
<li><span class="kid">Kids</span> Fill it over the sink, put the lid on, and time it. Too slow? Make the hole a little bigger.</li>
<li>When your plants are growing, fill it, put the lid on, and tie it back up.</li>
<li><span class="kid">Kids</span> Mark the water line every hour. How thirsty is it today?</li></ol>
<div class="box" style="clear:both"><h2>It’s heavy</h2><p>A full gallon is more than 8 pounds. Tie it tight, and never hang it over the outside, where it could fall on somebody.</p></div>
<h2>Is it thirsty?</h2><p>Stick a finger in the dirt. If it’s dry, water it. If it’s still wet, skip a day.</p>
<h2>When do I start?</h2><p>Tomatoes, squash and sweet potatoes die in a frost. Look up your <b>last frost date</b>, and don’t put them outside till after it.</p></div>'''

def note(i,t,b): return f'<div class="note"><b>{i}</b><div><h3>{t}</h3>{b}</div></div>'
n1=f'''<div class="h"><h1>The notes</h1>
{note(1,'What goes in the pot','<p>Get a bag that says <b>potting mix.</b> Don’t dig up the yard. In a pot, yard dirt packs down hard and the roots can’t get air.</p><p>The pot needs holes in the bottom. A clean food bucket works if you put holes in it.</p><p>There’s usually plant food in the bag already. It runs out in about 8 to 10 weeks, so start feeding it then.</p><p>Got kitchen scraps? Read note 7 first.</p>')}
{note(2,'Start three, keep one','<p>Plant three squash seeds. When you can tell which one’s the strongest, snip the other two off with scissors. Don’t pull them, or you’ll tear up its roots.</p><p>One’s plenty. Pixie gets <b>about 8 from each winter squash plant,</b> in the ground in South Carolina. A test garden in Maine got 3 to 5 butternuts. Expect fewer from a pot.</p>')}
{note(3,'Vines are bullies','<p>A vine will climb all over its neighbors. Give it its own pot, and point it away from everybody else.</p><p>Let a squash vine go up the railing. When a squash gets heavy, tie it up in a piece of old T-shirt, like a hammock.</p><p><b>You can eat squash flowers, too.</b> Pick the ones on a long, skinny stem. Those are the boys, and they won’t turn into squash. Leave a few for the bees. If there’s a tiny squash behind the flower, leave it alone. That’s dinner.</p><p><b>No bees up there?</b> In the morning, touch a paintbrush to the middle of a boy flower, then to the middle of a girl.</p>')}</div>'''
n2=f'''<div class="h">
{note(4,'Saving seeds? Take a family photo','<p>Before you cook the squash, take its picture, or have a kid draw it. When the new one’s ripe, hold it up to the picture. <b>Does it look like its parent?</b></p><ul><li><b>No:</b> it’s a mystery squash. Don’t eat it.</li><li><b>Yes:</b> cook a small piece and taste it. If it’s bitter, spit it out, and throw out everything from that plant. If it isn’t, make dinner.</li></ul><p>Do it for every plant. Brothers and sisters can turn out different.</p>')}
{note(5,'Hold that tomato up','<ul><li><b>Got a rail or a corner?</b> Put the pot there and run a loose strap across the plant.</li><li><b>No rail?</b> Push three tall sticks in at the edge of the pot. Tie string around all three, every 8 inches or so. Do it while the plant’s small.</li><li><b>Still tippy?</b> Pack bricks around the bottom of the pot.</li></ul><p>Tie the plant with strips of old T-shirt. String can cut the stem.</p>')}
{note(6,'Sweet potatoes are two dinners','<p><b>Start one:</b> sit a sweet potato in damp dirt, somewhere warm. It takes about 6 weeks to grow sprouts you can plant. Get an organic one. The others are often treated so they won’t sprout.</p><p><b>Greens:</b> after 2 months, snip the last 4 to 6 inches off the vines and cook them. You can do it again every couple of weeks. The more you cut, the smaller the potatoes.</p><p><b>Potatoes:</b> before it frosts, tip the whole pot over and dig. That’s the kids’ job.</p>')}</div>'''
n3=f'''<div class="h">
{note(7,'Scraps aren’t dirt yet','<p>Don’t put kitchen scraps straight in your pot. While they rot, they use up what your plant was going to eat.</p><p>Let them rot somewhere else first. That’s compost. It’s ready when it’s dark and crumbly and you can’t tell what it used to be. Then mix some into your pot.</p><p><b>Bugs in there aren’t a failure.</b> Worms and pill bugs are doing the work. If there’s a lot of maggots, it’s probably too wet, or there’s too much food in it. Mix in dry leaves or torn-up cardboard.</p><p><b>No place for that?</b> Skip it. Your plants will be fine in potting mix.</p>')}
<div class="box" style="margin-top:12px"><h2>If it dies</h2><p>Everybody kills some. It was probably too much water, or not enough. Plant another one.</p></div>
<h2>How to print this</h2><ol><li>Print pages 1 and 2 on one sheet of letter paper, both sides. Pick “flip on short edge.” Do the same with 3 and 4.</li><li>Fold both in half, with the socks on the front.</li><li>Tuck the notes inside.</li><li>Page 5 is for kids. It has a box to draw every pot.</li></ol></div>'''
src=[('Pot sizes','Alabama Extension (butternut, sweet potato). Georgia Extension (tomatoes). The Old Farmer’s Almanac (10 gallons for a sweet potato). Iowa State says 6 to 8 inches of dirt for most vegetables.'),
('Small butternuts, and the paintbrush','West Virginia Extension.'),
('How long they take','Clemson (tomatoes, sweet potatoes) and Delaware (butternut) Extension.'),
('Potting mix and plant food','Clemson and Penn State Extension.'),
('How many squash','SD Pixie Rapp, from her own garden. University of Maine’s 2014 butternut trial.'),
('Picking greens','Clemson Extension.'),
('Sweet potatoes','Clemson, Alabama and Maryland Extension. Washington State Extension (eating the leaves, and what it does to the potatoes).'),
('Squash flowers','Illinois Extension and Fine Gardening.'),
('Saving seeds','Iowa State, South Dakota State and Oregon State Extension. This year’s squash is fine no matter what grows next to it. It’s the seeds inside that can be mixed.'),
('Compost','Oklahoma State and Georgia Extension.'),
('Potato leaves','MedlinePlus, from the National Library of Medicine.'),
('Bitter squash','Poison Control (poison.org).'),
('The jug, starting three, the straps, the family photo and the vines','SD Pixie Rapp.'),
('How fast the jug drips','Nobody’s tested it. On paper, a needle hole empties a gallon in about 10 hours, and a pushpin hole takes 2 or 3. That’s why you time yours.')]
s=f'''<div class="h src"><p class="g" style="font-size:19pt;color:{NAVY}">The Traditional Growing of Things in Pots</p><h1 style="margin-bottom:8px">Where this came from</h1>{''.join(f'<p><b>{a}:</b> {b}</p>' for a,b in src)}</div>'''
html=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Traditional Growing of Things in Pots</title><style>{css}</style></head><body><div class="pg">{back}<div class="h f">{front()}</div></div><div class="pg">{plants}{jugp}</div><div class="pg">{n1}{n2}</div><div class="pg">{n3}{s}</div></body></html>'
(R/'pots.html').write_text(html)
from playwright.async_api import async_playwright
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        g=await b.new_page(viewport={'width':1056,'height':816}); await g.goto((R/'pots.html').as_uri()); await g.evaluate('document.fonts.ready')
        print(await g.evaluate('''[...document.querySelectorAll('.h:not(.f)')].map(h=>{const r=h.getBoundingClientRect();let m=0;h.querySelectorAll('*').forEach(e=>{if(!e.closest('.cr')&&!e.closest('svg'))m=Math.max(m,e.getBoundingClientRect().bottom-r.top)});return Math.round(m)+'/'+Math.round(r.height)})'''))
        await g.pdf(path=str(R/'growing-things-in-pots.pdf'),prefer_css_page_size=True,print_background=True); await b.close()
asyncio.run(go())
