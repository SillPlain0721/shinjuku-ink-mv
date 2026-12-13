"""第 4 幕 ｜ 御厨子显现、领域中的五条悟。"""

import random
from arms import A
from blocking import gojo_pose, keyact
from celluloid import dust
from choreo import pose, put
from ensemble import incantpose, palms, skullcharm
from figure import sukuna_rig
from functools import lru_cache
from gullet import incisors, throat
from lens import cel, plane
from math import atan, cos, pi, sin
from noir import WH
from paint import (
    add,
    blade,
    clip,
    draw,
    fill,
    glow,
    grad,
    ip,
    line,
    off,
    oval,
    polar,
    pulse,
    rad,
    seg,
    sm,
    tr,
)
from pencil import join, sl, slash, teeth
from performers import focuspt
from scenery import dye, savebrush, setup
from stride import L
from studio import applyxy, bez, left, times, track, unit
from weather import grit, mount

voidink = "010104"
bone0 = "f3efea"
coldstone = "605759"


def ridgedhorn(x, y, d, z, a, key="d0c5ba", b=0):
    # Thick base tapering into a convex hook. Contours run across the ridges.
    with tr(x, y, d * z, a, z):
        a0 = (2, 6)
        b0 = (-87, -33)
        c0 = (-146, -127 - b)
        d0 = (-106, -196 - b)
        pt = [bez(a0, b0, c0, d0, j / 84) for j in range(85)]

        def point0(i, k):
            q = left(unit(pt[max(0, i - 1)], pt[min(84, i + 1)]))
            return add(pt[i], times(q, k * 44 * (1 - i / 84) ** 1.12))

        a1 = [point0(j, -1) for j in range(85)]
        a2 = [point0(j, 1) for j in range(85)]
        draw(
            a1 + a2[::-1],
            grad(-117, -50, -36, -146, voidink, coldstone, voidink, voidink),
            voidink,
            3.1,
        )
        for j in range(0, 80, 4):
            slash(a1[j], a2[j], 7 - j * 0.068, 6.44 * (1 - j / 86), voidink)
            slash(a1[j + 1], a2[j + 1], 7 - j * 0.07, 1.34, key, 0.66)
            slash(a1[j + 2], point0(j + 4, 0.23), 8, 2.34, key, 0.81)
            seg(*point0(j, -0.6), *point0(j + 3, -0.53), key, 1.8)
        for j in range(3):
            a = [point0(i, 0.47 - 0.23 * j) for i in range(85)]
            line(a, voidink, 3.61 - j * 0.72)
        line(a1, key, 2.76)
        line(a2, coldstone, 1.72)
        for j in range(4, 78, 7):
            slash(point0(j, -0.93), point0(j + 6, -0.81), -1, 2.52, WH, 0.92)


def tangle(a, b, c, d, w, seed, k=1):
    # Twisted black sinew around the stairs. Width varies along the curve.
    r = random.Random(seed)
    pts = [bez(a, b, c, d, i / 57) for i in range(58)]

    def arc(i, val):
        n = left(unit(pts[max(0, i - 1)], pts[min(57, i + 1)]))
        return add(pts[i], times(n, w * val * (1.0 - i * 0.016) ** 0.75))

    edge1 = [arc(j, 1) for j in range(58)]
    edge2 = [arc(j, -1) for j in range(58)]
    draw(edge1 + edge2[::-1], grad(*a, *d, "020307", "201721", "08080d", "1c131d"), voidink, 2.0)
    for j in range(15):
        u = -0.95 + j * 0.13
        path1 = [arc(i, u + 0.08 * sin(i * 0.17 + j)) for i in range(58)]
        line(path1, "41313e" if j % 4 == 3 else "06070a", r.uniform(0.42, 2.19))
        for h in range(4):
            i = r.randint(1, 41)
            slash(
                path1[i],
                path1[i + r.randint(2, 10)],
                1.0,
                r.uniform(0.5, 2.1),
                r.choice(("0a030a", "977d8f")),
                r.uniform(0.17, 0.64) * k,
            )
    for i in range(2, 57, 2):
        v = cos(i * 1.11)
        slash(arc(i, -1), arc(i, 0.38), v * w * 0.22, 2.3, "070308", 0.9)
        slash(arc(i, 0.81), arc(i, -0.11), -5.0, 1.3, "443344", 0.73)
    for i in range(2, 50, 4):
        j = r.randint(0, 2)
        slash(arc(i, 0.95), arc(i + j + 3, 0.83), -1, r.uniform(1.21, 3.6), bone0, 0.8 * k)
    line(edge1, "d9c4b9", 1.23, 0.89 * k)
    line(edge2, "5d5660", 1.11, 0.8 * k)


