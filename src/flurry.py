"""专用原画 ｜ 连打的肩线、拳头与残像。"""

import paint as p
import random
from lens import cel
from math import sin
from paint import add, angle, cl, clip, dist, draw, glow, grad, ip, mix, off, polar, tr
from pencil import cuts, join, sl, slash, taper, teeth

B = "0b0a11"
W = "f5f5ea"
D = "42393f"
T = "866961"


def shoulderturn(q):
    # Rear three-quarter view. A sliver of reflected sky on the occluded cheek.
    with tr(*q.skull(), q.s * 0.657, q.a + q.head[2]):
        draw("M-17 8L56 -13 90 44 91 65 73 78 66 55 42 70 -10 64Z", "87655b", B, 2)
        face = draw(
            "M-103 -53L-84 -124 28 -139 100 -64 98 -17 76 43 44 51 28 61 11 60 -11 71 -24 73 -52 99 -62 98 -68 78 -73 76 -71 70 -77 66 -76 60 -86 56 -82 30 -88 5 -95 -10Z",
            grad(-88, 10, 39, 25, "fffde7", "ecdac1", "d3b7a7", "99716c", "a08779"),
            B,
            2.46,
        )
        with clip(face):
            draw(
                "M-109 -37L-58 -6 -46 10 -27 12 -45 16 -7 27 -42 25 -21 33 -35 38 -12 38 -21 49 -18 64 -32 62 -38 82 -22 94 46 71 68 -36Z",
                "a88179",
                o=0.89,
            )
            draw("M-96 1Q-76 18 -75 51L-78 55 -70 63 -60 94 -48 111 -85 104 -104 45Z", W)
            draw("M-91 -7L-73 4 -80 22 -80 15 -87 14Z", "3f3443")
            sl(
                "M-89 -1L-82 18 -76 25M-74 28L-60 37M-70 61L-62 69M-13 21L32 41M-14 35L8 46M-25 65L-51 86",
                D,
                1.26,
            )
            teeth((-17, 69), (-29, 87), 46, -79, 19, 1.14, D, 0.82)
            teeth((22, 59), (62, 52), 26, -120, 21, 1.24, D, 0.75)
            teeth((-83, 16), (-76, 33), 11, 33, 9, 1.14, D, 0.7)
        sl("M-85 6L-81 30 -86 56 -76 61 -77 66 -71 70 -73 75 -68 78 -62 98 -52 98", W, 2.8)
        # concha, helix and lobe are prominent at this angle
        draw(
            "M-44 17Q-43 -13 -29 -11Q-16 -7 -19 13L-18 29 -25 43Q-32 50 -38 41L-41 26Z",
            "d9b4a0",
            B,
            1.92,
        )
        draw("M-40 22L-42 12 -36 2 -32 0 -25 4 -25 12 -31 23 -27 29 -30 37 -37 34Z", "845d57")
        sl(
            "M-41 20L-39 7 -33 2 -27 5 -27 11 -34 18 -31 23M-29 18L-31 28 -26 30 -32 34 -36 31M-38 37L-33 41",
            B,
            1.67,
        )
        # combed nape
        draw(
            "M-102 -46L-112 -101 -67 -151 64 -144 119 -97 111 -38 94 2 82 46 54 35 43 40 20 32 11 36 -5 26 -18 34 -21 -8 -39 -14 -52 24 -66 -6 -88 -14Z",
            grad(-77, 3, 77, -29, "bba697", "7e7372", "c3bcad", "72666c"),
            B,
            2.1,
        )
        for j in range(6):
            y = 8 * j - 21
            cuts(
                (-21, y + 9, 93 - j, y, 1.62, -12),
                (-19, y + 12, 78 - j, y + 9, 1.09, -7),
                (-21, y + 14, 65 - j, y + 11, 0.76, -6),
                c=D,
                o=0.89,
            )
        teeth((9, 29), (83, 43), 16, -96, 39, 1.1, B, 0.69)
        d = p.F * 0.52
        q0 = draw(
            "M-54 7L-92 -21 -126 -15 -126 -32 -142 -73 -124 -62 -144 -99 -116 -75 -126 -135 -102 -112 -99 -157 -67 -119 -51 -174 -27 -141 31 -174 62 -139 128 -154 94 -111 154 -104 134 -76 175 -62 115 -39 148 -16 78 -6 101 9 44 -4 31 1 -21 -7 -30 -16Z",
            grad(-49, -128, 53, 15, "f7f3e8", "f8fbec", "e2d5ca", "beb4aa"),
            B,
            2.13,
        )
        for j in range(17):
            a = -167 + j * 10.37 + sin(d * 0.6 + j) * 2.34
            x, y = off(polar(165 + sin(j * 6.43) * 19, a), 25, -40)
            start = (mix(-59, 21, j / 16.0), -13 + sin(j * 22) * 6)
            cur = (x * 0.21 - 50 + 32 * j / 17, y * 0.43 - 34 + sin(3 * j) * 11)
            w = 19 + 8 * sin(j * 2.21)
            q = join(start, (*off(cur, -w, -5), x, y), (*off(cur, w, 17), *off(start, 16, 4))).close()
            draw(q, grad(*start, x, y, "bdb4ad", "e5e2d7", "fffef1"))
            sl(join(start, (*off(cur, -w, -5), x, y)), B, 1.14, 0.93)
            sl(join((x, y), (*off(cur, w, 17), *off(start, 16, 4))), D, 0.91, 0.82)
            slash(start, ip(cur, (x, y), 0.71), -11, 1.19, "716b6f")
            slash((x, y), ip(start, cur, 0.48), 8, 2.13, W)
        cuts(
            (-59, -7, -78, -51, 1.26, -5),
            (-50, 9, -64, -26, 1.34, 4),
            (-115, -18, -103, -53, 1.72, -11),
            (-14, -13, 88, -19, 1.6, -17),
            (-8, -16, 83, -33, 1.04, -14),
            (-49, -8, -69, 4, 1.0, 3),
        )
        sl("M-140 -67L-129 -39 -118 -26 -111 -16M-125 -48L-125 -19 -90 -24", W, 3.7)


