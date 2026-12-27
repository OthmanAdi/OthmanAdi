"""Original pencil mechanisms for the profile's fork collection."""

import math


SKETCHES = [
    ('kickbacks.ai', 'Kickbacks.ai', ['Kickbacks', '.ai'],
     ['Run sponsored', 'status lines'], 'coin-hourglass',
     {'moving': 'rotate(180deg)', 'accent': 'translateY(58px)'}),
    ('latent', 'Latent', ['Latent'],
     ['Learn to code', 'with agents'], 'flying-cap',
     {'moving': 'translateY(-42px) rotate(5deg)', 'accent': 'rotate(-29deg)'}),
    ('openmind', 'OpenMind', ['OpenMind'],
     ['Keep AI memory', 'on your device'], 'disk-platter',
     {'moving': 'rotate(146deg)', 'accent': 'rotate(-26deg)'}),
    ('openui', 'OpenUI', ['OpenUI'],
     ['Generate UIs', 'from prompts'], 'layout-blocks',
     {'moving': 'translate(-58px, 42px)', 'accent': 'translate(-43px, 23px)'}),
    ('rea', 'REA', ['REA'],
     ['Study how', 'apps work'], 'inspection-lens',
     {'moving': 'translate(-65px, 17px)', 'accent': 'translateX(42px)'}),
    ('simple-turtle-tutorial-for-python', 'Python Turtle', ['Python', 'Turtle'],
     ['Draw in Python', 'with a turtle'], 'turtle-trail',
     {'moving': 'translateX(54px)', 'accent': 'rotate(-30deg)', 'echo': 'rotate(28deg)'}),
    ('skillss', 'Skillss', ['Skillss'],
     ['Plan and review', 'agent work'], 'skill-toolbox',
     {'moving': 'translateY(-46px) rotate(-6deg)', 'accent': 'translateY(-29px) rotate(12deg)'}),
    ('T3MP3ST', 'T3MP3ST', ['T3MP3ST'],
     ['Multi-agent', 'testing'], 'storm-cloud',
     {'moving': 'translate(-14px, 37px)', 'accent': 'translateX(28px)',
      'echo': 'translate(-10px, 25px)'}),
    ('uisfx', 'UI SFX', ['UI SFX'],
     ['Add sounds to', 'UI controls'], 'sound-horn',
     {'moving': 'translateX(36px)', 'accent': 'translateX(19px)',
      'echo': 'rotate(-10deg)'}),
]


def _arc(cx, cy, rx, ry, start, end, steps=10):
    """Sample a few points for the pencil's slightly uneven closed outlines."""
    for i in range(steps + 1):
        a = math.radians(start + (end - start) * i / steps)
        yield (cx + rx * math.cos(a), cy + ry * math.sin(a))


def _hourglass(p):
    c = p.c
    p.line(83, 232, 382, 232, c['soft'], 3)
    p.move((177, 143))
    p.rect(117, 55, 120, 176, fill=c['wash'], fill_opacity='.18')
    for x in (118, 236):
        p.line(x, 58, x, 226, c['moss'], 8)
    p.poly([(128, 62), (134, 97), (145, 117), (169, 141),
            (144, 169), (133, 188), (129, 223), (225, 223),
            (219, 188), (210, 169), (185, 141), (209, 117),
            (221, 97), (226, 62)], fill=c['stock'], fill_opacity='.9')
    p.poly([(142, 91), (210, 91), (202, 110), (177, 136), (152, 109)],
           fill=c['orange'], color=c['orange'], fill_opacity='.76')
    p.line(176, 138, 177, 180, c['orange'], 4)
    p.poly([(137, 217), (177, 191), (216, 217)],
           fill=c['orange'], color=c['orange'], hatch=True, fill_opacity='.67')
    for y in (54, 220):
        p.rect(107, y, 140, 12, fill=c['moss'], fill_opacity='.84', hatch=True)
    p.endmove()

    # The loose coin descends until it meets the two coins on the bench.
    for y in (203, 218):
        p.rect(303, y, 67, 13, fill=c['orange'], hatch=True)
    p.move((335, 105), 'accent')
    p.circle(335, 105, 39, fill=c['orange'], width=5)
    p.circle(335, 105, 30, color=c['orange'], width=3)
    glyph = [(347, 90), (323, 91), (323, 103), (346, 107), (346, 119), (322, 120)]
    for a, b in zip(glyph, glyph[1:]):
        p.line(*a, *b, c['ink'], 4)
    p.line(335, 83, 335, 128, c['ink'], 4)
    p.endmove()