def eeriehead(x, y, k, a, side=1):
    # Hanging effigy. Twin hollows, cracked lacquer and seam at the temple.
    with tr(x, y, k * side, a, k * 1.17):
        skullcharm(0, 0, 1.13, -6)
        draw(
            "M-26 -22Q-24 -44 6 -48L21 -44 19 -35 25 -22 22 -12 11 -6 23 6 12 14 19 18 15 37 5 44 22 39 30 24 42 6 41 -24 14 -50 -11 -52Z",
            voidink,
            o=0.66,
        )
        sl("M-39 -13Q-36 -56 11 -52L28 -44 M-34 16L-16 43 3 49", bone0, 2.2)
        teeth((-31, 14), (-11, 33), 14, -79, 12, 1.47, voidink, 0.94, 16)
        sl(
            "M-2 -54L-12 -42 -4 -38 -17 -30 -16 -20 M-4 -38L3 -29 -1 -25 M31 -38L23 -22 21 -18 M-41 -2L-29 13 -23 16",
            voidink,
            2.1,
        )
        for d in (-1, 1):
            with tr(0, 0, d, 0, 1):
                sl(
                    "M7 3L13 -9 28 -14 M15 8L21 9 33 -3 M11 23L20 20 28 13 M16 -13L25 -19 33 -14",
                    voidink,
                    2.7,
                )
                teeth((3, 31), (21, 27), 19, 79, 9, 1.21, voidink, 0.97, 35)
                slash((11, -19), (26, -28), 3, 3.41, bone0)


