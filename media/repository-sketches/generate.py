"""Rebuild the self-contained footer SVGs. Requires fonttools[woff]==4.61.1.

Original drawing geometry, seeded pencil strokes and motion adaptation.
Typography: Caveat 600 and Courier Prime 700, converted to paths. See ATTRIBUTION.md.
"""
from pathlib import Path
import hashlib, html, json, math, random, re
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parent
W, H = 432, 600
FONTS = {}
for key, filename in [('hand','Caveat-latin.woff2'),('mono','CourierPrime-700-latin.woff2')]:
    f = TTFont(ROOT/'fonts'/filename)
    if 'fvar' in f:
        f = instantiateVariableFont(f, {'wght':600}, inplace=False)
    FONTS[key] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)

THEMES = {
 'light': dict(paper='#e8e4d9', stock='#f6f1e6', ink='#30382f', pencil='#4a5046', soft='#858875', moss='#70805a', green='#536d3d', orange='#ad7041', wash='#b7c19e', tape='#30352d', tapeInk='#faf4e5', fiber='#727663'),
 'dark': dict(paper='#242d26', stock='#343d31', ink='#f0e9d8', pencil='#d7dcc5', soft='#93a183', moss='#869a70', green='#b4c98d', orange='#dfad78', wash='#526846', tape='#181e18', tapeInk='#f6eedc', fiber='#a7ae8f'),
}

ITEMS = [
 ('plandeck','Plandeck',['Plandeck'],'Find the next ready task',['Find the next','ready task'],'clipboard','translate(0px, 8px)'),
 ('chronos','chronos',['chronos'],'Give agents time awareness',['Give agents','time awareness'],'clock','rotate(8deg)'),
 ('stateassure','StateAssure',['StateAssure'],'Find agent memory stores',['Find agent','memory stores'],'drawer','translate(7px, -3px)'),
 ('skill-deck','Skill Deck',['Skill Deck'],'Inspect local agent skills',['Inspect local','agent skills'],'cards','translate(0px, -8px)'),
 ('index','INDEX',['INDEX'],'Review agent artifact risks',['Review agent','artifact risks'],'binder','translate(6px, 0px)'),
 ('bunbite','BunBite',['BunBite'],'Shrink images. Stay local.',['Shrink images.','Stay local.'],'press','translate(0px, 8px)'),
 ('loophole','Loophole',['Loophole'],'Agent control for Ableton',['Agent control','for Ableton'],'piano','translate(0px, 5px)'),
 ('openui-forge','OpenUI Forge',['OpenUI','Forge'],'Integrate OpenUI into your app',['Integrate','OpenUI into','your app'],'fold','rotate(-4deg)'),
 ('openmark','OpenMark',['OpenMark'],'Connect bookmarks into a graph',['Connect','bookmarks into','a graph'],'linked','rotate(3deg)'),
 ('langsmith-fetch','LangSmith Fetch',['LangSmith','Fetch'],'Read traces. Debug agent runs.',['Read traces.','Debug agent runs.'],'receipt','translate(0px, 7px)'),
 ('haircut','haircut',['haircut'],'Trim agent context with undo',['Trim agent','context with undo'],'scissors','rotate(-8deg)'),
 ('promptfusion','PromptFusion',['PromptFusion'],'Weight and layer agent prompts',['Weight and layer','agent prompts'],'mixer','translateY(-43px)'),
 ('planning-with-teams','Planning with Teams',['Planning','with Teams'],'Share team plans across agents',['Share team plans','across agents'],'relay','translate(55px, -7px) rotate(5deg)'),
 ('codebase-knowledge-builder','Codebase Knowledge Builder',['Codebase','Knowledge','Builder'],'Build source-cited codebase guides',['Build source-cited','codebase guides'],'file-index','translate(25px, -21px)'),
 ('researchclaw-skill','ResearchClaw Skill',['ResearchClaw','Skill'],'Run upstream AutoResearchClaw',['Run upstream','AutoResearchClaw'],'research-notebook','translateX(38px)'),
 ('barbersbuddies','BarbersBuddies',['Barbers','Buddies'],'Book barbershop appointments',['Book barbershop','appointments'],'booking-calendar','translate(45px, 41px)'),
 ('mddesign','MDDesign',['MDDesign'],'Hand off designs between agents',['Hand off designs','between agents'],'tracing-sheet','translate(-22px, -17px) rotate(-5deg)'),
 ('named-council','Named Council',['Named','Council'],'Independent review and recheck',['Independent','review and recheck'],'review-slips','rotate(-16deg)'),
]

