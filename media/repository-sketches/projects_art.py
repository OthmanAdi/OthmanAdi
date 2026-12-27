"""Additional project illustrations drawn with the footer's two-pass pencil."""

SKETCHES = [
    ('12-days-of-claude-widgets', '12 Days of Claude Widgets',
     ['12 Days of', 'Claude', 'Widgets'], ['Try home screen', 'prompts'],
     'widget-phone', {'moving': 'translate(46px, -20px)', 'accent': 'translate(-38px, 16px)'}),
    ('ai-model-directory-router-rs', 'AI Model Router for Rust',
     ['AI Model', 'Router'], ['Route requests', 'across models'],
     'rail-switch', {'moving': 'rotate(59deg)', 'accent': 'translate(26px, -18px)'}),
    ('casebound', 'casebound',
     ['casebound'], ['Turn pages in', 'a 3D book'],
     'turning-leaf', {'moving': 'scaleX(-0.88)', 'accent': 'translate(0px, -26px)'}),
    ('contractor-first-execution', 'Contractor First Execution',
     ['Contractor', 'First'], ['Set proof rules', 'for agents'],
     'proof-stamp', {'moving': 'translate(0px, 49px)', 'accent': 'translate(-42px, 0px)'}),
    ('gandalf', 'gandalf',
     ['gandalf'], ['Review changes', 'and roll back'],
     'review-lens', {'moving': 'translate(-77px, 34px)', 'accent': 'rotate(-26deg)'}),
    ('gmira', 'gmira',
     ['gmira'], ['Design and test', 'web interfaces'],
     'swatch-fan', {'moving': 'rotate(32deg)', 'accent': 'rotate(-28deg)'}),
    ('hf-exit', 'hf-exit',
     ['hf-exit'], ['Back up Hugging', 'Face projects'],
     'archive-box', {'moving': 'translate(0px, -43px)', 'accent': 'translate(0px, -37px)'}),
    ('langgraph-checkpoint-neo4j-js', 'LangGraph Checkpoints for Neo4j',
     ['LangGraph', 'Neo4j'], ['Save agent state', 'in a graph'],
     'graph-flag', {'moving': 'translate(0px, -42px)', 'accent': 'translate(39px, -29px)'}),
    ('Laravel-Task-Management-System', 'Laravel Task Management',
     ['Laravel', 'Tasks'], ['Track projects', 'and tasks'],
     'project-rail', {'moving': 'translate(78px, 0px)', 'accent': 'translate(0px, 32px)'}),
    ('motion-day-3-cursor-and-tabs', 'Motion Day 3',
     ['Motion', 'Day 3'], ['Animate cursors', 'and tabs'],
     'motion-tab', {'moving': 'translate(75px, -33px)', 'accent': 'translate(76px, 0px)'}),
    ('schema-architect', 'Schema Architect',
     ['Schema', 'Architect'], ['Design database', 'schemas'],
     'database-compass', {'moving': 'rotate(-18deg)', 'accent': 'translate(0px, 24px)'}),
    ('swarm', 'swarm',
     ['swarm'], ['Have agents', 'prove a fix'],
     'hive-flight', {'moving': 'translate(48px, -23px) rotate(13deg)',
                     'accent': 'translate(-38px, 25px) rotate(-17deg)',
                     'echo': 'translate(41px, 12px) rotate(12deg)'}),
    ('TodoListLaravel', 'Todo List Laravel',
     ['Todo List', 'Laravel'], ['Check off', 'daily tasks'],
     'ticked-roll', {'moving': 'translate(0px, 41px)', 'accent': 'translate(32px, 41px)'}),
]


def _tick(p, x, y, color, size=1):
    p.line(x, y, x + 11*size, y + 11*size, color, 6)
    p.line(x + 11*size, y + 11*size, x + 34*size, y - 15*size, color, 6)


def _bee(p, x, y, face):
    c = p.c
    def shape(points, fill):
        p.poly([(x + face*dx, y + dy) for dx, dy in points],
               fill=c[fill], fill_opacity='.92', width=3)
    shape([(-9, -8), (-26, -21), (-24, -31), (-15, -33),
           (-6, -29), (1, -8)], 'wash')
    shape([(-4, -10), (6, -29), (17, -34), (24, -28),
           (22, -19), (9, -9)], 'stock')
    shape([(-34, 3), (-23, -3), (-20, 7)], 'ink')
    shape([(-27, 1), (-18, -12), (-3, -15), (10, -12),
           (17, -1), (12, 12), (-7, 16), (-21, 12)], 'orange')
    for dx in (-15, -2):
        p.line(x + dx*face, y - 10, x + (dx+3)*face, y + 12, c['ink'], 6)
    p.line(x + 20*face, y - 8, x + 28*face, y - 22, c['ink'], 3)
    p.circle(x + 18*face, y - 1, 10, fill=c['ink'], color=c['ink'], width=5)