def chapelroof():
    f = voidink
    hi = "b6aca4"
    m = "66595a"
    r = random.Random(1915)
    # Gable behind the eaves. Its axis is displaced to the left of the vertical column.
    gable = [(-249, -242), (75, -421), (319, -293), (226, -259), (-158, -211)]
    draw(gable, grad(-60, -337, 161, -248, "141618", "201a20", "050409", "241721"), f, 4.01)
    for v in range(13):
        a = (-228 + v * 9, -242 + v * 6)
        b = (79, -432 + v * 13)
        c = (294, -333 + v * 4)
        line([a, b, c], (hi, m, "161319")[v % 3], 1.62)
        if v % 3 == 1:
            for j in range(27):
                k = (j + 0.1) / 27
                pt = ip(a, b, k)
                end = off(pt, 5, 7)
                seg(*pt, *end, hi, 1.78, 0.6)
    for i in range(15):
        x0 = -29 + 16 * i
        yy = -302 + abs(5 - i) * 9.4
        seg(x0, yy, x0 + 3, -207, m, 8.0)
        seg(x0 - 2, yy + 1, x0, -235, hi, 2.1)
        oval(x0 - 1, yy, 6, 7, f, hi, 1.36)
    eeriehead(77, -417, 0.41, -24)
    ridgedhorn(-150, -227, 1, 0.74, 0, "f0ebdb")
    ridgedhorn(-83, -237, -1, 0.52, -4)
    ridgedhorn(226, -338, -1, 0.72, -29)
    ridgedhorn(268, -344, -1, 0.58, -11)
    for i in range(7):
        x0 = -131 + i * 72
        yy = -188 - i * 16 - 2 * i**2
        ridgedhorn(x0, yy, -1, 0.33, -7.0 + sin(12 * i) * 21)
    # Long returning roof on the right. Paint before left edge.
    draw("M347 -403Q391 -216 595 -282L649 -213 624 -88 355 -163Z", f, f, 2.1)
    for j in range(14):
        slash((342, -384 + j * 15), (591, -276 + j * 8), 161 - j * 7, 4.1, hi if j % 2 else m, 0.66)
        slash((342, -379 + j * 15), (611, -270 + j * 8), 161 - j * 7, 3.4, "120f14")

    def cap(t, d=0):
        xx = -372 + 759 * t
        yy = -269 + 314 * t - 497 * t * t + 49 * t**3
        return xx + 0.27 * d * (0.49 - t), yy + d * (0.16 + 1.65 * t * (1 - t) + 0.28 * t)

    for n in range(9):
        y0 = [-11, -4, 3, 21, 31, 46, 57, 70, 88][n]
        y1 = [-4, 3, 21, 31, 46, 57, 70, 88, 105][n]
        v1 = [cap(j / 91, y0) for j in range(92)]
        v2 = [cap(j / 91, y1) for j in range(92)]
        draw(
            v1 + v2[::-1],
            grad(-269, -194, 187, -219, f, m if n % 2 else "372c2f", f, "2d2427", f),
            f,
            2.11,
        )
        if n == 0 or n == 6:
            line(v1, hi, 1.61, 0.91)
        for j in range(97):
            t = j / 97
            a, b = cap(t, y0), cap(t, y1)
            seg(*a, *b, f, 3.1 if j % 2 else 1.61)
            if n in (1, 2, 4) and j % 2 == 1:
                x0, y = ip(a, b, 0.5)
                oval(x0, y, 2.87, 3.41, f, hi if j % 4 == 1 else m, 1.16, 0.91)
            elif n >= 5:
                if j % 3 == 0:
                    blade(a, off(b, 1, 4), 1.86, m)
                    blade(off(a, -2, 3), off(b, -2, -3), 1.12, hi, 0.47)
    for j in range(83):
        v = j / 83
        u = (j + 1) / 83
        line([cap(v, -11), cap(v, 17), cap(u, 19), cap(u, 4)], f, 2.81, 0.72)
        if j % 7 == 1:
            slash(cap(v, -12), cap((j + 0.74) / 83, -11), -2, 3.41, bone0)
    # Pendants at the swept ends
    for j in (0, 1):
        x = -365 + j * 25
        y = -252 + j * 6
        for i in range(8):
            u = x - i * (3.6 if not j else 1.44)
            oval(u, y + i * 6.0, 3.53, 4.92, f, "7e6e71", 1.54)
        eeriehead(x - 42 + 26 * j, y + 55 + 3 * j, 0.42, 25 + 17 * j)
    eeriehead(344, -364, 0.556, 16, -1)
    ridgedhorn(382, -390, -1, 0.33, -37)


