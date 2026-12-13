"""第 3 幕 ｜ 凌空翻身、高架路面、逆光闪切等分镜。"""

import random
from blocking import gojo_pose, sukuna_pose, keyact
from boundary import cement
from celluloid import dust, windline
from choreo import pose, put
from district import hail
from energy import boltpaths
from lens import cel, plane
from math import cos, sin
from noir import WH
from paint import (
    add,
    cl,
    clip,
    draw,
    fill,
    glow,
    grad,
    ip,
    line,
    norm,
    off,
    oval,
    polar,
    pulse,
    rad,
    seg,
    sm,
    tr,
)
from pavement import centeractor, fractures, plumetrail
from pencil import sl, slash, teeth
from performers import focuspt
from studio import track
from weather import cloud, iceflare, sky, texturize

deepair = ("020e2a", "214877", "f9fbfa", "abc6e5", "fffbe7")


def prismghost(s, x, y, L=1, k=1, angle0=0, arcs=1):
    # Internal reflections. The pupil's polygon is offset towards the anti-solar point.
    if k < 0.003:
        return
    with tr(x, y, L, angle0):
        glow(0, 0, 331, "ffc799", k * 0.27)
        glow(0, 0, 122, "ffe3ae", k * 0.84)
        glow(0, 0, 49, WH, k)
        for j in range(12):
            d = 36 if j % 2 else 181
            if j % 3 == 0:
                d *= 1.27
            sail = polar(d, 27 + 30 * j)
            v = polar(14 if j % 2 == 0 else 6.7, 27 + 30 * j - 90)
            draw([v, sail, (-v[0], -v[1])], grad(0, 0, *sail, ("fffdda", 0.83), ("fffaee", 0)), o=k)
        oval(0, 0, 18, c="ffffff", o=k)
        for j, a in enumerate((0.22, 0.33, 0.51, 0.81, 1.16, 1.76, 1.87, 2.13)):
            u = (640 - x) * a / L
            v = (360 - y) * a / L
            r = (34, 56, 43, 7, 93, 13, 28, 73)[j]
            c = ("ff6b27", "f2b471", "aae5ac", "a6e5ff", "f0b5fe", "56affb", "36ff99", "edc150")[j]
            draw(
                [add((u, v), polar(r, h * 60 + j * 8)) for h in range(6)],
                rad(u, v, r, (c, 0.044), (c, 0.13), (c, 0.21)),
                o=k,
            )
            if j >= 5 and arcs:
                for l, col0 in enumerate(("ed6104", "e5f20c", "1aff14", "04dbff", "5558ff")):
                    slash(
                        (u - 12 + 4 * l, v + 13 + 3 * l),
                        (u + 13 + 3 * l, v - 16 + 3 * l),
                        7,
                        23,
                        col0,
                        0.28 * k,
                    )
        if arcs:
            for r, a, b in [(740, 9, 62), (912, 14, 45), (481, 35, 27)]:
                for j, col0 in enumerate(("eb2211", "ffc50a", "f2fd2b", "28ff88", "27daf7", "4091fe")):
                    rr = r + 5 - j * 4.04
                    pts = [polar(rr, a + h * b / 40) for h in range(41)]
                    for h in range(4):
                        line(
                            pts[h * 10 : h * 10 + 11],
                            col0,
                            9 + 1.3 * j,
                            k * (0.09, 0.21, 0.18, 0.07)[h] * arcs,
                        )
    focuspt(s, x, y, 192 * L, "fff6de", 1.42 * k, 0.99)
    focuspt(s, x, y, 133 * L, "fffdee", 1.0 * k, 0.41, 132 * L)


def highhop(t):
    a = gojo_pose(
        (604, 231, 0.43, 0.32, 627, 333, -7),
        (624, 194, 16, 0.85, 1),
        (549, 291, 559, 353, 1.0, 178, "fist", 2),
        (711, 291, 692, 350, 0.8, 179, "drive", 0),
        (571, 411, 603, 474, 17, 1.06, -1),
        (694, 387, 653, 428, 18, 0.91, 1),
        wind=-39,
        twist=-8,
        seat=0.31,
    )
    b = gojo_pose(
        (599, 211, 0.445, 0.61, 608, 308, 3),
        (638, 175, 26, 0.92, 1.04),
        (516, 249, 488, 315, 1.04, 209, "fist", 2),
        (674, 285, 707, 327, 0.88, 155, "fist", 0),
        (565, 374, 592, 453, -23, 1.07, 1, 1.0, 1),
        (691, 349, 633, 408, 41, 0.93, 1),
        wind=-79,
        twist=18,
        seat=0.74,
    )
    c = gojo_pose(
        (615, 275, 0.445, 0.21, 647, 346, -11),
        (648, 253, 17, 0.43, 1.14),
        (498, 258, 471, 306, 0.94, 194, "drive", 0),
        (679, 332, 657, 392, 1.22, 181, "punch", 2),
        (575, 381, 567, 472, 3, 1.1, -1, 1.12, 1),
        (691, 420, 706, 476, 16, 0.87, 1),
        wind=54,
        twist=18,
        seat=0.34,
    )
    return pose(1211, a, 1216, b, 1220, c, f=t, lead=0.26, drag=0.31)


