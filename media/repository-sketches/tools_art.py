"""Repository sketches for the tools shelf, drawn in 432 by 600 pencil units."""

SKETCHES = [
    ('AI-Docs-Copier', 'AI Docs Copier', ['AI Docs', 'Copier'],
     ['Copy docs', 'for AI tools'], 'copier',
     {'moving': 'translateY(40px)', 'accent': 'translateX(110px)'}),
    ('humanizer-semitic', 'Humanizer Semitic', ['Humanizer', 'Semitic'],
     ['Edit Arabic', 'and Hebrew'], 'ink-book',
     {'moving': 'translateX(-55px) rotate(7deg)', 'accent': 'scaleX(3.2)'}),
    ('plan-it', 'Plan It', ['Plan It'],
     ['Keep a plan', 'in one HTML file'], 'plan-browser',
     {'moving': 'translate(-43px, -39px)', 'accent': 'scaleX(1.7)'}),
    ('cowork-workflows', 'Cowork Workflows', ['Cowork', 'Workflows'],
     ['Plan in files', 'with Cowork'], 'paper-trays',
     {'moving': 'translate(78px, 16px) rotate(13deg)', 'accent': 'translateY(-28px)'}),
    ('code-memory-router', 'Code Memory Router', ['Code Memory', 'Router'],
     ['Search code', 'or project notes'], 'rail-switch',
     {'moving': 'rotate(56deg)', 'accent': 'translateX(36px)'}),
    ('YouTube-Clipper', 'YouTube Clipper', ['YouTube', 'Clipper'],
     ['Transcribe', 'YouTube clips'], 'film-cut',
     {'moving': 'translateY(-35px) rotate(-5deg)', 'accent': 'translateX(69px)'}),
    ('appwrite-keepalive', 'Appwrite Keepalive', ['Appwrite', 'Keepalive'],
     ['Keep Appwrite', 'projects active'], 'pulse-screen',
     {'moving': 'scale(1.36)', 'accent': 'translateX(117px)'}),
    ('commit-fm', 'Commit FM', ['Commit FM'],
     ['Broadcast', 'recent commits'], 'fm-radio',
     {'moving': 'translateX(68px)', 'accent': 'rotate(-28deg)', 'echo': 'rotate(112deg)'}),
    ('kickbacks-kit', 'Kickbacks Kit', ['Kickbacks', 'Kit'],
     ['Save ads from', 'your terminal'], 'ticket-file',
     {'moving': 'translateY(-56px) rotate(6deg)', 'accent': 'translate(23px, -17px) rotate(9deg)'}),
    ('agent-blueprint', 'Agent Blueprint', ['Agent', 'Blueprint'],
     ['Build agents', 'from templates'], 'drafting-roll',
     {'moving': 'rotate(21deg)', 'accent': 'rotate(-15deg)'}),
]