# Start, arrival, release and return points of each physical gesture.
GESTURE_TIMING = {
    'mixer': (57,69,76,88),
    'relay': (58,72,78,94),
    'file-index': (64,72,82,91),
    'research-notebook': (52,62,78,88),
    'booking-calendar': (62,73,81,92),
    'tracing-sheet': (54,69,83,96),
    'review-slips': (69,73,76,85),
}

def num(v): return str(round(v,2)).rstrip('0').rstrip('.') if round(v,2)%1 else str(int(round(v)))
def seed(s): return int.from_bytes(hashlib.sha256(s.encode()).digest()[:8],'big')
def esc(s): return html.escape(s, quote=True)

class Pencil:
    def __init__(self, key, c):
        self.r=random.Random(seed(key)); self.c=c; self.parts=[]; self.defs=[]; self.n=0
    def line(self,x1,y1,x2,y2,color=None,width=4,opacity=.9):
        color=color or self.c['pencil']
        for j in range(2):
            a,b,d,e=[v+self.r.uniform(-1.25,1.25) for v in (x1,y1,x2,y2)]
            cx=(a+d)/2+self.r.uniform(-1.8,1.8); cy=(b+e)/2+self.r.uniform(-1.8,1.8)
            self.parts.append(f'<path d="M{num(a)} {num(b)}Q{num(cx)} {num(cy)} {num(d)} {num(e)}" fill="none" stroke="{color}" stroke-width="{num(width*(.8 if j else 1))}" opacity="{num(opacity*(.55 if j else 1))}" stroke-linecap="round"/>')
    def poly(self,pts,fill=None,hatch=False,color=None,width=4,fill_opacity='.34'):
        color=color or self.c['pencil']; self.n+=1
        points=' '.join(f'{num(x)},{num(y)}' for x,y in pts)
        if fill:
            self.parts.append(f'<polygon points="{points}" fill="{fill}" opacity="{fill_opacity}"/>')
        if hatch:
            cid=f'h{self.n}'
            self.defs.append(f'<clipPath id="{cid}"><polygon points="{points}"/></clipPath>')
            x0=min(x for x,y in pts);x1=max(x for x,y in pts);y0=min(y for x,y in pts);y1=max(y for x,y in pts)
            self.parts.append(f'<g clip-path="url(#{cid})" opacity=".28">')
            for x in range(int(x0-(y1-y0)),int(x1+8),12):
                self.parts.append(f'<path d="M{x} {num(y1)}L{num(x+y1-y0)} {num(y0)}" stroke="{fill or color}" stroke-width="2.2"/>')
            self.parts.append('</g>')
        for j in range(2):
            jitter=[(x+self.r.uniform(-1.3,1.3),y+self.r.uniform(-1.3,1.3)) for x,y in pts]
            d='M'+'L'.join(f'{num(x)} {num(y)}' for x,y in jitter)+'Z'
            self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{num(width*(.8 if j else 1))}" opacity="{.52 if j else .9}" stroke-linecap="round" stroke-linejoin="round"/>')
    def rect(self,x,y,w,h,**kw): self.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],**kw)
    def circle(self,x,y,r,fill=None,color=None,width=4):
        pts=[]
        phase=self.r.random()*6.28
        for i in range(33):
            t=i*math.tau/32
            rr=r+math.sin(3*t+phase)*.8+math.sin(5*t)*.4
            pts.append((x+math.cos(t)*rr,y+math.sin(t)*rr))
        self.poly(pts,fill=fill,color=color,width=width)
    def move(self,origin): self.parts.append(f'<g class="moving" style="transform-origin:{origin[0]}px {origin[1]}px">')
    def endmove(self): self.parts.append('</g>')
    def paper(self,x,y,w,h):
        self.rect(x+4,y+5,w,h,color=self.c['soft'],width=2)
        self.rect(x,y,w,h,fill=self.c['stock'],width=3.5)
    def rows(self,x,y,width,rows=3,gap=17):
        for i in range(rows):self.line(x,y+i*gap,x+width-(i%2)*15,y+i*gap,self.c['soft'],2.5)

