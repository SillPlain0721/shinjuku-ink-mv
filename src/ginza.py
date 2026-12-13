"""第 5 幕 ｜ 路口急停。"""

import random
from blocking import gojo_pose, airspeed, keyact
from boundary import fixedrays
from celluloid import dust, gradekey
from choreo import pose, put
from district import hail
from lens import cel, plane
from metropolis import face4
from paint import cl, draw, fill, glow, grad, oval, pulse, seg, sm, tr
from pavement import centeractor, plumetrail
from repel import concussion
from studio import track
from weather import cloud, halo, iceflare, texturize

flint = ("080b13", "1c1e24", "393f41", "777978", "acb2ad", "e6eadc")


def boulevard(s, x=867, y=268, z=0, a=0, red=0, wet=0.27, roll=1, bright=0.64, n=1):
    cs, p1, p2, p3, p4, p5 = (
        flint if not red else ("030204", "0a0105", "26050c", "551117", "aa141f", "ffa5a9")
    )
    with plane(s, 0):
        fill(grad(621, -61, 633, 604, p4, p5, p2))
        with tr(x, y, 1.0, a * 0.49):
            for j in range(13):
                r = random.Random(j * 33 + 51)
                w = r.randint(77, 198)
                xx = -737 + 121 * j
                h = r.randint(336, 621)
                yy = 44 - r.randint(-3, 16)
                face4(
                    [(xx - 14, -h), (xx + w + 14, -h - 13), (xx + w, yy), (xx, yy + 4)],
                    "grey" if not red else "carmine",
                    j + 12,
                    7 + j % 5,
                    23 + j % 6,
                    2 * j % 9,
                    j % 2,
                )
            if not red:
                glow(-28, -141, 603, "f4f8fb", 0.71, 419)
            glow(117, -7, 217, p5, 0.37 if not red else 0.17, 211)
        texturize(s, 0.18, 98)
    with plane(s, 1):
        # All street marks share the same point at infinity.
        with tr(x, y, 1.0, a, roll):

            def at(x0, l, height=0):
                return (x0 * l, (156 - height) * l)

            def quad(x1, x2, lo, hi, h=0):
                return [at(x1, lo, h), at(x2, lo, h), at(x2, hi, h), at(x1, hi, h)]

            draw(
                [(-1533, 23), (1488, 23), (1613, 1564), (-1591, 1564)],
                grad(0, -21, -31, 622, p3, p2, p1, cs),
            )
            # Road centerline, curbs, storm-drain, pedestrian zebra, pavement seams.
            draw(quad(-378, 378, 0.17, 7), grad(-9, 26, -108, 543, p2, cs, p2, p1), cs, 1.0)
            draw(quad(-2.3, 2.3, 0.2, 7.0), "ddd2ae" if not red else "de3032", o=0.36)
            for d in (-1, 1):
                draw(quad(256 * d, 732 * d, 0.21, 7.0), grad(37, 12, 31, 781, p3, p2, p2, p1), cs, 0.7)
                draw(quad(251 * d, 258 * d, 0.21, 7.0), p4, o=0.68)
                draw(quad(244 * d, 247 * d, 0.21, 7.0), p5, o=0.41)
                draw(quad(262 * d, 267 * d, 0.21, 7.0, 3), p1, o=0.78)
                draw(quad(314 * d, 439 * d, 0.21, 7.0), p4, o=0.29 + 0.21 * d)
                for i in range(23):
                    distance = z + 0.065 + i * 0.1125
                    if distance <= 0.09:
                        continue
                    aa = 1 / distance
                    if aa > 6.1:
                        continue
                    seg(*at(268 * d, aa), *at(620 * d, aa), p1, cl(aa * 1.23, 0.56, 5.3), 0.76)
                    if i % 5 == 1:
                        draw(quad(261 * d, 284 * d, aa, 1 / (distance + 0.043)), p1)
                        for j in range(7):
                            ss = 1 / (distance + 0.006 * j)
                            seg(*at(262 * d, ss), *at(281 * d, ss), p3, 1.16)
                for i in range(8):
                    l = z + 0.03 + 0.51 * i
                    if l < 0.12:
                        continue
                    draw(quad(120 * d, 124 * d, 1 / (l + 0.28), 1 / l), p4, o=0.57)
            for g in (0.0, 1.23, 2.51):
                L = z + g + 0.043
                if L > 0.094:
                    for j in range(-8, 9):
                        draw(
                            quad(26 * j - 6.0, 26 * j + 6.0, 1 / (L + 0.133), 1 / L, 1.0),
                            p5,
                            o=0.56 if not red else 0.14,
                        )
                    draw(
                        quad(-228, 228, 1 / (L + 0.173), 1 / (L + 0.181)),
                        p5,
                        o=0.43 if not red else 0.12,
                    )
            # Staggered corner blocks; glazing, recessed entrances, mullions and drain pipes.
            for side in (-1, 1):
                front = side * 424
                for i in range(4, -1, -1):
                    Z = z + (0.011 if side < 0 else 0.13) + (-0.45, 0.41, 1.52, 2.28, 3.19)[i]
                    ne = 1.0 / max(0.137, Z)
                    fa = 1.0 / max(0.15, Z + (0.77, 0.94, 0.56, 0.74, 0.8)[i])
                    if (
                        fa >= ne - 0.001
                        or (side > 0 and fa * 424 > 1231)
                        or (side < 0 and fa * 424 > 1648)
                    ):
                        continue
                    h = 913 if i != 2 else 1477
                    xx = front + side * (21 + 16 * i % 3)
                    wallbase = at(xx, ne)
                    wallend = at(xx, fa)
                    if ne < 3.2:
                        f0 = xx + side * 717
                        wings = [at(xx, ne, h), at(f0, ne, h), at(f0, ne), wallbase]
                        face4(
                            wings,
                            "grey" if not red else ("phantom" if side > 0 else "carmine"),
                            41 + side * 3 + i,
                            14,
                            21,
                            3 if side > 0 else 6,
                            0.23,
                            1,
                            0.91,
                        )
                        if side > 0:
                            for k in range(8):
                                m = 19 + k * 48
                                draw(
                                    [
                                        at(xx, ne, m),
                                        at(f0, ne, m),
                                        at(f0, ne, m + 31),
                                        at(xx, ne, m + 31),
                                    ],
                                    p5,
                                    o=(0.94 if red else 0.76) if i <= 1 else 0.21,
                                )
                    q = [at(xx, ne, h), at(xx, fa, h), wallend, wallbase]
                    normal = "day" if i == 0 and side < 0 else "grey" if side > 0 else "iron"
                    key = normal if not red else ("carmine" if side < 0 or i > 1 else "phantom")
                    face4(
                        q,
                        key,
                        65 + side * 11 + i,
                        17,
                        19,
                        (i + side + 1) % 8,
                        0.2 if side < 0 else 0,
                        1,
                        1.33,
                    )
                    if i <= 2:
                        for j in range(9):
                            h2 = 7 + 61 * j
                            draw(
                                [
                                    at(xx, ne, h2),
                                    at(xx, fa, h2),
                                    at(xx, fa, h2 + 17),
                                    at(xx, ne, h2 + 17),
                                ],
                                cs,
                                o=0.86,
                            )
                            seg(*at(xx, ne, h2 + 16), *at(xx, fa, h2 + 16), p4, 1.6, 0.74)
                            if (i == 1 and side > 0) or (i == 0 and side < 0):
                                draw(
                                    [
                                        at(xx, ne, h2 + 17),
                                        at(xx, fa, h2 + 17),
                                        at(xx, fa, h2 + 57),
                                        at(xx, ne, h2 + 57),
                                    ],
                                    grad(*at(xx, ne, h2), *at(xx, fa, h2), p4, p5, p4),
                                    o=0.68 if not red else 0.39,
                                )
                        for j in range(22):
                            a0 = j / 22
                            l = 1 / (a0 / fa + (1 - a0) / ne)
                            seg(*at(xx, l), *at(xx, l, h), p1, l * (2.8 if j % 3 == 0 else 1.2), 0.87)
                            if j % 4 == 0:
                                seg(*at(xx + 2, l), *at(xx + 2, l, h), p5, l * 1.21, 0.27)
                        at0 = at(xx - 11 * side, fa)
                        seg(*at0, *at(xx - 11 * side, fa, h), cs, 7.1 * fa, 0.96)
                        seg(*at(xx - 9 * side, fa), *at(xx - 9 * side, fa, h), p4, 1.81 * fa, 0.83)
            if not red:
                glow(-2, -9, 396, "eceadc", 0.43 * bright, 271)
                glow(321, -321, 339, "edffff", 0.7 * bright, 697)
                if wet > 0.02:
                    glow(213, 365, 135, "ffffff", 0.43 * wet, 457)
            else:
                glow(393, 3, 416, "fd1228", 0.62, 389)
                glow(411, 351, 337, "f6040c", 0.61, 152)
                fill(grad(-172, 721, -26, 1, ("5d090d", 0.27), ("cb081b", 0.26), ("5c0005", 0.19)))
        texturize(s, 0.133 if not red else 0.19, 91)


