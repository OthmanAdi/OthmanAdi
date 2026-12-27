"""Pencil illustrations of live feedback, project tools and milestone cards."""

SKETCHES = [
    ('margin', 'margin', ['margin'],
     ['Rate an agent', 'as it works'], 'feedback-key',
     {'moving': 'translateY(31px)', 'accent': 'translate(18px,-32px) rotate(5deg)',
      'echo': 'scale(1.48)'}),
    ('patchbay', 'Patchbay', ['Patchbay'],
     ['Switch agent', 'personas'], 'patch-cord',
     {'moving': 'rotate(-25deg)', 'accent': 'rotate(105deg)',
      'echo': 'translateX(32px)'}),
    ('which-revision', 'Which Revision?', ['Which', 'Revision?'],
     ['Check which', 'revision passed'], 'check-revision',
     {'moving': 'translate(115px,-8px) rotate(-8deg)',
      'accent': 'translateY(-21px) rotate(7deg)'}),
    ('openui-forge-wirebench', 'Wirebench', ['Wirebench'],
     ['Replay OpenUI', 'streams'], 'stream-replay',
     {'moving': 'translateX(118px)', 'accent': 'translate(-33px,-28px)',
      'echo': 'scaleX(1.86)'}),
    ('celebrate', 'celebrate', ['celebrate'],
     ['Turn wins into', 'shareable images'], 'milestone-print',
     {'moving': 'translate(0px,-28px) rotate(-6deg)',
      'accent': 'translate(-29px,-7px) rotate(-18deg)',
      'echo': 'translate(24px,-38px) rotate(20deg)'}),
]


