#!/usr/bin/env python3
"""Draws entry.png: the inside of a fridge at 3 a.m.

Scene: on the middle shelf the leftovers hold a secret meeting around a
plate-table, a milk carton stands guard with a flashlight, and the cake
pretends it was never touched while crumbs give it away.
Flat vector-style shapes, bold outlines, readable at thumbnail size.
Run locally with Pillow; the graded program (main.py) only copies the
finished PNG, so the grader needs no Pillow.
"""

from PIL import Image, ImageDraw

W = H = 1024
INK = (18, 24, 48)
NIGHT = (10, 14, 38)
FRIDGE = (168, 205, 214)
INNER = (38, 58, 92)
SHELF = (220, 240, 244)
GLOW = (255, 230, 150)


def rr(d, box, r, fill, outline=INK, w=8):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=w)


def eyes(d, cx, cy, gap=26, r=11, look=(0, 0), happy=False):
    for s in (-1, 1):
        x = cx + s * gap
        d.ellipse([x - r, cy - r, x + r, cy + r], fill=(255, 255, 255), outline=INK, width=4)
        d.ellipse([x - 5 + look[0], cy - 5 + look[1], x + 5 + look[0], cy + 5 + look[1]], fill=INK)
    if happy:
        d.arc([cx - 16, cy + 8, cx + 16, cy + 34], 10, 170, fill=INK, width=5)