def upview(t):
    a = sukuna_pose(
        (749, 349, 0.91, -0.68, 561, 481, 26),
        (819, 301, 26, 2, 1.06),
        (546, 241, 400, 289, 1.24, 242, "drive", 2),
        (720, 501, 824, 532, 0.88, 117, "fist", 0),
        (345, 635, 297, 767, 6, 1.3, -1),
        (763, 566, 732, 777, 4, 1.4, 1),
        wind=-51,
        twist=25,
        back=True,
        seat=-0.3,
        lift=0.12,
    )
    b = sukuna_pose(
        (751, 334, 0.99, -0.31, 652, 481, 21),
        (824, 303, 11, 2, 1.03),
        (597, 183, 466, 212, 1.28, -112, "punch", 2),
        (767, 516, 904, 579, 0.92, 126, "fist", 0),
        (427, 657, 377, 774, 9, 1.19, -1),
        (796, 703, 857, 829, 11, 1.26, 1),
        wind=-64,
        twist=35,
        back=True,
        seat=0.23,
        lift=0.28,
    )
    return pose(1209, a, 1213, b, 1216.8, a, 1220, b, f=t, drag=0.28, lead=0.27)


# 镜头 048 · 凌空翻身。60 fps 第 2418 至 2439 帧。
def apex(s):
    t = s.F
    a = sm(1209, 1213)
    v = sm(1218, 1220)
    s.lens(29 - 47 * a, 23 * a, 1.05 - 0.03 * a, -3.9 + 3.1 * a, 0.51)
    s.tone = 0.14
    s.grain = 0.62
    s.vign = 0.16
    s.edge = 0.41
    s.bloom = 0.37
    j = pulse(1211, 1.48) + pulse(1213, 0.56)
    s.blur(3, 46 * j + 67 * v, 0.021 * j, -0.36 * v)
    with plane(s, 0):
        sky(s, deepair, -219, -286 + 146 * a, 1, 0, 1.052, None, 0.21, -0.102, 331)
        glow(1181, 913, 793, "fffbee", 0.61)
        fill(
            grad(
                29, 35, 121, 713, ("165499", 0.39), ("518be3", 0.38), ("fffef4", 0.76), ("ffffff", 0.66)
            )
        )
        glow(485, 511, 762, "fff9dd", 0.23, 271)
    with plane(s, 1):
        dust(s, 466, 16, 0.83, 3.59, 0.7, WH, 0.91, -78)
        if t > 1211.3:
            x, y, k, ang = track(
                1211.6,
                (1010, 952, 1.8, -17),
                1213,
                (861, 395, 0.83, -11),
                1215,
                (806, 196, 0.56, 1),
                1217,
                (772, 114, 0.49, 4),
                1219,
                (758, 141, 0.59, 11),
                1220,
                (740, 236, 1.25, 24),
            )
            q = centeractor(highhop(t), x, y, k, ang)
            with cel(1.0, sm(1215, 1213) * 4.4 + 1.1):
                keyact(s, q, key="snow", edge=1.47, side=-1, shade=0.16)
    with plane(s, 2):
        q = centeractor(upview(t), 572 - 71 * v, 551 + 120 * a - 141 * v, 1.08 - 0.19 * v, -13 * v)
        keyact(s, q, key="shade", side=-1, edge=5.33, blue=0.34, shade=0.11)
        if v:
            for d in [-1, 1]:
                for r in range(11):
                    yy = round(861 - (226 - r * 14) * v)
                    xx = 627 + d * (469 - r * 42)
                    seg(xx, yy, xx, 733, "1a2831", 4.9 * v)
    with plane(s, 3):
        prismghost(s, 218, 119 * a - 94, 0.98, 0.93 * sm(1209.5, 1212), -1.4 + 3 * v, 0.85)
        dust(s, 86, 4, 2.01, 1.37, 0.57, WH, 1.26, -63)