def draw(p, kind):
    c = p.c
    if kind == 'feedback-key':
        # The middle key depresses. Its acknowledgement rises separately.
        p.poly([(76, 158), (338, 158), (362, 215), (355, 241),
                (73, 241), (67, 218)], fill=c['moss'], hatch=True)
        p.poly([(76, 158), (338, 158), (362, 215), (67, 218)],
               fill=c['stock'], fill_opacity='1')
        for x in (94, 257):
            p.rect(x, 184, 63, 23, fill=c['moss'], hatch=True)
            p.poly([(x, 184), (x+7, 163), (x+58, 163), (x+63, 184)],
                   fill=c['wash'], fill_opacity='.92')
            p.line(x+22, 174, x+43, 174, c['soft'], 3)
        p.rect(173, 167, 70, 38, fill=c['ink'], fill_opacity='.66')
        p.move((208, 155))
        p.rect(172, 142, 72, 30, fill=c['green'], hatch=True, fill_opacity='.78')
        p.poly([(172, 142), (182, 113), (234, 113), (244, 142)],
               fill=c['stock'], fill_opacity='1')
        p.line(196, 128, 220, 128, c['green'], 5)
        p.line(208, 119, 208, 137, c['green'], 5)
        p.endmove()
        p.move((279, 98), 'accent')
        p.poly([(241, 68), (340, 64), (343, 126), (271, 129),
                (250, 144), (250, 129), (242, 129)],
               fill=c['stock'], fill_opacity='1')
        p.line(265, 95, 281, 111, c['orange'], 8)
        p.line(281, 111, 316, 80, c['orange'], 8)
        p.endmove()
        p.move((165, 104), 'echo')
        for x, y, dx, dy in [(153, 113, -23, 3), (159, 97, -21, -11), (174, 87, -9, -19)]:
            p.line(x, y, x + dx, y + dy, c['orange'], 5)
        p.endmove()

    elif kind == 'patch-cord':
        # Swivel a flexible patch lead from one socket to the other.
        p.poly([(76, 57), (97, 39), (358, 39), (359, 176), (340, 196), (76, 196)],
               fill=c['moss'], hatch=True)
        p.rect(76, 57, 264, 139, fill=c['stock'], fill_opacity='1')
        p.line(88, 57, 88, 195, c['soft'], 3)
        p.line(328, 57, 328, 195, c['soft'], 3)
        p.circle(139, 102, 30, fill=c['wash'])
        p.circle(139, 102, 21, color=c['green'], width=3)
        p.move((139, 102), 'accent')
        p.line(139, 102, 125, 82, c['orange'], 8)
        p.endmove()
        p.rect(187, 72, 57, 20, fill=c['ink'], fill_opacity='.80')
        p.move((199, 82), 'echo')
        p.rect(189, 73, 21, 18, fill=c['orange'], color=c['orange'], fill_opacity='1')
        p.endmove()
        for x in (276, 303):
            p.circle(x, 81, 6, color=c['green'], width=4)
        for x, y in ((144, 160), (196, 160), (255, 160), (245, 113), (302, 160)):
            p.circle(x, y, 13, fill=c['wash'], width=3)
            p.circle(x, y, 6, fill=c['ink'], width=3)
        p.move((144, 160))
        cord = [(144, 160), (146, 201), (158, 226), (179, 238),
                (211, 241), (239, 228), (252, 203), (255, 160)]
        for a, b in zip(cord, cord[1:]):
            p.line(*a, *b, c['orange'], 11)
        for x in (144, 255):
            p.rect(x-9, 155, 18, 30, fill=c['moss'], fill_opacity='1')
            p.line(x-6, 175, x+6, 175, c['stock'], 3)
        p.endmove()

    elif kind == 'check-revision':
        # A reviewer slides a large proof lens across two competing revisions.
        p.poly([(78, 71), (177, 64), (196, 83), (202, 209), (88, 216)],
               fill=c['moss'], hatch=True)
        p.poly([(88, 61), (177, 54), (202, 76), (209, 195), (96, 201)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(177, 54), (178, 78), (202, 76)], fill=c['wash'])
        p.line(107, 86, 155, 82, c['green'], 5)
        p.line(116, 121, 131, 135, c['green'], 6)
        p.line(131, 135, 161, 106, c['green'], 6)
        p.rows(113, 165, 75, 2, 15)
        p.move((265, 130), 'accent')
        p.poly([(221, 54), (309, 59), (335, 84), (328, 203), (215, 196)],
               fill=c['stock'], fill_opacity='1')
        p.poly([(309, 59), (309, 82), (335, 84)], fill=c['wash'])
        p.line(237, 82, 283, 85, c['orange'], 5)
        p.line(240, 104, 277, 136, c['orange'], 6)
        p.line(241, 136, 277, 103, c['orange'], 6)
        p.rows(236, 161, 72, 2, 15)
        p.endmove()
        p.move((141, 122))
        p.circle(141, 122, 49, color=c['ink'], width=5)
        p.circle(141, 122, 42, fill=c['wash'], color=c['green'], width=3)
        p.line(170, 161, 188, 184, c['ink'], 10)
        p.poly([(175, 182), (190, 170), (236, 227), (221, 241)],
               fill=c['orange'], hatch=True, fill_opacity='1')
        p.endmove()

    elif kind == 'stream-replay':
        # A transport control advances as a second UI panel slots into place.
        p.rect(84, 59, 269, 178, fill=c['moss'], hatch=True)
        p.rect(74, 62, 269, 182, fill=c['stock'], fill_opacity='1')
        p.rect(87, 78, 240, 111, fill=c['wash'], fill_opacity='.48')
        p.line(187, 79, 187, 188, c['soft'], 2)
        for x, y in ((106, 96), (118, 127), (106, 157)):
            p.line(x, y, x+9, y+7, c['green'], 4)
            p.line(x+9, y+7, x, y+15, c['green'], 4)
            p.line(x+20, y+8, x+49, y+8, c['pencil'], 4)
        p.rect(203, 92, 109, 21, fill=c['moss'], fill_opacity='.77')
        p.rect(203, 123, 41, 52, fill=c['stock'], fill_opacity='1')
        p.move((300, 149), 'accent')
        p.rect(286, 151, 59, 52, fill=c['stock'], color=c['orange'],
               width=5, fill_opacity='1')
        p.rows(296, 168, 39, 2, 14)
        p.endmove()
        p.poly([(95, 203), (95, 233), (120, 218)], fill=c['green'], fill_opacity='.8')
        p.line(144, 218, 312, 218, c['soft'], 4)
        p.move((144, 218), 'echo')
        p.line(144, 218, 213, 218, c['green'], 6)
        p.endmove()
        p.move((166, 218))
        p.rect(158, 204, 16, 29, fill=c['orange'], fill_opacity='1')
        p.endmove()

    elif kind == 'milestone-print':
        # A milestone print rises from a proof envelope, flanked by confetti.
        p.poly([(106, 143), (218, 86), (327, 143), (318, 237), (116, 237)],
               fill=c['moss'], hatch=True)
        p.move((216, 171))
        p.rect(137, 71, 159, 154, fill=c['stock'], fill_opacity='1')
        p.rect(149, 83, 135, 103, fill=c['wash'], fill_opacity='.48')
        for x in (181, 249):
            p.circle(x, 116, 18, color=c['orange'], width=5)
        p.poly([(179, 97), (251, 97), (244, 132), (227, 147),
                (205, 147), (189, 134)], fill=c['orange'], fill_opacity='1')
        p.line(216, 148, 216, 163, c['ink'], 6)
        p.line(196, 166, 236, 166, c['ink'], 6)
        p.line(197, 107, 220, 107, c['stock'], 4)
        p.endmove()
        p.poly([(106, 143), (217, 205), (327, 143), (318, 240), (116, 240)],
               fill=c['wash'], fill_opacity='1')
        p.poly([(116, 240), (217, 185), (318, 240)], fill=c['stock'], fill_opacity='1')
        p.line(200, 213, 211, 223, c['green'], 6)
        p.line(211, 223, 233, 202, c['green'], 6)
        for x, sign, role in [(100, -1, 'accent'), (328, 1, 'echo')]:
            p.move((x, 126), role)
            p.line(x, 116, x+sign*24, 96, c['orange'], 6)
            p.line(x+sign*6, 136, x+sign*37, 135, c['green'], 5)
            p.poly([(x, 87), (x-sign*6, 76), (x+sign*4, 70), (x+sign*11, 80)],
                   fill=c['orange'], width=3, fill_opacity='.88')
            p.endmove()
    else:
        raise ValueError(f'Unknown workshop sketch {kind}')