def draw(p,kind):
    c=p.c
    if kind=='clipboard':
        p.poly([(126,49),(306,55),(300,239),(119,233)],fill=c['moss'],hatch=True)
        p.paper(136,63,153,157);p.rect(182,42,64,32,fill=c['orange'],hatch=True)
        p.rect(153,96,17,17);p.rect(153,132,17,17);p.rect(153,168,17,17)
        p.rows(184,104,79,3,36)
        p.line(152,206,252,206,c['green'],3)
        p.move((315,140));p.poly([(312,101),(329,106),(297,207),(281,218),(282,195)],fill=c['orange'],hatch=True)
        p.line(319,109,290,200,c['stock'],2);p.poly([(281,218),(284,202),(294,207)],fill=c['ink']);p.endmove()
    elif kind=='clock':
        p.poly([(151,207),(141,236),(163,236),(174,213)],fill=c['moss'],hatch=True)
        p.poly([(264,212),(276,238),(297,237),(285,205)],fill=c['moss'],hatch=True)
        p.circle(216,142,86,fill=c['moss']);p.circle(216,142,72,fill=c['stock'])
        for i in range(12):
            a=i*math.tau/12;p.line(216+math.sin(a)*58,142-math.cos(a)*58,216+math.sin(a)*65,142-math.cos(a)*65,c['soft'],3)
        p.line(216,142,188,117,c['ink'],5)
        p.move((216,142));p.line(216,142,238,94,c['orange'],5);p.circle(216,142,5,fill=c['ink'],width=2);p.endmove()
        p.line(199,52,199,36);p.line(233,52,233,36);p.line(199,36,233,36)
    elif kind=='drawer':
        p.poly([(112,77),(139,50),(286,50),(286,213),(260,240),(112,240)],fill=c['moss'],hatch=True)
        p.rect(112,77,148,163,fill=c['stock']);p.rect(122,89,128,62);p.rect(122,164,128,62)
        p.rect(160,108,53,20,fill=c['wash']);p.line(170,119,202,119);p.rect(160,184,53,20,fill=c['wash'])
        p.move((285,143));p.circle(288,146,43,fill=c['stock'],color=c['orange']);p.circle(288,146,34,color=c['soft'],width=2)
        p.line(316,179,343,218,c['orange'],11);p.line(270,140,302,140,c['green'],3);p.line(270,154,294,154,c['green'],3);p.endmove()
    elif kind=='cards':
        p.poly([(91,93),(227,61),(261,224),(124,248)],fill=c['moss'],hatch=True)
        p.poly([(206,54),(344,91),(309,245),(173,209)],fill=c['orange'],hatch=True)
        p.move((216,150));p.paper(145,54,145,183);p.circle(175,87,12,fill=c['wash']);p.rows(167,122,103,5,18)
        p.rect(165,215,37,10,fill=c['orange']);p.endmove()
    elif kind=='binder':
        p.poly([(113,55),(278,42),(306,53),(306,234),(140,246),(113,231)],fill=c['moss'],hatch=True)
        p.poly([(140,67),(306,53),(306,234),(140,246)],fill=c['stock'])
        p.line(140,67,140,246);p.circle(126,95,7,fill=c['stock']);p.circle(126,208,7,fill=c['stock'])
        p.paper(163,93,115,108);p.rows(180,120,80,4,20)
        p.move((310,140));p.rect(284,92,39,28,fill=c['orange'],hatch=True);p.rect(284,133,39,28,fill=c['wash'],hatch=True);p.rect(284,174,39,28,fill=c['wash'],hatch=True);p.endmove()
    elif kind=='press':
        p.rect(103,63,23,173,fill=c['moss'],hatch=True);p.rect(308,63,23,173,fill=c['moss'],hatch=True)
        p.rect(89,219,257,26,fill=c['moss'],hatch=True);p.rect(112,59,211,24,fill=c['moss'],hatch=True)
        p.line(214,35,214,101,c['ink'],7);p.line(176,36,252,36,c['orange'],7)
        p.paper(142,125,142,83);p.circle(253,148,11,fill=c['orange']);p.poly([(155,195),(186,157),(216,185),(239,167),(271,195)],fill=c['wash'],hatch=True)
        p.move((216,110));p.rect(131,102,169,18,fill=c['orange'],hatch=True);p.endmove()
    elif kind=='piano':
        p.poly([(97,108),(316,88),(341,118),(121,140)],fill=c['moss'],hatch=True)
        p.poly([(121,140),(341,118),(341,220),(121,238)],fill=c['stock'])
        p.line(121,160,341,138)
        for x in [152,183,214,245,276,307]:p.line(x,158-(x-121)*.1,x,235-(x-121)*.08)
        for x in [143,174,236,267,298]:p.poly([(x,153-(x-121)*.1),(x+17,151-(x-121)*.1),(x+17,191-(x-121)*.1),(x,193-(x-121)*.1)],fill=c['ink'])
        p.move((215,197));p.poly([(215,151),(245,148),(245,225),(215,228)],fill=c['orange'],hatch=True);p.endmove()
        p.line(98,132,76,145,c['orange'],5);p.line(76,145,74,202,c['orange'],5);p.line(74,202,101,215,c['orange'],5);p.rect(101,207,19,14,fill=c['moss'])
    elif kind=='fold':
        p.poly([(96,82),(194,67),(202,220),(105,235)],fill=c['wash'],hatch=True)
        p.poly([(194,67),(290,83),(283,235),(202,220)],fill=c['stock'])
        p.move((289,83));p.poly([(290,83),(349,64),(350,219),(283,235)],fill=c['orange'],hatch=True);p.line(311,107,334,100,c['pencil'],3);p.line(309,128,333,121,c['pencil'],3);p.endmove()
        p.rect(113,109,61,27,fill=c['moss']);p.rect(116,155,27,52,fill=c['stock']);p.rows(153,157,22,3,18)
        p.rect(215,112,50,27,fill=c['wash']);p.rect(215,160,49,43,fill=c['moss'],hatch=True)
    elif kind=='linked':
        p.line(143,114,222,174,c['orange'],4);p.line(219,174,294,105,c['orange'],4);p.line(219,174,306,225,c['orange'],4)
        p.paper(89,66,108,81);p.rows(105,94,76,2,19);p.circle(143,71,5,fill=c['orange'],width=2)
        p.paper(170,151,106,82);p.rows(187,181,72,2,20);p.circle(222,157,5,fill=c['orange'],width=2)
        p.move((292,80));p.poly([(250,52),(350,66),(338,144),(239,131)],fill=c['wash'],hatch=True);p.line(264,83,326,92,c['soft'],3);p.line(261,103,309,110,c['soft'],3);p.circle(295,66,5,fill=c['orange'],width=2);p.endmove()
    elif kind=='receipt':
        p.poly([(103,73),(302,73),(320,196),(91,196)],fill=c['moss'],hatch=True);p.rect(121,90,161,91,fill=c['ink']);p.line(143,111,157,123,c['green'],4);p.line(157,123,143,134,c['green'],4);p.line(166,136,201,136,c['green'],4)
        p.rect(92,196,228,26,fill=c['stock']);p.line(118,205,297,205,c['ink'],7)
        p.move((228,195));p.poly([(179,163),(279,163),(279,253),(270,247),(260,254),(250,247),(240,254),(230,247),(220,254),(210,247),(199,254),(188,247),(179,253)],fill=c['stock']);p.rows(194,182,69,4,17);p.line(194,232,232,232,c['orange'],4);p.endmove()
    elif kind=='scissors':
        p.paper(245,63,96,123);p.paper(236,55,96,123);p.rows(252,80,64,4,19);p.line(257,59,272,59,c['orange'],5)
        p.poly([(106,197),(209,124),(220,139),(140,221)],fill=c['moss'],hatch=True);p.circle(116,217,29,color=c['orange']);p.circle(116,217,17,color=c['orange'],width=3)
        p.move((211,135));p.poly([(131,87),(215,128),(205,144),(119,113)],fill=c['moss'],hatch=True);p.circle(107,94,29,color=c['orange']);p.circle(107,94,17,color=c['orange'],width=3);p.endmove();p.circle(211,135,8,fill=c['ink'])
        p.rect(267,194,77,44,fill=c['wash'],hatch=True);p.line(280,208,330,208,c['soft'],3);p.line(281,222,318,222,c['soft'],3)
    elif kind=='mixer':
        # A small mixing console with three separate prompt layers.
        p.poly([(104,70),(305,59),(331,82),(325,225),(112,242),(89,218)],
               fill=c['moss'],hatch=True)
        p.poly([(109,79),(312,67),(315,217),(109,227)],
               fill=c['stock'],fill_opacity='.87')
        for x,y in [(150,111),(211,108),(273,105)]:
            p.circle(x,y-15,11,fill=c['wash'],width=3)
            p.line(x,y+14,x,y+88,c['ink'],7)
            for step in (24,41,58,75):
                p.line(x-25,y+step,x-17,y+step,c['soft'],3)
        p.rect(132,142,36,16,fill=c['wash'],fill_opacity='.85',width=3)
        p.rect(255,157,36,16,fill=c['wash'],fill_opacity='.85',width=3)
        p.move((211,178))
        p.rect(191,169,40,19,fill=c['orange'],hatch=True,fill_opacity='.92')
        p.line(200,179,223,179,c['stock'],4)
        p.endmove()
        p.line(125,215,298,205,c['soft'],3)
    elif kind=='relay':
        # Shared plan underneath, with a loose task slip passing between two hands.
        p.poly([(129,56),(304,58),(297,226),(124,220)],fill=c['moss'],hatch=True)
        p.poly([(142,68),(291,71),(286,210),(138,205)],fill=c['stock'],fill_opacity='.87')
        p.line(209,78,206,194,c['soft'],3)
        p.rows(155,91,36,3,15)
        p.rows(226,94,50,3,15)
        p.line(156,183,192,183,c['soft'],3)
        p.line(221,184,273,185,c['soft'],3)
        p.poly([(79,151),(112,135),(132,136),(149,146),(166,150),(169,159),(158,168),
                (137,162),(122,176),(99,188)],fill=c['stock'],fill_opacity='.94')
        p.poly([(62,153),(89,144),(107,185),(78,200)],fill=c['moss'],hatch=True)
        p.poly([(351,142),(319,132),(301,133),(283,143),(265,148),(263,157),(274,166),
                (296,159),(311,174),(337,180)],fill=c['stock'],fill_opacity='.94')
        p.poly([(369,143),(341,137),(324,177),(351,191)],fill=c['moss'],hatch=True)
        p.move((179,144))
        p.poly([(145,122),(212,120),(216,158),(150,165)],
               fill=c['stock'],color=c['orange'],width=5,fill_opacity='1')
        p.rect(158,133,10,10,color=c['orange'],width=3)
        p.line(175,137,202,135,c['pencil'],3)
        p.line(159,151,195,148,c['soft'],3)
        p.endmove()
    elif kind=='file-index':
        # File cards in an open index box. The pull tab exposes one citation.
        p.poly([(108,156),(294,154),(320,135),(338,144),(329,218),(297,239),(114,235)],
               fill=c['moss'],hatch=True,fill_opacity='.65')
        p.poly([(293,156),(322,134),(338,144),(329,218),(297,239)],
               fill=c['moss'],hatch=True)
        p.poly([(128,155),(127,97),(207,95),(208,79),(263,79),(271,153)],
               fill=c['wash'],hatch=True,fill_opacity='.8')
        p.poly([(148,161),(145,110),(170,109),(169,96),(222,94),(229,105),(283,105),(285,162)],
               fill=c['stock'],fill_opacity='.95')
        p.move((257,110))
        p.poly([(185,160),(182,117),(223,116),(224,104),(271,103),(276,114),(302,113),(307,158)],
               fill=c['stock'],color=c['orange'],fill_opacity='1')
        p.line(233,109,263,108,c['orange'],4)
        p.line(203,129,285,126,c['soft'],3)
        p.line(211,143,267,141,c['soft'],3)
        p.endmove()
        p.poly([(107,158),(293,158),(297,239),(114,235)],
               fill=c['stock'],fill_opacity='1')
        p.rect(170,179,72,32,fill=c['wash'],width=3)
        p.line(187,188,183,202,c['green'],3)
        p.line(197,188,193,202,c['green'],3)
        p.line(181,192,201,192,c['green'],3)
        p.line(180,198,200,198,c['green'],3)
        p.line(210,195,229,195,c['soft'],3)
    elif kind=='research-notebook':
        # A lab notebook, with a paper clip indexing successive research stages.
        p.poly([(88,64),(316,58),(332,73),(331,219),(99,238),(86,224)],
               fill=c['moss'],hatch=True)
        p.poly([(103,77),(315,69),(316,214),(104,226)],fill=c['stock'],fill_opacity='.96')
        for y in (95,123,151,179,207):
            p.circle(112,y,6,fill=c['ink'],width=2)
            p.line(94,y-2,111,y,c['ink'],4)
        p.line(136,101,297,95,c['soft'],3)
        for x in (167,205,243,281):
            p.line(x,96,x,105,c['soft'],3)
        p.rows(136,122,56,4,16)
        p.line(210,180,210,124,c['soft'],3)
        p.line(210,180,287,180,c['soft'],3)
        p.line(219,167,238,151,c['green'],4)
        p.line(238,151,254,158,c['green'],4)
        p.line(254,158,279,130,c['green'],4)
        p.line(135,207,288,198,c['soft'],3)
        p.move((205,86))
        p.poly([(194,67),(214,66),(214,99),(204,107),(194,100)],
               fill=c['orange'],color=c['orange'],width=4,fill_opacity='.95')
        p.line(200,77,207,77,c['stock'],3)
        p.endmove()
    elif kind=='booking-calendar':
        # Countertop appointment book with a movable marker on the booking grid.
        p.poly([(103,67),(298,67),(328,217),(120,236)],fill=c['moss'],hatch=True)
        p.poly([(118,75),(310,72),(324,218),(131,223)],
               fill=c['stock'],fill_opacity='.96')
        for x in (153,209,272):
            p.line(x,77,x,63,c['moss'],9)
            p.circle(x,60,8,color=c['pencil'],width=3)
        p.line(130,103,309,99,c['pencil'],4)
        for x in (181,226,271):
            p.line(x,105,x+4,200,c['soft'],3)
        for y in (118,158,199):
            p.line(139,y,304,y,c['soft'],3)
        p.line(150,144,169,144,c['green'],4)
        p.line(282,185,305,185,c['green'],4)
        p.move((204,138))
        p.circle(205,137,13,color=c['orange'],width=5)
        p.line(199,137,204,142,c['orange'],4)
        p.line(204,142,213,131,c['orange'],4)
        p.endmove()
        p.line(145,215,214,213,c['soft'],3)
    elif kind=='tracing-sheet':
        # An annotated tracing overlay aligns with the registration marks on a design plate.
        p.poly([(112,75),(301,68),(320,217),(132,237)],fill=c['moss'],hatch=True)
        p.poly([(123,84),(291,77),(308,211),(140,228)],
               fill=c['stock'],fill_opacity='.98')
        p.rect(149,100,121,99,color=c['soft'],width=3)
        p.rect(161,112,96,17,fill=c['wash'],width=3)
        p.rect(161,141,37,44,fill=c['wash'],width=3)
        p.rows(208,149,40,3,12)
        p.line(144,100,155,100,c['orange'],3)
        p.line(149,95,149,105,c['orange'],3)
        p.line(264,199,276,199,c['orange'],3)
        p.line(270,193,270,205,c['orange'],3)
        p.move((232,157))
        p.poly([(167,108),(287,107),(299,217),(176,230)],
               fill=c['wash'],color=c['pencil'],width=3,fill_opacity='.5')
        p.line(174,107,175,118,c['orange'],3)
        p.line(170,112,181,111,c['orange'],3)
        p.line(286,216,287,227,c['orange'],3)
        p.line(281,222,292,221,c['orange'],3)
        p.line(192,139,220,137,c['orange'],4)
        p.line(219,137,224,166,c['orange'],4)
        p.line(224,166,260,163,c['orange'],4)
        p.endmove()
    elif kind=='review-slips':
        # Separate signed checks on three slips and a pencil returning to the final one.
        p.poly([(106,75),(192,59),(215,176),(125,192)],
               fill=c['moss'],hatch=True)
        p.poly([(220,56),(305,74),(281,188),(197,168)],
               fill=c['wash'],fill_opacity='.92')
        p.line(125,95,181,86,c['soft'],4)
        p.line(235,84,290,95,c['soft'],4)
        p.line(130,127,140,135,c['green'],5)
        p.line(140,135,156,111,c['green'],5)
        p.line(250,122,258,133,c['green'],5)
        p.line(258,133,278,112,c['green'],5)
        p.poly([(164,123),(252,118),(260,233),(170,238)],
               fill=c['stock'],fill_opacity='1')
        p.line(180,146,238,142,c['soft'],4)
        p.circle(213,190,23,color=c['orange'],width=4)
        p.line(199,190,210,200,c['green'],5)
        p.line(210,200,226,180,c['green'],5)
        p.move((301,159))
        p.poly([(240,185),(255,167),(318,136),(326,152),(263,183)],
               fill=c['orange'],hatch=True,fill_opacity='.88')
        p.line(240,185,250,181,c['ink'],5)
        p.line(257,170,317,141,c['stock'],3)
        p.endmove()

