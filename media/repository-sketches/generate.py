"""Rebuild the self-contained footer SVGs. Requires fonttools[woff]==4.61.1.

Original drawing geometry, seeded pencil strokes and motion adaptation.
Typography: Caveat 600 and Courier Prime 700, converted to paths. See ATTRIBUTION.md.
"""
from datetime import date
from pathlib import Path
import argparse, hashlib, html, json, math, random, re

import collections_art, creative_art, labs_art, projects_art, studio_art, tools_art, workshop_art
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parent
W, H = 432, 600
DISPLAY_WIDTH = 124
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

SKETCHES = [
    ('planning-with-files', 'Planning with Files', ['Planning', 'with Files'],
     ['Keep your plan', 'across sessions'], 'planning-folder',
     {'moving': 'translateY(-49px)', 'accent': 'rotate(-18deg)', 'echo': 'rotate(21deg)'}),
    ('plandeck', 'Plandeck', ['Plandeck'],
     ['Find the next', 'ready task'], 'clipboard',
     {'moving': 'translate(-109px,-40px) rotate(13deg)', 'accent': 'scale(1.38) rotate(-8deg)'}),
    ('chronos', 'chronos', ['chronos'],
     ['Give agents', 'time awareness'], 'clock',
     {'moving': 'rotate(149deg)', 'accent': 'rotate(17deg)'}),
    ('StateAssure', 'StateAssure', ['StateAssure'],
     ['Find agent', 'memory stores'], 'drawer',
     {'moving': 'translate(-91px,-29px) rotate(-10deg)', 'accent': 'translate(0px,20px)'}),
    ('skill-deck', 'Skill Deck', ['Skill Deck'],
     ['Inspect local', 'agent skills'], 'cards',
     {'moving': 'translate(34px,-23px) rotate(9deg)', 'accent': 'rotate(-10deg)', 'echo': 'rotate(12deg)'}),
    ('index', 'INDEX', ['INDEX'],
     ['Review agent', 'artifact risks'], 'binder',
     {'moving': 'translate(40px,0px)', 'accent': 'translate(25px,0px)', 'echo': 'translate(13px,0px)'}),
    ('bunbite', 'BunBite', ['BunBite'],
     ['Shrink images.', 'Stay local.'], 'press',
     {'moving': 'translateY(52px)', 'accent': 'scaleY(.5)', 'echo': 'translateY(39px)'}),
    ('loophole', 'Loophole', ['Loophole'],
     ['Agent control', 'for Ableton'], 'piano',
     {'moving': 'translateY(19px)', 'accent': 'translate(-28px,-37px) rotate(-15deg)', 'echo': 'translate(16px,-31px) rotate(13deg)'}),
    ('openui-forge', 'OpenUI Forge', ['OpenUI', 'Forge'],
     ['Integrate', 'OpenUI into', 'your app'], 'fold',
     {'moving': 'scaleX(.18) skewY(10deg)', 'accent': 'translate(1px,24px)'}),
    ('OpenMark', 'OpenMark', ['OpenMark'],
     ['Connect', 'bookmarks into', 'a graph'], 'linked',
     {'moving': 'rotate(-24deg)', 'accent': 'rotate(16deg)'}),
    ('langsmith-fetch-skill', 'LangSmith Fetch', ['LangSmith', 'Fetch'],
     ['Read traces.', 'Debug agent runs.'], 'receipt',
     {'moving': 'translateY(-46px)', 'accent': 'scaleX(2.5)'}),
    ('haircut', 'haircut', ['haircut'],
     ['Trim agent', 'context with undo'], 'scissors',
     {'moving': 'rotate(-27deg)', 'accent': 'rotate(9deg)', 'echo': 'translate(38px,15px) rotate(16deg)'}),
    ('promptfusion', 'PromptFusion', ['PromptFusion'],
     ['Weight and layer', 'agent prompts'], 'mixer',
     {'moving': 'translateY(-51px)', 'accent': 'translateY(43px)', 'echo': 'translateY(-30px)'}),
    ('planning-with-teams', 'Planning with Teams', ['Planning', 'with Teams'],
     ['Share team plans', 'across agents'], 'relay',
     {'moving': 'translate(90px,-4px) rotate(7deg)', 'accent': 'translate(15px,-5px)', 'echo': 'translate(-15px,3px)'}),
    ('codebase-knowledge-builder', 'Codebase Knowledge Builder', ['Codebase', 'Knowledge', 'Builder'],
     ['Build source-cited', 'codebase guides'], 'file-index',
     {'moving': 'translate(14px,-63px) rotate(6deg)', 'accent': 'translate(-14px,-27px) rotate(-4deg)'}),
    ('researchclaw-skill', 'ResearchClaw Skill', ['ResearchClaw', 'Skill'],
     ['Run upstream', 'AutoResearchClaw'], 'research-notebook',
     {'moving': 'translateX(76px)', 'accent': 'scaleY(.35)'}),
    ('BarbersBuddies_Onlineshop_maker', 'BarbersBuddies', ['Barbers', 'Buddies'],
     ['Book barbershop', 'appointments'], 'booking-calendar',
     {'moving': 'translate(90px,41px) rotate(12deg)', 'accent': 'translateX(72px)'}),
    ('MDDesign', 'MDDesign', ['MDDesign'],
     ['Hand off designs', 'between agents'], 'tracing-sheet',
     {'moving': 'translate(-53px,-41px) rotate(-8deg)', 'accent': 'scaleX(.56)'}),
    ('council', 'Council', ['Council'],
     ['Independent', 'review and recheck'], 'review-slips',
     {'moving': 'translate(-32px,-33px) rotate(-25deg)', 'accent': 'scale(1.33) rotate(-6deg)'}),
]

