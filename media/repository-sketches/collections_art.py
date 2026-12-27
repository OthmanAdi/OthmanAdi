"""Pencil studies of agent components, career tools and design collections."""

SKETCHES = [
    ('agentcn', 'agentcn', ['agentcn'],
     ['Build agents', 'from recipes'], 'modular-bot',
     {'moving': 'translateY(-26px) rotate(7deg)', 'accent': 'rotate(-33deg)'}),
    ('ai-doc-gen', 'AI Doc Gen', ['AI Doc Gen'],
     ['Turn code into', 'project docs'], 'desk-printer',
     {'moving': 'translateY(-49px)', 'accent': 'translateX(89px)'}),
    ('ai-engineer-jobs', 'AI Engineer Jobs', ['AI Engineer', 'Jobs'],
     ['Find companies', 'hiring for AI'], 'hiring-shingle',
     {'moving': 'rotate(-14deg)', 'accent': 'translateY(-59px)'}),
    ('ai-job-hunter', 'AI Job Hunter', ['AI Job', 'Hunter'],
     ['Match AI jobs', 'to your skills'], 'job-target',
     {'moving': 'translate(-58px, 33px)', 'accent': 'scale(1.34)'}),
    ('analyzeRepo', 'analyzeRepo', ['analyzeRepo'],
     ['Map a repo', 'for newcomers'], 'branch-lens',
     {'moving': 'translate(-62px, 26px)', 'accent': 'translateY(-41px)'}),
    ('awesome-agent-skills', 'Awesome Agent Skills', ['Awesome', 'Agent', 'Skills'],
     ['Find skills for', 'coding agents'], 'skill-toolbox',
     {'moving': 'translateY(-38px) rotate(9deg)', 'accent': 'rotate(-20deg)'}),
    ('awesome-claude-skills-karanb192', 'Awesome Claude Skills', ['Awesome', 'Claude', 'Skills'],
     ['Browse skills', 'for Claude'], 'checked-guide',
     {'moving': 'translateX(51px)', 'accent': 'rotate(21deg)'}),
    ('career-ops', 'Career Ops', ['Career Ops'],
     ['Track your job', 'applications'], 'work-satchel',
     {'moving': 'translate(-18px, -38px) rotate(-8deg)', 'accent': 'translateY(31px)'}),
    ('flutter-examples', 'Flutter Examples', ['Flutter', 'Examples'],
     ['Explore Flutter', 'UI layouts'], 'phone-gallery',
     {'moving': 'translateX(-73px)', 'accent': 'translateX(-33px)'}),
]