def asphaltstage(s, h=180, offx=857):
    # Horizon, expansion joints and aggregate completely drawn on the page. Use inverse depth to space posts.
    x0 = offx
    with tr(0, h):
        dim = "172128"
        con = "aea99a"
        shell = "d9d5c2"
        draw(
            [(-421, 0), (1790, 0), (1790, 984), (-421, 984)],
            grad(-44, 0, 141, 785, "faf5dc", "b6ae98", "777064", "655e53", "2e2e30"),
        )
        with clip([(-425, 0), (1810, 0), (1810, 926), (-425, 926)]):
            cement(s, ("1d232b", "746f63", "e4dac4"), -272, -111, 1.26, 0, 774, 0)
            fill(grad(613, 0, 821, 452, ("fffcef", 0.8), ("d2cbb6", 0.17), ("1f222b", 0.16)))
            for k, n in enumerate(
                (-1291, -1003, -865, -606, -544, -226, -213, 0.4, 198, 242, 553, 694, 838, 975)
            ):
                xx = x0 + n
                draw(
                    [(x0, 0), (xx, 625), (xx + (0.7 if k == 6 else 16 + 35 * (k % 5)), 625)],
                    "e2dfcf" if k % 2 else "121b25",
                    o=(0.14, 0.27, 0.11)[k % 3],
                )
            for i in range(2):
                x1 = x0 - 254 - i * 21
                seg(x0, 0, x1, 653 - i * 5, dim, 1.68)
                seg(x0, 0, x1 + 4, 653 - i * 5, "f7f2db", 2.9, 0.53)
            for j in range(1, 15):
                y = 501 / (1 + j * 0.54)
                seg(-14, y, 1504, y - 13, "12161a", max(0.47, 2.41 - j * 0.47), 0.41)
                seg(-14, y + 2, 1504, y - 11, WH, 0.85, 0.34)
            seg(-73, 577, 1422, 514, dim, 3.8)
            seg(-73, 581, 1422, 518, shell, 1.69)
            rd = random.Random(1716)
            for i in range(550):
                y = rd.uniform(11, 609)
                g0 = y / 429
                x = rd.uniform(-69, 1377)
                dw = g0 * rd.uniform(0.8, 3.6)
                c = rd.choice(("171d20", "282726", "dfd7c2", "f9f1de"))
                dx = (x0 - x) * 0.106
                slash(
                    (x, y),
                    (x + dx * dw, y - rd.uniform(4, 24) * dw),
                    0.68,
                    dw,
                    c,
                    rd.uniform(0.11, 0.49),
                )
                if i % 7 == 1:
                    teeth(
                        (x, y),
                        (x + dw * 11, y - 0.11),
                        dw * 4,
                        -69,
                        6,
                        max(0.64, g0 * 1.2),
                        c,
                        0.68,
                        27 + i,
                    )
            for j in range(19):
                y = rd.uniform(158, 613)
                x = rd.uniform(-76, 1338)
                a = rd.uniform(0, 360)
                q = boltpaths((x, y), (x + cos(a) * 92, y + sin(a) * 47), 111 + j, 0.11, 3)
                line(q, dim, 1.09, 0.53)
        for d, w in [(-1, 963), (1, 733)]:
            with tr(x0, 0, d, 0, 1):
                # short crash barrier, zinc caps and their reflected light
                c = "464849" if d < 0 else "dcd5bf"
                for k, (y, y1, c0) in enumerate(
                    [
                        (0, 86, c),
                        (86, 156, "b5ad98" if d < 0 else "eae3cd"),
                        (156, 177, "313434"),
                        (177, 181, "fcfce9"),
                        (181, 211, "0b0c0e"),
                    ]
                ):
                    draw(
                        [(0, 0), (w * 2, y * 2), (w * 2, y1 * 2)],
                        c0,
                        "121716",
                        1.37,
                        0.29 if k == 4 else 1,
                    )
                seg(0, 0, w * 2, 7, WH, 5.44, 0.86)
                seg(0, 0, w * 2, 15, dim, 1.28)
                for i in range(17, -2, -1):
                    k = 1 / (1 + i * 0.31)
                    with tr(w * k, 0, k):
                        sl("M-5 0L-6 86 -9 144 -11 177 M1 0L-1 86 -5 147 -5 176", dim, 1.29, 0.82)
                        teeth((-13, 8), (-51, 7), 39, -100, 7, 1.38, dim, 0.53, 811 + i)
                        draw(
                            "M-16 0Q-39 -13 -10 -64L2 -67Q-15 -5 4 -3Z",
                            grad(-26, -29, 6, -26, "090c14", "424949", "989485", "202329"),
                            dim,
                            2.5,
                        )
                        seg(-18, 0, -7, -59, "d7d5bf", 1.82)
                draw(
                    [(0, -3), (w * 2, -126), (w * 2, -84)],
                    grad(0, -61, 2, -44, "eeefec", "aba99e", "faf9e9", "514f51", "191b18"),
                    dim,
                    1.9,
                )
                seg(0, -3, 2 * w, -121, "fff8e5", 2.69)
                for i in range(14):
                    k = 1 / (1 + i * 0.31)
                    with tr(w * k, 0, k):
                        draw("M-9 -40Q-16 -54 -6 -65L3 -66Q-5 -50 3 -41Z", "7d817d", dim, 1.81)
                        seg(-8, -62, -1, -62, WH, 1.8)
        glow(x0, 21, 423, "fffae5", 0.64, 163)