# 镜头 098 · 路口急停。60 fps 第 3906 至 3933 帧。
def skid(s):
    t = s.F
    u = sm(1953, 1958)
    v = sm(1959, 1967)
    rush = pulse(1954.4, 1.51)
    x, y, k, a = track(
        1953,
        (-133, 164, 1.21, -29),
        1955,
        (-39, 71, 1.2, -24),
        1957,
        (4, 16, 1.09, -14),
        1960,
        (8, 0, 1.01, -5.9),
        1963,
        (-11, 8, 0.99, 4.1),
        1967,
        (-93, -38, 1.19, 26.4),
    )
    s.lens(x, y, k, a, 1.61, 1.12)
    s.blur(
        -58 * rush - 26 * v,
        26 * rush - 14 * v,
        -0.154 * (1 - u) - 0.037 * u,
        -3.1 * rush + 1.84 * v,
        821,
        294,
    )
    s.vign = 0.23
    s.edge = 0.54
    s.grain = 0.51
    s.bloom = 0.4
    s.tone = 0.16
    s.bgblur = 2.63
    s.midblur = 1.17 + 2.81 * v
    movement = -0.065 + (t - 1953) * 0.049
    boulevard(s, 818 + 86 * u + 117 * v, 241 + 35 * u + 36 * v, movement, a * 0.47, 0, 0.71, 1.0, 0.95)
    with plane(s, 1):
        x0 = 802 + 87 * u + 124 * v
        y0 = 247 + 44 * u + 45 * v
        fill(
            grad(
                -12,
                46,
                377,
                786,
                ("e5f2fa", 0.24),
                ("e1e4de", 0.113),
                ("e5e8eb", 0.19),
                ("ced2d9", 0.063),
            )
        )
        zz = sm(1953, 1960)
        for j in range(6):
            d = j * 19
            cloud(
                x0 + d - 92,
                y0 + 11.0 - 32 * zz,
                158 - 78 * zz,
                0.97 - 0.46 * v,
                "161823",
                "aeb2a6",
                882 + j,
                j * 64 + zz * 43,
            )
        if t < 1958.5:
            r = 287 * (1.0 - 0.64 * zz)
            concussion(
                s,
                x0 - 91,
                y0,
                r,
                zz * 1.3,
                ("932719", "ffc001", "ffffa9", "ffffef"),
                116,
                sm(1958.1, 1954.6),
            )
            glow(x0 - 84, y0, 387, "ffac0c", 0.91 * sm(1957.5, 1954.2))
            halo(s, x0 - 94, y0, r * 1.21, "ffdf51", 0.81 * (1 - u), 0.93, 0.93 * (1 - u))
            fixedrays(s, x0 - 84, y0, 83, 1157, 0.44, 0.65 * (1 - u), "ffcb77", 41, 631)
        hail(s, (x0, y0), 142, 0.07 + 0.41 * s.u, 1.0, 763, "grey", 279, 1.0, (-171, 96), 29, 0.46)
        glow(1129, 26, 461, "fafcfc", 0.52, 411)
    xx, yy, z, ang = track(
        1953,
        (918, 507, 0.61, -41),
        1954,
        (621, 484, 1.01, -11),
        1956,
        (501, 391, 0.84, -5),
        1959,
        (472, 415, 0.96, 1.7),
        1962,
        (399, 419, 1.19, -2.2),
        1964,
        (186, 453, 1.51, 2),
        1967,
        (-291, 482, 2.11, 7),
    )
    q = pose(
        1953,
        gojo_pose(
            (417, 342, 0.589, -0.61, 482, 465, -18),
            (409, 290, 7, 2, 0.94),
            (313, 337, 301, 256, 1.0, -13, "guard", 2),
            (511, 339, 524, 257, 1.0, -4, "grip", 2),
            (371, 498, 397, 631, 8, 1.0, -1),
            (612, 422, 701, 495, 19, 1.11, 1, 1.03, 1),
            wind=-86,
            back=True,
            twist=-4,
            seat=-0.41,
            rag=0.67,
        ),
        1958.2,
        gojo_pose(
            (383, 368, 0.606, -0.61, 454, 487, -13),
            (366, 313, -14, 2, 1.03),
            (307, 440, 294, 513, 1.0, 192, "fist", 2),
            (507, 383, 482, 336, 0.99, -37, "grip", 2),
            (373, 552, 317, 644, -5, 1.06, -1),
            (598, 472, 711, 568, 17, 1.1, 1, 1.11, 1),
            wind=-73,
            back=True,
            twist=-8,
            seat=-0.67,
            rag=0.67,
        ),
        1962,
        gojo_pose(
            (363, 352, 0.621, -0.61, 427, 487, -15),
            (345, 299, -12, 2, 1.04),
            (295, 432, 279, 512, 1.0, 185, "fist", 2),
            (493, 374, 452, 321, 1.0, -44, "fist", 2),
            (336, 535, 291, 628, -11, 1.04, -1),
            (576, 478, 694, 603, 13, 1.09, 1, 1.11, 1),
            wind=-37,
            back=True,
            twist=-11,
            seat=-0.57,
            rag=0.67,
        ),
        1967,
        gojo_pose(
            (356, 333, 0.632, -0.63, 415, 481, -13),
            (342, 274, -11, 2, 1.06),
            (253, 426, 233, 513, 1.04, 191, "fist", 2),
            (492, 332, 424, 288, 1.0, -52, "fist", 2),
            (315, 533, 282, 612, -14, 1.02, -1),
            (563, 471, 601, 599, 17, 1.1, 1, 1.1, 1),
            wind=-16,
            back=True,
            twist=3,
            seat=-0.47,
            rag=0.67,
        ),
        f=t,
        drag=0.17,
    )
    q = centeractor(
        put(q, tail=((-28, 9), (-141, 16), (-195, -17 - 36 * u), (-231, 71 - 31 * u))), xx, yy, z, ang
    )
    with plane(s, 2):
        with cel(0.61, 8):
            oval(xx + 36, yy + 186 * z, 133 * z, 29 * z, "0a0b13")
        keyact(
            s,
            q,
            key=gradekey("dayrim", "silver", 0.73),
            shade=0.19,
            side=1,
            edge=3.66,
            shine=1,
            rim="fffef7",
        )
        plumetrail(
            s,
            xx + 59 * z,
            yy + 158 * z,
            82 * z,
            7,
            138,
            0.56 * (1 - v),
            17,
            1,
            s.u,
            ("29323b", "bfbfbc"),
            1.64,
            0.38,
        )
    with plane(s, 3):
        airspeed(s, 72, -1, 0.19 + 0.22 * rush, -21, 0.34, "f3f3de")
        iceflare(s, 1119, 74, 351, 0.57, "f5faff", 373, 1, 0.34)
        dust(s, 162, 264, 0.86, 1.74, 0.58, "e8f4ff", 1.63, -27)
        if t < 1957:
            glow(614, 271, 644, "ffb84a", 0.62 * (1 - u))
        glow(77, 156, 693, "ebe5df", 0.28 * sm(1966, 1960), 616)