# Preserve existing image URLs for display names that differ from repository slugs.
ASSET_NAMES = {
    'langsmith-fetch-skill': 'langsmith-fetch',
    'BarbersBuddies_Onlineshop_maker': 'barbersbuddies',
    'council': 'named-council'
}

def num(v): return str(round(v,2)).rstrip('0').rstrip('.') if round(v,2)%1 else str(int(round(v)))
def seed(s): return int.from_bytes(hashlib.sha256(s.encode()).digest()[:8],'big')
def esc(s): return html.escape(s, quote=True)

class Pencil:
    def __init__(self, key, c):
        self.r=random.Random(seed(key)); self.c=c; self.parts=[]; self.defs=[]; self.n=0; self.motion_groups=[]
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
    def move(self,origin,role='moving'):
        if role not in ('moving','accent','echo'):
            raise ValueError(f'Unknown motion group {role}')
        self.motion_groups.append(role)
        self.parts.append(f'<g class="{role}" style="transform-origin:{origin[0]}px {origin[1]}px">')
    def endmove(self): self.parts.append('</g>')
    def paper(self,x,y,w,h):
        self.rect(x+4,y+5,w,h,color=self.c['soft'],width=2)
        self.rect(x,y,w,h,fill=self.c['stock'],width=3.5)
    def rows(self,x,y,width,rows=3,gap=17):
        for i in range(rows):self.line(x,y+i*gap,x+width-(i%2)*15,y+i*gap,self.c['soft'],2.5)