def leapin(t):
    down = gojo_pose(
        (761, 203, 0.44, -0.42, 769, 316, 2),
        (737, 166, -18, -0.28, 1.01),
        (640, 207, 669, 277, 0.89, 171, "fist", 0),
        (847, 271, 834, 327, 1.0, 197, "drive", 2),
        (673, 381, 702, 460, -31, 1.12, -1, 1.1, 1),
        (810, 369, 762, 424, -3, 0.88, 1),
        wind=85,
        twist=21,
        seat=-0.46,
    )
    crouch = gojo_pose(
        (767, 303, 0.506, -0.32, 778, 406, -9),
        (748, 272, -14, -0.42, 1.01),
        (679, 284, 621, 354, 0.87, 198, "fist", 0),
        (859, 351, 862, 414, 1.17, 181, "punch", 2),
        (702, 425, 682, 494, -5, 1.07, -1, 1.07, 1),
        (815, 439, 785, 491, 12, 0.89, 1),
        wind=84,
        twist=12,
        seat=-0.5,
        tail=False,
    )
    reach = gojo_pose(
        (723, 315, 0.49, -0.39, 739, 407, -3),
        (710, 291, -11, -0.21, 1.02),
        (639, 265, 573, 250, 0.96, -87, "fist", 0),
        (849, 264, 897, 294, 1.04, 104, "fist", 2),
        (673, 412, 692, 492, 0, 1.07, -1, 1.17, 1),
        (802, 431, 781, 491, 7, 0.97, 1),
        wind=107,
        twist=5,
        seat=-0.62,
        tail=False,
    )
    release = gojo_pose(
        (735, 252, 0.52, -0.42, 748, 377, -7),
        (706, 201, 1, -0.34, 1.03),
        (645, 294, 646, 374, 1.0, 184, "fist", 0),
        (838, 323, 849, 393, 1.07, 181, "punch", 2),
        (663, 428, 690, 496, -7, 1.14, -1, 1.14, 1),
        (794, 451, 779, 479, 6, 0.86, 1),
        wind=55,
        twist=8,
        seat=-0.49,
    )
    return pose(
        1222,
        down,
        1224,
        crouch,
        1229.1,
        crouch,
        1233,
        reach,
        1234,
        reach,
        1235.31,
        release,
        1237,
        down,
        lead=0.14,
        drag=0.4,
        delay=(0.15, 0.23),
    )


def spallring(s, x, y, k):
    # Fourteen shingles heave up in perspective. The fractured rim catches
    # a different side of the key from the floor inside the pit.
    if k < 0.02:
        return
    rd = random.Random(437)
    with tr(x, y, max(0.02, k), -1.4, 0.31 * max(0.02, k)):
        p0 = [polar(rd.uniform(169, 216), j * 360 / 15.0) for j in range(15)]
        p1 = [polar(rd.uniform(62, 113), (j + 0.23) * 360 / 15.0) for j in range(15)]
        draw(p0, "0b1011", "f3ead1", 6)
        for j in range(15):
            i = (j + 1) % 15
            r0, r1 = p0[j], p0[i]
            q0, q1 = p1[j], p1[i]
            fill0 = rd.choice(["736f63", "bcb6a6", "9c998f", "b1ab9f", "a8a492", "474640"])
            dy = -rd.uniform(13, 39)
            v0, v1 = off(r0, 4, dy), off(r1, -4, dy * 0.79)
            e0, e1 = off(q0, -7, 16), off(q1, 4, 11)
            mids = off(ip(v0, v1, 0.39), rd.uniform(-14, 11), -14)
            f = draw(
                [v0, mids, v1, e1, ip(ip(v0, v1, 0.53), ip(e0, e1, 0.3), 0.76), e0],
                grad(*v0, *q0, fill0, "726e64", "181912"),
                "161616",
                5,
            )
            seg(*v0, *mids, "f9f2de", 5, 0.85)
            seg(*mids, *v1, "e7e2d4", 3, 0.87)
            if j % 2:
                seg(*v1, *e1, "efe4d3", 3, 0.6)
            for h in range(5):
                aa = ip(v0, e0, rd.random())
                slash(aa, off(aa, -18, 13), 2.1, 3, "080b0b", 0.59)
        oval(17, 6, 61, 46, "060a0a")