def jacket(q, k):
    x, y = q.top(1)
    a = q.tilt + q.a
    # Near sleeve, shoulder and trapezius. Pull up the lower ribcage on the recoil.
    with tr(x, y, 1.05, a * 0.68):
        draw(
            "M-180 -59Q-35 -131 45 -108Q158 -62 184 47L154 267 117 301 119 338 81 371 -92 352 -177 340 -164 326 -182 301 -171 293 -187 261 -214 222 -240 174 -193 86Z",
            grad(109, 76, -123, 354, "05050a", "15121c", "0a0a10", "15141d"),
            B,
            3.89,
        )
        draw(
            "M-42 -54L34 -63 86 -10 60 -22 17 -17 67 4 19 5 -112 86 -91 44 -111 42 -201 127 -169 56Z",
            "1c1d27",
        )
        draw(
            "M113 38L106 89 76 146 95 109 -125 276 -91 255 -143 293 -24 260 -156 348 -114 344 -152 396 44 293 113 231Z",
            "030309",
        )
        cuts(
            (-184, 286, 59, 131, 6.0, 61),
            (-141, 297, -24, 243, 4.3, 16),
            (-150, 352, -50, 321, 3.7, 12),
            (-163, 197, -12, 101, 3.1, -21),
            (178, 88, 123, 11, 2.5, -6),
            (-179, -36, 15, -79, 2.7, -34),
            (-93, 17, 53, -24, 2.4, -32),
            (-177, 266, -64, 214, 3, 5),
            (-166, 308, -121, 289, 1.9),
            (-205, 184, -148, 149, 2.76, -17),
            c="414351",
            o=0.69,
        )
        teeth((-53, -62), (46, -62), 47, 17, 27, 1.47, "47464e", 0.48)
        teeth((-174, 277), (-149, 293), 139, -17, 18, 2.07, "555561", 0.47, 73)
        teeth((151, 188), (132, 223), 98, -126, 29, 2.47, "4e4d5b", 0.53, 35)
        sl(
            "M-143 -59Q-67 -118 14 -109L54 -98 123 -40M96 217L71 240 31 257M-123 112L-31 71",
            "d6d5cd",
            1.46,
            0.59,
        )


def afterimage(start, end, elbow, i, t, power, k):
    # The half-toned speed brush is only present along the path just travelled.
    rd = random.Random(int(t * 2) * 123 + 43 + i)
    pathangle = angle(start, end)
    dist0 = dist(start, end)
    if dist0 < 2 or power < 0.03:
        return
    length = cl(dist0, 190, 970)
    with tr(*start, 1.0, pathangle):
        if i == 0:
            loft = -32
        else:
            loft = 55
        k0 = 1 - 0.58 * k
        for j in range(76):
            x = rd.uniform(-48, 45)
            y = rd.uniform(-59, 56)
            z = rd.uniform(0.17, 1.22)
            w = rd.uniform(1, 6.1)
            c = (
                rd.choice(("efe4cb", "eadcca", "f7f1e4", "d2bda4", "bca991", "fffefa"))
                if abs(y) < 45
                else rd.choice((B, D, "c1b4a3", "ada294", "6f5956"))
            )
            y1 = y * rd.uniform(0.71, 1.16) + z * rd.uniform(-21, 21)
            if j % 4 == 0 and x < 5:
                x -= 21
            slash(
                (x, y),
                (x + length * z, y1),
                loft * 0.89 * (1 - z) + rd.uniform(-9, 9),
                w * 1.39,
                c,
                power * rd.uniform(0.17, 0.61) * k0,
            )
        for j in range(16):
            x = rd.uniform(-81, 121)
            y = rd.uniform(-88, 81)
            slash(
                (x, y),
                (x + rd.uniform(29, 218), y + rd.uniform(-4, 4)),
                3,
                rd.uniform(0.86, 1.9),
                B,
                0.63 * power,
            )