def draw(p, kind):
    c = p.c
    if kind == 'copier':
        # The scan head travels across the glass while a fresh page rolls out.
        p.poly([(91, 108), (117, 78), (321, 78), (346, 103),
                (344, 187), (89, 190)], fill=c['moss'], hatch=True)
        p.poly([(148, 97), (140, 38), (257, 36), (283, 60), (289, 96)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(257, 36), (257, 61), (283, 60)], fill=c['wash'])
        p.rows(162, 58, 84, 2, 15)
        p.rect(90, 101, 254, 87, fill=c['wash'], fill_opacity='.92')
        p.rect(128, 155, 175, 31, fill=c['ink'], fill_opacity='.85')
        p.poly([(130, 180), (302, 180), (321, 218), (108, 218)],
               fill=c['moss'], hatch=True, fill_opacity='.75')
        p.move((215, 187))
        p.poly([(148, 119), (284, 119), (294, 208), (137, 208)],
               fill=c['stock'], fill_opacity='1')
        p.rows(162, 147, 108, 4, 15)
        p.line(161, 192, 230, 192, c['orange'], 4)
        p.endmove()
        # This fixed lip conceals the sheet above the output slot.
        p.rect(130, 106, 170, 53, fill=c['wash'], fill_opacity='1', color=c['wash'], width=1)
        p.rect(109, 114, 158, 23, fill=c['stock'], fill_opacity='1')
        p.move((124, 126), 'accent')
        p.rect(116, 117, 17, 19, fill=c['orange'], color=c['orange'], fill_opacity='.96')
        p.endmove()
        p.circle(294, 126, 8, fill=c['moss'], width=3)
        p.circle(321, 126, 8, fill=c['orange'], width=3)
        p.line(129, 158, 302, 158, c['ink'], 5)

    elif kind == 'ink-book':
        # A writer's nib crosses the right-hand page from right to left.
        p.poly([(75, 74), (180, 59), (211, 72), (243, 58), (341, 73),
                (340, 221), (240, 216), (212, 232), (181, 218), (75, 227)],
               fill=c['moss'], hatch=True)
        p.poly([(87, 60), (165, 49), (210, 62), (211, 217), (168, 204), (87, 213)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(210, 62), (249, 49), (329, 59), (328, 209), (250, 203), (211, 217)],
               fill=c['stock'], fill_opacity='1')
        p.line(199, 70, 201, 202, c['soft'], 2)
        p.line(221, 71, 220, 202, c['soft'], 2)
        # Alef and baa, drawn as ink marks so no system font is needed.
        p.line(123, 92, 175, 146, c['green'], 10)
        p.line(169, 93, 161, 113, c['green'], 10)
        p.line(161, 113, 150, 119, c['green'], 8)
        p.line(136, 108, 124, 145, c['green'], 9)
        p.line(240, 107, 244, 125, c['ink'], 7)
        p.line(244, 125, 267, 129, c['ink'], 8)
        p.line(267, 129, 295, 124, c['ink'], 8)
        p.line(295, 124, 293, 104, c['ink'], 7)
        p.circle(268, 148, 4, fill=c['ink'], color=c['ink'], width=3)
        p.rows(107, 168, 75, 2, 15)
        p.move((311, 180), 'accent')
        p.line(289, 180, 311, 180, c['orange'], 4)
        p.endmove()
        p.move((290, 180))
        p.poly([(290, 180), (298, 145), (311, 132), (332, 146), (317, 163)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(308, 135), (365, 53), (388, 69), (328, 151)],
               fill=c['orange'], hatch=True, fill_opacity='.85')
        p.line(319, 135, 367, 67, c['stock'], 3)
        p.line(294, 175, 309, 155, c['ink'], 4)
        p.line(311, 132, 330, 147, c['ink'], 6)
        p.endmove()

    elif kind == 'plan-browser':
        # A browser checklist and progress indicator advance with the pointer.
        p.rect(100, 54, 241, 161, fill=c['moss'], hatch=True)
        p.rect(91, 44, 241, 162, fill=c['stock'], fill_opacity='.99')
        p.rect(91, 44, 241, 33, fill=c['wash'])
        for x in (106, 125, 144):
            p.circle(x, 60, 4, fill=c['orange'], width=3)
        p.line(192, 61, 305, 61, c['soft'], 3)
        for y in (95, 131):
            p.rect(115, y, 20, 20, fill=c['wash'])
            p.line(117, y + 9, 126, y + 15, c['green'], 5)
            p.line(126, y + 15, 140, y - 2, c['green'], 5)
            p.line(156, y + 9, 242, y + 9, c['soft'], 4)
        p.rect(113, 171, 126, 13, fill=c['wash'], width=3)
        p.move((116, 177), 'accent')
        p.rect(116, 174, 69, 7, fill=c['green'], fill_opacity='1', color=c['green'], width=2)
        p.endmove()
        p.rect(262, 97, 49, 56, fill=c['moss'], hatch=True)
        p.move((322, 158))
        p.poly([(322, 158), (319, 231), (337, 211), (355, 246), (369, 238),
                (351, 204), (378, 200)], fill=c['orange'], fill_opacity='1', width=5)
        p.line(329, 175, 327, 209, c['stock'], 3)
        p.endmove()

    elif kind == 'paper-trays':
        # A task card travels from the left tray to a colleague on the right.
        for x in (66, 228):
            p.poly([(x, 176), (x + 24, 136), (x + 112, 136), (x + 134, 176),
                    (x + 132, 230), (x + 3, 230)], fill=c['moss'], hatch=True)
        p.move((130, 148), 'accent')
        p.poly([(90, 123), (168, 108), (181, 183), (105, 198)],
               fill=c['stock'], fill_opacity='1')
        p.line(108, 141, 153, 133, c['soft'], 3)
        p.line(113, 157, 145, 151, c['soft'], 3)
        p.endmove()
        p.poly([(249, 133), (327, 142), (323, 198), (244, 189)],
               fill=c['stock'], fill_opacity='1')
        p.line(261, 153, 311, 158, c['soft'], 3)
        for x in (66, 228):
            p.poly([(x, 176), (x + 41, 176), (x + 48, 190), (x + 85, 190),
                    (x + 93, 176), (x + 134, 176), (x + 132, 230), (x + 3, 230)],
                   fill=c['wash'], fill_opacity='1')
            p.line(x + 49, 207, x + 85, 207, c['pencil'], 5)
        p.move((174, 77))
        p.poly([(122, 59), (220, 41), (231, 103), (133, 119)],
               fill=c['stock'], fill_opacity='1')
        p.line(123, 59, 182, 85, c['orange'], 5)
        p.line(182, 85, 220, 41, c['orange'], 5)
        p.line(133, 119, 161, 80, c['soft'], 3)
        p.line(231, 103, 200, 74, c['soft'], 3)
        p.endmove()
        p.line(296, 46, 359, 46, c['green'], 5)
        p.line(344, 33, 359, 46, c['green'], 5)
        p.line(344, 59, 359, 46, c['green'], 5)

    elif kind == 'rail-switch':
        # A brass switch chooses between a source window and a file drawer.
        p.poly([(226, 140), (290, 104), (290, 110), (226, 146)], fill=c['soft'], width=3)
        p.poly([(225, 146), (290, 180), (290, 186), (224, 152)], fill=c['soft'], width=3)
        p.rect(263, 38, 101, 81, fill=c['stock'], fill_opacity='1')
        p.rect(263, 38, 101, 16, fill=c['wash'], hatch=True)
        p.line(297, 71, 282, 85, c['green'], 5)
        p.line(282, 85, 297, 100, c['green'], 5)
        p.line(316, 68, 306, 102, c['orange'], 5)
        p.line(331, 71, 346, 85, c['green'], 5)
        p.line(346, 85, 331, 100, c['green'], 5)
        p.poly([(258, 182), (274, 164), (355, 164), (370, 182), (365, 239), (261, 239)],
               fill=c['moss'], hatch=True)
        p.rect(264, 182, 101, 56, fill=c['wash'], fill_opacity='1')
        p.rect(288, 193, 53, 22, fill=c['stock'], fill_opacity='1', width=3)
        p.line(299, 203, 330, 203, c['pencil'], 3)
        p.line(67, 144, 156, 144, c['pencil'], 8)
        p.move((95, 144), 'accent')
        p.poly([(59, 121), (88, 121), (102, 143), (88, 168), (59, 168), (75, 144)],
               fill=c['moss'], fill_opacity='1')
        p.endmove()
        p.move((160, 144))
        p.poly([(154, 134), (219, 100), (212, 87), (259, 91), (235, 130),
                (227, 117), (164, 154)], fill=c['orange'], hatch=True, fill_opacity='.95')
        p.endmove()
        p.circle(160, 144, 15, fill=c['stock'], width=4)
        p.circle(160, 144, 4, fill=c['ink'], width=2)

    elif kind == 'film-cut':
        # The selected frames lift out of the film while the playhead scrubs.
        p.rect(69, 90, 293, 118, fill=c['moss'], hatch=True)
        p.rect(77, 111, 276, 76, fill=c['stock'], fill_opacity='.94')
        for x in range(79, 353, 23):
            p.rect(x, 96, 12, 8, fill=c['stock'], width=2)
            p.rect(x, 194, 12, 8, fill=c['stock'], width=2)
        p.line(94, 168, 107, 131, c['green'], 4)
        p.line(107, 131, 127, 163, c['green'], 4)
        p.line(307, 132, 340, 132, c['soft'], 4)
        p.line(307, 147, 336, 147, c['soft'], 4)
        p.line(307, 162, 328, 162, c['soft'], 4)
        p.move((215, 133))
        p.rect(139, 77, 151, 115, fill=c['stock'], fill_opacity='1', width=5)
        p.rect(149, 88, 131, 92, fill=c['wash'], hatch=True)
        p.poly([(197, 109), (197, 161), (243, 135)],
               fill=c['orange'], fill_opacity='1', color=c['orange'])
        p.endmove()
        p.line(89, 232, 341, 232, c['pencil'], 5)
        for x in (142, 288):
            p.line(x, 220, x, 246, c['green'], 5)
        p.move((177, 229), 'accent')
        p.poly([(168, 217), (186, 217), (186, 227), (177, 240), (168, 227)],
               fill=c['orange'], fill_opacity='1', width=3)
        p.endmove()

    elif kind == 'pulse-screen':
        # A portable heart monitor with its orange scan cursor behind the trace.
        p.poly([(91, 69), (117, 46), (314, 46), (339, 67),
                (340, 199), (319, 225), (91, 225)], fill=c['moss'], hatch=True)
        p.rect(91, 68, 226, 157, fill=c['stock'], fill_opacity='.94')
        p.rect(106, 83, 169, 125, fill=c['green'], hatch=True, fill_opacity='.19')
        p.move((126, 144), 'accent')
        p.line(126, 92, 126, 199, c['orange'], 6, .75)
        p.endmove()
        trace = [(113, 151), (144, 151), (158, 132), (174, 176), (191, 102),
                 (211, 189), (224, 143), (235, 151), (268, 151)]
        for a, b in zip(trace, trace[1:]):
            p.line(*a, *b, c['ink'], 6)
        p.circle(297, 102, 8, fill=c['wash'], width=3)
        p.circle(297, 134, 8, fill=c['wash'], width=3)
        p.move((302, 200))
        p.poly([(302, 238), (264, 201), (261, 185), (271, 171), (286, 169),
                (302, 182), (318, 169), (334, 172), (343, 186), (340, 202)],
               fill=c['orange'], fill_opacity='1', width=5)
        p.line(274, 188, 282, 181, c['stock'], 4)
        p.endmove()

    elif kind == 'fm-radio':
        # The aerial swings out and the tuner sweeps past the numbered ticks.
        p.move((278, 95), 'accent')
        p.line(278, 95, 363, 73, c['ink'], 6)
        p.circle(363, 73, 6, fill=c['orange'], width=3)
        p.endmove()
        p.poly([(118, 102), (119, 57), (241, 57), (241, 103),
                (227, 103), (226, 70), (133, 70), (132, 102)],
               fill=c['moss'], hatch=True)
        p.poly([(84, 92), (316, 92), (339, 106), (340, 217), (322, 230), (83, 230)],
               fill=c['moss'], hatch=True)
        p.rect(83, 92, 234, 138, fill=c['stock'], fill_opacity='.95', width=5)
        p.circle(146, 160, 53, fill=c['moss'], width=5)
        p.circle(146, 160, 40, fill=c['wash'], width=3)
        for x in range(119, 179, 11):
            half = (36**2 - (x - 146)**2)**.5
            p.line(x, 160 - half, x, 160 + half, c['pencil'], 4)
        p.rect(207, 117, 95, 33, fill=c['wash'])
        for x in range(216, 296, 11):
            p.line(x, 120, x, 127, c['pencil'], 2)
        p.move((220, 130))
        p.line(220, 114, 220, 153, c['orange'], 7)
        p.endmove()
        p.circle(228, 187, 14, fill=c['moss'])
        p.circle(278, 187, 23, fill=c['wash'], width=4)
        p.move((278, 187), 'echo')
        p.line(278, 187, 269, 173, c['orange'], 7)
        p.endmove()

    elif kind == 'ticket-file':
        # A pair of clipped-corner ad tickets slide behind a metal archive lip.
        p.poly([(99, 123), (315, 123), (345, 150), (337, 225),
                (318, 237), (104, 237), (91, 148)], fill=c['moss'], hatch=True)
        p.move((252, 135), 'accent')
        p.poly([(203, 81), (314, 96), (311, 113), (301, 119), (307, 129),
                (294, 198), (187, 182), (194, 115), (202, 109), (198, 100)],
               fill=c['wash'], fill_opacity='1')
        p.line(233, 103, 286, 111, c['green'], 4)
        p.line(229, 117, 272, 125, c['green'], 4)
        p.endmove()
        p.move((192, 144))
        p.poly([(117, 103), (258, 93), (260, 110), (253, 117), (262, 126),
                (269, 217), (126, 229), (120, 139), (128, 130), (118, 122)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(144, 129), (158, 127), (193, 108), (196, 146), (159, 139), (145, 140)],
               fill=c['orange'], fill_opacity='.94', width=3)
        p.line(157, 140, 163, 151, c['ink'], 6)
        p.line(207, 126, 223, 124, c['orange'], 4)
        p.line(208, 114, 218, 108, c['orange'], 4)
        p.line(210, 137, 221, 142, c['orange'], 4)
        p.rows(143, 166, 98, 3, 16)
        p.endmove()
        p.poly([(91, 149), (345, 149), (328, 236), (104, 236)],
               fill=c['wash'], fill_opacity='1')
        p.rect(171, 177, 94, 35, fill=c['stock'], fill_opacity='1')
        p.line(189, 195, 247, 195, c['pencil'], 5)
        p.line(102, 161, 334, 161, c['moss'], 4)

    elif kind == 'drafting-roll':
        # An unfolded robot drawing with a brass compass working over the sheet.
        p.poly([(89, 44), (296, 44), (321, 63), (321, 226),
                (106, 226), (87, 212)], fill=c['wash'], hatch=True)
        p.rect(104, 44, 211, 187, fill=c['stock'], fill_opacity='.95')
        p.poly([(83, 56), (92, 44), (118, 44), (119, 220),
                (107, 233), (91, 230), (83, 222)], fill=c['moss'], hatch=True)
        p.circle(101, 221, 11, fill=c['stock'], width=3)
        p.line(126, 70, 281, 70, c['soft'], 3)
        p.line(126, 190, 273, 190, c['soft'], 3)
        p.line(145, 60, 145, 205, c['soft'], 3)
        p.line(239, 60, 239, 204, c['soft'], 3)
        p.rect(145, 105, 94, 62, fill=c['wash'], width=4)
        p.line(192, 105, 192, 90, c['pencil'], 5)
        p.circle(192, 84, 5, fill=c['orange'], width=3)
        for x in (172, 212):
            p.circle(x, 128, 6, fill=c['green'], width=3)
        p.line(178, 150, 205, 150, c['pencil'], 4)
        p.line(137, 125, 137, 145, c['pencil'], 6)
        p.line(247, 125, 247, 145, c['pencil'], 6)
        p.move((302, 108))
        p.poly([(296, 106), (314, 112), (256, 232), (239, 249), (243, 226)],
               fill=c['moss'], fill_opacity='1', width=4)
        p.endmove()
        p.move((302, 108), 'accent')
        p.poly([(295, 112), (310, 106), (359, 224), (361, 246), (347, 231)],
               fill=c['orange'], fill_opacity='1', width=4)
        p.endmove()
        p.line(302, 105, 302, 78, c['ink'], 7)
        p.circle(302, 108, 15, fill=c['wash'], width=5)
        p.circle(302, 108, 5, fill=c['ink'], width=2)

    else:
        raise ValueError(f'Unknown tool sketch: {kind}')