def draw(p,kind):
    c=p.c
    if kind=='planning-folder':
        # The plan, findings and progress sheets fan out from one manila folder.
        p.poly([(95,102),(105,82),(171,82),(182,95),(333,94),(322,231),
                (109,237)], fill=c['moss'],hatch=True,fill_opacity='.78')
        for x,y,role,shade in [(128,78,'accent','green'),(196,74,'echo','orange')]:
            p.move((x+55,207),role)
            p.poly([(x,y),(x+89,y),(x+110,y+21),(x+110,y+139),(x,y+139)],
                   fill=c['stock'],fill_opacity='1')
            p.poly([(x+89,y),(x+89,y+21),(x+110,y+21)],fill=c['wash'])
            p.line(x+12,y+18,x+62,y+18,c[shade],7)
            p.rows(x+11,y+38,86,4,15)
            p.endmove()
        p.move((217,166))
        p.rect(152,85,130,130,fill=c['stock'],fill_opacity='1')
        p.line(170,104,245,104,c['orange'],7)
        for n in range(3):
            y=119+n*20
            p.rect(168,y,12,12,fill=c['wash'],width=2.5)
            if n<2:
                p.line(169,y+5,175,y+10,c['green'],4)
                p.line(175,y+10,185,y-4,c['green'],4)
            p.line(194,y+6,258-n*6,y+6,c['pencil'],3)
        p.endmove()
        p.poly([(89,146),(184,145),(199,160),(341,158),(322,241),(106,247)],
               fill=c['wash'],hatch=True,fill_opacity='1')
        p.poly([(89,146),(184,145),(199,160),(341,158),(337,170),(94,174)],
               fill=c['moss'],fill_opacity='.65')
        p.rect(168,185,94,41,fill=c['stock'],fill_opacity='1',width=3)
        p.line(188,204,205,216,c['green'],7)
        p.line(205,216,240,191,c['green'],7)
    elif kind=='clipboard':
        p.poly([(126,49),(306,55),(300,239),(119,233)],fill=c['moss'],hatch=True)
        p.paper(136,63,153,157);p.rect(182,42,64,32,fill=c['orange'],hatch=True)
        p.rect(153,96,17,17);p.rect(153,132,17,17);p.rect(153,168,17,17)
        p.rows(184,104,79,3,36)
        p.line(152,206,252,206,c['green'],3)
        p.move((164,173),'accent')
        p.line(153,170,162,183,c['green'],6)
        p.line(162,183,181,160,c['green'],6)
        p.endmove()
        p.move((315,140));p.poly([(312,101),(329,106),(297,207),(281,218),(282,195)],fill=c['orange'],hatch=True)
        p.line(319,109,290,200,c['stock'],2);p.poly([(281,218),(284,202),(294,207)],fill=c['ink']);p.endmove()
    elif kind=='clock':
        p.poly([(151,207),(141,236),(163,236),(174,213)],fill=c['moss'],hatch=True)
        p.poly([(264,212),(276,238),(297,237),(285,205)],fill=c['moss'],hatch=True)
        p.circle(216,142,86,fill=c['moss']);p.circle(216,142,72,fill=c['stock'])
        for i in range(12):
            a=i*math.tau/12;p.line(216+math.sin(a)*58,142-math.cos(a)*58,216+math.sin(a)*65,142-math.cos(a)*65,c['soft'],3)
        p.move((216,142),'accent');p.line(216,142,188,117,c['ink'],7);p.endmove()
        p.move((216,142));p.line(216,142,240,90,c['orange'],8);p.circle(216,142,5,fill=c['ink'],width=2);p.endmove()
        p.line(199,52,199,36);p.line(233,52,233,36);p.line(199,36,233,36)
    elif kind=='drawer':
        p.poly([(112,77),(139,50),(286,50),(286,213),(260,240),(112,240)],fill=c['moss'],hatch=True)
        p.rect(112,77,148,163,fill=c['stock']);p.rect(122,89,128,62);p.rect(122,164,128,62)
        p.rect(160,108,53,20,fill=c['wash']);p.line(170,119,202,119);p.move((186,194),'accent');p.rect(160,184,53,20,fill=c['wash']);p.endmove()
        p.move((285,143));p.circle(288,146,43,fill=c['stock'],color=c['orange']);p.circle(288,146,34,color=c['soft'],width=2)
        p.line(316,179,343,218,c['orange'],11);p.line(270,140,302,140,c['green'],3);p.line(270,154,294,154,c['green'],3);p.endmove()
    elif kind=='cards':
        p.move((195,200),'accent');p.poly([(91,93),(227,61),(261,224),(124,248)],fill=c['moss'],hatch=True)
        p.endmove();p.move((239,192),'echo');p.poly([(206,54),(344,91),(309,245),(173,209)],fill=c['orange'],hatch=True)
        p.endmove();p.move((216,150));p.paper(145,54,145,183);p.circle(175,87,12,fill=c['wash']);p.rows(167,122,103,5,18)
        p.rect(165,215,37,10,fill=c['orange']);p.endmove()
    elif kind=='binder':
        p.poly([(113,55),(278,42),(306,53),(306,234),(140,246),(113,231)],fill=c['moss'],hatch=True)
        p.poly([(140,67),(306,53),(306,234),(140,246)],fill=c['stock'])
        p.line(140,67,140,246);p.circle(126,95,7,fill=c['stock']);p.circle(126,208,7,fill=c['stock'])
        p.paper(163,93,115,108);p.rows(180,120,80,4,20)
        for i,role in enumerate(('moving','accent','echo')):
            y=92+41*i
            p.rect(275,y+3,28,22,fill=c['wash'],width=2)
            p.move((310,y),role)
            p.rect(266,y,57,28,fill=c['orange' if not i else 'wash'],hatch=True,fill_opacity='1')
            p.endmove()
    elif kind=='press':
        p.rect(103,63,23,173,fill=c['moss'],hatch=True);p.rect(308,63,23,173,fill=c['moss'],hatch=True)
        p.rect(89,219,257,26,fill=c['moss'],hatch=True);p.rect(112,59,211,24,fill=c['moss'],hatch=True)
        p.move((214,36),'echo')
        p.line(214,35,214,108,c['ink'],7);p.line(176,36,252,36,c['orange'],7)
        p.endmove()
        p.move((216,208),'accent')
        p.paper(142,125,142,83);p.circle(253,148,11,fill=c['orange']);p.poly([(155,195),(186,157),(216,185),(239,167),(271,195)],fill=c['wash'],hatch=True)
        p.endmove();p.move((216,110));p.rect(131,102,169,18,fill=c['orange'],hatch=True);p.endmove()
    elif kind=='piano':
        p.poly([(97,108),(316,88),(341,118),(121,140)],fill=c['moss'],hatch=True)
        p.poly([(121,140),(341,118),(341,220),(121,238)],fill=c['stock'])
        p.line(121,160,341,138)
        for x in [152,183,214,245,276,307]:p.line(x,158-(x-121)*.1,x,235-(x-121)*.08)
        for x in [143,174,236,267,298]:p.poly([(x,153-(x-121)*.1),(x+17,151-(x-121)*.1),(x+17,191-(x-121)*.1),(x,193-(x-121)*.1)],fill=c['ink'])
        p.move((215,197));p.poly([(215,151),(245,148),(245,225),(215,228)],fill=c['orange'],hatch=True);p.endmove()
        for x,y,role in [(171,93,'accent'),(279,85,'echo')]:
            p.move((x,y),role);p.circle(x,y,10,fill=c['orange'],color=c['orange'])
            p.line(x+9,y,x+9,y-27,c['orange'],6)
            p.line(x+9,y-27,x+24,y-21,c['orange'],6);p.endmove()
        p.line(98,132,76,145,c['orange'],5);p.line(76,145,74,202,c['orange'],5);p.line(74,202,101,215,c['orange'],5);p.rect(101,207,19,14,fill=c['moss'])
    elif kind=='fold':
        p.poly([(96,82),(194,67),(202,220),(105,235)],fill=c['wash'],hatch=True)
        p.poly([(194,67),(290,83),(283,235),(202,220)],fill=c['stock'])
        p.move((289,83));p.poly([(290,83),(349,64),(350,219),(283,235)],fill=c['orange'],hatch=True);p.line(311,107,334,100,c['pencil'],3);p.line(309,128,333,121,c['pencil'],3);p.endmove()
        p.rect(113,109,61,27,fill=c['moss']);p.rect(116,155,27,52,fill=c['stock']);p.rows(153,157,22,3,18)
        p.rect(215,112,50,27,fill=c['wash']);p.move((240,165),'accent');p.rect(215,152,49,34,fill=c['moss'],hatch=True);p.endmove()
    elif kind=='linked':
        p.line(143,114,222,174,c['orange'],4);p.line(219,174,294,105,c['orange'],4);p.line(219,174,306,225,c['orange'],4)
        p.move((143,71),'accent');p.paper(89,66,108,81);p.rows(105,94,76,2,19);p.circle(143,71,5,fill=c['orange'],width=2)
        p.endmove();p.paper(170,151,106,82);p.rows(187,181,72,2,20);p.circle(222,157,5,fill=c['orange'],width=2)
        p.move((295,66));p.poly([(250,52),(350,66),(338,144),(239,131)],fill=c['wash'],hatch=True);p.line(264,83,326,92,c['soft'],3);p.line(261,103,309,110,c['soft'],3);p.circle(295,66,5,fill=c['orange'],width=2);p.endmove()
    elif kind=='receipt':
        p.poly([(103,73),(302,73),(320,196),(91,196)],fill=c['moss'],hatch=True);p.rect(121,90,161,91,fill=c['ink']);p.line(143,111,157,123,c['green'],4);p.line(157,123,143,134,c['green'],4);p.move((166,136),'accent');p.line(166,136,201,136,c['green'],6);p.endmove()
        p.rect(92,196,228,26,fill=c['stock']);p.line(118,205,297,205,c['ink'],7)
        p.move((228,195));p.poly([(179,163),(279,163),(279,253),(270,247),(260,254),(250,247),(240,254),(230,247),(220,254),(210,247),(199,254),(188,247),(179,253)],fill=c['stock'],fill_opacity='.98');p.rows(194,182,69,4,17);p.line(194,232,232,232,c['orange'],4);p.endmove()
    elif kind=='scissors':
        p.paper(245,63,96,123);p.paper(236,55,96,123);p.rows(252,80,64,4,19);p.line(257,59,272,59,c['orange'],5)
        p.move((211,135),'accent');p.poly([(106,197),(209,124),(220,139),(140,221)],fill=c['moss'],hatch=True);p.circle(116,217,29,color=c['orange']);p.circle(116,217,17,color=c['orange'],width=3)
        p.endmove();p.move((211,135));p.poly([(131,87),(215,128),(205,144),(119,113)],fill=c['moss'],hatch=True);p.circle(107,94,29,color=c['orange']);p.circle(107,94,17,color=c['orange'],width=3);p.endmove();p.circle(211,135,8,fill=c['ink'])
        p.move((305,215),'echo');p.rect(267,194,77,44,fill=c['wash'],hatch=True);p.line(280,208,330,208,c['soft'],3);p.line(281,222,318,222,c['soft'],3);p.endmove()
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
        p.move((150,150),'accent');p.rect(132,142,36,16,fill=c['wash'],fill_opacity='.85',width=3)
        p.endmove();p.move((273,165),'echo');p.rect(255,157,36,16,fill=c['wash'],fill_opacity='.85',width=3)
        p.endmove();p.move((211,178))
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
        p.move((118,155),'accent');p.poly([(79,151),(112,135),(132,136),(149,146),(166,150),(169,159),(158,168),
                (137,162),(122,176),(99,188)],fill=c['stock'],fill_opacity='.94')
        p.poly([(62,153),(89,144),(107,185),(78,200)],fill=c['moss'],hatch=True)
        p.endmove();p.move((319,150),'echo');p.poly([(351,142),(319,132),(301,133),(283,143),(265,148),(263,157),(274,166),
                (296,159),(311,174),(337,180)],fill=c['stock'],fill_opacity='.94')
        p.poly([(369,143),(341,137),(324,177),(351,191)],fill=c['moss'],hatch=True)
        p.endmove();p.move((179,144))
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
        p.move((167,118),'accent');p.poly([(128,155),(127,97),(207,95),(208,79),(263,79),(271,153)],
               fill=c['wash'],hatch=True,fill_opacity='.8')
        p.endmove();p.poly([(148,161),(145,110),(170,109),(169,96),(222,94),(229,105),(283,105),(285,162)],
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
        p.move((216,180),'accent');p.line(219,167,238,151,c['green'],4)
        p.line(238,151,254,158,c['green'],4)
        p.line(254,158,279,130,c['green'],4)
        p.endmove();p.line(135,207,288,198,c['soft'],3)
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
        p.move((145,215),'accent');p.line(145,215,214,213,c['orange'],5);p.endmove()
    elif kind=='tracing-sheet':
        # An annotated tracing overlay aligns with the registration marks on a design plate.
        p.poly([(112,75),(301,68),(320,217),(132,237)],fill=c['moss'],hatch=True)
        p.poly([(123,84),(291,77),(308,211),(140,228)],
               fill=c['stock'],fill_opacity='.98')
        p.rect(149,100,121,99,color=c['soft'],width=3)
        p.move((161,120),'accent');p.rect(161,112,96,17,fill=c['wash'],width=3);p.endmove()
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
        p.move((213,190),'accent');p.circle(213,190,23,color=c['orange'],width=4)
        p.line(199,190,210,200,c['green'],5)
        p.line(210,200,226,180,c['green'],5)
        p.endmove();p.move((301,159))
        p.poly([(240,185),(255,167),(318,136),(326,152),(263,183)],
               fill=c['orange'],hatch=True,fill_opacity='.88')
        p.line(240,185,250,181,c['ink'],5)
        p.line(257,170,317,141,c['stock'],3)
        p.endmove()

class Glyphs:
    def __init__(self):self.defs={};self.metrics=[]
    def line(self,kind,txt,size,baseline,color,role,left=None):
        f,gs,cmap,upem=FONTS[kind]; scale=size/upem
        advances=[]
        for ch in txt:
            name=cmap.get(ord(ch))
            if not name:raise ValueError(f'Missing font glyph: {ch!r}')
            advances.append((ch,name,f['hmtx'][name][0]))
        width=sum(a for ch,n,a in advances)*scale
        if width>391:raise ValueError(f'Text too wide ({width:.1f}): {txt}')
        x=(W-width)/2 if left is None else left; uses=[];cursor=0
        for ch,name,a in advances:
            gid=f'{kind}{ord(ch):x}'
            if gid not in self.defs:
                pen=SVGPathPen(gs,ntos=lambda n:num(n));gs[name].draw(pen)
                self.defs[gid]=f'<path id="{gid}" d="{pen.getCommands()}"/>'
            uses.append(f'<use href="#{gid}" x="{cursor}"/>');cursor+=a
        self.metrics.append(dict(text=txt,role=role,sourceSize=size,displaySize=round(size*DISPLAY_WIDTH/W,2),advanceWidth=round(width,2),baseline=baseline))
        return f'<g class="static-text {role}" data-text="{esc(txt)}" data-size="{size}" aria-label="{esc(txt)}" fill="{color}" transform="translate({num(x)} {baseline}) scale({scale:.6f} {-scale:.6f})">'+''.join(uses)+'</g>'

def write_output(filename, content, check):
    path = ROOT / filename
    # Keep an unchanged checkout intact even when Git uses CRLF on disk.
    if not path.exists() or path.read_text(encoding='utf-8') != content:
        if check:
            raise ValueError(f'Stale gallery file: {filename}')
        path.write_text(content, encoding='utf-8', newline='\n')

def motion_css(actions, index):
    # Offset whole mechanisms from tile to tile, then let the linked parts
    # follow through. The rest pose also works without animation support.
    duration = 3.65 + (index * 7 % 11) * .115
    delay = -duration * ((index * .381966 + .19) % 1)
    rules = []
    for role, peak in actions.items():
        start, arrival, release, end = {
            'moving': (8, 35, 44, 75),
            'accent': (17, 39, 49, 80),
            'echo': (24, 43, 53, 87),
        }[role]
        rules.append(
            f'.{role}{{transform-box:view-box;animation:{role} {duration:.3f}s '
            f'cubic-bezier(.42,.05,.22,1) {delay:.3f}s infinite}}'
            f'@keyframes {role}{{0%,{start}%,{end}%,100%{{transform:none}}'
            f'{arrival}%,{release}%{{transform:{peak}}}}}'
        )
    rules.append('@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
    return ''.join(rules), round(duration,3), round(delay,3)


def star_stamp(ident, c, g, stars):
    stamp = Pencil(ident+'-stamp',c)
    pts = []
    for i in range(10):
        angle = math.pi*i/5 - 1.68
        r = 20 if i%2==0 else 10
        pts.append((40+math.cos(angle)*r,36+math.sin(angle)*r))
    stamp.poly(pts,fill='#efa934' if stars else c['paper'],color=c['ink'],width=3,fill_opacity='1')
    text = f'{stars/1000:.1f}k' if stars>=1000 else str(stars)
    return ''.join(stamp.parts)+g.line('mono',text,44,49,c['ink'],'stars',left=64)


# Clearance for the star stamp, including the widest moving poses.
ART_PLACEMENT = {
    'patchbay': (0, 19, 1),
    'planning-with-files': (12, 27, .94),
    'OpenMark': (0, 15, 1),
    'plan-it': (0, 15, 1),
    'agent-blueprint': (0, 15, 1),
    'open-responses-agent-skill': (0, 21, 1),
    'analyzeRepo': (0, 15, 1),
    'awesome-claude-skills-karanb192': (0, 10, 1),
    'simple-turtle-tutorial-for-python': (0, 13, 1),
}


def create(item, artist, theme, index, stars, check):
    repo,name,names,lines,kind,actions=item
    ident=ASSET_NAMES.get(repo, repo.lower())
    purpose=' '.join(lines)
    c=THEMES[theme]
    p=Pencil(ident,c)
    g=Glyphs()
    fibers=[]
    r=random.Random(seed(ident+'paper'))
    for _ in range(105):
        x=r.uniform(12,W-12); y=r.uniform(10,H-10); length=r.uniform(4,13)
        fibers.append(f'M{num(x)} {num(y)}l{num(length)} {num(r.uniform(-2,2))}')
    paper=(f'<rect width="{W}" height="{H}" fill="{c["paper"]}"/>'
           f'<path d="{"".join(fibers)}" stroke="{c["fiber"]}" stroke-width=".92" opacity=".22"/>')
    p.rect(7,8,W-14,H-16,color=c['soft'],width=2)
    stamp=star_stamp(ident,c,g,stars)
    if repo in ART_PLACEMENT:
        dx,dy,k=ART_PLACEMENT[repo]
        p.parts.append(f'<g transform="translate({dx} {dy}) scale({k})">')
    artist(p,kind)
    if repo in ART_PLACEMENT:
        p.parts.append('</g>')
    if set(p.motion_groups)!=set(actions) or len(actions)<2:
        raise ValueError(f'{repo}: motion mismatch {p.motion_groups} and {actions}')
    drawing=''.join(p.parts)
    # Keep the torn name tape, star count and handwritten caption still.
    tape=[(19,281),(54,278),(64,282),(366,280),(412,286),(408,305),(413,328),
          (409,352),(412,379),(405,398),(53,397),(21,401),(24,376),(19,350),(22,322)]
    points=' '.join(f'{x},{y}' for x,y in tape)
    labels=f'<polygon points="{points}" fill="{c["tape"]}"/>'
    if len(names)==3:
        bases=[311,347,383]
        name_size=46
    else:
        bases=[357] if len(names)==1 else [327,384]
        name_size=52 if max(map(len,names))>=12 else 56
    for txt,y in zip(names,bases,strict=True):
        labels+=g.line('mono',txt,name_size,y,c['tapeInk'],'name')
    bases=[463,531] if len(lines)==2 else [455,514,573]
    for txt,y in zip(lines,bases,strict=True):
        labels+=g.line('hand',txt,60,y,c['ink'],'purpose')
    css,duration,delay=motion_css(actions,index)
    star_label=f" · {stars:,} {'star' if stars==1 else 'stars'}"
    header=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">'
            f'<title id="title">{esc(name+star_label)}</title><desc id="desc">{esc(purpose)}</desc>'
            '<metadata>Original pencil art. Caveat and Courier Prime outlines under SIL OFL 1.1. '
            'Bundled notices in fonts/.</metadata>')
    defs='<defs>'+''.join(p.defs)+''.join(g.defs.values())+'</defs>'
    layout=defs+paper+drawing+stamp+labels+'</svg>\n'
    result=header+f'<style>{css}</style>'+layout
    static=header+re.sub(r'<g class="(?:moving|accent|echo)" style="[^"]*">','<g>',layout)
    filename=f'tile-{ident}-{theme}.svg'
    staticname=f'tile-{ident}-static-{theme}.svg'
    write_output(filename,result,check)
    write_output(staticname,static,check)
    common=dict(repository=repo,name=name,stars=stars,purpose=purpose,width=W,height=H,text=g.metrics)
    motion=dict(durationSeconds=duration,delaySeconds=delay,actions=actions,groupCount=len(p.motion_groups))
    return [dict(**common,filename=filename,bytes=len(result.encode()),static=False,motion=motion),
            dict(**common,filename=staticname,bytes=len(static.encode()),static=True,motion=dict(groupCount=0))]


def asset_url(filename):
    # The profile is served independently of the files on GitHub's image CDN.
    # Give a changed drawing a new browser cache key, stable for LF and CRLF.
    content=(ROOT/filename).read_text(encoding='utf-8')
    version=hashlib.sha256(content.encode()).hexdigest()[:12]
    return ('https://raw.githubusercontent.com/OthmanAdi/OthmanAdi/refs/heads/main/'
            f'media/repository-sketches/{filename}?v={version}')


def link(item, stars):
    repo,_,_,lines,_,_=item
    slug=ASSET_NAMES.get(repo,repo.lower())
    path=f'tile-{slug}'
    label=esc(f"{repo} · {' '.join(lines)}")
    count=f" · {stars:,} {'star' if stars==1 else 'stars'}"
    srcs=[]
    for static in (True,False):
        for theme in ('dark','light'):
            media=('(prefers-reduced-motion: reduce) and ' if static else '')+f'(prefers-color-scheme: {theme})'
            filename=f'{path}{"-static" if static else ""}-{theme}.svg'
            srcs.append(f'<source media="{media}" srcset="{asset_url(filename)}">')
    fallback=asset_url(f'{path}-light.svg')
    return (f'<a href="https://github.com/OthmanAdi/{repo}" title="{label}{count}"><picture>'
            +''.join(srcs)+f'<img src="{fallback}" width="{DISPLAY_WIDTH}" alt="{label}{count}"></picture></a>')


def update_footer(gallery, artists, check):
    readme=ROOT.parent.parent/'Readme.md'
    text=readme.read_text(encoding='utf-8')
    before,marker,tail=text.partition('## More repositories\n')
    end='<!-- end repository sketches -->'
    if not marker or end not in tail:
        raise ValueError('Missing repository gallery boundary')
    suffix=tail.split(end,1)[1]
    recorded=date.fromisoformat(gallery['date'])
    stamp=f'{recorded.day} {recorded:%B %Y}'
    lines=['', f'<sub>GitHub stars on {stamp}. Select a sketch to open the repository.</sub>', '']
    for group,summary in [('featured',''),('more','More of my projects'),('hidden_gems','Hidden gems')]:
        if summary:
            lines.extend(['<details>',f'<summary><strong>{summary} ({len(gallery[group])})</strong></summary>',''])
        lines.append('<p align="center">')
        lines.extend(link(artists[repo][0],stars) for repo,stars in gallery[group].items())
        lines.extend(['</p>',''])
        if summary:
            lines.extend(['</details>',''])
    write_output(readme,before+marker+'\n'.join(lines)+'\n'+end+suffix,check)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true',help='Check the generated files without writing')
    check=parser.parse_args().check
    gallery=json.loads((ROOT/'gallery.json').read_text(encoding='utf-8'))
    repos=[(repo,n) for group in ('featured','more','hidden_gems') for repo,n in gallery[group].items()]
    artists={}
    for items,artist in [(SKETCHES,draw)]+[(m.SKETCHES,m.draw) for m in (
            tools_art,studio_art,projects_art,creative_art,workshop_art)]:
        for item in items:
            if item[0] in artists:
                raise ValueError(f'Duplicate drawing for {item[0]}')
            artists[item[0]]=(item,artist)
    if len(repos)!=len(artists) or set(dict(repos))!=set(artists):
        raise ValueError(f'Mismatched catalog and drawings: {set(dict(repos)) ^ set(artists)}')
    manifest=[]
    for theme in THEMES:
        for i,(repo,stars) in enumerate(repos):
            manifest.extend(create(*artists[repo],theme,i,stars,check))
    filenames={m['filename'] for m in manifest}
    if len(filenames)!=len(manifest):
        raise ValueError('Two drawings have the same filename')
    # Keep retired artwork available at its existing URLs, outside the gallery.
    retired = {
        f'tile-{item[0].lower()}{suffix}-{theme}.svg'
        for module in (collections_art, labs_art) for item in module.SKETCHES
        for suffix in ('', '-static') for theme in THEMES
    }
    if filenames!={p.name for p in ROOT.glob('tile-*.svg') if p.name not in retired}:
        raise ValueError('Unexpected SVG inventory. Review unreferenced drawings before proceeding.')
    info=dict(displayWidth=DISPLAY_WIDTH,displayHeight=round(DISPLAY_WIDTH*H/W,2),
              recorded=gallery['date'],files=manifest)
    write_output('manifest.json',json.dumps(info,indent=2)+'\n',check)
    update_footer(gallery,artists,check)
    print(f'{"Verified" if check else "Generated"} {len(manifest)} SVGs for {len(repos)} repositories.')


if __name__=='__main__':
    main()
