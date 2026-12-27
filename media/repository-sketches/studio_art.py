"""Original stationery and workshop sketches for the profile gallery."""

SKETCHES = [
    ('OthmanAdi', 'OthmanAdi', ['OthmanAdi'],
     ['Explore my work', 'and teaching'], 'profile-pass',
     {'moving': 'rotate(-15deg)', 'accent': 'rotate(72deg)'}),
    ('StartstepsStarterTemplate', 'Startsteps Starter Template',
     ['Startsteps', 'Starter', 'Template'], ['Start a web app', 'from a template'],
     'step-blocks', {'moving': 'translate(50px, -38px)', 'accent': 'skewY(-18deg)'}),
    ('bookmark-bookshelf', 'Bookmark Bookshelf', ['Bookmark', 'Bookshelf'],
     ['Save links on', 'a 3D shelf'], 'shelf-books',
     {'moving': 'translateY(-39px) rotate(7deg)', 'accent': 'rotate(14deg)'}),
    ('open-responses-agent-skill', 'Open Responses Agent Skill',
     ['Open', 'Responses', 'Agent Skill'], ['Choose models', 'for your agent'],
     'reply-plane', {'moving': 'translate(65px, -42px) rotate(-8deg)',
                     'accent': 'translate(-16px, -19px)'}),
    ('APEX', 'APEX', ['APEX'], ['Move apps to', 'a new platform'],
     'summit-lift', {'moving': 'translate(81px, -36px)', 'accent': 'rotate(10deg)'}),
    ('awesome-here-now', 'Awesome Here Now', ['Awesome', 'Here Now'],
     ['Browse sites', 'on here.now'], 'postcard-fan',
     {'moving': 'rotate(-24deg)', 'accent': 'rotate(21deg)', 'echo': 'translateY(-34px)'}),
    ('Mystic-Portfolio', 'Mystic Portfolio', ['Mystic', 'Portfolio'],
     ['See my work in', 'three languages'], 'star-scope',
     {'moving': 'rotate(-23deg)', 'accent': 'translate(-40px, -23px) rotate(34deg)'}),
    ('pr-perfect', 'PR Perfect', ['PR Perfect'],
     ['Draft PRs in', "your team's style"], 'approval-stamp',
     {'moving': 'translateY(52px)', 'accent': 'scale(1.38)'}),
    ('sketchy', 'Sketchy', ['Sketchy'], ['Sketch slides', 'and videos'],
     'drawing-easel', {'moving': 'translate(34px, -30px) rotate(12deg)',
                       'accent': 'scale(2)'}),
    ('vibe-skills', 'Vibe Skills', ['Vibe Skills'],
     ['Turn words into', 'a live site'], 'launch-pencil',
     {'moving': 'translate(29px, -22px)', 'accent': 'scale(1.26)', 'echo': 'translate(-34px, 30px)'}),
]


def _spark(p, x, y, radius):
    points = [(x + dx * radius, y + dy * radius) for dx, dy in
              [(0, -1), (.23, -.22), (.86, 0), (.22, .21),
               (0, 1), (-.22, .21), (-.86, 0), (-.23, -.22)]]
    p.poly(points, fill=p.c['orange'], color=p.c['orange'], width=3, fill_opacity='.85')


def _profile_pass(p):
    c = p.c
    # The pass swings from a metal clip. Its rosette turns with the badge.
    p.line(196, 29, 215, 54, c['moss'], 12)
    p.line(237, 28, 215, 54, c['moss'], 12)
    p.move((215, 53))
    p.poly([(104, 80), (329, 73), (335, 219), (110, 228)],
           fill=c['moss'], hatch=True, width=5)
    p.poly([(102, 74), (323, 68), (328, 212), (107, 221)],
           fill=c['stock'], fill_opacity='1')
    p.poly([(102, 74), (323, 68), (324, 97), (103, 104)],
           fill=c['moss'], hatch=True, fill_opacity='.55')
    p.rect(193, 81, 46, 8, fill=c['ink'], width=3)
    p.rect(206, 52, 18, 35, fill=c['orange'], fill_opacity='.95')
    p.rect(122, 118, 71, 83, fill=c['wash'], hatch=True, width=3)
    p.circle(157, 145, 17, fill=c['moss'], width=4)
    p.poly([(128, 198), (132, 179), (147, 168), (164, 167), (181, 176), (187, 198)],
           fill=c['moss'], fill_opacity='.9')
    p.line(210, 124, 298, 121, c['green'], 7)
    p.rows(210, 142, 86, 2, 15)
    p.move((294, 192), 'accent')
    _spark(p, 294, 192, 29)
    p.endmove()
    p.endmove()
    p.circle(215, 53, 8, fill=c['stock'], width=3)