def hallowed(x, y, z, a=0, sy=1, depth=1):
    with tr(x, y, z, a, z * sy):
        f = voidink
        r = random.Random(888)
        draw(
            "M-130 121Q-157 -133 -33 -158Q97 -199 145 -31L171 144Z",
            grad(0, -136, -11, 116, "72645b", "41383a", "15151b", "221f23"),
            f,
            2.1,
        )
        for m in (-1, 1):
            with tr(0, 0, m, 0, 1):
                draw(
                    "M86 134Q105 86 95 -32C91 -90 56 -152 -4 -156L5 -172C108 -157 149 -82 143 29L138 148Z",
                    grad(82, 29, 142, 22, "a39586", "ebe5db", "746962", "251f26", "090408"),
                    f,
                    2.3,
                )
                for j in range(10):
                    i = 4 * j
                    line(
                        join(
                            (0, -160 + i * 0.33),
                            (127 - i, -131, 142 - i, 6, 133 - i, 96),
                            (129 - i, 113),
                        ),
                        f,
                        1.4 + (j % 3),
                    )
                    slash((121 - i, -72), (139 - i, 115), -21, 2.71, bone0, 0.83)
        oval(0, 2, 107, 138, "000001")
        with tr(4, 22, 0.58, -12, 0.76):
            throat(19, 0.3, 0.96, 0.88, True)
        with tr(-2, 1, 0.538, -1, 0.556):
            incisors(1, 0, 1, 281, 1)
        with tr(0, 29, 0.54, 0, -0.36):
            incisors(1, 1, 1, 681, 1)
        for d in (-1, 1):
            with tr(0, 0, d, 0, 1):
                for i in range(23):
                    y0 = r.uniform(-90, 94)
                    x0 = 103 * (1.0 - 0.38 * (y0 / 110) ** 2)
                    slash(
                        (x0 + 9, y0 - 39),
                        (x0 - 16, y0 + 38),
                        r.uniform(-8, 31),
                        r.uniform(1, 5.1),
                        f,
                        0.93,
                    )
                    if i % 3 == 1:
                        slash((x0 + 14, y0 - 7), (x0 + 19, y0 + 14), 6, 2.21, bone0, 0.39)
                for j in range(7):
                    i = j * 5.0
                    slash((37 + i, -87), (94 + i, 11), -29, 2.51, f, 0.91)
                    slash((74 + i, -34), (101 + i, 92), -25, 4.41, f, 0.86)
                draw(
                    "M8 142Q77 83 133 98L150 141 131 179 81 232 6 212Z",
                    grad(19, 128, 114, 176, "101318", "575253", "241e21", f),
                    f,
                    3.1,
                )
                for i in range(17):
                    slash((12 + i * 6, 128), (66 + i * 5, 213), 23, r.uniform(1.9, 4.27), f, 0.93)
        # Filaments reaching out of the ink well
        for j in range(41):
            x = r.uniform(-77, 139)
            y = r.uniform(-156, -82)
            line(
                join(
                    (x, y), (x + 4, y + 19, x + r.uniform(-21, 16), y + 34), (x, y + r.uniform(37, 108))
                ),
                f,
                r.uniform(0.36, 1.89),
                0.93,
            )
        for i in range(4):
            slash((-88 + 9 * i, -89), (38 + 21 * i, -134), -33, 2.21, f, 0.83)


def nave(s=0):
    r = random.Random(413)
    draw("M-204 -168L207 -284 437 -247 594 224 -223 288Z", "050408")
    draw("M-318 -244Q-212 -113 68 -221L344 -401 421 -116 128 -166 -194 -104Z", "09080a")
    for i in range(18):
        yy = -154 + 12 * i
        draw(
            [(-187, yy), (182, yy - 91), (216, yy - 76), (-176, yy + 13)],
            grad(-173, -119, 166, -268, "1b1216", "826b5f", "302429", "55423a"),
            voidink,
            1.45,
        )
        for j in range(14):
            xx = r.uniform(-187, 177)
            slash(
                (xx, yy - xx * 0.25 - 38),
                (xx + r.uniform(-42, 65), yy - xx * 0.25 - 39),
                r.uniform(-3, 3),
                2.0,
                voidink,
                0.9,
            )
    hallowed(294, -19, 1.03, -12, 1.05)
    hallowed(17, 18, 0.998, -10, 1.06)
    for d in (0, 1):
        with tr(
            180 if d else -141,
            -31 if d else 21,
            1.21 if d else 0.884,
            -7 if d else -4,
            1.28 if d else 1.11,
        ):
            shaft0 = draw(
                "M-18 -150Q-42 -9 -17 203L37 211Q4 12 29 -151Z",
                grad(-31, -31, 27, -31, "221c20", "c2a591", "b29883", "604e46", "110c11"),
                voidink,
                2.93,
            )
            with clip(shaft0):
                for i in range(26):
                    x = r.uniform(-31, 29)
                    slash(
                        (x, -172),
                        (x, 209),
                        r.uniform(-28, 2),
                        r.uniform(0.87, 2.71),
                        voidink if i % 3 else "b29682",
                    )
                for i in range(219):
                    x = r.uniform(-37, 27)
                    y = r.uniform(-192, 211)
                    blade(
                        (x, y),
                        (x + r.uniform(-3, 2), y + r.uniform(6, 31)),
                        r.uniform(1.16, 3.91),
                        r.choice([voidink, voidink, "392728", "dcc2ab"]),
                        0.76,
                    )
            for i in range(4):
                oval(-1, -134 + 6 * i, 46, 12, "201921", voidink, 2.1)
                slash((-43, -129 + 7 * i), (37, -129 + 7 * i), 5, 1.73, "9b8779")
            for k in (-1, 1):
                with tr(0, 0, k, 0, 1):
                    ridgedhorn(5, -112, 1, 0.27, -44)
                    eeriehead(23, -102, 0.41, 27 + k * 9)
                    slash((-18, -75), (-3, 155), 18, 3.73, bone0, 0.64)
            eeriehead(-6, -101, 0.52, 14, -1)
    chapelroof()