class Glyphs:
    def __init__(self):self.defs={};self.metrics=[]
    def line(self,kind,txt,size,baseline,color,role):
        f,gs,cmap,upem=FONTS[kind]; scale=size/upem
        advances=[]
        for ch in txt:
            name=cmap.get(ord(ch))
            if not name:raise ValueError(f'Missing font glyph: {ch!r}')
            advances.append((ch,name,f['hmtx'][name][0]))
        width=sum(a for ch,n,a in advances)*scale
        if width>391:raise ValueError(f'Text too wide ({width:.1f}): {txt}')
        x=(W-width)/2; uses=[];cursor=0
        for ch,name,a in advances:
            gid=f'{kind}{ord(ch):x}'
            if gid not in self.defs:
                pen=SVGPathPen(gs,ntos=lambda n:num(n));gs[name].draw(pen)
                self.defs[gid]=f'<path id="{gid}" d="{pen.getCommands()}"/>'
            uses.append(f'<use href="#{gid}" x="{cursor}"/>');cursor+=a
        self.metrics.append(dict(text=txt,role=role,sourceSize=size,displaySizeAt108=size/4,advanceWidth=round(width,2),baseline=baseline))
        return f'<g class="static-text {role}" data-text="{esc(txt)}" data-size="{size}" aria-label="{esc(txt)}" fill="{color}" transform="translate({num(x)} {baseline}) scale({scale:.6f} {-scale:.6f})">'+''.join(uses)+'</g>'