def _step_blocks(p):
    c = p.c
    # Three risers carry a code glyph, and a pointer hops up to the pennant.
    for i, colour in enumerate(('wash', 'moss', 'green')):
        x, y = 93 + 72 * i, 194 - 43 * i
        p.poly([(x, y), (x + 24, y - 16), (x + 96, y - 16), (x + 72, y)],
               fill=c['stock'], fill_opacity='1')
        p.rect(x, y, 72, 238 - y, fill=c[colour], hatch=True, fill_opacity='.45')
    p.poly([(309, 108), (333, 92), (333, 221), (309, 238)],
           fill=c['moss'], fill_opacity='.82')
    p.line(278, 99, 278, 51, c['ink'], 5)
    p.move((278, 57), 'accent')
    p.poly([(278, 52), (342, 62), (278, 80)], fill=c['orange'], fill_opacity='.95')
    p.endmove()
    for a, b in ((252, 268), (297, 281)):
        p.line(a, 171, b, 156, c['stock'], 6)
        p.line(a, 171, b, 185, c['stock'], 6)
    p.line(280, 146, 269, 196, c['stock'], 5)
    p.move((136, 158))
    p.poly([(106, 103), (176, 127), (150, 138), (174, 166),
            (156, 179), (134, 148), (113, 165)],
           fill=c['orange'], fill_opacity='.92', width=5)
    p.line(117, 119, 124, 142, c['stock'], 3)
    p.endmove()


def _shelf_books(p):
    c = p.c
    p.poly([(72, 198), (99, 180), (355, 180), (334, 200)],
           fill=c['moss'], hatch=True)
    for x in (93, 298):
        p.poly([(x, 217), (x + 38, 217), (x, 249)], fill=c['moss'], hatch=True)
    for x, y, w, shade in ((95, 78, 40, 'moss'), (136, 100, 26, 'stock'),
                           (217, 51, 35, 'wash'), (254, 71, 24, 'orange')):
        p.rect(x, y, w, 199 - y, fill=c[shade], hatch=shade == 'moss')
        for mark in (y + 15, 183):
            p.line(x + 5, mark, x + w - 5, mark, c['pencil'], 3)
        p.line(x + w / 2, y + 34, x + w / 2, 159, c['soft'], 4)
    p.move((320, 197), 'accent')
    p.poly([(281, 91), (314, 83), (343, 191), (312, 199)], fill=c['wash'], hatch=True)
    p.line(290, 109, 316, 102, c['soft'], 4)
    p.line(305, 176, 332, 169, c['soft'], 4)
    p.endmove()
    p.move((187, 194))
    p.poly([(165, 77), (182, 65), (220, 65), (204, 77)], fill=c['stock'])
    p.poly([(204, 77), (220, 65), (220, 187), (204, 199)],
           fill=c['moss'], hatch=True)
    p.rect(165, 77, 39, 122, fill=c['orange'], fill_opacity='.88', width=5)
    p.poly([(174, 78), (195, 78), (195, 125), (185, 115), (174, 125)],
           fill=c['stock'], fill_opacity='1', width=3)
    p.line(171, 178, 199, 178, c['stock'], 4)
    p.endmove()
    p.rect(72, 198, 262, 20, fill=c['moss'], hatch=True, fill_opacity='.6')
    p.poly([(334, 198), (355, 180), (355, 201), (334, 218)], fill=c['moss'])


def _reply_plane(p):
    c = p.c
    p.move((158, 95), 'accent')
    p.poly([(95, 58), (220, 57), (225, 119), (151, 122), (121, 145),
            (124, 122), (95, 123)], fill=c['wash'], hatch=True)
    for x in (131, 160, 189):
        p.circle(x, 90, 6, fill=c['ink'], width=4)
    p.endmove()
    p.poly([(242, 165), (350, 161), (350, 224), (328, 223),
            (327, 244), (302, 224), (243, 227)], fill=c['moss'], hatch=True)
    p.line(268, 187, 328, 184, c['ink'], 4)
    p.line(268, 203, 308, 202, c['ink'], 4)
    for x, y in ((81, 189), (104, 212), (135, 235)):
        p.line(x, y, x + 24, y - 10, c['soft'], 4)
    p.move((199, 161))
    p.poly([(119, 162), (291, 98), (232, 210), (191, 184), (164, 221), (164, 174)],
           fill=c['stock'], fill_opacity='1', width=5)
    p.poly([(163, 173), (291, 98), (186, 183), (164, 221)],
           fill=c['orange'], fill_opacity='.87')
    p.poly([(186, 183), (291, 98), (232, 210)], fill=c['wash'], hatch=True)
    p.endmove()