def _cap(p):
    c = p.c
    # The notebook remains on the desk as the mortarboard leaves the pages.
    p.poly([(81, 151), (190, 156), (217, 171), (244, 154), (351, 148),
            (354, 221), (240, 230), (215, 241), (190, 231), (79, 227)],
           fill=c['moss'], hatch=True, fill_opacity='.66')
    for sign in (-1, 1):
        def x(d):
            return 216 + sign * d

        p.poly([(216, 173), (x(31), 147), (x(111), 138), (x(122), 209),
                (x(28), 220), (216, 233)], fill=c['stock'], fill_opacity='1')
        for d in (0, 17, 34):
            p.line(x(26), 176 + d, x(91 if d < 30 else 67), 165 + d, c['soft'], 3)
    p.move((214, 116))
    p.poly([(155, 110), (158, 139), (180, 145), (221, 165), (258, 143),
            (277, 139), (278, 107)], fill=c['moss'], hatch=True, fill_opacity='.95')
    p.poly([(109, 109), (218, 73), (320, 107), (215, 142)],
           fill=c['wash'], fill_opacity='1', width=5)
    p.line(218, 107, 293, 119, c['orange'], 4)
    p.circle(218, 107, 6, color=c['orange'], fill=c['orange'], width=3)
    p.move((293, 119), 'accent')
    p.line(293, 119, 293, 154, c['orange'], 5)
    p.poly([(293, 151), (304, 178), (285, 178)], fill=c['orange'], fill_opacity='.88')
    p.endmove()
    p.endmove()


def _platter(p):
    c = p.c
    p.poly([(116, 49), (313, 49), (329, 66), (329, 232), (311, 246),
            (113, 246), (99, 231), (99, 67)], fill=c['moss'], hatch=True)
    p.rect(108, 57, 211, 176, fill=c['stock'], fill_opacity='.98')
    for x in (119, 305):
        for y in (68, 221):
            p.line(x - 3, y, x + 3, y, c['ink'], 5)
    p.circle(192, 144, 73, fill=c['wash'], width=5)
    p.circle(192, 144, 59, color=c['soft'], width=2)
    p.move((192, 144))
    for angle in (-68, 112):
        p.poly([*_arc(192, 144, 65, 65, angle, angle + 31, 5),
                *_arc(192, 144, 21, 21, angle + 31, angle, 4)],
               fill=c['orange'], fill_opacity='.52', color=c['orange'], width=2)
    p.line(157, 110, 150, 103, c['green'], 5)
    p.endmove()
    p.circle(192, 144, 16, fill=c['moss'])
    p.circle(192, 144, 5, color=c['ink'], width=3)
    p.move((284, 196), 'accent')
    p.poly([(274, 201), (213, 122), (225, 119), (296, 184), (296, 202)],
           fill=c['moss'], fill_opacity='1', width=5)
    p.line(240, 143, 274, 179, c['stock'], 3)
    p.poly([(214, 125), (210, 111), (226, 116)], fill=c['orange'], fill_opacity='1')
    p.endmove()
    p.circle(284, 196, 16, fill=c['orange'])
    p.circle(284, 196, 5, color=c['ink'], width=3)