def roadcut(s):
    t = s.F
    if t >= 1239:
        return bridge(s)
    a = sm(1220, 1224)
    b = sm(1234.8, 1237.61)
    c = sm(1238, 1240.7)
    blur0 = 0.61 * pulse(1220, 1.31) + pulse(1222.9, 1.78) + pulse(1235.9, 1.0) + c
    pan = 8 - 12 * a - 773 * c
    s.lens(
        pan,
        -61 * (1 - a) + 436 * b,
        1.03 + 0.06 * (1 - a) + 0.07 * b,
        -1 + 1.21 * a + 2.6 * c,
        0.61,
        3.6,
    )
    s.blur(-84 * c - 24 * (1 - a), -91 * blur0, 0.065 * blur0, 1.1 * c, 729, 397)
    s.grain = 0.69
    s.edge = 0.52
    s.vign = 0.28
    with plane(s, 0):
        sky(
            s,
            ("000822", "173668", "d9e3fb", "c6ddff", "ffffef"),
            -232,
            -153 + 31 * b,
            1,
            0,
            0.9 + 0.34 * b,
            None,
            0.113,
            0.02,
            412,
        )
        fill(grad(0, 64, 0, 186, ("061831", 0), ("38547b", 0.6)), 0.67)
    with plane(s, 1):
        with tr(-387 * c, 57 * (1 - a) + 253 * b):
            asphaltstage(s)
            texturize(s, 0.41, 3)
            glow(855, 179, 227, WH, 0.85, 64)
            iceflare(s, 854, 179, 176, 1.0, WH, 316, -1, 0.76)
            iceflare(s, 1011, 186, 75, 0.69, WH, 107, 1, 0.46)
            if t > 1222.61:
                m = sm(1222.71, 1224)
                fractures(
                    s,
                    688,
                    518,
                    261 * m + 75 * sm(1235, 1236.6),
                    413,
                    "040805",
                    "dad5bd",
                    0.29,
                    1,
                    12,
                    31,
                )
                spallring(s, 688, 521, m)
                with cel(0.53 - 0.31 * b, 6):
                    oval(723, 501, 93, 38, "000501")
                    draw(
                        [(703, 521), (821, 501), (1301, 889), (853, 902)],
                        grad(723, 521, 1031, 793, "000109", ("090909", 0.17)),
                        o=0.74,
                    )
                if t < 1238:
                    plumetrail(
                        s,
                        652,
                        505,
                        76,
                        9,
                        8,
                        0.66 * m * sm(1231, 1224),
                        3,
                        1,
                        a,
                        ("303338", "d5cfc1"),
                        2,
                        0.36,
                    )
    with plane(s, 2):
        if t < 1236.98:
            q = leapin(t)
            q = put(q, x=q.x - 37 * (1 - a) - 42 * b, y=q.y - 141 * (1 - a) - 921 * b, tail=False)
            keyact(s, q, key="backs", side=1, edge=2.74, shade=0.13, op=0.88)
            if t > 1222.84:
                hail(
                    s,
                    (693, 519),
                    69,
                    (t - 1222.76) * 0.071,
                    0.35,
                    959,
                    "asphalt",
                    1141,
                    0.96,
                    (-174, 4),
                    28,
                    0.19,
                )
        if t > 1235.3:
            hail(
                s,
                (701, 534),
                179,
                (t - 1235.62) * 0.19,
                0.81,
                559,
                "asphalt",
                540,
                1.0,
                (-163, -47),
                24,
                0.35,
            )
            plumetrail(
                s, 703, 461, 126, 9, 2, 0.93 * sm(1235, 1237), 7, 1, b, ("1c222b", "999991"), 1.42, 0.82
            )
            if t < 1237:
                windline(s, 123, 5, -84, 0.32, 974, WH, (11, 218), 1.43)
    with plane(s, 3):
        if t < 1225.33:
            x, y, k, ang = track(
                1220,
                (533, 462, 0.91, -9),
                1221,
                (477, 486, 0.69, -19),
                1222.4,
                (404, 495, 0.59, -23),
                1223,
                (338, 611, 0.89, -59),
                1224,
                (270, 845, 1.0, -89),
                1225.5,
                (121, 1372, 1.61, -116),
            )
            q = centeractor(upview(1216.8 - t + 1221.6), x, y, k, ang)
            with cel(1.0, 3.0):
                keyact(s, q, key="rooftop", blue=0.4, rim="ffffff", edge=2.43, side=1)
        dust(s, 122, 397, 0.96, 4, 0.61, WH, 3.5, -71)
        glow(855, 180 + 451 * b, 171, "fffceb", 0.68)
        if t >= 1236:
            glow(903, 543, 719, "70abff", 0.21, 281)


# 镜头 050 · 逆光闪切。60 fps 第 2474 至 2479 帧。
def sundog(s):
    roadcut(s)


# 镜头 049 · 高架路面。60 fps 第 2440 至 2473 帧。
def runway(s):
    roadcut(s)


