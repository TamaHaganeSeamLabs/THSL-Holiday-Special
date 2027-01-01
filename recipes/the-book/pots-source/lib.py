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