def main():
    img = Image.new("RGB", (W, H), NIGHT)
    d = ImageDraw.Draw(img, "RGBA")

    # Fridge body and interior
    rr(d, [70, 40, 954, 990], 46, FRIDGE, w=10)
    rr(d, [110, 80, 914, 950], 30, INNER, w=8)
    # door seal highlight
    d.rounded_rectangle([110, 80, 914, 950], radius=30, outline=(255, 255, 255, 70), width=3)

    # Bulb glow at top
    for r, a in [(330, 26), (240, 40), (150, 60)]:
        d.ellipse([512 - r, 60 - r // 2, 512 + r, 60 + r], fill=(255, 230, 150, a))
    d.ellipse([482, 96, 542, 140], fill=GLOW, outline=INK, width=6)
    d.rectangle([498, 82, 526, 100], fill=INK)

    # Clock showing 3:00 on the back wall
    d.ellipse([760, 120, 860, 220], fill=(245, 248, 255), outline=INK, width=7)
    d.line([810, 170, 810, 138], fill=INK, width=8)
    d.line([810, 170, 838, 170], fill=INK, width=8)
    d.ellipse([802, 162, 818, 178], fill=INK)

    # Shelves
    for y in (330, 610, 880):
        d.rounded_rectangle([130, y, 894, y + 22], radius=10, fill=SHELF, outline=INK, width=6)

    # ---- Top shelf: sleepy jam jar + carrot peeking
    rr(d, [180, 225, 270, 330], 16, (220, 70, 90))
    d.rectangle([172, 205, 278, 232], fill=(250, 200, 80), outline=INK, width=6)
    eyes(d, 225, 275, gap=20, r=9)
    d.arc([208, 286, 242, 306], 200, 340, fill=INK, width=4)
    # carrot lying down, green top
    d.polygon([(700, 300), (840, 268), (700, 330)], fill=(245, 130, 40), outline=INK)
    d.line([(700, 300), (700, 330)], fill=INK, width=7)
    for dx in (-18, 0, 18):
        d.line([(700, 312), (662, 312 + dx)], fill=(60, 170, 80), width=9)

    # ---- Middle shelf: the leftovers' meeting (focal)
    # Milk carton standing guard, left, with flashlight
    rr(d, [150, 430, 262, 610], 12, (250, 252, 255))
    d.polygon([(150, 430), (206, 388), (262, 430)], fill=(250, 252, 255), outline=INK)
    d.line([(150, 430), (262, 430)], fill=INK, width=6)
    d.rectangle([150, 470, 262, 512], fill=(70, 140, 230))
    eyes(d, 206, 545, gap=22, r=10, look=(6, 0))
    d.line([196, 572, 216, 572], fill=INK, width=5)  # stern mouth
    # arm holding flashlight toward the cake
    d.line([(258, 540), (310, 520)], fill=INK, width=12)
    d.polygon([(306, 506), (338, 514), (334, 538), (304, 534)], fill=(60, 60, 70), outline=INK)
    # small warm glow at the flashlight lens
    d.ellipse([330, 508, 356, 534], fill=(255, 242, 175, 160))

    # Meeting table: an upturned plate
    d.ellipse([360, 560, 660, 612], fill=(245, 248, 255), outline=INK, width=7)
    d.rectangle([492, 600, 528, 610], fill=INK)
    # tiny cards on the table
    for x in (440, 500, 560):
        d.rounded_rectangle([x, 566, x + 34, 590], radius=4, fill=(255, 255, 255), outline=INK, width=3)

    # Leftover container (chair of the meeting), centre
    rr(d, [462, 440, 558, 562], 14, (255, 214, 120))
    d.rectangle([452, 424, 568, 448], fill=(90, 180, 200), outline=INK, width=6)
    eyes(d, 510, 492, gap=24, r=11, happy=True)
    # arms raised, presenting
    d.line([(466, 510), (420, 470)], fill=INK, width=11)
    d.line([(554, 510), (600, 470)], fill=INK, width=11)

    # Pickle jar, left of table, listening
    rr(d, [330, 470, 410, 562], 14, (150, 200, 90))
    d.rectangle([324, 450, 416, 474], fill=(230, 90, 90), outline=INK, width=6)
    eyes(d, 370, 512, gap=18, r=9, look=(5, -2))

    # Egg, right of table, taking notes
    d.ellipse([600, 466, 676, 562], fill=(255, 252, 245), outline=INK, width=7)
    eyes(d, 638, 512, gap=17, r=9, look=(-5, 2))
    d.rounded_rectangle([612, 540, 664, 566], radius=4, fill=(255, 255, 255), outline=INK, width=3)

    # Speech bubble with three dots: the meeting is in session (no words)
    d.rounded_rectangle([560, 372, 660, 420], radius=18, fill=(255, 255, 255), outline=INK, width=5)
    d.polygon([(575, 418), (560, 442), (600, 420)], fill=(255, 255, 255), outline=INK)
    for x in (585, 610, 635):
        d.ellipse([x - 6, 390, x + 6, 402], fill=INK)
    # Cheese wedge behind the egg
    d.polygon([(660, 562), (760, 500), (760, 562)], fill=(255, 205, 70), outline=INK)
    d.line([(660, 562), (760, 562)], fill=INK, width=7)
    d.ellipse([700, 530, 724, 550], fill=(240, 175, 40))
    d.ellipse([728, 512, 744, 528], fill=(240, 175, 40))

    # ---- Bottom shelf: the cake pretending it was never touched
    # Cake stand
    d.ellipse([330, 856, 700, 892], fill=(245, 248, 255), outline=INK, width=7)
    d.rectangle([498, 884, 532, 896], fill=INK)
    # Cake body with a slice missing (wedge cut on the right)
    d.pieslice([350, 690, 680, 880], 25, 335, fill=(255, 170, 190), outline=INK, width=8)
    d.ellipse([350, 690, 680, 770], fill=(255, 205, 220), outline=INK, width=7)
    d.pieslice([350, 690, 680, 770], 25, 335, fill=(255, 205, 220), outline=INK, width=7)
    # the missing slice stays an open notch; cream lines mark the cut faces
    d.line([(515, 785), (662, 742)], fill=(255, 240, 210), width=10)
    d.line([(515, 785), (662, 828)], fill=(255, 240, 210), width=10)
    # cherries on top
    for x in (420, 510, 600):
        d.ellipse([x - 20, 692, x + 20, 728], fill=(215, 40, 70), outline=INK, width=5)
    # innocent eyes looking away from the missing slice + halo
    eyes(d, 470, 800, gap=30, r=13, look=(-7, -4))
    d.arc([452, 820, 488, 844], 200, 340, fill=INK, width=5)
    d.ellipse([420, 648, 520, 678], outline=(255, 220, 90), width=9)
    # crumb trail from the cake to the right edge
    for (x, y, r) in [(690, 860, 9), (730, 872, 7), (770, 858, 8), (815, 870, 6), (855, 860, 7)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(200, 140, 90), outline=INK, width=3)
    # a fork hiding behind the cake, tines up
    d.line([(640, 880), (672, 790)], fill=(190, 200, 215), width=10)
    for dx in (-10, 0, 10):
        d.line([(672 + dx, 790), (672 + dx, 762)], fill=(190, 200, 215), width=6)

    # Cold mist at the bottom
    for (x, y, r) in [(220, 920, 60), (420, 935, 80), (640, 920, 70), (820, 932, 55)]:
        d.ellipse([x - r, y - r // 3, x + r, y + r // 3], fill=(220, 240, 250, 60))

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