def _layout(p):
    c = p.c
    # A little window with a loose chart block which docks in its upper row.
    p.rect(79, 58, 210, 176, fill=c['moss'], hatch=True)
    p.rect(87, 66, 194, 160, fill=c['stock'], fill_opacity='1')
    p.line(88, 91, 281, 91)
    for x in (102, 117, 132):
        p.line(x, 78, x + 2, 78, c['moss'], 6)
    p.rect(102, 106, 57, 103, fill=c['wash'], hatch=True)
    p.rows(111, 123, 37, 4, 17)
    p.rect(172, 173, 92, 36, fill=c['moss'])
    p.line(184, 191, 226, 191, c['pencil'], 4)
    p.move((279, 89))
    p.rect(230, 64, 92, 54, fill=c['orange'], fill_opacity='.95', width=5)
    for x, h in ((249, 15), (270, 31), (291, 23)):
        p.line(x, 107, x, 107 - h, c['stock'], 9)
    p.endmove()
    p.move((331, 132), 'accent')
    p.poly([(318, 113), (328, 175), (342, 159), (356, 182), (368, 175),
            (354, 152), (377, 149)], fill=c['paper'], fill_opacity='1', width=5)
    p.endmove()


def _lens(p):
    c = p.c
    # Pull apart three layers, then follow their traces with a loupe.
    for y, shade in ((185, 'moss'), (148, 'wash'), (111, 'stock')):
        p.poly([(75, y), (183, y - 53), (295, y - 2), (185, y + 51)],
               fill=c[shade], hatch=shade != 'stock', fill_opacity='.97')
    p.line(113, 113, 154, 91, c['moss'], 5)
    p.line(155, 91, 190, 106, c['moss'], 5)
    p.line(190, 106, 220, 91, c['moss'], 5)
    p.line(154, 129, 172, 120, c['soft'], 4)
    p.move((148, 95), 'accent')
    p.circle(151, 94, 10, color=c['orange'], fill=c['orange'], width=4)
    p.endmove()
    p.move((262, 108))
    p.poly([(298, 152), (310, 142), (370, 203), (354, 221), (289, 162)],
           fill=c['orange'], hatch=True, fill_opacity='.84', width=5)
    p.circle(262, 108, 62, color=c['ink'], fill=c['wash'], width=7)
    p.circle(262, 108, 51, color=c['pencil'], width=3)
    p.line(231, 95, 243, 81, c['stock'], 6)
    p.endmove()


def _turtle(p):
    c = p.c
    # A geometric spiral is left behind the travelling turtle.
    trail = [(110, 103), (110, 78), (72, 78), (72, 125), (133, 125),
             (133, 48), (49, 48), (49, 168), (172, 168)]
    for a, b in zip(trail, trail[1:]):
        p.line(*a, *b, c['orange'], 4)
    p.move((216, 146))
    for x, role in ((174, 'accent'), (256, 'echo')):
        p.move((x, 183), role)
        p.poly([(x - 14, 177), (x + 12, 176), (x + 18, 220),
                (x + 11, 229), (x - 20, 229), (x - 12, 212)],
               fill=c['moss'], hatch=True, fill_opacity='.9')
        p.endmove()
    p.poly([(131, 167), (108, 157), (133, 185), (296, 189), (317, 154),
            (308, 141), (274, 157)], fill=c['wash'], fill_opacity='1')
    p.poly([*_arc(215, 168, 88, 85, 180, 360, 20), (293, 188), (147, 188)],
           fill=c['wash'], fill_opacity='1', hatch=True, width=5)
    p.poly([(171, 123), (203, 104), (242, 121), (238, 151), (191, 158)],
           fill=c['moss'], fill_opacity='.8')
    for x1, y1, x2, y2 in ((171, 123, 143, 121), (203, 104, 204, 84),
                           (242, 121, 278, 110), (191, 158, 174, 180),
                           (238, 151, 254, 179)):
        p.line(x1, y1, x2, y2, c['pencil'], 4)
    p.line(134, 171, 300, 169, c['green'], 5)
    p.poly([*_arc(318, 135, 32, 29, 143, 445, 18), (297, 171)],
           fill=c['wash'], fill_opacity='1', width=5)
    p.line(325, 128, 326, 128, c['ink'], 7)
    p.line(333, 147, 346, 144, c['pencil'], 3)
    p.endmove()