def undercroft(rear=True):
    r = random.Random(583 if rear else 131)
    if rear:
        for j in range(8):
            a = (-170 - j * 53, 246)
            b = (-217 - j * 51, -282 + 34 * j)
            c = (-282 - j * 47, -118 + 26 * j)
            d = (-379 - j * 39, 291)
            tangle(a, b, c, d, 27 + r.random() * 11, 32 * j, 0.89)
        for j in range(17):
            a = (-174 - j * 24, 206)
            b = off(a, r.uniform(-185, 154), r.uniform(-249, -89))
            c = off(a, r.uniform(-219, 174), r.uniform(-309, -136))
            d = off(c, r.uniform(-101, 98), r.uniform(37, 238))
            tangle(a, b, c, d, 0.9 * r.uniform(11, 48), 512 + j)
        # Jagged circular bones under the frieze.
        for i in range(18):
            x = -733 + 71 * i
            y = 169 + 43 * sin(i * 7.55)
            k = r.uniform(0.41, 1.18)
            ridgedhorn(x, y, 1 if i % 2 else -1, k, 22 - 17 * sin(i), key="887d82", b=7)
            eeriehead(x + 7, y + 37, k * 1.39, r.uniform(-137, 139), 1 if i % 3 else -1)
        return
    for j in range(24):
        x = -691 + 47 * j
        y = 234 + 67 * cos(j * 4.7)
        k = r.uniform(0.81, 1.68)
        eeriehead(x, y, k, 61 * cos(j), r.choice((-1, 1)))
        with tr(x, y, k * 0.86, r.uniform(-43, 71)):
            for n in range(6):
                slash((-114, 42 + n * 7), (81, -31 + n * 5), -13, 2.6, voidink, 0.97)
                slash((-41, -3 + n * 4), (33, -31 + n * 4), -11, 1.91, "968787", 0.87)
    tangle((-674, 381), (-733, -39), (-351, -37), (-411, 218), 78, 719)
    tangle((-481, 291), (-399, 27), (-287, 91), (-119, 57), 38, 395)
    tangle((-117, 151), (-232, 137), (-214, -113), (-309, 13), 20, 39)
    tangle((-817, 241), (-548, 157), (-507, -195), (-384, 91), 16, 73, 0.7)
    tangle((-77, 285), (-299, 164), (-202, 221), (-156, 3), 22, 511)
    tangle((281, 229), (214, 127), (66, 115), (139, 29), 41, 111)
    tangle((287, 416), (81, 67), (-169, 114), (-29, 47), 58, 79)
    tangle((672, 281), (403, 61), (153, 137), (251, 22), 67, 239)
    tangle((463, 262), (361, -78), (491, 21), (379, -16), 42, 38)
    tangle((3, 286), (-34, 169), (-179, 113), (22, 66), 17, 917, 0.73)
    for i in range(16):
        x = r.uniform(-657, 378)
        y = r.uniform(120, 266)
        a = (x, y + 107)
        b = (x + 61, y - 102)
        c = (x - 119, y - 109)
        d = (x - 71, y + 11)
        tangle(a, b, c, d, r.uniform(1, 6.0), 315 + i)