def dangling(x, y, L=120, dx=18, w=11, k=0, ink0="050812", light="959b98"):
    end = (x + dx, y + L)
    pts = boltpaths((x, y), end, 71 + k, 0.027, 3)
    line(pts, ink0, w + 3.3)
    line(pts, light, w - 1.0)
    line([off(a, -w * 0.22, -1) for a in pts], "2b2924", w * 0.36)
    for j in range(max(2, round(L / 8))):
        u = cl(j * 8 / max(1, L))
        i = min(len(pts) - 2, int(u * (len(pts) - 1)))
        pt = ip(pts[i], pts[i + 1], u * (len(pts) - 1) - i)
        line([off(pt, -0.49 * w, -0.23 * w), off(pt, 0.4 * w, 0.21 * w)], ink0, max(1.3, w * 0.213))
    oval(*end, w * 0.46, w * 0.34, "b7c4be", ink0, 1.33)


def bridgebar(s, x=630, y=541, k=1, a=16):
    # A ragged edge down the bridge, exposing rebar in the pier.
    with tr(x, y, k, a):
        blk = "080a0d"
        dark = "171921"
        rim = "c2bca5"
        steel = "736c5e"
        cut = [
            (-512, 0),
            (466, 0),
            (465, 21),
            (439, 24),
            (455, 46),
            (413, 63),
            (421, 79),
            (444, 91),
            (432, 112),
            (390, 138),
            (427, 151),
            (426, 178),
            (401, 190),
            (366, 200),
            (296, 274),
            (-513, 275),
        ]
        draw(cut, grad(-20, 1, -47, 267, "fceac1", "989690", "656462", "343638", "11151d"), blk, 4)
        with clip(cut):
            for j in range(3):
                z = j * 127
                seg(-539, z + 8, 461, z + 8, dark, 5.3)
                seg(-539, z + 4, 488, z + 4, rim, 2.13)
            for j in range(13):
                xx = -544 + j * 84
                seg(xx, 0, xx, 269, blk, 1.22)
                seg(xx - 2.4, 0, xx - 2.0, 253, rim, 1.03)
                teeth((xx + 6, 11), (xx - 19, 16), 29, -88, 9, 1.21, blk, 0.77, j * 7 + 864)
                for m in (34, 96, 162, 221):
                    oval(xx + 26, m, 2, 1.61, blk)
                    oval(xx + 55, m, 2, 1.61, blk)
                slash((xx + 19, 14), (xx + 18, 92 + j * 2), 5, 4.41, steel, 0.63)
            for j in range(21):
                k0 = j * 12
                line(boltpaths((436, k0), (389 - j * 8, k0 - 141), j + 317, 0.161, 4), blk, 1.81)
        for j in range(6):
            dangling(
                352 + j * 17,
                29 + 21 * (j % 5),
                109 + j * 17,
                44 + 23 * sin(j),
                5.11,
                89 + j,
                blk,
                steel,
            )
        for j in range(42):
            xx = -517 + j * 24
            seg(xx, -116, xx, 0, blk, 4.2)
            seg(xx + 1.1, -109, xx + 1.5, -1, rim, 1.27)
            if j % 7 == 0:
                draw(
                    [(xx - 24, -1), (xx - 8, -12), (xx - 7, -116), (xx, -114), (xx + 1, 0)],
                    steel,
                    blk,
                    2.0,
                )
        draw(
            [(-512, -124), (470, -124), (470, -113), (-512, -113)],
            grad(0, -124, 0, -113, "fffdea", steel, dark),
            blk,
            2.16,
        )
        seg(-499, -127, 470, -127, "fffddd", 2.73)
        seg(-506, -1, 469, -1, "efe8cf", 3.11)
        seg(-502, 1, 468, 1, blk, 4.72)
        texturize(s, 0.49, 2)