def fist(s, q, i, t):
    from crossing import targetable, striker, armcel, gradekey

    tm, arm, x, y, r = targetable(t, i)
    c = q.hand(i)
    el = q.limb(i)
    a = q.top(i)
    prev = striker(t - 0.31).hand(i)
    sp = dist(prev, c)
    hit = cl(1 - (abs(t - tm) - 0.16) / 0.25)
    rd = random.Random(31 + int(t * 2) + i)
    e = ip(el, a, 0.4)
    if i == 1:
        # connecting cuff of the near arm
        with tr(*a, 1.0, angle(a, el) - 180):
            draw(
                "M73 -82Q24 -142 -105 -77L-149 -72 -179 -57 -178 -32 -199 -2 -190 51 -140 64Q-19 139 81 82Z",
                grad(-9, -47, 32, 88, "1f1c25", "09090e", "171521", "090711"),
                B,
                2.8,
            )
            teeth((-173, -33), (-164, 12), 111, 7, 13, 2.3, "4c4b57", 0.44, 45)
    if sp > 22:
        with cel(0.32 * cl(sp / 121), 5.7):
            armcel(striker(t - 0.36), i, 0, "dayrim", "fff8e8", 1, 2.7, 0.05)
    # stretch the frame only along the leading hand and forearm
    with cel(0.99, 0.39 + 5.11 * cl(sp / 171) * (1 - hit * 0.89)):
        armcel(q, i, 0, gradekey("snow", "tan", 0.49), "f1ffff", 1, 2.7, 0.047)
        with tr(*c, 1, angle(c, el)):
            draw(
                "M-49 -29L-5 -52 29 -49 94 -36Q172 -43 242 -31L113 -21 86 -2 106 19Q201 56 43 32L-12 45 -50 13Z",
                "ecdbc5",
                o=0.34,
            )
    afterimage(c, e, el, i, t, cl(sp / 117, 0.54, 1), hit)
    # tracing accents around the wrist scar
    if i == 1:
        with tr(*a, 1.0, angle(a, el) - 180):
            draw("M-181 -56Q-61 -114 38 -92L67 -51 19 -68Q-134 -42 -168 -21L-204 -7Z", "05050d", o=0.74)
            draw("M-180 61Q-43 101 72 29L48 66 -64 97 -168 74Z", "0c0b14", o=0.84)
            cuts(
                (-183, -51, -7, -91, 3.9, -36),
                (-182, -31, -73, -77, 2.7, -19),
                (-149, 57, 38, 61, 4.5, 44),
                (-172, 51, -58, 67, 2.9, 19),
                (-181, -16, -129, -44, 4.0, -12),
                c="575662",
                o=0.73,
            )
            teeth((-158, -48), (-131, -62), 102, 1, 17, 2.03, "474953", 0.61)
            teeth((-172, 51), (-45, 76), 45, -154, 33, 1.7, "6d6973", 0.47)
    with tr(*c, 1.0, angle(c, el)):
        cuts(
            (-54, -33, -29, -53, 3.0, -4),
            (-49, 31, -22, 49, 2.8, 7),
            (-49, -15, 39, -28, 2.8, -16),
            (-42, 11, 74, 6, 2.9, 14),
            (-39, 22, 27, 38, 2.41, -6),
            (-14, 47, 124, 41, 3.3, 7),
            (39, -31, 218, -37, 2.78, -8),
            (38, 19, 226, 31, 2.51, -5),
            (21, -33, 112, -22, 2.7, -12),
            c=D,
            o=0.43 + hit * 0.5,
        )
        teeth((131, -27), (140, 1), 93, 165, 13, 1.2, T, 0.76, 45)
        for j in range(24):
            r0 = rd.uniform(-63, 53)
            x = rd.uniform(-53, 82)
            slash(
                (x, r0),
                (x + rd.uniform(26, 201), r0 + rd.uniform(-14, 18)),
                rd.uniform(-9, 9),
                rd.uniform(1.07, 3.8),
                rd.choice((B, D, "ebdfcc", "f6e8d1")),
                rd.uniform(0.28, 0.76),
            )
    if hit > 0.1:
        glow(*c, 109, "effffe", hit * 0.38, 84)
        for j in range(29):
            r0 = rd.uniform(62, 172)
            a = rd.uniform(71, 274)
            z = add(c, polar(r0, a))
            taper(z, add(z, polar(rd.uniform(6, 115), a - 5)), rd.uniform(1.09, 5.2), B, 0.86 * hit)