def _tools(p):
    c = p.c
    p.poly([(100, 146), (128, 123), (310, 123), (334, 146),
            (306, 163), (121, 163)], fill=c['moss'], hatch=True)
    p.move((157, 172))
    p.poly([(135, 212), (139, 128), (121, 113), (120, 93),
            (135, 81), (139, 108), (157, 106), (162, 79), (177, 93),
            (175, 114), (162, 129), (168, 212)], fill=c['wash'], fill_opacity='1', width=5)
    p.line(151, 148, 151, 163, c['soft'], 4)
    p.endmove()
    p.move((274, 164), 'accent')
    p.poly([(247, 185), (285, 81), (303, 74), (319, 82), (311, 110),
            (298, 116), (267, 191)], fill=c['orange'], hatch=True, fill_opacity='.9')
    p.line(287, 107, 304, 114, c['pencil'], 4)
    p.line(300, 88, 292, 100, c['stock'], 4)
    p.endmove()
    p.poly([(100, 146), (334, 146), (324, 230), (109, 230)],
           fill=c['moss'], fill_opacity='1', hatch=True, width=5)
    p.rect(98, 144, 238, 18, fill=c['wash'], fill_opacity='.95')
    p.rect(184, 152, 66, 46, fill=c['stock'], fill_opacity='1', width=4)
    p.line(198, 174, 212, 185, c['green'], 6)
    p.line(212, 185, 234, 162, c['green'], 6)


def _storm(p):
    c = p.c
    p.move((222, 113), 'accent')
    p.poly([*_arc(139, 115, 59, 43, 90, 275),
            *_arc(203, 91, 65, 49, 199, 346),
            *_arc(274, 113, 55, 45, 256, 450), (139, 158)],
           fill=c['moss'], hatch=True, fill_opacity='.55', width=5)
    p.line(132, 87, 117, 95, c['stock'], 5)
    p.line(118, 93, 110, 107, c['stock'], 5)
    p.endmove()
    p.move((195, 159))
    p.poly([(200, 104), (251, 103), (224, 149), (252, 149),
            (186, 218), (205, 168), (175, 168)], color=c['pencil'],
           fill=c['orange'], fill_opacity='1', width=5)
    p.endmove()
    p.move((205, 188), 'echo')
    for x, y in ((110, 179), (151, 185), (275, 187), (309, 179)):
        p.line(x, y, x - 14, y + 31, c['green'], 6)
    p.endmove()


def _sound(p):
    c = p.c
    # Separate wavefronts open out from the horn.
    p.move((165, 149), 'echo')
    p.poly([(90, 108), (146, 108), (222, 57), (222, 228), (147, 181),
            (91, 181)], fill=c['wash'], hatch=True, fill_opacity='.89', width=5)
    p.rect(78, 111, 65, 69, fill=c['moss'], fill_opacity='1')
    for x in (93, 106, 119):
        p.line(x, 124, x, 164, c['stock'], 4)
    p.rect(214, 55, 14, 174, fill=c['orange'], fill_opacity='1')
    p.endmove()
    for radius, role, shade in ((62, 'accent', 'green'), (101, 'moving', 'orange')):
        p.move((214, 142), role)
        p.poly([*_arc(219, 142, radius + 8, radius + 8, -54, 54, 12),
                *_arc(219, 142, radius - 4, radius - 4, 54, -54, 12)],
               fill=c[shade], fill_opacity='.92', color=c[shade], width=3)
        p.endmove()


_DRAWINGS = {
    'coin-hourglass': _hourglass,
    'flying-cap': _cap,
    'disk-platter': _platter,
    'layout-blocks': _layout,
    'inspection-lens': _lens,
    'turtle-trail': _turtle,
    'skill-toolbox': _tools,
    'storm-cloud': _storm,
    'sound-horn': _sound,
}


def draw(p, kind):
    _DRAWINGS[kind](p)