# 镜头 051 · 越过护栏。60 fps 第 2480 至 2505 帧。
def bridge(s):
    t = s.F
    u = norm(1240, 1252, t)
    v = sm(1240, 1244)
    a = track(1239, -13, 1240, -8, 1242, 7, 1245, 14, 1252.5, 21)
    y = track(1240, 464, 1242, 513, 1244, 563, 1252.5, 684)
    x = track(1240, 783, 1242, 617, 1245, 578, 1252.5, 560)
    s.lens(56 * (1 - v) - 6 * u, 36 * (1 - v), 1.16 - 0.183 * v, 0.71 - 2.0 * v, 0.53)
    s.grain = 0.51
    s.edge = 0.5
    s.vign = 0.34
    s.bloom = 0.29
    s.tone = 0.23
    s.blur(-141 * (1 - v), 29 * (1 - v), -0.033 * (1 - v), 3 * (1 - v))
    s.soft = 3.1 * sm(1242, 1240)
    s.bloom = 0.29 + 0.13 * v
    s.midblur = 1.1
    s.foreblur = 1.52
    with plane(s, 0):
        sky(s, deepair, -215, -165, 1, 0, 1.0, (668, 571, 362, 0.91), 0.29, -0.086, 599)
        glow(693, 681, 461, "ffeece", 0.65)
        fill(grad(0, 19, 0, 663, ("001849", 0.69), ("004492", 0.36), ("9bceff", 0), ("ffffe7", 0)))
        cloud(105, 439, 179, 0.57, "13181a", "6d717b", 11)
    with plane(s, 1):
        bridgebar(s, x, y, 1.16 - 0.145 * v, a)
        for d in (-1, 1):
            bx = 656 + d * (580 - 13 * u)
            plumetrail(s, bx, 513, 199, 12, 44 + 3 * d, 0.91, 1, d, u, ("0f1317", "8c8677"), 1.01, 1.26)
            for j in range(3):
                cloud(
                    bx - d * j * 59,
                    611 - 124 * j + 41 * d - 77 * u,
                    296 - j * 43,
                    0.83,
                    "1b1e21",
                    "6d7477",
                    4 + j,
                    3 + 19 * u,
                    0.8,
                )
        dust(s, 850, 79, 0.91, 1.72, 0.82, WH, 1.05, -89)
        hail(s, (543, 532), 83, 0.261 + 0.39 * u, 0.61, 66, "asphalt", 339, 1.04, (-169, -23), 14, 0.19)
    with plane(s, 2):
        q = centeractor(
            highhop(1214.84 + u * 2.7),
            x - 115 - 19 * v,
            track(1240, 257, 1242, 259, 1244, 196, 1252, 128),
            0.59 + 0.13 * (1 - v),
            3.0 - 9 * u,
        )
        keyact(s, q, key="backs", edge=1.65, side=1, shade=0.11)
        q = sukuna_pose(
            (733, 281, 0.51, -0.86, 706, 394, 24),
            (719, 231, -7, -0.97, 0.99),
            (619, 304, 559, 269, 0.91, -65, "open", 0),
            (781, 346, 845, 373, 1.0, 138, "fist", 2),
            (603, 413, 638, 484, -37, 1.0, -1, 1.0, 1),
            (725, 484, 692, 562, 11, 1.0, -1),
            wind=73,
            lift=0.11 + 0.29 * u,
            twist=-6.0,
            seat=-0.73,
        )
        q = centeractor(
            q,
            x + 201 + 47 * v,
            track(1240, 212, 1242, 315, 1245, 425, 1252.5, 469),
            0.55 - 0.073 * u,
            -5 + 9 * v + 14 * u,
        )
        keyact(s, q, key="backs", rim="ffefd2", edge=1.39, side=-1, shade=0.06)
        dust(s, 120, 358, 1.1, 1.47, 0.77, WH, 1.24, -45)
    with plane(s, 3):
        for d in (-1, 1):
            for j in range(6):
                xx = 632 + d * (708 - (j % 2) * 141 + 42 * u)
                yy = 765 - 118 * j + 56 * d - 85 * u
                cloud(xx, yy, 313 - 24 * j, 0.97, "070b10", "5a5a59", 12 + j + 6 * d, 21 * u + 41 * j)
        dust(s, 116, 13, 1.56, 3.7, 0.63, "f4e6cf", 2.01, -84)
        prismghost(
            s, 639 - 9 * u, 389 - 66 * (1 - v), 0.76 + 0.52 * v, 0.39 + 0.66 * v, -11 + v * 2, 0.41
        )
        if t < 1244:
            # Fast pan through the rail and the column of smoke.
            a0 = sm(1239.99, 1243.72)
            with tr(431 + 191 * sm(1240.17, 1238.7) - 1152 * a0, 263 + 480 * a0, 1.47, -13):
                bridgebar(s, 4, 121, 1.39, 5)
                for j in range(5):
                    cloud(
                        364 + 27 * j,
                        498 - 137 * j,
                        232 + 46 * sin(j * 8),
                        0.95,
                        "050911",
                        "494c54",
                        j + 12,
                    )
            fill("051a31", 0.36 * (1 - v))
        glow(686, 497, 458, "ffdb9e", 0.16 * v)
        glow(763, 563, 379, WH, 0.18 * v)
        s.mark(818, 533, 342, "fff5e4", 0.24 * v)