def weathered():
    # Dents in the eaves and hand hatching up into the bevel, avoiding a clean CG edge.
    r = random.Random(7184)
    for i in range(62):
        v = r.random()
        x = -373 + 759 * v
        y = -269 + 314 * v - 497 * v**2 + 49 * v**3
        y += r.uniform(6, 42)
        length = r.uniform(6, 52)
        a0 = atan((314 - 994 * v + 147 * v * v) / 759.0) * 180 / pi
        with tr(x, y, 1, a0):
            slash((0, 0), (length, 0), 1.52, 2.41, voidink)
            if i % 3 == 1:
                teeth((0, -1.1), (length, -1.1), 9, -66, 11, 1.47, voidink, 0.94, 931 + i)
    for j in range(8):
        x = 61 + 16 * j
        teeth((x, -362 + 6 * j), (x + 8, -349 + 6 * j), 67, 74, 6, 2.71, voidink, 0.9, 811 + j)


@lru_cache(4)
def shrineink(passno=0):
    # Bake only our vector contours at a higher magnification. Anchor on the interior vortex.
    with savebrush():
        if passno == 0:
            x, y, w, h, k = 953, 345, 1632, 888, 1.6
        elif passno == 1:
            x, y, w, h, k = 489, 604, 1112, 1006, 3.25
        else:
            x, y, w, h, k = 843, 258, 1536, 749, 2.3
        buf = setup(round(k * w), round(k * h), k, (round(x * k), round(y * k)))
        if passno == 1:
            nave()
            weathered()
            r = random.Random(821)
            for j in range(1592):
                x1 = r.uniform(-273, 421)
                y1 = r.uniform(-157, 251)
                # This exposure stays inky except for little dry-brush cuts.
                if abs(x1 - 17) < 87 and abs(y1 - 21) < 101:
                    continue
                if x1 < (-202 + 53 * cos(0.041 * y1)) and y1 < -31:
                    continue
                seg(
                    x1,
                    y1,
                    x1 + r.uniform(-4, 3),
                    y1 + r.uniform(-11, 4),
                    r.choice((voidink, voidink, "c6b6b5")),
                    r.uniform(0.4, 2.26),
                    r.uniform(0.16, 0.66),
                )
        else:
            undercroft(not passno)
        result = dye(buf, ("000001", "161216", "6f5851", "c6b4a4", "f0eae6", "fffef7"))
        result = grit(None, result, 0.24, 64 + passno, 117, 1.01)
        result.putalpha(buf.getchannel(3))
        return result, x, y, k


def shrineplate(passno, x, y, z, a=0):
    if z < 0.001:
        return
    out, dx, dy, k = shrineink(passno)
    with tr(x, y, z, a):
        mount(out, -dx, -dy, 1 / k)


def inkgate(s, x, y, z, a=0, forest=1):
    if forest:
        shrineplate(0, x, y, z, a)
    shrineplate(1, x, y, z, a)
    shrineplate(2, x, y, z, a)


def purplewire(s, x=871, y=388, n=23, seed=55, travel=1, k=1, rush=0, hue="fc25ff", star=0):
    if k < 0.002:
        return
    rd = random.Random(seed)
    for i in range(n):
        a = rd.uniform(-180, 180)
        if not rush:
            a = (0 if i % 2 else 180) + rd.gauss(0, 6.1)
        dx = rd.uniform(17, 1387)
        speed = rd.uniform(0.77, 2.5) * travel
        t = ((s.F * 0.01 - 15.65) * speed + dx * 0.1) % 1
        tail = rd.uniform(51, 324)
        ang = a + 0.11 * t
        w = rd.uniform(0.71, 3.7)
        r = (79 + 1273 * t**1.5) if rush else (-321 + 1628 * t)
        aa = rd.uniform(-521, 512)
        p0 = off((x, y), 0, aa * (1 - rush))
        pt = add(p0, polar(r, ang))
        pt1 = add(p0, polar(r + tail, ang))
        if (
            min(pt[0], pt1[0]) > 1388
            or max(pt[0], pt1[0]) < -96
            or min(pt[1], pt1[1]) > 801
            or max(pt[1], pt1[1]) < -93
        ):
            continue
        bend = rd.uniform(-1.6, 1.6) if rush else rd.uniform(-14, 29)
        bright = k * rd.uniform(0.36, 1.27)
        if i % 4 == 0:
            blade(pt, pt1, w * 6.0, hue, bright * 0.14, bend)
        blade(pt, pt1, w, hue, bright, bend)
        if i % 4 == 2:
            blade(pt, pt1, w * 0.41, WH, 0.84 * bright, bend)
        if star and i % 24 == 5:
            focuspt(s, *pt, 54, hue, bright * 0.31, 0.78, 76)


