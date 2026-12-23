#!/usr/bin/env python3
"""No. 25: Closed for Humans, Open for Gingerbread.

A deterministic flat storybook illustration drawn from scratch with Pillow:
a ginger cat secretly running a Christmas bakery at night, caught mid-icing
by the door while its tiny night customers queue at the counter.
Writes /output/entry.png (1024x1024). No network, no randomness, no clock.
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample factor; all coordinates are in 1024-space
W = H = 1024

TEAL_D = (15, 50, 57)
TEAL = (23, 78, 84)
TEAL_L = (40, 108, 112)
AMBER = (246, 183, 92)
AMBER_L = (255, 216, 145)
CREAM = (255, 243, 214)
PAPER = (250, 233, 198)
CRAN = (170, 42, 54)
CRAN_D = (128, 30, 44)
GINGER = (233, 142, 62)
GINGER_L = (247, 182, 110)
GINGER_D = (192, 104, 42)
BROWN = (110, 66, 39)
BROWN_D = (76, 45, 29)
WOOD = (150, 97, 57)
WOOD_L = (184, 128, 76)
GREEN = (47, 112, 75)
GREEN_D = (31, 84, 58)
INK = (46, 34, 30)
GOLD = (246, 199, 68)
PINK = (245, 166, 152)
WHITE = (255, 252, 244)
GREY = (152, 154, 164)
GREY_D = (116, 118, 130)


class C:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), TEAL_D)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def box(self, b):
        return [v * S for v in b]

    def ellipse(self, b, fill, outline=None, width=1):
        self.d.ellipse(self.box(b), fill=fill, outline=outline,
                       width=max(1, int(width * S)))

    def circle(self, cx, cy, r, fill, outline=None, width=1):
        self.ellipse((cx - r, cy - r, cx + r, cy + r), fill, outline, width)

    def rrect(self, b, rad, fill, outline=None, width=1):
        self.d.rounded_rectangle(self.box(b), radius=rad * S, fill=fill,
                                 outline=outline, width=max(1, int(width * S)))

    def rect(self, b, fill):
        self.d.rectangle(self.box(b), fill=fill)

    def poly(self, pts, fill, outline=None, width=1):
        p = [(x * S, y * S) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if outline:
            self.d.line(p + [p[0]], fill=outline, width=max(1, int(width * S)),
                        joint="curve")

    def line(self, pts, fill, width=3):
        p = [(x * S, y * S) for x, y in pts]
        self.d.line(p, fill=fill, width=max(1, int(width * S)), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.circle(x, y, width / 2, fill)

    def arc(self, b, a0, a1, fill, width=3):
        self.d.arc(self.box(b), a0, a1, fill=fill,
                   width=max(1, int(width * S)))

    def text(self, xy, s, size, fill):
        try:
            font = ImageFont.load_default(size=int(size * S))
        except TypeError:
            font = ImageFont.load_default()
        self.d.text((xy[0] * S, xy[1] * S), s, font=font, fill=fill,
                    anchor="mm")


def paw_print(c, cx, cy, r, fill):
    c.ellipse((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill)
    for dx, dy in ((-r * 1.05, -r * 0.95), (-r * 0.38, -r * 1.3),
                   (r * 0.38, -r * 1.3), (r * 1.05, -r * 0.95)):
        c.circle(cx + dx, cy + dy, r * 0.42, fill)


def background(c):
    # teal night wall, soft vertical gradient
    for i in range(64):
        t = i / 63
        col = tuple(int(TEAL_D[j] + (TEAL[j] - TEAL_D[j]) * t) for j in range(3))
        c.rect((0, i * 16, W, i * 16 + 16), col)
    # big arched amber window behind the hero (halo)
    c.rrect((292, 74, 688, 580), 190, AMBER)
    c.rrect((312, 94, 668, 580), 172, AMBER_L)
    # snowy rooftops silhouette low in the window
    c.poly([(312, 580), (312, 500), (392, 452), (472, 500), (548, 458),
            (668, 516), (668, 580)], (52, 92, 96))
    for x, y in ((356, 520), (430, 536), (590, 528), (630, 548)):
        c.rrect((x, y, x + 20, y + 26), 4, AMBER)
    # moon + snow
    c.circle(596, 168, 34, CREAM)
    c.circle(614, 156, 30, AMBER_L)
    for x, y, r in ((356, 150, 5), (420, 120, 4), (486, 176, 5), (540, 128, 4),
                    (382, 250, 4), (628, 262, 5), (452, 300, 4), (352, 356, 5),
                    (612, 360, 4), (512, 244, 4)):
        c.circle(x, y, r, WHITE)
    # window mullions
    c.line([(490, 84), (490, 580)], TEAL, 12)
    c.arc((292, 74, 688, 470), 180, 360, BROWN_D, 14)
    c.line([(292, 272), (292, 580)], BROWN_D, 14)
    c.line([(688, 272), (688, 580)], BROWN_D, 14)


def door_and_shelf(c):
    # shop door at left
    c.rrect((34, 196, 202, 726), 16, BROWN_D)
    c.rrect((50, 212, 186, 726), 12, BROWN)
    # door window, dim amber, half-drawn cranberry curtain
    c.rrect((68, 232, 168, 398), 10, (222, 158, 84))
    c.poly([(68, 232), (126, 232), (104, 398), (68, 398)], CRAN)
    c.line([(118, 232), (118, 398)], BROWN_D, 7)
    c.line([(68, 315), (168, 315)], BROWN_D, 7)
    # wreath on the door window
    c.circle(142, 282, 27, GREEN_D)
    c.circle(142, 282, 16, (222, 158, 84))
    for x, y in ((122, 262), (162, 262), (142, 308), (118, 288), (166, 290)):
        c.circle(x, y, 5, CRAN)
    c.circle(184, 520, 8, GOLD)  # knob
    # hanging CLOSED sign (text element 1 of 2)
    c.line([(84, 404), (76, 438)], INK, 4)
    c.line([(152, 404), (160, 438)], INK, 4)
    c.rrect((40, 438, 196, 516), 12, CREAM, BROWN_D, 5)
    c.text((118, 479), "CLOSED", 34, CRAN_D)
    # shelf of jars above the door
    c.rrect((30, 150, 246, 166), 6, WOOD)
    for x, col in ((52, CRAN), (104, GOLD), (156, GREEN), (204, AMBER)):
        c.rrect((x, 96, x + 36, 150), 8, col)
        c.rrect((x + 4, 86, x + 32, 98), 4, BROWN_D)
        c.ellipse((x + 8, 112, x + 28, 140), (255, 255, 255, 70))


def tree(c):
    # mini Christmas tree at right
    c.rrect((918, 636, 962, 712), 8, BROWN)
    for i, (hw, y0, y1) in enumerate(((86, 470, 660), (70, 372, 540),
                                      (52, 282, 438))):
        c.poly([(940 - hw, y1), (940, y0), (940 + hw, y1)],
               GREEN if i % 2 == 0 else GREEN_D)
    # star
    cx, cy = 940, 262
    pts = []
    for i in range(10):
        r = 26 if i % 2 == 0 else 11
        import math
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    c.poly(pts, GOLD, (214, 160, 40), 2)
    for x, y, col in ((906, 380, CRAN), (966, 408, GOLD), (928, 452, AMBER),
                      (892, 512, GOLD), (976, 532, CRAN), (936, 566, CRAN),
                      (902, 612, AMBER), (972, 618, GOLD), (940, 486, CRAN)):
        c.circle(x, y, 10, col)
        c.circle(x - 3, y - 3, 3, WHITE)


def garland(c):
    # pine garland + string lights across the top
    import math
    for x in range(-20, 1060, 44):
        y = 6 + 26 * abs(math.sin(x / 150.0))
        c.circle(x, y, 30, GREEN_D)
        c.circle(x + 18, y + 8, 24, GREEN)
    for x, y in ((90, 34), (300, 18), (520, 36), (730, 20), (940, 34)):
        c.circle(x, y, 7, CRAN)
        c.circle(x + 16, y + 6, 6, CRAN)
    # sagging light strings
    for x0, x1, sag in ((0, 360, 66), (330, 700, 78), (670, 1024, 66)):
        pts = []
        for i in range(21):
            t = i / 20
            pts.append((x0 + (x1 - x0) * t,
                        44 + sag * 4 * t * (1 - t)))
        c.line(pts, (20, 40, 44), 3)
        cols = (AMBER, CRAN, GOLD, GREEN)
        for i in range(1, 10):
            t = i / 10
            x = x0 + (x1 - x0) * t
            y = 44 + sag * 4 * t * (1 - t)
            c.circle(x, y + 12, 15, (255, 210, 130, 60))
            c.circle(x, y + 12, 8, cols[i % 4])
            c.circle(x - 2, y + 9, 2.5, WHITE)


def cat(c):
    cx = 470
    # ears (poke out either side of the chef hat)
    c.poly([(348, 252), (330, 128), (440, 196)], GINGER, GINGER_D, 5)
    c.poly([(592, 252), (610, 128), (500, 196)], GINGER, GINGER_D, 5)
    c.poly([(362, 226), (352, 158), (416, 200)], PINK)
    c.poly([(578, 226), (588, 158), (524, 200)], PINK)
    # striped tail curling up beside the counter
    c.line([(336, 720), (272, 668), (258, 580), (282, 512)], GINGER, 40)
    for x, y in ((268, 624), (262, 566)):
        c.line([(x - 16, y), (x + 16, y - 8)], GINGER_D, 10)
    c.circle(284, 506, 21, GINGER_L)
    # body behind the counter
    c.ellipse((310, 452, 630, 800), GINGER)
    # head
    c.ellipse((316, 176, 624, 512), GINGER)
    c.ellipse((368, 330, 572, 512), GINGER_L)  # muzzle/chest glow patch
    # forehead + cheek stripes
    for x in (428, 470, 512):
        c.line([(x, 196), (x - 4, 240)], GINGER_D, 11)
    for y in (330, 372):
        c.line([(330, y), (382, y + 8)], GINGER_D, 10)
        c.line([(610, y), (558, y + 8)], GINGER_D, 10)
    # chef hat, tilted, between the ears
    for x, y, r in ((404, 150, 52), (470, 122, 60), (536, 150, 52),
                    (438, 166, 46), (504, 166, 46)):
        c.circle(x, y, r, WHITE)
    c.rrect((382, 158, 558, 224), 18, CREAM, (226, 208, 176), 4)
    c.line([(420, 176), (420, 206)], (226, 208, 176), 6)
    c.line([(470, 176), (470, 206)], (226, 208, 176), 6)
    c.line([(520, 176), (520, 206)], (226, 208, 176), 6)
    # wide eyes, pupils glancing left toward the door (caught!)
    for ex in (408, 532):
        c.ellipse((ex - 42, 282, ex + 42, 368), WHITE)
        c.circle(ex - 20, 326, 21, INK)
        c.circle(ex - 27, 318, 7, WHITE)
    # raised brows
    c.arc((362, 238, 454, 300), 200, 330, GINGER_D, 9)
    c.arc((486, 238, 578, 300), 210, 340, GINGER_D, 9)
    # nose + small surprised mouth
    c.poly([(450, 392), (490, 392), (470, 414)], CRAN)
    c.ellipse((452, 426, 488, 462), (120, 52, 48))
    c.ellipse((460, 442, 480, 458), PINK)
    # whiskers
    for y0, y1 in ((392, 380), (410, 412), (428, 442)):
        c.line([(392, y0), (300, y1)], (255, 240, 214), 5)
        c.line([(548, y0), (640, y1)], (255, 240, 214), 5)
    # blush
    c.ellipse((344, 398, 404, 436), (244, 150, 120, 130))
    c.ellipse((536, 398, 596, 436), (244, 150, 120, 130))
    # cranberry scarf
    c.rrect((352, 470, 588, 540), 34, CRAN)
    c.rrect((352, 470, 588, 506), 30, CRAN_D)
    c.poly([(540, 520), (596, 520), (584, 640), (532, 612)], CRAN)
    c.line([(538, 622), (584, 640)], GOLD, 7)
    # cream apron with the big "25" patch (text element 2 of 2)
    c.poly([(392, 528), (548, 528), (578, 760), (362, 760)], CREAM)
    c.line([(392, 528), (362, 760)], (226, 208, 176), 5)
    c.line([(548, 528), (578, 760)], (226, 208, 176), 5)
    c.circle(470, 632, 56, CRAN, CRAN_D, 5)
    c.circle(470, 632, 46, CRAN)
    c.text((470, 634), "25", 56, CREAM)
    paw_print(c, 540, 716, 13, (214, 188, 150))
    c.line([(398, 560), (578, 560)], (226, 208, 176), 5)


def counter(c):
    c.rrect((-10, 700, 1034, 752), 10, WOOD_L)
    c.rect((0, 744, W, H), WOOD)
    for x in range(64, 1024, 128):
        c.line([(x, 756), (x, 1024)], (128, 82, 48), 6)
    c.rect((0, 744, W, 758), BROWN)
    # glass display case in the counter front, full of cakes
    c.rrect((56, 786, 968, 986), 18, (30, 74, 80), BROWN_D, 8)
    c.rrect((72, 802, 952, 970), 12, (44, 96, 102))
    c.line([(72, 892), (952, 892)], (222, 184, 138), 8)
    for x in (352, 640):
        c.line([(x, 802), (x, 970)], BROWN_D, 7)
    # top shelf: layer cakes and cupcakes
    for x, col in ((130, CRAN), (470, (120, 74, 46)), (760, GREEN)):
        c.rrect((x, 842, x + 120, 890), 8, CREAM)
        c.rrect((x, 842, x + 120, 862), 8, col)
        for dx in (18, 48, 78, 104):
            c.circle(x + dx, 866, 7, col)
        c.circle(x + 60, 832, 11, CRAN)
        c.line([(x + 60, 824), (x + 68, 812)], GREEN_D, 4)
    for x, col in ((282, PINK), (620, AMBER), (906, PINK)):
        c.poly([(x - 24, 856), (x + 24, 856), (x + 16, 890), (x - 16, 890)],
               (196, 138, 92))
        c.circle(x, 848, 22, col)
        c.circle(x, 830, 9, CRAN)
    # bottom shelf: croissants, loaves, a gingerbread house row
    for x in (150, 250, 500, 600, 810):
        c.arc((x - 42, 912, x + 42, 972), 180, 360, (222, 158, 84), 26)
        c.line([(x - 18, 924), (x - 12, 946)], (184, 116, 58), 5)
        c.line([(x + 14, 924), (x + 20, 946)], (184, 116, 58), 5)
    for x in (370, 700, 910):
        c.rrect((x - 34, 922, x + 34, 966), 10, (164, 102, 58))
        c.poly([(x - 42, 926), (x, 894), (x + 42, 926)], (128, 74, 42))
        c.rrect((x - 10, 938, x + 10, 966), 6, BROWN_D)
        c.circle(x, 918, 5, WHITE)
    # glass shine
    c.poly([(120, 970), (300, 802), (380, 802), (200, 970)],
           (255, 255, 255, 26))
    c.poly([(660, 970), (800, 802), (848, 802), (708, 970)],
           (255, 255, 255, 20))
    # floury paw prints trailing across the counter top
    for x, y, r in ((150, 726, 11), (226, 716, 11), (306, 728, 11),
                    (586, 720, 11)):
        paw_print(c, x, y, r, (255, 248, 230, 200))


def gingerbread_house(c):
    c.ellipse((640, 716, 872, 740), (90, 56, 34, 100))
    # house body + roof on the counter
    c.rrect((656, 612, 856, 726), 8, (164, 102, 58), BROWN_D, 4)
    c.poly([(632, 620), (756, 528), (880, 620)], (128, 74, 42), BROWN_D, 4)
    # icing scallops along the roof edge
    for i in range(9):
        t = i / 8
        c.circle(640 + 232 * t, 618 - 6 * abs(t - 0.5) * 2, 13, WHITE)
    for i in range(6):
        t = i / 5
        c.circle(660 + 88 * t, 612 - 74 * t, 10, WHITE)
        c.circle(852 - 88 * t, 612 - 74 * t, 10, WHITE)
    paw_print(c, 756, 578, 15, WHITE)  # icing paw-print on the roof
    # chimney with icing cap
    c.rrect((806, 512, 842, 580), 5, (128, 74, 42), BROWN_D, 4)
    c.rrect((800, 502, 848, 522), 8, WHITE)
    # door with tiny cat-flap
    c.rrect((724, 640, 788, 726), 26, BROWN_D)
    c.rrect((738, 686, 774, 720), 8, (52, 34, 26), CREAM, 4)
    c.circle(780, 676, 5, GOLD)
    # glowing windows + candy dots
    for x in (676, 812):
        c.rrect((x, 642, x + 34, 684), 8, AMBER_L, BROWN_D, 4)
        c.line([(x + 17, 642), (x + 17, 684)], BROWN_D, 4)
    for x, y, col in ((676, 706, CRAN), (706, 712, GREEN), (806, 710, CRAN),
                      (836, 704, GOLD), (756, 634, CRAN)):
        c.circle(x, y, 8, col)


def customers(c):
    c.ellipse((846, 718, 1020, 740), (90, 56, 34, 100))
    # mouse in a green scarf, holding up one gold coin
    c.line([(872, 708), (838, 730)], PINK, 6)  # tail
    c.ellipse((852, 642, 922, 728), GREY)
    c.ellipse((866, 668, 908, 724), (210, 212, 220))  # belly
    c.circle(878, 622, 31, GREY)
    c.circle(854, 596, 18, GREY)
    c.circle(854, 596, 10, PINK)
    c.circle(890, 596, 15, GREY_D)
    c.circle(890, 596, 8, PINK)
    c.circle(870, 618, 5.5, INK)
    c.circle(849, 634, 6, PINK)  # nose
    c.line([(856, 638), (832, 634)], WHITE, 3)
    c.line([(856, 644), (834, 648)], WHITE, 3)
    c.rrect((856, 646, 916, 674), 12, GREEN)
    c.poly([(898, 666), (922, 666), (916, 716), (896, 704)], GREEN_D)
    c.line([(908, 664), (928, 612)], GREY_D, 13)  # arm up with the coin
    c.circle(934, 592, 23, GOLD, (214, 160, 40), 4)
    paw_print(c, 934, 594, 7.5, (214, 160, 40))
    # sparrow in a red hat queuing behind
    c.poly([(1002, 690), (1024, 660), (1024, 716), (1006, 720)],
           (120, 80, 54))  # tail feathers
    c.ellipse((938, 650, 1018, 728), (176, 126, 88))
    c.ellipse((952, 680, 1000, 726), CREAM)  # belly
    c.circle(966, 632, 28, (196, 146, 104))
    c.poly([(942, 626), (912, 640), (944, 652)], GOLD)  # beak
    c.circle(958, 626, 5.5, INK)
    c.ellipse((966, 666, 1014, 714), (138, 92, 60))  # wing
    c.line([(976, 682), (1004, 700)], (110, 70, 46), 5)
    c.rrect((938, 594, 996, 618), 9, CRAN)  # hat
    c.circle(967, 590, 12, WHITE)


def counter_props(c):
    # tray of gingerbread-cat cookies, left
    c.ellipse((52, 688, 268, 738), (196, 198, 206))
    c.ellipse((64, 694, 256, 730), (222, 224, 232))
    for x, y in ((112, 694), (168, 686), (222, 696)):
        c.poly([(x - 20, y - 8), (x - 24, y - 34), (x - 4, y - 18)],
               (164, 102, 58))
        c.poly([(x + 20, y - 8), (x + 24, y - 34), (x + 4, y - 18)],
               (164, 102, 58))
        c.circle(x, y, 24, (164, 102, 58))
        c.circle(x - 8, y - 4, 3.5, WHITE)
        c.circle(x + 8, y - 4, 3.5, WHITE)
        c.arc((x - 8, y, x + 8, y + 14), 15, 165, WHITE, 3)
    # steaming mug
    c.rrect((282, 652, 340, 714), 10, CRAN)
    c.arc((330, 660, 372, 706), 270, 90, CRAN, 10)
    c.ellipse((282, 644, 340, 664), (122, 74, 46))
    paw_print(c, 311, 688, 10, CREAM)
    for x in (300, 320):
        c.line([(x, 638), (x - 6, 618), (x + 4, 600)],
               (255, 255, 255, 150), 5)
    # soft contact shadows grounding the counter props
    c.ellipse((386, 724, 560, 742), (90, 56, 34, 90))


def arms(c):
    # left paw raised in a "shh" hush right by the mouth
    c.line([(356, 580), (408, 492)], GINGER, 52)
    c.ellipse((394, 406, 466, 510), GINGER_L)
    for x in (414, 430, 446):
        c.line([(x, 428), (x, 456)], GINGER_D, 5)
    # right arm squeezing a piping bag over the gingerbread roof
    c.line([(584, 580), (678, 560)], GINGER, 52)
    # piping bag: fat cream cone, cranberry cuff, metal tip
    c.poly([(640, 496), (722, 514), (716, 598), (696, 598)], CREAM,
           (214, 188, 150), 4)
    c.poly([(640, 496), (722, 514), (718, 540), (646, 524)], CRAN)
    c.poly([(696, 598), (716, 598), (708, 620)], (176, 180, 188))
    c.circle(680, 542, 30, GINGER_L)  # paw gripping the bag
    for x in (664, 680, 696):
        c.line([(x, 526), (x, 548)], GINGER_D, 5)
    # thick icing line from the tip down the roof slope
    c.line([(708, 620), (700, 640), (684, 650)], WHITE, 11)
    c.circle(678, 652, 9, WHITE)


def draw():
    c = C()
    background(c)
    garland(c)
    door_and_shelf(c)
    tree(c)
    cat(c)
    counter(c)
    gingerbread_house(c)
    customers(c)
    counter_props(c)
    arms(c)
    # warm spotlight on the hero, darkened corners so the eye lands on the cat
    glow = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-200 * S, -260 * S, 1224 * S, 900 * S), fill=(255, 190, 110, 30))
    mask = Image.new("L", (W * S, H * S), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((-260 * S, -340 * S, 1284 * S, 1180 * S), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(140 * S))
    dark = Image.new("RGBA", (W * S, H * S), (8, 26, 32, 150))
    glow = Image.composite(glow, dark, mask)
    c.img = Image.alpha_composite(c.img.convert("RGBA"), glow).convert("RGB")
    return c.img.resize((W, H), Image.LANCZOS)


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    draw().save(path, format="PNG", optimize=True)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
