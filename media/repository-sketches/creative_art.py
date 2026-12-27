"""Moving pencil studies of photography, play, listening and learning."""

SKETCHES = [
    ('yearcut', 'Yearcut', ['Yearcut'],
     ['Turn photos into', 'a year recap'], 'contact-sheet',
     {'moving': 'translate(78px, -67px) rotate(12deg) scale(1.48)',
      'accent': 'translate(-43px, 22px) rotate(-13deg)'}),
    ('windowlight', 'Windowlight', ['Windowlight'],
     ['Steer light with', 'a window'], 'harbour-light',
     {'moving': 'rotate(-26deg)', 'accent': 'scale(1.65)', 'echo': 'translateX(32px)'}),
    ('md-audio', 'md-audio', ['md-audio'],
     ['Hear Markdown', 'read aloud'], 'spoken-page',
     {'moving': 'translateY(58px)', 'accent': 'translateX(13px) scale(1.25)',
      'echo': 'translateX(27px) scale(1.26)'}),
    ('zero-to', 'zero-to', ['zero-to'],
     ['Map a learning', 'path in 3D'], 'trekking-map',
     {'moving': 'translate(73px, -38px)', 'accent': 'skewY(19deg) scaleX(.68)'}),
    ('paris-or-rome', 'Paris or Rome?', ['Paris', 'or Rome?'],
     ['Solve a puzzle', 'with a table'], 'city-table',
     {'moving': 'translateX(86px)', 'accent': 'rotate(175deg)'}),
]


def _snapshot(p, x, y, image):
    """Draw a small print, with a different horizon in each frame."""
    c = p.c
    p.rect(x, y, 72, 50, fill=c['stock'], fill_opacity='1', width=3)
    p.rect(x+5, y+5, 62, 34, fill=c['wash'], width=2)
    if image == 'sea':
        p.circle(x+20, y+16, 7, fill=c['orange'], color=c['orange'], width=3)
        p.line(x+6, y+24, x+66, y+24, c['pencil'], 3)
        p.line(x+14, y+32, x+36, y+32, c['soft'], 3)
        p.line(x+43, y+30, x+57, y+30, c['soft'], 2)
    elif image == 'city':
        p.poly([(x+7, y+38), (x+7, y+22), (x+22, y+22), (x+22, y+11),
                (x+36, y+11), (x+36, y+29), (x+46, y+29), (x+46, y+18),
                (x+62, y+18), (x+62, y+38)], fill=c['moss'], width=3)
    else:
        p.poly([(x+6, y+38), (x+23, y+13), (x+37, y+28), (x+48, y+20),
                (x+66, y+38)], fill=c['moss'], fill_opacity='.78', width=3)
        p.circle(x+53, y+12, 4, fill=c['orange'], color=c['orange'], width=2)