def _summit_lift(p):
    c = p.c
    p.poly([(66, 227), (154, 118), (192, 161), (275, 49), (361, 226)],
           fill=c['wash'], hatch=True)
    p.poly([(144, 227), (275, 49), (362, 226)],
           fill=c['moss'], hatch=True)
    p.poly([(226, 116), (275, 49), (313, 122), (282, 105),
            (274, 127), (259, 101)], fill=c['stock'], fill_opacity='1')
    p.line(69, 169, 348, 45, c['ink'], 5)
    p.line(340, 49, 340, 119, c['ink'], 6)
    p.line(329, 54, 350, 45, c['moss'], 9)
    p.move((154, 131))
    p.circle(154, 131, 10, fill=c['stock'], width=4)
    p.move((154, 132), 'accent')
    p.line(154, 132, 154, 156, c['ink'], 6)
    p.poly([(118, 155), (189, 155), (196, 170), (196, 204), (184, 216),
            (121, 216), (110, 203), (110, 170)],
           fill=c['orange'], fill_opacity='1', width=5)
    p.rect(119, 167, 68, 27, fill=c['stock'], fill_opacity='1')
    p.line(153, 167, 153, 194, c['ink'], 4)
    p.endmove()
    p.endmove()


def _postcard_fan(p):
    c = p.c
    for role, x, y, colour in [('moving', 99, 69, 'moss'), ('accent', 152, 78, 'orange')]:
        p.move((216, 205), role)
        p.rect(x, y, 184, 130, fill=c[colour], hatch=True, fill_opacity='.55')
        p.line(x + 14, y + 18, x + 99, y + 18, c['pencil'], 4)
        p.line(x + 14, y + 33, x + 76, y + 33, c['soft'], 3)
        p.rect(x + 144, y + 15, 23, 24, fill=c['stock'])
        p.endmove()
    p.rect(115, 98, 202, 132, fill=c['stock'], fill_opacity='1', width=5)
    p.rect(128, 112, 176, 89, fill=c['wash'])
    p.poly([(128, 200), (169, 148), (192, 174), (230, 129), (277, 191),
            (304, 171), (304, 201)], fill=c['moss'], hatch=True)
    p.circle(154, 134, 10, fill=c['orange'], width=3)
    p.line(136, 215, 241, 215, c['soft'], 4)
    p.move((271, 141), 'echo')
    p.poly([(271, 163), (241, 121), (235, 100), (242, 81), (255, 70),
            (273, 67), (292, 72), (304, 85), (307, 104), (299, 126)],
           fill=c['orange'], fill_opacity='1', width=5)
    p.circle(271, 101, 15, fill=c['stock'], width=3)
    p.endmove()


def _star_scope(p):
    c = p.c
    p.poly([(194, 146), (207, 151), (153, 241), (136, 242)],
           fill=c['moss'], hatch=True)
    p.poly([(206, 147), (219, 144), (280, 236), (264, 239)],
           fill=c['moss'], hatch=True)
    p.line(208, 153, 209, 229, c['green'], 8)
    p.line(170, 197, 244, 194, c['pencil'], 4)
    p.move((206, 142))
    p.poly([(105, 127), (296, 101), (302, 151), (112, 159)],
           fill=c['wash'], hatch=True, width=5)
    p.poly([(85, 134), (107, 131), (111, 155), (89, 160)],
           fill=c['orange'], fill_opacity='.81')
    p.poly([(166, 119), (188, 116), (193, 157), (171, 158)],
           fill=c['moss'], fill_opacity='.9')
    p.poly([(276, 96), (311, 90), (320, 159), (285, 164)],
           fill=c['moss'], fill_opacity='.8', hatch=True)
    p.line(298, 97, 305, 155, c['stock'], 4)
    p.endmove()
    p.circle(206, 142, 14, fill=c['orange'], width=5)
    p.circle(206, 142, 4, fill=c['ink'], width=3)
    p.move((365, 81), 'accent')
    _spark(p, 365, 81, 26)
    p.endmove()
    _spark(p, 218, 48, 12)
    p.poly([(145, 41), (134, 52), (133, 66), (141, 79), (154, 86), (171, 85),
            (158, 95), (141, 96), (126, 87), (118, 72), (119, 56), (129, 45)],
           fill=c['orange'], fill_opacity='.6', width=3)