def write_svg(filename, content):
    path = ROOT / filename
    # Keep an unchanged checkout intact even when Git uses CRLF on disk.
    if not path.exists() or path.read_text(encoding='utf-8') != content:
        path.write_text(content, encoding='utf-8', newline='\n')

def create(item,theme,index):
    ident,name,names,purpose,lines,kind,motion=item;c=THEMES[theme];p=Pencil(ident,c);g=Glyphs()
    if ' '.join(lines)!=purpose:raise ValueError('Purpose altered')
    fibers=[];r=random.Random(seed(ident+'paper'))
    for _ in range(105):
        x=r.uniform(12,W-12);y=r.uniform(10,H-10);length=r.uniform(4,13)
        fibers.append(f'<path d="M{num(x)} {num(y)}l{num(length)} {num(r.uniform(-2,2))}" stroke="{c["fiber"]}" stroke-width="{num(r.uniform(.5,1))}" opacity=".17"/>')
    p.rect(7,8,W-14,H-16,color=c['soft'],width=2)
    # A subdued cancellation mark carries the dealt postal stationery motif.
    for j in range(3):p.line(29,28+j*8,74,32+j*8,c['soft'],1.8,.35)
    draw(p,kind)
    # Torn-edge tape stays fixed. Only the small mechanical group above moves.
    tape=[(19,281),(54,278),(64,282),(366,280),(412,286),(408,305),(413,328),(409,352),(412,379),(405,398),(53,397),(21,401),(24,376),(19,350),(22,322)]
    points=' '.join(f'{x},{y}' for x,y in tape)
    labels=f'<polygon points="{points}" fill="{c["tape"]}"/>'
    if len(names)==3:
        bases=[311,347,383]
        name_size=46
    else:
        bases=[357] if len(names)==1 else [327,384]
        name_size=52 if max(map(len,names))>=12 else 56
    for txt,y in zip(names,bases):labels+=g.line('mono',txt,name_size,y,c['tapeInk'],'name')
    bases=[463,531] if len(lines)==2 else [455,514,573]
    for txt,y in zip(lines,bases):labels+=g.line('hand',txt,60,y,c['ink'],'purpose')
    duration=7.6+(index%4)*.4;delay=-(index*.67)%duration
    # Long still intervals, one small gesture per cycle, staggered by tool.
    start,arrival,release,end=GESTURE_TIMING.get(kind,(65,74,74,84))
    rest=f'0%,{start}%,{end}%,100%'
    engaged=f'{arrival}%' if arrival==release else f'{arrival}%,{release}%'
    css=f'.moving{{transform-box:view-box;animation:gesture {duration:.1f}s cubic-bezier(.2,.8,.2,1) {-delay:.2f}s infinite}}@keyframes gesture{{{rest}{{transform:none}}{engaged}{{transform:{motion}}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}'
    active_fraction=(end-start)/100
    desc=purpose+' Original pencil illustration. Text remains still; one small object part moves slowly. Motion is disabled when reduced motion is preferred.'
    result=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">{esc(name)}</title><desc id="desc">{esc(desc)}</desc><metadata>Original art, inspired by sketchy and sketch-board. Caveat and Courier Prime outlines under SIL OFL1.1; bundled notices in fonts/.</metadata><style>{css}</style><defs>'+''.join(p.defs)+''.join(g.defs.values())+'</defs>'+f'<rect width="{W}" height="{H}" fill="{c["paper"]}"/>'+''.join(fibers)+''.join(p.parts)+labels+'</svg>\n'
    filename=f'tile-{ident}-{theme}.svg';write_svg(filename,result)
    static=re.sub(r'<style>.*?</style>','',result)
    static=re.sub(r'<g class="moving" style="[^"]*">','<g class="mechanism">',static)
    static=static.replace(esc(desc),esc(purpose+' Original pencil illustration. Reduced-motion variant: all text and artwork remain still.'))
    staticname=f'tile-{ident}-static-{theme}.svg';write_svg(staticname,static)
    common=dict(name=name,purpose=purpose,width=W,height=H,text=g.metrics)
    return [dict(**common,filename=filename,bytes=len(result.encode()),static=False,motion=dict(durationSeconds=duration,activeFraction=active_fraction,gesture=motion,groupCount=1)),dict(**common,filename=staticname,bytes=len(static.encode()),static=True,motion=dict(groupCount=0))]

manifest=[]
for theme in THEMES:
    for i,item in enumerate(ITEMS):manifest.extend(create(item,theme,i))
(ROOT/'manifest.json').write_text(json.dumps(dict(displayWidth=108,displayHeight=150,files=manifest),indent=2)+'\n',encoding='utf-8')
print(f'Generated {len(manifest)} SVGs; {sum(x["bytes"] for x in manifest):,} SVG bytes.')