# 镜头 052 · 桥下仰视。60 fps 第 2506 至 2523 帧。
def underdeck(s):
    t = s.F
    s.grain = 1.21
    s.tone = 0.66
    s.edge = 0.16
    s.vign = 0.28
    s.bloom = 0.17
    s.lens(0, 0, 1.03, 0, 0.46)
    x, y, z = track(
        1253,
        (269, -826, 1.29),
        1255,
        (229, -251, 1.05),
        1257,
        (116, 7, 1.0),
        1259,
        (86, 89, 0.99),
        1260,
        (51, -298, 0.97),
        1261.5,
        (24, -751, 0.97),
    )
    rd = random.Random(445)
    with plane(s, 0):
        fill(grad(0, 0, 6, 729, "ffffff", "ffffff", "dcdbdc", "5e5d5c", "121315", "28292d"))
        fill(grad(0, 20, 9, 612, ("ffffff", 0.77), ("a9a9a9", 0)), 1 - sm(1256, 1259))
        texturize(s, 0.27, 124)
    with plane(s, 1):
        glow(113, 395, 431, WH, 0.17)
        for j in range(13):
            cloud(
                133 * j - 73,
                680 + 51 * sin(0.3 * t + j),
                136,
                0.22,
                "0c0d0d",
                "ababab",
                j + 6,
                -14,
                1.29,
            )
    with plane(s, 2):
        with tr(x, y, z, -5):
            ink0 = "040606"
            light = "d1d2d0"
            grey = "666868"
            # Cross-beams in extreme perspective
            draw(
                [(-394, -263), (1340, -329), (1424, -51), (312, 223), (42, 309), (-398, 131)],
                grad(62, -198, 81, 342, ink0, "575a5b", "9c9f9f", "05080a"),
                ink0,
                6.0,
            )
            for j in range(12):
                x0 = j * 116 - 119
                y0 = 251 - j * 22
                q = (x0 - 511, y0 - 262)
                seg(*q, x0, y0, ink0, 7.1)
                seg(q[0], q[1] + 4, x0, y0 + 4, grey, 3.17)
                teeth((x0 - 208, y0 - 105), (x0 - 23, y0 - 7), 37, 59, 27, 1.35, ink0, 0.8, 34 + j)
            for i in range(3):
                xx = i * 459 + 18
                yy = 249 - 83 * i
                draw(
                    [
                        (xx - 601, yy - 322),
                        (xx - 539, yy - 327),
                        (xx + 69, yy - 15),
                        (xx + 53, yy + 47),
                        (xx, yy + 55),
                        (xx - 601, yy - 265),
                    ],
                    grad(xx - 42, yy - 36, xx - 81, yy + 31, "858789", "242525", "141619"),
                    ink0,
                    5.75,
                )
                for j in range(6):
                    seg(xx - 601, yy - 326 + j * 10, xx + 17, yy + j * 10, ink0, 2.1)
            with tr(19, 213, 1, -11):
                draw(
                    "M0 0L1510 -32 1543 79 110 124 -6 72Z",
                    grad(22, 1, 13, 131, "949398", "616365", "c2c3c8", "676b70"),
                    ink0,
                    5.8,
                )
                draw("M0 0L1511 -34 1496 25 9 71Z", grey, ink0, 3.6)
                for j in range(9):
                    seg(3, 8 * j, 1498, -26 + 6 * j, ink0, 2.62)
                for j in range(4):
                    l = 67 + j * 316
                    line([(l, -2.1 * j), (l + 3, 69 - 11 * j), (l + 103, 124 - 9 * j)], ink0, 5.2)
                    teeth((l + 20, 6), (l + 21, 63 - 9 * j), 76, 159, 15, 2.21, ink0, 0.87, 875 + j)
                seg(111, 123, 1527, 79, "fffefe", 5.0)
            draw(
                "M570 -229L1418 -341 1445 25 1200 89 1088 57 1031 101 943 54 821 12 773 36Z",
                grad(928, -51, 931, 82, "030606", "56595b", "b6b8b6", "666968"),
                ink0,
                4.7,
            )
            for j in range(12):
                phi = 811 + j * 56
                a0 = rd.randint(-11, 91)
                for i in range(3):
                    slash((phi - 178, a0 - 137 + i * 7), (phi + 51, a0 + 8 * i), -28, 2.21, ink0, 0.91)
                if j % 2 == 0:
                    dangling(
                        phi,
                        a0 - 38,
                        rd.randint(89, 222),
                        rd.randint(-18, 21),
                        rd.uniform(14, 23),
                        j + 417,
                    )
            for j in range(340):
                xx = rd.uniform(-111, 1391)
                yy = rd.uniform(-215, 213 - xx * 0.21)
                u = rd.uniform(0.77, 4.0)
                oval(xx, yy, u, u * 0.74, light, o=rd.uniform(0.27, 0.85))
            texturize(s, 0.84, 83)
    with plane(s, 3):
        dust(s, 422, 39, 1.66, 5.43, 0.89, WH, 1.0, -81)
        glow(1104, 98, 399, WH, 0.1 + 0.64 * sm(1258, 1256))
        glow(610, 655, 789, "010203", 0.52, 149)
        if t < 1256 or t >= 1259.5:
            fill(
                grad(10, 51, 11, 527, ("ffffff", 1), ("ffffff", 0.16)),
                0.71 * (1 - sm(1253, 1256) * sm(1261.5, 1259)),
            )