def draw(p, kind):
    c = p.c
    if kind == 'contact-sheet':
        # The final two prints fan out and shrink back into the six windows.
        p.poly([(107, 46), (281, 37), (301, 227), (122, 247)],
               fill=c['moss'], hatch=True)
        p.rect(113, 48, 181, 194, fill=c['stock'], fill_opacity='1')
        for x, y, scene in [(126, 62, 'hill'), (208, 62, 'sea'),
                            (126, 120, 'city'), (208, 120, 'hill')]:
            _snapshot(p, x, y, scene)
        for x in (126, 208):
            p.rect(x, 178, 72, 50, fill=c['wash'], hatch=True, width=2)
        p.move((162, 203), 'accent')
        _snapshot(p, 126, 178, 'sea')
        p.endmove()
        p.move((244, 203))
        _snapshot(p, 208, 178, 'hill')
        p.endmove()

    elif kind == 'harbour-light':
        # The lamp in the small window sweeps across the bay to the tower.
        p.rect(47, 105, 91, 103, fill=c['stock'], fill_opacity='1')
        p.rect(47, 105, 91, 18, fill=c['wash'])
        for x in (58, 71, 84):
            p.line(x, 113, x+3, 113, c['pencil'], 4)
        p.line(74, 194, 110, 194, c['ink'], 5)
        p.line(92, 176, 92, 194, c['ink'], 5)
        p.poly([(256, 224), (271, 110), (314, 110), (331, 224)],
               fill=c['stock'], fill_opacity='.85')
        for y, a, b in [(124, 269, 316), (174, 263, 323)]:
            p.poly([(a, y), (b, y), (b+3, y+23), (a-3, y+23)],
                   fill=c['orange'], hatch=True, fill_opacity='.8')
        p.rect(279, 199, 21, 25, fill=c['moss'])
        p.rect(260, 100, 65, 12, fill=c['moss'], hatch=True)
        p.rect(271, 65, 43, 35, fill=c['wash'])
        p.poly([(258, 65), (292, 41), (326, 65)],
               fill=c['orange'], fill_opacity='.85')
        p.line(292, 41, 292, 29, c['pencil'], 4)
        p.move((92, 161))
        p.poly([(100, 154), (284, 140), (290, 193), (100, 168)],
               fill=c['orange'], color=c['orange'], width=3, fill_opacity='.34')
        p.line(106, 161, 279, 165, c['orange'], 5)
        p.endmove()
        p.circle(92, 161, 16, fill=c['orange'], color=c['ink'])
        p.move((292, 83), 'accent')
        p.circle(292, 83, 9, fill=c['orange'], color=c['orange'], width=3)
        p.endmove()
        p.line(234, 224, 355, 224, c['ink'], 6)
        p.move((183, 237), 'echo')
        for x in (61, 143, 225, 307):
            p.line(x, 245, x+21, 237, c['green'], 4)
            p.line(x+21, 237, x+44, 245, c['green'], 4)
        p.endmove()

    elif kind == 'spoken-page':
        p.poly([(100, 52), (221, 52), (253, 85), (253, 243), (100, 243)],
               fill=c['moss'], hatch=True)
        p.poly([(89, 61), (112, 42), (208, 42), (241, 76), (241, 232), (89, 232)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(208, 42), (208, 76), (241, 76)], fill=c['wash'])
        for x in (123, 141):
            p.line(x, 63, x-10, 102, c['green'], 6)
        for y in (75, 90):
            p.line(106, y, 150, y, c['green'], 5)
        p.line(162, 84, 193, 84, c['soft'], 5)
        p.move((111, 121))
        p.rect(104, 112, 107, 18, fill=c['orange'], color=c['orange'],
               fill_opacity='.6', width=2)
        p.endmove()
        for y, w in [(121, 86), (150, 68), (179, 87), (208, 54)]:
            p.line(113, y, 113+w, y, c['pencil'], 4)
        p.poly([(206, 126), (234, 126), (274, 91), (274, 211),
                (234, 175), (206, 175)], fill=c['moss'], hatch=True, fill_opacity='1')
        p.line(234, 126, 234, 175, c['pencil'], 4)
        for role, radius in [('accent', 36), ('echo', 71)]:
            p.move((287, 151), role)
            arc = [(287+radius*dx, 151+radius*dy) for dx, dy in
                   [(.48, -.82), (.78, -.55), (.93, -.28), (.97, 0),
                    (.91, .30), (.77, .59), (.48, .85)]]
            for a, b in zip(arc, arc[1:]):
                p.line(*a, *b, c['orange'] if role == 'accent' else c['green'], 7)
            p.endmove()

    elif kind == 'trekking-map':
        # Folding panels carry the route from the trailhead to the summit.
        p.poly([(64, 106), (144, 82), (154, 223), (69, 248)],
               fill=c['wash'], hatch=True)
        p.poly([(144, 82), (235, 110), (246, 245), (154, 223)],
               fill=c['stock'], fill_opacity='.96')
        p.poly([(235, 110), (337, 75), (355, 212), (246, 245)],
               fill=c['wash'], hatch=True)
        p.poly([(255, 195), (282, 136), (300, 160), (316, 134), (337, 171)],
               fill=c['moss'], width=3)
        trail = [(98, 218), (129, 188), (163, 201), (192, 180), (154, 166),
                 (165, 147), (219, 151), (265, 142), (290, 108)]
        for a, b in zip(trail, trail[1:]):
            p.line(*a, *b, c['green'], 6)
        for x, y in (trail[0], trail[3], trail[-2]):
            p.circle(x, y, 7, fill=c['stock'], width=3)
        p.line(290, 108, 290, 35, c['ink'], 5)
        p.move((290, 38), 'accent')
        p.poly([(291, 38), (347, 39), (331, 56), (347, 72), (291, 72)],
               fill=c['orange'], fill_opacity='.94')
        p.endmove()
        p.move((192, 180))
        p.poly([(192, 180), (168, 138), (166, 124), (171, 109), (182, 101),
                (196, 99), (211, 105), (218, 119), (216, 139)],
               fill=c['orange'], color=c['ink'], fill_opacity='1')
        p.circle(192, 125, 10, fill=c['stock'], width=4)
        p.endmove()

    elif kind == 'city-table':
        # A comparison table with two skyline headers and a ticking stopwatch.
        p.rect(84, 70, 190, 166, fill=c['moss'], hatch=True)
        p.rect(76, 62, 190, 166, fill=c['stock'], fill_opacity='1')
        p.line(171, 67, 171, 223, c['soft'], 3)
        for y in (136, 166, 196):
            p.line(81, y, 260, y, c['soft'], 3)
        p.line(123, 72, 123, 89, c['ink'], 4)
        for sign in (-1, 1):
            p.line(123, 85, 123+sign*10, 107, c['pencil'], 5)
            p.line(123+sign*10, 107, 123+sign*23, 124, c['pencil'], 5)
        p.line(106, 115, 140, 115, c['pencil'], 4)
        p.line(112, 104, 134, 104, c['pencil'], 4)
        p.poly([(184, 93), (241, 78), (241, 123), (184, 123)],
               fill=c['wash'], width=3)
        for x in (193, 207, 221, 235):
            p.line(x, 108, x, 121, c['pencil'], 5)
        p.line(186, 102, 239, 93, c['pencil'], 3)
        p.move((122, 181))
        p.rect(87, 169, 71, 24, fill=c['orange'], color=c['orange'],
               fill_opacity='.65', width=3)
        p.endmove()
        for x in (105, 192):
            for y, w in ((151, 24), (181, 36), (210, 29)):
                p.line(x, y, x+w, y, c['ink'], 4)
        p.line(312, 64, 312, 86, c['ink'], 8)
        p.rect(297, 49, 30, 16, fill=c['orange'], hatch=True)
        p.line(347, 90, 359, 76, c['pencil'], 9)
        p.circle(312, 142, 60, fill=c['wash'], color=c['ink'], width=5)
        p.circle(312, 142, 49, fill=c['stock'], width=3)
        for x, y, dx, dy in [(312, 98, 0, 7), (356, 142, -7, 0),
                             (312, 186, 0, -7), (268, 142, 7, 0)]:
            p.line(x, y, x+dx, y+dy, c['pencil'], 3)
        p.move((312, 142), 'accent')
        p.line(312, 142, 342, 122, c['orange'], 7)
        p.endmove()
        p.circle(312, 142, 6, fill=c['ink'], width=3)