def spirepose(s, x, y, z, a=0):
    # Toes of the small figure stay on the sloped roof ridge as the lens pulls away.
    q = sukuna_rig(
        0,
        0,
        1.0,
        0,
        1,
        -0.44,
        head=(-22, -102, -7, 1.2),
        arms=(A(-101, 111, -66, -33, 1.0, 0, "two", 3), A(107, 141, -19, 8, 1.0, 0, "two", 2)),
        legs=(L(-119, 401, -117, 624, 9, 1.0, -1), L(171, 308, 128, 533, 17, 1.0, 1)),
        wind=106,
        tilt=-4,
        seat=-0.73,
        view=-0.56,
    )
    q = incantpose(q, (-58, -104), 1.0, -4)
    q = put(q, x=x, y=y, s=z, a=a)

    def palms0(v):
        with v.canvas():
            palms(-58, -104, 1.0, -4)

    keyact(
        s,
        q,
        key=("010106", "857f82", "d2c9ce", "e4dce5", "fff5fc", "ffffff"),
        rim=WH,
        side=-1,
        edge=1.67,
        op=0.87,
        power=0.37,
        blue=0.0,
        mark=0.72,
        extra=palms0,
        shade=0.0,
    )


def intruder(s, x, y, z, ang, t):
    d = sm(1583.6, 1592.8, t)
    ca = gojo_pose(
        (455, 299, 0.991, 0.44, 414, 516, -18),
        (527, 227, 16, 2, 1.04),
        (252, 384, 263, 538, 1.27, 184, "point", 2, -1),
        (682, 429, 659, 259, 1.12, 0, "sign", 2, 1, 0.36),
        (168, 666, 64, 901, 14, 1.27, -1, 1.47),
        (713, 689, 716, 984, -6, 1.19, 1, 1.29),
        twist=-8,
        seat=0.31,
        wind=-74,
        back=True,
    )
    cb = gojo_pose(
        (386, 293, 1.0, -0.46, 324, 492, 6),
        (422, 203, 3, 2, 1.05),
        (184, 351, 149, 514, 1.21, 197, "point", 2, -1),
        (597, 433, 575, 278, 1.0, -19, "sign", 2, 1, 0),
        (97, 641, 103, 877, 2, 1.16, -1, 1.41),
        (547, 696, 563, 924, -21, 1.12, 1, 1.47),
        twist=3,
        seat=-0.09,
        wind=-89,
        back=True,
    )
    q = pose(1583, ca, 1593, cb, 1611, cb, f=t, delay=(0.35, 0.29), lead=0.4)
    q = put(q, x=x, y=y, s=z, a=q.a + ang)
    keyact(s, q, key="backs", rim="eee7fc", edge=4.47, side=1, shade=0.17, blue=0.0)


def shrineview(t):
    return track(
        1566,
        (546, 392, 3.79, 6.6),
        1567,
        (589, 410, 3.27, 5.1),
        1570,
        (641, 445, 2.24, 1.33),
        1574,
        (844, 497, 1.83, -2.3),
        1579,
        (896, 506, 1.42, -1.7),
        1583,
        (922, 491, 1.21, -1.8),
        1587,
        (962, 503, 1.04, -1.61),
        1593,
        (958, 488, 0.99, -1.17),
        1602,
        (937, 484, 0.94, -1.3),
        1611,
        (947, 479, 0.969, -1.13),
        f=t,
    )