def _approval_stamp(p):
    c = p.c
    p.poly([(112, 109), (313, 104), (333, 224), (99, 241)],
           fill=c['wash'], hatch=True)
    p.poly([(108, 99), (309, 93), (327, 219), (94, 233)],
           fill=c['stock'], fill_opacity='1')
    # A branch diagram on the left and a stamper descending onto the sign-off.
    p.line(140, 132, 140, 201, c['ink'], 6)
    p.line(176, 188, 176, 162, c['green'], 6)
    p.line(176, 162, 141, 146, c['green'], 6)
    for x, y in ((140, 128), (140, 202), (176, 192)):
        p.circle(x, y, 9, fill=c['wash'], width=4)
    p.move((257, 182), 'accent')
    p.line(233, 181, 250, 198, c['green'], 9)
    p.line(250, 198, 282, 161, c['green'], 9)
    p.endmove()
    p.move((257, 90))
    p.poly([(233, 88), (226, 66), (229, 48), (241, 35), (263, 32),
            (281, 39), (290, 53), (287, 73), (278, 88), (278, 95), (233, 95)],
           fill=c['orange'], hatch=True, fill_opacity='.9', width=5)
    p.line(241, 49, 236, 63, c['stock'], 4)
    p.rect(199, 91, 115, 21, fill=c['moss'], hatch=True, fill_opacity='.9')
    p.rect(207, 113, 99, 11, fill=c['ink'], fill_opacity='.94')
    p.endmove()


def _drawing_easel(p):
    c = p.c
    p.line(192, 42, 116, 244, c['moss'], 12)
    p.line(204, 42, 278, 245, c['moss'], 12)
    p.line(197, 126, 196, 228, c['pencil'], 8)
    p.rect(94, 73, 208, 126, fill=c['stock'], fill_opacity='1', width=5)
    p.rect(81, 198, 233, 15, fill=c['moss'], hatch=True, fill_opacity='.8')
    p.rect(169, 62, 56, 20, fill=c['wash'], hatch=True, fill_opacity='.92')
    p.line(118, 102, 182, 102, c['soft'], 4)
    p.line(118, 118, 153, 118, c['soft'], 4)
    p.line(119, 179, 276, 179, c['pencil'], 3)
    p.line(129, 163, 159, 139, c['green'], 6)
    p.line(159, 139, 184, 158, c['green'], 6)
    p.move((184, 158), 'accent')
    p.line(184, 158, 218, 128, c['green'], 6)
    p.endmove()
    p.move((218, 128))
    p.poly([(218, 128), (231, 97), (305, 41), (324, 64), (250, 120)],
           fill=c['orange'], fill_opacity='.95', width=5)
    p.poly([(218, 128), (231, 97), (250, 120)], fill=c['stock'], fill_opacity='.96')
    p.poly([(218, 128), (223, 116), (231, 125)], fill=c['ink'], width=3)
    p.line(241, 102, 299, 57, c['stock'], 4)
    p.line(292, 51, 311, 73, c['ink'], 4)
    p.endmove()


def _launch_pencil(p):
    c = p.c
    # The pencil, fins and folded-paper exhaust all travel along the same axis.
    p.move((213, 147))
    p.move((157, 189), 'accent')
    p.poly([(156, 166), (91, 196), (120, 194), (86, 239), (144, 210),
            (132, 237), (180, 193)],
           fill=c['orange'], color=c['orange'], hatch=True, fill_opacity='.62')
    p.line(116, 214, 154, 182, c['ink'], 3)
    p.endmove()
    p.poly([(160, 153), (162, 113), (225, 95), (183, 162)],
           fill=c['moss'], hatch=True, fill_opacity='.88')
    p.poly([(194, 197), (235, 201), (257, 141), (188, 173)],
           fill=c['moss'], hatch=True, fill_opacity='.88')
    p.poly([(144, 160), (268, 55), (321, 63), (319, 106), (195, 207)],
           fill=c['stock'], fill_opacity='1', width=5)
    p.poly([(268, 55), (333, 48), (319, 106), (287, 96)],
           fill=c['orange'], fill_opacity='.69')
    p.poly([(309, 51), (333, 48), (328, 72)], fill=c['ink'], fill_opacity='1')
    p.poly([(144, 160), (268, 55), (276, 76), (162, 174)],
           fill=c['wash'], hatch=True, fill_opacity='.9')
    p.poly([(176, 192), (287, 96), (319, 106), (195, 207)],
           fill=c['moss'], hatch=True)
    p.poly([(143, 160), (157, 148), (207, 196), (194, 207)],
           fill=c['orange'], fill_opacity='.9')
    p.circle(239, 124, 17, fill=c['wash'], width=5)
    p.endmove()
    p.move((132, 111), 'echo')
    p.line(95, 114, 139, 74, c['moss'], 5)
    p.line(123, 123, 154, 95, c['soft'], 4)
    p.line(285, 211, 322, 179, c['moss'], 5)
    p.endmove()


_DRAW = {
    'profile-pass': _profile_pass,
    'step-blocks': _step_blocks,
    'shelf-books': _shelf_books,
    'reply-plane': _reply_plane,
    'summit-lift': _summit_lift,
    'postcard-fan': _postcard_fan,
    'star-scope': _star_scope,
    'approval-stamp': _approval_stamp,
    'drawing-easel': _drawing_easel,
    'launch-pencil': _launch_pencil,
}


def draw(p, kind):
    _DRAW[kind](p)