def draw(p, kind):
    c = p.c
    if kind == 'widget-phone':
        # The clock and prompt widgets pop out on opposite sides of the phone.
        p.poly([(149, 40), (269, 37), (281, 50), (285, 226),
                (272, 241), (150, 244), (138, 231), (135, 54)],
               fill=c['moss'], hatch=True, width=5)
        p.poly([(148, 57), (268, 53), (272, 216), (151, 221)],
               fill=c['stock'], fill_opacity='.98')
        p.line(193, 48, 225, 47, c['ink'], 5)
        p.line(195, 232, 227, 231, c['ink'], 4)
        for x, y in [(162, 76), (197, 76), (212, 177), (245, 177)]:
            p.rect(x, y, 18, 19, fill=c['wash'], width=3)
        p.move((280, 104))
        p.poly([(225, 76), (322, 73), (324, 127), (283, 129),
                (261, 146), (262, 129), (227, 131)],
               fill=c['stock'], fill_opacity='1', color=c['orange'], width=5)
        p.line(242, 95, 308, 93, c['ink'], 4)
        p.line(242, 112, 290, 111, c['orange'], 4)
        p.endmove()
        p.move((151, 164), 'accent')
        p.rect(109, 119, 90, 85, fill=c['wash'], fill_opacity='1')
        p.circle(154, 161, 30, fill=c['stock'])
        p.line(154, 161, 152, 140, c['ink'], 5)
        p.line(154, 161, 172, 168, c['orange'], 6)
        p.endmove()
    elif kind == 'rail-switch':
        # A railway switch chooses which model receives a request.
        for side in (-1, 1):
            for i in range(5):
                x, y = 216 + side*(21+20*i), 147 - 18*i
                p.line(x-25, y-24*side, x+25, y+24*side, c['soft'], 5)
            for rail in (-1, 1):
                p.line(216 + rail*19, 170, 216 + 121*side + rail*19, 58, c['ink'], 5)
        for y in (184, 209, 234):
            p.line(181, y, 251, y, c['soft'], 5)
        for x in (197, 235):
            p.line(x, 170, x, 239, c['ink'], 5)
        p.move((216, 207))
        p.poly([(207, 211), (150, 102), (161, 95), (226, 201)],
               fill=c['moss'], hatch=True, fill_opacity='1')
        p.circle(154, 94, 20, fill=c['orange'], color=c['orange'], width=8)
        p.line(149, 88, 156, 85, c['stock'], 4)
        p.endmove()
        p.circle(216, 207, 13, fill=c['ink'], width=6)
        p.move((305, 83), 'accent')
        p.poly([(278, 87), (299, 68), (290, 58), (328, 57), (325, 94),
                (314, 83), (293, 102)], fill=c['wash'], fill_opacity='1', width=4)
        p.endmove()
    elif kind == 'turning-leaf':
        # The raised leaf folds across the spine and uncovers the right page.
        p.poly([(76, 80), (193, 85), (216, 98), (240, 85), (352, 73),
                (358, 210), (241, 223), (223, 233), (207, 233), (189, 221),
                (71, 214)], fill=c['moss'], hatch=True, fill_opacity='.78')
        p.move((288, 187), 'accent')
        p.poly([(276, 178), (301, 176), (306, 244), (292, 234), (281, 248)],
               fill=c['orange'], fill_opacity='1')
        p.endmove()
        for side in (-1, 1):
            def mirrored(x, y):
                return (216 + side*x, y)
            p.poly([mirrored(x, y) for x, y in
                    [(0, 94), (30, 75), (122, 64), (125, 196), (26, 205), (0, 218)]],
                   fill=c['stock'], fill_opacity='1')
            for n in range(5):
                p.line(*mirrored(18, 111+18*n), *mirrored(106-11*(n%2), 98+18*n),
                       c['soft'], 3)
        p.move((216, 95))
        p.poly([(216, 94), (233, 72), (290, 39), (298, 168), (240, 198), (216, 218)],
               fill=c['wash'], fill_opacity='1', width=4)
        for i in range(5):
            p.line(235, 102+i*18, 277, 79+i*18, c['moss'], 3)
        p.endmove()
        p.line(216, 94, 216, 220, c['ink'], 5)
    elif kind == 'proof-stamp':
        # Approval stamp descends over a contract on the desk.
        p.poly([(95, 100), (235, 96), (325, 231), (151, 242)],
               fill=c['wash'], hatch=True)
        p.poly([(100, 88), (235, 86), (313, 219), (148, 230)],
               fill=c['stock'], fill_opacity='.98')
        for i in range(4):
            p.line(128+i*8, 113+i*18, 192+i*9, 111+i*18, c['soft'], 4)
        p.line(157, 202, 205, 200, c['pencil'], 3)
        p.circle(246, 187, 23, color=c['green'], width=4)
        _tick(p, 231, 189, c['green'], .82)
        p.move((247, 147))
        p.poly([(223, 124), (235, 93), (220, 73), (220, 52), (235, 39), (266, 39),
                (281, 55), (280, 74), (264, 94), (273, 122)],
               fill=c['moss'], hatch=True, fill_opacity='.95')
        p.line(237, 93, 262, 92, c['ink'], 5)
        p.rect(195, 118, 110, 26, fill=c['orange'], fill_opacity='.94')
        p.rect(201, 145, 98, 8, fill=c['ink'], fill_opacity='1', width=3)
        p.endmove()
        p.move((329, 188), 'accent')
        for i in range(3):
            p.line(325+i*3, 186+12*i, 341+i*7, 176+17*i, c['orange'], 5)
        p.endmove()
    elif kind == 'review-lens':
        # A magnifier passes over the green addition and the deleted line.
        p.paper(110, 60, 160, 168)
        p.line(127, 84, 248, 84, c['ink'], 5)
        for y, col in [(111, 'green'), (145, 'orange')]:
            p.line(126, y, 144, y, c[col], 5)
            p.line(162, y, 245, y, c[col], 6)
        p.line(135, 102, 135, 120, c['green'], 5)
        p.rows(127, 179, 105, 2, 20)
        p.move((237, 111))
        p.poly([(270, 141), (284, 127), (338, 182), (322, 199)],
               fill=c['orange'], hatch=True, fill_opacity='.98')
        p.circle(237, 111, 54, fill=c['wash'], width=8)
        p.circle(237, 111, 44, color=c['moss'], width=3)
        p.line(208, 91, 220, 79, c['stock'], 8)
        p.endmove()
        p.move((114, 139), 'accent')
        p.poly([(109, 111), (90, 116), (74, 134), (68, 153), (78, 177),
                (91, 166), (86, 153), (90, 140), (99, 131), (111, 129),
                (110, 141), (132, 117), (107, 96)], fill=c['green'], fill_opacity='.86')
        p.endmove()
    elif kind == 'swatch-fan':
        # A fan of colour proofs opens around one brass pin.
        for angle, col, role in [(0, 'orange', None), (-25, 'wash', 'accent'), (25, 'moss', 'moving')]:
            if role:
                p.move((215, 207), role)
            p.parts.append(f'<g transform="rotate({angle} 215 207)">')
            p.rect(182, 45, 66, 192, fill=c['stock'], fill_opacity='1')
            for i, tone in enumerate((col, 'soft', 'wash')):
                p.rect(190, 53+i*40, 50, 33, fill=c[tone], hatch=i == 1,
                       fill_opacity='.84', width=3)
            p.line(197, 178, 232, 178, c['pencil'], 3)
            p.parts.append('</g>')
            if role:
                p.endmove()
        p.circle(215, 207, 10, fill=c['orange'], width=5)
        p.line(210, 211, 220, 203, c['ink'], 3)

    elif kind == 'archive-box':
        # The file lifts out of an open storage box with the export arrow.
        p.poly([(104, 151), (150, 114), (282, 110), (332, 149), (241, 187)],
               fill=c['moss'], hatch=True, fill_opacity='.9')
        p.move((204, 132))
        p.poly([(141, 175), (138, 91), (220, 88), (245, 112), (248, 176)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(220, 88), (219, 113), (245, 112)], fill=c['wash'], fill_opacity='1')
        p.rows(159, 120, 55, 3, 16)
        p.endmove()
        p.move((277, 111), 'accent')
        p.poly([(265, 150), (264, 103), (243, 103), (276, 69), (312, 103),
                (289, 102), (288, 151)], fill=c['orange'], hatch=True, fill_opacity='1')
        p.endmove()
        p.poly([(105, 154), (272, 152), (278, 235), (112, 240)],
               fill=c['wash'], fill_opacity='1')
        p.poly([(272, 152), (331, 132), (329, 210), (278, 235)],
               fill=c['moss'], hatch=True, fill_opacity='.9')
        p.poly([(272, 152), (331, 132), (361, 154), (297, 178)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(104, 153), (271, 151), (250, 182), (78, 186)],
               fill=c['stock'], fill_opacity='1')
        p.rect(157, 198, 72, 21, fill=c['stock'], fill_opacity='.96', width=3)
        p.line(170, 208, 216, 208, c['soft'], 3)
    elif kind == 'graph-flag':
        # The flag rises at the end of one branch as its checkpoint advances.
        for x, y, xx, yy in [(95, 188, 171, 131), (171, 131, 247, 185),
                             (171, 131, 242, 77), (247, 185, 325, 128),
                             (247, 185, 318, 223)]:
            p.line(x, y, xx, yy, c['ink'], 6)
        for x, y in [(95, 188), (171, 131), (242, 77), (247, 185), (318, 223)]:
            p.circle(x, y, 19, fill=c['moss'], width=5)
            p.circle(x, y, 9, fill=c['stock'], width=2)
        p.line(325, 43, 325, 126, c['ink'], 6)
        p.move((325, 92))
        p.poly([(324, 79), (275, 82), (285, 96), (277, 113), (325, 111)],
               fill=c['orange'], hatch=True, fill_opacity='1')
        p.endmove()
        p.circle(325, 128, 16, fill=c['wash'], width=5)
        p.move((267, 171), 'accent')
        p.poly([(250, 171), (267, 154), (284, 171), (267, 188)],
               fill=c['orange'], fill_opacity='1')
        p.endmove()
    elif kind == 'project-rail':
        # Work cards advance between the three columns of a hanging board.
        p.line(112, 76, 213, 37, c['pencil'], 4)
        p.line(213, 37, 318, 74, c['pencil'], 4)
        p.circle(214, 39, 7, fill=c['ink'], width=3)
        p.poly([(88, 75), (341, 72), (346, 224), (85, 229)],
               fill=c['moss'], hatch=True)
        p.rect(98, 86, 235, 131, fill=c['stock'], fill_opacity='1')
        for x in (176, 254):
            p.line(x, 87, x, 216, c['soft'], 3)
        for x in (110, 188, 266):
            p.line(x, 101, x+53, 101, c['ink'], 5)
        p.move((138, 141), 'accent')
        p.rect(109, 117, 55, 45, fill=c['wash'], hatch=True, fill_opacity='.76')
        p.rows(118, 130, 37, 2, 15)
        p.endmove()
        p.move((214, 157))
        p.poly([(186, 128), (241, 125), (243, 174), (189, 180)],
               fill=c['orange'], fill_opacity='.88')
        _tick(p, 200, 154, c['ink'], .92)
        p.endmove()
        p.line(265, 192, 319, 192, c['green'], 5)
        p.line(267, 204, 301, 204, c['green'], 3)
    elif kind == 'motion-tab':
        # A spring cursor chases the sliding tab selection.
        p.rect(84, 64, 256, 150, fill=c['moss'], hatch=True)
        p.rect(93, 73, 238, 132, fill=c['stock'], fill_opacity='.94')
        p.line(94, 122, 329, 122, c['ink'], 4)
        for x in (171, 246):
            p.line(x, 74, x, 121, c['pencil'], 4)
        for x in (111, 187, 263):
            p.line(x, 92, x+41, 92, c['soft'], 4)
        p.move((135, 105), 'accent')
        p.rect(101, 106, 62, 12, fill=c['orange'], color=c['orange'], fill_opacity='1')
        p.endmove()
        p.rect(112, 141, 75, 43, fill=c['wash'], hatch=True, width=3)
        p.rows(208, 147, 101, 3, 15)
        p.move((189, 189))
        p.poly([(138, 143), (143, 222), (163, 206), (185, 241),
                (203, 229), (181, 195), (210, 192)], fill=c['green'], fill_opacity='1', width=5)
        p.line(151, 167, 154, 198, c['stock'], 4)
        p.endmove()
    elif kind == 'database-compass':
        # A drafting compass opens over the stacked database disks.
        p.poly([(92, 102), (102, 122), (134, 132), (184, 132), (219, 121),
                (226, 104), (226, 205), (217, 220), (185, 231), (132, 229),
                (101, 219), (92, 204)], fill=c['wash'], hatch=True, fill_opacity='.84')
        p.poly([(92, 102), (102, 87), (132, 77), (184, 77), (217, 88),
                (226, 104), (219, 121), (184, 132), (134, 132), (102, 122)],
               fill=c['stock'], fill_opacity='.96')
        for y in (135, 168):
            chain = [(93, y), (104, y+17), (134, y+26), (184, y+26), (216, y+17), (225, y)]
            for left, right in zip(chain, chain[1:]):
                p.line(*left, *right, c['pencil'], 4)
        p.move((146, 104), 'accent')
        p.poly([(112, 104), (128, 97), (156, 95), (187, 98), (205, 105),
                (189, 113), (156, 116), (130, 113)], fill=c['orange'], hatch=True)
        p.endmove()
        p.poly([(267, 74), (241, 149), (200, 232), (227, 155), (249, 70)],
               fill=c['stock'], fill_opacity='1', width=4)
        p.move((262, 76))
        p.poly([(257, 75), (270, 72), (313, 184), (303, 196), (294, 185)],
               fill=c['moss'], fill_opacity='1')
        p.poly([(291, 166), (306, 161), (326, 219), (324, 238), (311, 221)],
               fill=c['orange'], fill_opacity='1')
        p.line(324, 235, 320, 225, c['ink'], 6)
        p.endmove()
        p.rect(254, 35, 16, 29, fill=c['ink'])
        p.circle(262, 75, 19, fill=c['stock'], width=5)
        p.circle(262, 75, 7, fill=c['ink'], width=3)
    elif kind == 'hive-flight':
        # Three small independent flights around a single verified result.
        p.poly([(167, 139), (192, 96), (239, 96), (266, 139), (240, 182), (191, 182)],
               fill=c['wash'], hatch=True, width=5)
        _tick(p, 191, 141, c['green'], 1.5)
        for x, y, face, role in [(111, 99, 1, 'moving'), (324, 83, -1, 'accent'), (266, 223, -1, 'echo')]:
            p.move((x, y), role)
            _bee(p, x, y, face)
            p.endmove()
        for x, y, xx, yy in [(84, 137, 83, 149), (88, 164, 94, 177), (107, 191, 117, 198),
                             (135, 209, 147, 213), (167, 218, 180, 218), (201, 219, 214, 218),
                             (252, 65, 265, 63), (277, 64, 288, 69)]:
            p.line(x, y, xx, yy, c['soft'], 4)
    elif kind == 'ticked-roll':
        # The pencil follows the check mark down a perforated list.
        p.poly([(123, 61), (142, 41), (277, 41), (292, 55), (294, 83), (125, 86)],
               fill=c['moss'], hatch=True)
        p.circle(123, 66, 24, fill=c['stock'], width=4)
        p.circle(123, 66, 10, fill=c['ink'], width=3)
        p.poly([(146, 65), (294, 65), (286, 239), (271, 228), (254, 239),
                (238, 228), (222, 239), (205, 228), (189, 239), (173, 228),
                (157, 239), (138, 230)], fill=c['stock'], fill_opacity='.98')
        for y in (91, 132, 173):
            p.rect(158, y, 23, 23, color=c['soft'], width=3)
            p.line(198, y+10, 264, y+10, c['pencil'], 4)
        p.move((170, 102))
        _tick(p, 157, 102, c['green'], 1.05)
        p.endmove()
        p.move((237, 114), 'accent')
        p.poly([(193, 113), (214, 92), (308, 44), (318, 63), (223, 111)],
               fill=c['orange'], hatch=True, fill_opacity='1', width=4)
        p.line(216, 94, 224, 110, c['ink'], 4)
        p.line(196, 112, 206, 108, c['ink'], 5)
        p.line(228, 95, 305, 55, c['stock'], 3)
        p.endmove()
    else:
        raise ValueError(f'Unknown project sketch {kind!r}')