def sanctuary(s):
    t = s.F
    x, y, z, ang = shrineview(t)
    pulse1 = 0.45 * sm(1592.1, 1596.3) + 0.55 * sm(1596.4, 1600.25)
    u = sm(1566, 1571.67)
    s.lens(-14 * u, -8 * u, 1.02 + 0.02 * pulse1, 1.4 - 2 * u, 0.49, 1.6)
    s.tone = 0.23
    s.grain = 0.52
    s.vign = 0.23
    s.bloom = 0.27
    s.edge = 0.63 + 0.41 * (1 - u)
    s.blur(0, 0, -0.079 * (1 - u) - 0.013 * sm(1582, 1572), -1.01 * (1 - u), 584, 391)
    with plane(s, 0):
        fill("010002")
        if t > 1593:
            fill(rad(716, 391, 871, "3d0b62", "210337", "11021b", "050010"), pulse1)
            glow(1079, 411, 481, "a017e9", 0.14 * pulse1)
            purplewire(s, 984, 399, 916, 111, 2.24, 0.91 * pulse1, 1, "c320ee", 1)
            purplewire(s, 985, 399, 113, 312, 1.51, 0.87 * pulse1, 1, "ebadfa")
            dust(s, 191, 731, 1.44, 1.11, pulse1, "dd48fd", 1.77, 46)
            if t < 1599:
                # The second barrier instantaneously breaks across the tiles.
                oval(961, 431, 1144 * sm(1599, 1594), 1177 * sm(1599, 1594), "010002")
        else:
            purplewire(s, x, y, 33, 481, 1.39, 0.81, 0, "be14c6")
    with plane(s, 1, 1.27):
        shrineplate(0, x - 19 * (z - 1), y + 34 * (z - 1), z, ang * 0.8)
        shrineplate(1, x, y, z, ang)
        if t > 1576:
            x1, y1 = applyxy((126, -347), x, y, z, ang)
            spirepose(s, x1, y1, 0.179 * z, ang + 0.4)
        purplewire(s, 926, 421, 17, 1581, 2.13, 0.91, 0, "ff28f7")
        if t > 1593:
            purplewire(s, 923, 412, 81, 2181, 2.13, 0.69 * pulse1, 1, "e16eff")
    with plane(s, 2):
        shrineplate(2, x + 41 * (z - 1), y + 19 * (z - 1), z, ang)
        if t > 1582:
            xx, yy, k, a = track(
                1582,
                (-659, 441, 1.81, -19),
                1584,
                (-259, 361, 1.52, -8),
                1586,
                (123, 257, 1.31, 1.71),
                1589,
                (349, 287, 1.11, 7),
                1592,
                (393, 303, 1.02, 1),
                1597,
                (382, 303, 0.99, 0),
                1607,
                (376, 309, 0.97, -1.61),
                1611,
                (376, 307, 0.98, -2),
            )
            with cel(1.0, 3.13 * pulse(1584.6, 2.8)):
                intruder(s, xx, yy, k, a, t)
        purplewire(s, 818, 421, 26, 819, 3.7, 0.98, 0, "f33ffd")
    with plane(s, 3):
        dust(s, 363, 94, 1.0, 1.4, 0.7, "ecdcec", 1.09, -11)
        if t > 1590:
            dust(s, 109, 418, 1.9, 1.86, pulse1, "fa61ff", 3.21, -45, sparks=True)
            glow(48, 147, 521, "710ac8", 0.12 * pulse1)
        fill(grad(0, 516, 7, 791, ("000000", 0), ("05040c", 0.66)), 0.92)


# 镜头 071 · 御厨子显现。60 fps 第 3132 至 3167 帧。
def maw(s):
    sanctuary(s)


# 镜头 072 · 领域中的五条悟。60 fps 第 3168 至 3221 帧。
def sanctum(s):
    sanctuary(s)