def draw(p, kind):
    c = p.c
    ink, soft, stock = c['ink'], c['soft'], c['stock']
    moss, wash, green, orange = c['moss'], c['wash'], c['green'], c['orange']

    if kind == 'modular-bot':
        # The telescoping neck stays inside the head at its highest position.
        p.rect(202, 111, 28, 57, fill=wash, hatch=True)
        for x in (167, 229):
            p.rect(x, 221, 36, 20, fill=moss, hatch=True)
        p.move((281, 175), 'accent')
        p.line(282, 176, 322, 158, ink, 12)
        p.poly([(314, 164), (313, 143), (326, 132), (329, 148),
                (344, 142), (339, 159), (322, 168)], fill=orange, fill_opacity='.84')
        p.endmove()
        p.line(151, 178, 116, 196, ink, 12)
        p.poly([(127, 198), (112, 214), (90, 211), (105, 198),
                (92, 186), (114, 182)], fill=moss, hatch=True)
        p.rect(149, 157, 134, 66, fill=stock, fill_opacity='1')
        p.rect(168, 176, 56, 27, fill=wash, hatch=True)
        p.line(178, 190, 211, 190, green, 5)
        p.circle(250, 189, 10, fill=orange, width=3)
        p.move((216, 112))
        p.line(214, 81, 213, 58, ink, 5)
        p.circle(213, 64, 8, fill=orange, color=orange, width=5)
        p.rect(122, 97, 185, 26, fill=moss, hatch=True)
        p.poly([(143, 81), (288, 79), (291, 144), (141, 146)],
               fill=wash, fill_opacity='1', width=5)
        p.rect(158, 95, 116, 35, fill=ink, fill_opacity='.91')
        for x in (183, 246):
            p.line(x, 107, x, 119, stock, 8)
        p.endmove()

    elif kind == 'desk-printer':
        # The page feeds behind the printer body. The carriage rides its rail.
        p.poly([(95, 128), (132, 92), (303, 92), (336, 125)],
               fill=moss, hatch=True, fill_opacity='.55')
        p.move((216, 101))
        p.poly([(147, 177), (149, 79), (283, 77), (284, 178)],
               fill=stock, fill_opacity='1')
        p.line(169, 96, 220, 95, green, 7)
        p.rows(167, 110, 97, 4, 12)
        p.endmove()
        p.rect(95, 124, 241, 86, fill=stock, fill_opacity='1', width=5)
        p.circle(311, 145, 8, fill=orange, color=orange)
        p.rect(132, 140, 148, 18, fill=wash, hatch=True, width=3)
        p.move((157, 150), 'accent')
        p.rect(142, 135, 32, 29, fill=orange, fill_opacity='1', width=3)
        p.endmove()
        p.rect(122, 177, 190, 22, fill=ink, fill_opacity='.8')
        p.poly([(145, 189), (288, 189), (313, 239), (120, 239)],
               fill=stock, fill_opacity='1')
        p.line(151, 204, 258, 204, green, 5)
        p.line(145, 222, 279, 222, soft, 3)

    elif kind == 'hiring-shingle':
        # A vacancy sign swings from a short iron bracket on an office block.
        p.line(76, 234, 352, 234, soft, 3)
        p.poly([(94, 233), (96, 67), (175, 40), (177, 233)],
               fill=moss, hatch=True, fill_opacity='.58')
        p.poly([(175, 40), (204, 53), (205, 233), (177, 233)],
               fill=wash, hatch=True)
        for x in (109, 138):
            for y in (83, 125, 167):
                p.rect(x, y, 19, 24, fill=stock, fill_opacity='1', width=3)
        p.rect(116, 202, 38, 31, fill=stock, fill_opacity='.88')
        p.move((187, 200), 'accent')
        p.rect(180, 193, 15, 20, fill=orange, fill_opacity='1', width=3)
        p.endmove()
        p.line(183, 74, 335, 74, ink, 7)
        p.line(200, 105, 233, 74, ink, 4)
        p.move((278, 75))
        p.line(277, 76, 231, 122)
        p.line(277, 76, 326, 122)
        p.poly([(214, 121), (348, 119), (349, 188), (215, 191)],
               fill=stock, fill_opacity='1', width=5)
        p.line(269, 156, 324, 155, green, 6)
        p.line(307, 138, 325, 155, green, 6)
        p.line(307, 174, 325, 155, green, 6)
        p.line(231, 145, 249, 145, orange, 6)
        p.line(240, 136, 240, 154, orange, 6)
        p.line(231, 171, 249, 171, soft, 3)
        p.endmove()
        p.circle(278, 75, 8, fill=orange, color=orange)

    elif kind == 'job-target':
        # The arrow lands in the centre of a target on a tabletop easel.
        p.line(156, 197, 130, 241, ink, 9)
        p.line(222, 196, 246, 241, ink, 9)
        for r, fill in ((89, moss), (68, stock), (48, wash)):
            p.circle(186, 139, r, fill=fill, width=4)
        p.move((186, 139), 'accent')
        p.circle(186, 139, 23, fill=orange, color=orange, width=8)
        p.endmove()
        p.move((244, 106))
        p.line(253, 101, 359, 41, ink, 8)
        p.poly([(243, 107), (267, 75), (278, 95)], fill=orange, fill_opacity='1')
        p.poly([(316, 65), (326, 43), (350, 29), (347, 47),
                (366, 53), (337, 69)], fill=green, hatch=True, fill_opacity='.74')
        p.line(314, 67, 357, 42, ink, 3)
        p.endmove()

    elif kind == 'branch-lens':
        # A search lens sweeps across a branch diagram on a tabbed folder.
        p.poly([(85, 67), (86, 45), (155, 44), (177, 64), (300, 64),
                (304, 212), (88, 215)], fill=moss, hatch=True, fill_opacity='.55')
        p.poly([(91, 87), (312, 85), (302, 223), (104, 225)],
               fill=stock, fill_opacity='1')
        p.line(125, 154, 252, 154, ink, 5)
        p.line(154, 153, 183, 120, green, 5)
        p.line(182, 120, 253, 120, green, 5)
        p.line(152, 154, 152, 195, green, 5)
        p.line(151, 195, 216, 195, green, 5)
        for x, y in ((126, 154), (185, 120), (252, 120), (251, 154), (217, 195)):
            p.rect(x-8, y-8, 16, 16, fill=wash, fill_opacity='1', width=3)
        p.move((153, 195), 'accent')
        p.rect(144, 186, 18, 18, fill=orange, fill_opacity='1', width=3)
        p.endmove()
        p.move((251, 126))
        p.line(289, 162, 340, 213, ink, 15)
        p.line(299, 174, 338, 212, orange, 9)
        p.circle(251, 126, 55, fill=wash, color=ink, width=7)
        p.circle(251, 126, 46, color=orange, width=4)
        p.line(217, 116, 228, 100, stock, 4)
        p.endmove()

    elif kind == 'skill-toolbox':
        # Two hinged hand tools open like a fan above the rolled edge.
        p.poly([(104, 162), (101, 105), (127, 92), (303, 92),
                (328, 105), (325, 163)], fill=moss, hatch=True)
        p.move((177, 174), 'accent')
        p.line(171, 178, 132, 87, ink, 10)
        p.poly([(129, 106), (106, 65), (128, 54), (150, 96)],
               fill=orange, fill_opacity='.92')
        p.line(122, 76, 134, 97, stock, 3)
        p.endmove()
        p.move((254, 185))
        p.poly([(227, 203), (263, 115), (255, 92), (267, 73), (278, 100),
                (296, 94), (299, 74), (313, 96), (301, 117), (286, 122),
                (251, 211)], fill=wash, fill_opacity='1', width=5)
        p.line(264, 147, 276, 119, soft, 4)
        p.endmove()
        p.poly([(79, 156), (349, 156), (331, 232), (98, 232)],
               fill=moss, fill_opacity='1')
        p.rect(80, 146, 269, 21, fill=stock, fill_opacity='1')
        p.rect(191, 157, 48, 37, fill=orange, hatch=True, fill_opacity='.92')
        p.line(203, 178, 226, 178, ink, 6)
        for x in (124, 302):
            p.line(x, 176, x, 219, stock, 3)

    elif kind == 'checked-guide':
        # A book ribbon slides along the top. A seal pivots from its eyelet.
        p.poly([(73, 72), (208, 85), (221, 88), (354, 72),
                (348, 219), (215, 240), (78, 223)], fill=moss, hatch=True)
        p.poly([(89, 51), (190, 63), (215, 77), (240, 63), (338, 51),
                (333, 207), (236, 218), (215, 229), (192, 218), (93, 207)],
               fill=stock, fill_opacity='1')
        p.line(215, 78, 215, 226, ink, 4)
        for y in (95, 122, 149, 176):
            p.line(111, y, 191, y+10, soft, 3)
            p.line(239, y+10, 315, y, soft, 3)
        p.move((130, 59))
        p.poly([(119, 56), (143, 59), (143, 124), (131, 109), (118, 122)],
               fill=orange, fill_opacity='.91')
        p.endmove()
        p.move((275, 92), 'accent')
        p.poly([(252, 158), (274, 160), (271, 207), (259, 194), (244, 202)],
               fill=wash, fill_opacity='1')
        p.poly([(276, 160), (295, 154), (310, 196), (294, 191), (283, 206)],
               fill=wash, fill_opacity='1')
        p.poly([(274, 92), (309, 107), (321, 133), (304, 166),
                (275, 178), (244, 168), (231, 138), (242, 109)],
               fill=stock, color=green, fill_opacity='1', width=6)
        p.line(253, 134, 269, 150, green, 7)
        p.line(269, 150, 298, 118, green, 7)
        p.endmove()

    elif kind == 'work-satchel':
        # A sliding clasp secures a leather bag with a loose application.
        p.poly([(163, 109), (164, 63), (179, 48), (258, 48),
                (273, 63), (274, 109), (256, 109), (254, 69),
                (182, 69), (181, 109)], fill=orange, hatch=True)
        p.rect(97, 105, 240, 123, fill=moss, hatch=True, fill_opacity='.7')
        p.move((173, 129))
        p.poly([(132, 89), (254, 94), (272, 114), (266, 192), (127, 191)],
               fill=stock, fill_opacity='1')
        p.poly([(254, 94), (253, 114), (272, 114)], fill=wash)
        p.line(146, 107, 197, 109, green, 6)
        p.rows(146, 127, 103, 3, 11)
        p.endmove()
        p.poly([(89, 143), (342, 143), (333, 235), (98, 235)],
               fill=wash, fill_opacity='1')
        p.poly([(88, 139), (342, 139), (335, 176), (215, 193), (96, 176)],
               fill=moss, hatch=True, fill_opacity='.87')
        for x in (133, 292):
            p.line(x, 144, x, 226, ink, 4)
        p.rect(195, 190, 41, 28, fill=stock, fill_opacity='1')
        p.move((216, 173), 'accent')
        p.rect(200, 154, 30, 30, fill=orange, fill_opacity='1')
        p.line(207, 169, 223, 169, stock, 4)
        p.endmove()

    elif kind == 'phone-gallery':
        # Two UI cards slide across a phone. The active page dot follows.
        p.poly([(155, 32), (277, 32), (291, 46), (291, 231), (277, 245),
                (155, 245), (141, 231), (141, 46)], fill=moss, hatch=True)
        p.rect(155, 60, 122, 156, fill=stock, fill_opacity='1')
        p.line(198, 45, 235, 45, ink, 5)
        p.line(201, 230, 231, 230, ink, 5)
        p.move((216, 127))
        p.rect(173, 74, 86, 101, fill=stock, fill_opacity='1')
        p.rect(181, 83, 69, 51, fill=wash, hatch=True, width=3)
        p.poly([(184, 130), (204, 104), (212, 119), (228, 96), (247, 130)],
               fill=green, fill_opacity='.65', width=3)
        p.rows(184, 146, 60, 2, 12)
        p.rect(270, 74, 86, 101, fill=stock, fill_opacity='1')
        p.rect(281, 84, 64, 21, fill=orange, fill_opacity='.72', width=3)
        for x in (282, 318):
            for y in (116, 144):
                p.rect(x, y, 24, 19, fill=wash, width=3)
        p.endmove()
        for x in (200, 233):
            p.line(x-6, 196, x+6, 196, soft, 5)
        p.move((233, 196), 'accent')
        p.line(224, 196, 242, 196, orange, 10)
        p.endmove()

    else:
        raise ValueError(f'Unknown collection sketch: {kind}')
