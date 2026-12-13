"""第 5 幕 ｜ 连拳突进、抱架防守、重拳命中等分镜。"""

import random
from blocking import gojo_pose, sukuna_pose, airspeed, armcel, bindhand, blastgust, dragink, keyact
from celluloid import dust, gradekey, windline
from choreo import newarm, pose, put
from concrete import rip
from district import hail
from ginza import boulevard
from kinetics import coronaedge, glovecrest, strand
from lens import cel, plane
from math import cos, pi, sin, sqrt
from metropolis import face4
from noir import WH
from paint import (
    add,
    angle,
    blade,
    cl,
    dist,
    draw,
    fill,
    glow,
    grad,
    ip,
    mix,
    off,
    oval,
    polar,
    pulse,
    seg,
    sm,
    tr,
)
from pavement import centeractor
from pencil import slash
from repel import concussion
from studio import left, times, track, unit
from violet import ash
from weather import cloud, halo

# index of leading arm, knuckle target a little way into the glove, elbow loft
salvo = [
    (2084.0, 1, 336, 386, 64),
    (2085.0, 0, 352, 249, -18),
    (2086.5, 1, 314, 411, 97),
    (2087.5, 0, 366, 191, -53),
    (2089.0, 1, 334, 304, 74),
    (2090.0, 0, 395, 149, -88),
    (2091.5, 1, 368, 317, 161),
    (2092.5, 0, 356, 267, -7),
    (2093.8, 1, 371, 211, -39),
    (2094.65, 0, 326, 338, 87),
    (2096.12, 1, 364, 296, 117),
    (2097.24, 0, 367, 122, -60),
    (2098.81, 1, 313, 365, 94),
    (2100.13, 0, 367, 258, -47),
    (2101.01, 1, 346, 396, 111),
    (2102.51, 0, 372, 199, -52),
    (2103.74, 1, 346, 319, 52),
]


def targetable(t, i0=None):
    return min((j for j in salvo if i0 == None or j[1] == i0), key=lambda v: abs(v[0] - t))


def slamlevel(t, i=None):
    tm, arm, x, y, el = targetable(t, i)
    return pulse(tm, 0.41, t)


def cover(t):
    w = sm(2084, 2088, t)
    v = sm(2105, 2112, t)
    kh = slamlevel(t - 0.21)
    z = targetable(t)[3]
    x = 268 + 19 * (1 - w) - 33 * kh - 19 * v
    y = 232 - 18 * (1 - w) + 23 * kh + 9 * sin(t * 0.86) * w - 14 * v
    tilt0 = 13 + 6 * kh
    h0 = y - 117 + 41 * kh
    q = sukuna_pose(
        (x, y, 1.38, 0.615, 197 - 26 * kh, 546 + 11 * kh, 17),
        (x + 65 + 5 * kh, h0 + 17, 26 + 6 * kh, 0.82, 1.07),
        (371 - 31 * kh, 399, 354 - 35 * kh, 229 + 10 * kh, 1.04, -3, "fist", 3, 1),
        (428 - 39 * kh, 411, 427 - 48 * kh, 232 + 24 * kh, 1.043, 13, "fist", 3, -1),
        (19, 914, -48, 1221, -13, 1.0, -1),
        (381, 874, 389, 1201, 9, 1.0, 1),
        twist=tilt0,
        wind=-87 + 38 * v + 9 * sin(t * 2.0),
        seat=0.59,
        rag=0.41,
        lift=0.13,
    )
    return q


def striker(t):
    m = slamlevel(t, 0) - slamlevel(t, 1)
    w = sm(2103.77, 2106.73, t)
    x = 1033 + 52 * m + 37 * w
    y = 254 + 23 * cos(t * 2.31) + 16 * w
    q = gojo_pose(
        (x, y, 1.744, 0.61 - 0.09 * m, 1112 + 24 * m, 651, 16),
        (978 + 25 * m, 83 + 13 * cos(t * 2.31), -9 + 4 * m, -0.93, 1.002),
        (759, 473, 591, 371, 1.02, -84, "fist", 0),
        (1246, 473, 1016, 414, 1.09, -111, "drive", 2),
        wind=47 + 19 * m,
        twist=4 + 17 * m,
        seat=0.61,
        back=True,
        tail=False,
        rag=0.64,
    )
    for i in (0, 1):
        tm, arm, ex, ey, loft = targetable(t, i)
        seq = [p0 for p0 in salvo if p0[1] == i]
        n = seq.index((tm, arm, ex, ey, loft))
        if t < tm:
            half = (tm - seq[n - 1][0]) * 0.5 if n > 0 else 1.31
        else:
            half = (seq[n + 1][0] - tm) * 0.5 if n + 1 < len(seq) else 1.81
        dt = (t - tm) / half
        # Fast extension, slight hold on contact, much looser elliptical return.
        fwd = sm(-0.94, -0.29, dt) * sm(0.93, 0.31, dt)
        slant = cl(dt, -1, 1)
        if i == 1:
            rest = (974, 423 + 69 * sin(t * 1.37))
            mid = (1235, 451 + 81 * sin(t * 1.41))
        else:
            rest = (786, 367 + 69 * cos(t * 1.33))
            mid = (894, 497 + 41 * cos(t * 1.76))
        target = ip(rest, (ex - 17 * slamlevel(t - 0.17), ey), fwd)
        target = off(target, 0, (1 if i else -1) * 68 * sin(pi * slant))
        elbow = ip(mid, (mix(ex, x, 0.671 if i else 0.54), mix(ey, y, 0.47) + loft), fwd)
        elbow = off(elbow, 16 * cos(t), 49 * sin(pi * slant))
        q = newarm(
            q, i, scale=mix(1.006, 0.789 if i == 0 else 0.831, fwd), kind="drive" if i else "fist"
        )
        q = bindhand(q, i, target, angle(elbow, target) + 90, 69 if i else 59, elbow=elbow)
    return q


def pressblue(s, x, y, r, k, phase=0, seed=471, hue="32bfff", ry=1):
    # Ragged fan on the parry outside the silhouette. Reuse the clouds at small scale.
    if r <= 1 or k < 0.01:
        return
    rng = random.Random(seed)
    with tr(x, y, r / 200, 0, r * ry / 200):
        glow(0, 0, 261, hue, 0.41 * k, 244)
        for i in range(73):
            a = i * 137 + sin(s.F * 0.91 + i) * 3
            b = (phase + i * 0.28 + rng.random()) % 1.0
            t0 = rng.uniform(52, 136) + 68 * b
            t1 = t0 + rng.uniform(51, 108)
            pt = polar(t0, a)
            end = polar(t1, a + 1.2)
            w = rng.uniform(1, 6.3)
            if i % 3 == 0:
                xx, yy = polar(t0 + 28, a)
                cloud(xx, yy, 67 + 29 * b, 0.76 * k, "112f56", "46caff", 302 + i % 4, a + 12, 0.51)
            if i % 4 == 1:
                xx, yy = polar(t0 + 41, a)
                with tr(xx, yy, 1.0, a):
                    glow(0, 0, 59, "6edefd", 0.59 * k, 21)
                    blade((-51, 0), (51, 1), 9 * sqrt(b), "ddfaff", 0.61 * k)
            blade(pt, end, w, hue, 0.45 * k, 4.0)
            if i % 3 == 0:
                blade(polar(t0, a + 3), polar(t0 + 36, a + 1), w * 0.63, WH, 0.91 * k)
        for i in range(36):
            phi = rng.uniform(0, 360)
            d = rng.uniform(130, 227)
            pt = polar(d, phi)
            oval(*pt, 2.07, 1.63, "9cefff", o=k * 0.83)


def salvolane(s, t, roll=0, lim=0):
    a = sm(2083, 2088, t)
    b = sm(2091, 2107, t)
    c = sm(2114, 2124, t)
    s.midblur = 1.63 + 0.76 * (1 - b) - 1.1 * c
    s.bgblur = 1.72
    boulevard(
        s,
        1766 - 432 * b - 487 * c,
        486 + 9 * b - 49 * c,
        0.09 + (0.21 * b - 0.3) * (1 - c),
        -2.7 + 2 * b + roll,
        0,
        0.39,
        0.89,
        0.69,
    )
    with plane(s, 1):
        if c < 0.91:
            dx = 846 - 521 * b - 881 * c
            with tr(dx, 322, 1.18 - 0.16 * b):
                face4(
                    [(-1693, -781), (303, -657), (338, 161), (-1573, 373)], "iron", 37, 26, 9, 2, 0.71
                )
                for i in range(27):
                    x = 332 - 52 * i
                    y = 159 + 6 * i
                    draw(
                        [(x - 14, -516), (x + 7, -514), (x + 11, y), (x - 13, y + 4)],
                        grad(x - 16, 74, x + 11, 74, "28292d", "090d13", "0f1419", "343e43", "14161d"),
                    )
                seg(-1418, 348, 361, 158, "555755", 2.1)
                draw(
                    [(-1531, 348), (342, 162), (338, 198), (-1291, 414)],
                    grad(-181, 246, 98, 486, "31393b", "535157", "22232d"),
                )
                for i in range(8):
                    y = 168 + 29 * i
                    seg(-276, y + 67, 736 - i * 101, y - 69, "080d14", 1.67, 0.69)
            fill(grad(811, 746, 772, 426, ("02121f", 0.33), ("050711", 0.07)))
        fill(
            grad(
                523,
                741,
                708,
                -71,
                ("bac4cd", 0.23 * (1 - c) + 0.087 * c),
                ("848ca2", 0.053),
                ("151618", 0.0),
            )
        )
        if c < 0.975:
            glow(374 - b * 287, 382, 472, "d2d9d9", (0.18 + 0.058 * slamlevel(t - 0.23)) * (1 - c), 411)
        halo(s, 1238 - 134 * c, 33, 461, "f5ffff", 0.39 + 0.32 * c, 0.93, 0.29)


# 镜头 108 · 连拳突进。60 fps 第 4168 至 4209 帧。专用原画见 flurry.py。
def barrage(s):
    t = s.F
    u = sm(2084, 2086.83)
    a = sm(2084.54, 2089.34) * sm(2105, 2102)
    v = sm(2086, 2106)
    m, arm, x, y, loft = targetable(t)
    k = slamlevel(t - 0.18)
    s.lens(
        -33 + 49 * u - 26 * v + 16 * k,
        7.0 + 9 * cos(t * 2.76),
        1.0 + 0.38 * (1 - u) + 0.015 * k,
        -3.6 + 2.4 * u + 1.7 * v,
        0.84,
        1.72,
    )
    s.blur(46 * (1 - u) + 9 * k, 7 * k, 0.027 * (1 - u) + 0.004 * k, 1.1 * (1 - u))
    s.tone = 0.24
    s.grain = 0.41
    s.vign = 0.24
    s.bloom = 0.36
    s.edge = 0.76
    salvolane(s, t)
    b = cover(t)
    q = striker(t)
    with plane(s, 2):
        keyact(
            s,
            b,
            key=gradekey("tan", "pale", 0.79),
            edge=3.13,
            side=1,
            rim="c3e7ff",
            op=0.59,
            blue=0.163,
            shade=0.04,
            mark=0.84,
            power=0.13,
            gaze=0.93,
            fury=0.91,
        )
        with cel(0.97, 3.8):
            pressblue(s, 338, 247, 289 * (0.96 + 0.22 * k), a, 0.48 * t, 377, "328df4", 1.19)
        glow(313, 324, 299, "236eff", 0.23 * a, 274)
        followthrough(s, q, arm, t)
        import flurry

        flurry.fist(s, q, 0, t)
        keyact(
            s,
            q,
            key=gradekey("dayrim", "pale", 0.31),
            edge=3.14,
            side=1,
            rim="effaff",
            op=0.83,
            shade=0.13,
            noface=True,
            omit=(0, 1),
            gaze=-0.87,
            power=0.14,
            pitch=0.26,
        )
        flurry.jacket(q, k)
        flurry.shoulderturn(q)
        flurry.fist(s, q, 1, t)
        skirmish(s, x, y, m, max(slamlevel(t), k), a)
        if k > 0.06:
            blastgust(s, (x + 19, y), "70d3ff", 0.44 + 0.17 * k, 0.49 * k, 346 + int(t))
            glow(x + 6, y, 136, "379df6", 0.54 * a, 114)
            glow(x + 16, y - 4, 46, "aef6ff", a * k * 0.69, 41)
        glow(1246, 16, 319, "e6eafe", 0.23, 314)
    with plane(s, 3):
        airspeed(s, 42, -1, 0.18 + 0.13 * k, 3, 0.36, "bcd3e2", 0, 2.0)
        ash(s, 41, 119, 1.93, -1, "080612", 0.43)
        dust(s, 173, 354, 0.91, -1.19, 0.57, "61a8ff", 1.23, -11)
    if t < 2085:
        s.shader = rip(14, 0.73 * s.arrive, 653)


def breathdown(t):
    a = striker(2104.2)
    q = pose(
        2104.2,
        a,
        2105.7,
        gojo_pose(
            (1002, 248, 1.41, 0.79, 1071, 561, 2),
            (895, 146, -24, -0.87, 1.03),
            (847, 446, 728, 372, 0.97, -39, "fist", 0),
            (1298, 385, 1074, 339, 1.11, -76, "drive", 2),
            wind=66,
            twist=19,
            seat=0.36,
            back=True,
            tail=False,
            rag=0.65,
        ),
        2107.6,
        gojo_pose(
            (1018, 242, 1.38, 0.71, 1036, 557, -13),
            (938, 132, -13, -0.72, 1.02),
            (861, 482, 803, 374, 0.99, -31, "fist", 0),
            (1333, 438, 1163, 341, 1.16, -54, "drive", 2),
            wind=-26,
            twist=6,
            seat=0.27,
            back=True,
            tail=False,
            rag=0.65,
        ),
        2112.76,
        gojo_pose(
            (1016, 241, 1.388, 0.66, 1035, 549, -16),
            (954, 126, -4, -0.79, 1.01),
            (879, 476, 829, 375, 1.0, -34, "fist", 0),
            (1338, 447, 1174, 337, 1.14, -64, "drive", 2),
            wind=-56,
            twist=4,
            seat=0.21,
            back=True,
            tail=False,
            rag=0.65,
        ),
        2114,
        gojo_pose(
            (904, 283, 1.41, 0.74, 1074, 563, -21),
            (825, 176, -23, -0.87, 1.02),
            (739, 482, 631, 359, 1.0, -48, "fist", 0),
            (1181, 473, 982, 359, 1.21, -71, "drive", 2),
            wind=64,
            twist=-14,
            seat=0.43,
            back=True,
            tail=False,
            rag=0.65,
        ),
        2115.51,
        gojo_pose(
            (595, 325, 1.21, 0.41, 851, 551, -47),
            (479, 264, -57, -0.99, 1.09),
            (634, 539, 913, 407, 0.97, 67, "fist", 0),
            (441, 369, 287, 277, 1.21, -74, "drive", 2),
            wind=116,
            twist=-28,
            seat=0.51,
            back=True,
            tail=False,
            rag=0.65,
        ),
        f=t,
        flow=0.83,
        delay=(0, 0.1),
        drag=0.26,
    )
    return q


# 镜头 109 · 抱架防守。60 fps 第 4210 至 4229 帧。
def compress(s):
    t = s.F
    u = sm(2105, 2108)
    v = sm(2112.33, 2115)
    a = sm(2105, 2110)
    s.lens(14, 1, 1.03 - 0.029 * u + 0.1 * v, -1.31 + 1.61 * u - 2 * v, 0.58)
    s.blur(-12 * (1 - u) - 42 * v, 13 * (1 - u), 0.019 * (1 - u) + 0.011 * v, -0.93 * v)
    s.vign = 0.28
    s.tone = 0.21
    s.bloom = 0.31
    s.edge = 0.63
    s.grain = 0.41
    salvolane(s, t)
    b = cover(t)
    q = breathdown(t)
    with plane(s, 2):
        keyact(
            s,
            b,
            key=gradekey("tan", "pale", 0.79),
            rim="c6f4ff",
            side=1,
            edge=2.89,
            op=0.68,
            blue=0.16,
            gaze=0.98,
            mark=0.83,
            shade=0.052,
        )
        if v > 0.12:
            dragink(s, q, 73, -39, 3, 1, 0.49 * v, "glass", 2.61)
        import flurry

        keyact(
            s,
            q,
            noface=True,
            key=gradekey("steel", "snow", 0.49),
            rim="eefeff",
            edge=3.1,
            side=1,
            shade=0.17,
            gaze=-0.96,
            op=0.71,
            power=0.33 + 0.22 * a,
            smile=0.36,
            say=0.11,
        )
        flurry.shoulderturn(q)
        glovecrest(s, q, 1, "12ccff", 0.17 + 0.82 * a, -1, 0.86, 15)
        if t < 2107:
            glow(479, 363, 202, "73bfff", 0.16 * (1 - u), 74)
        if v > 0.21:
            windline(s, 56, 4.1, -12, 0.46 * v, 994, "28c9ff", (29, 316), 1.21)
        glow(1189, 12, 231, "d6f3ff", 0.29, 271)
    with plane(s, 3):
        dust(s, 221, 544, 1.0, 1.33, 0.61, "bcffff", 1.93, 39)
        airspeed(s, 44, -1, 0.078 + 0.116 * v, 1, 0.29, "101122", 0, 2.0)
    if t >= 2113.5:
        s.shader = rip(18, 1.63 * v, 478)


def loupe(t):
    return pose(
        2115.62,
        gojo_pose(
            (599, 288, 1.1, 0.57, 781, 536, -27),
            (504, 212, 1, 2, 1.03),
            (487, 463, 661, 401, 1.13, 67, "fist", 2),
            (623, 337, 756, 307, 0.993, 63, "punch", 0, 1),
            (596, 723, 698, 942, 7, 1.0, -1),
            (1051, 657, 1222, 931, 13, 1.0, 1),
            twist=-17,
            seat=0.56,
            wind=-81,
            rag=0.66,
            tail=False,
        ),
        2117.4,
        gojo_pose(
            (493, 286, 1.07, 0.69, 523, 532, 7),
            (514, 172, 13, 0.91, 0.99),
            (323, 395, 465, 336, 1.04, 61, "fist", 2),
            (711, 238, 858, 178, 1.01, 56, "punch", 0, 1),
            (301, 716, 362, 982, -11, 1.01, -1),
            (793, 657, 879, 954, 4, 1.0, 1),
            twist=-19,
            seat=0.64,
            wind=-88,
            rag=0.66,
            tail=False,
        ),
        2120.51,
        gojo_pose(
            (321, 265, 1.1, 0.76, 304, 522, -0.7),
            (351, 152, -1, 0.97, 1.02),
            (139, 382, 240, 277, 0.97, 62, "fist", 2),
            (522, 229, 694, 175, 0.97, 72, "punch", 0, 1),
            (89, 703, 154, 1027, -32, 1.0, -1),
            (533, 676, 694, 884, 19, 1.0, 1),
            twist=-17,
            seat=0.62,
            wind=-74,
            rag=0.68,
            tail=False,
        ),
        2123.41,
        gojo_pose(
            (274, 238, 1.14, 0.783, 262, 512, -4),
            (305, 123, 4, 0.93, 1.01),
            (84, 383, 184, 268, 1.0, 57, "fist", 2),
            (498, 222, 676, 193, 0.99, 79, "punch", 0, 1),
            (47, 722, 129, 1069, -14, 1.0, -1),
            (492, 671, 664, 945, 21, 1.0, 1),
            twist=-13,
            seat=0.72,
            wind=-41,
            rag=0.68,
            tail=False,
        ),
        2129.3,
        gojo_pose(
            (261, 224, 1.13, 0.78, 247, 501, -5),
            (295, 107, 8, 0.92, 0.99),
            (61, 357, 181, 244, 1.03, 52, "fist", 2),
            (483, 201, 669, 177, 0.991, 69, "punch", 0, 1),
            (21, 698, 126, 1046, -14, 1.0, -1),
            (484, 663, 661, 932, 21, 1.0, 1),
            twist=-9,
            seat=0.68,
            wind=-16,
            rag=0.68,
            tail=False,
        ),
        2130.4,
        gojo_pose(
            (334, 255, 1.13, 0.83, 235, 518, 17),
            (381, 145, 22, 0.86, 1.01),
            (158, 183, 311, 81, 1.07, 37, "fist", 2),
            (545, 238, 729, 263, 1.02, 97, "fist", 0, 1),
            (11, 704, 142, 1029, -27, 1.0, -1),
            (511, 643, 702, 882, 23, 1.0, 1),
            twist=11,
            seat=0.44,
            wind=-74,
            rag=0.68,
            tail=False,
        ),
        2132.27,
        gojo_pose(
            (416, 303, 1.12, 0.41, 286, 521, 24),
            (497, 239, 34, 0.64, 1.03),
            (247, 197, 102, 103, 1.14, -67, "grip", 2),
            (642, 379, 742, 456, 0.94, 132, "guard", 0, 1, 0.18),
            (84, 704, 62, 981, -14, 1.0, -1),
            (537, 619, 783, 742, 13, 1.0, 1),
            twist=34,
            seat=0.06,
            wind=-111,
            rag=0.68,
            tail=False,
        ),
        2133.6,
        gojo_pose(
            (512, 367, 0.92, -0.17, 343, 492, 34),
            (578, 314, 39, 2, 1.03),
            (299, 315, 173, 269, 1.04, -77, "guard", 2),
            (688, 389, 783, 481, 1.11, 126, "guard", 0, 1, 0.18),
            (163, 593, 91, 784, 2, 0.96, -1),
            (544, 537, 686, 718, 14, 1.0, 1),
            twist=29,
            seat=-0.49,
            wind=-116,
            rag=0.68,
            tail=False,
            back=True,
        ),
        2136.54,
        gojo_pose(
            (848, 421, 0.034, 0.02, 841, 423, 31),
            (850, 418, 42, 2, 1.0),
            (839, 417, 832, 412, 0.81, -81, "drop", 2),
            (852, 427, 857, 427, 0.82, 121, "guard", 0),
            (838, 427, 831, 432, 29, 1.0, -1),
            (847, 429, 844, 435, 23, 1.0, 1),
            twist=33,
            seat=-0.39,
            wind=-78,
            rag=0.68,
            tail=False,
            back=True,
        ),
        f=t,
        flow=0.96,
        lead=0.063,
        drag=0.41,
    )


# 镜头 110 · 重拳命中。60 fps 第 4230 至 4235 帧。专用原画见 flurry.py。
def smash(s):
    roundhouse(s)


# 镜头 112 · 速度残影。60 fps 第 4260 至 4275 帧。
def vanish(s):
    roundhouse(s)


# 镜头 111 · 回旋踢。60 fps 第 4236 至 4259 帧。
def roundhouse(s):
    t = s.F
    u = sm(2115.19, 2120)
    v = sm(2118, 2124)
    w = sm(2129.5, 2133)
    x, y, z, ang = track(
        2115,
        (-36, 2, 1.1, 0.4),
        2117,
        (-84, 6, 1.12, 1.9),
        2121,
        (13, 7, 1.017, 0.3),
        2125,
        (5, -2, 1.007, -1.26),
        2129,
        (1, -9, 1.0, -0.64),
        2132,
        (37, -16, 0.941, 1.73),
        2135,
        (-4, 1, 1.11, -1.67),
        2138,
        (-17, 3, 1.03, 0.31),
    )
    s.lens(x, y, z, ang, 0.43, 4.7 if t < 2119 else 0.26)
    m = pulse(2116.26, 1.67)
    b = pulse(2133.4, 1.69)
    s.blur(-23 * m + 21 * b, 11 * m, -0.051 * m + 0.096 * b, 1.01 * m - 1.82 * b, 676 + 174 * w, 367)
    s.edge = 0.54
    s.vign = 0.27
    s.bloom = 0.27
    s.tone = 0.2
    s.grain = 0.51
    salvolane(s, t)
    if t > 2119.45:
        with plane(s, 1):
            xx = 1001 - 76 * v
            yy = 96 - 71 * v
            phase = sm(2119.55, 2127)
            cloud(xx + 41, yy, 103, 0.79, "1b2023", "adada2", 197, 34 + phase * 31)
            if t < 2127:
                concussion(
                    s,
                    xx + 22,
                    yy + 39,
                    49 + 4 * phase,
                    phase,
                    ("4c2514", "ff821e", "ffdc8a", "fff5c1"),
                    143,
                    sm(2127, 2123),
                    0,
                )
                glow(xx + 18, yy, 142, "ffe4b6", 0.51 * (1 - phase))
            hail(
                s,
                (xx + 19, yy + 16),
                66,
                (t - 2120) * 0.037,
                0.43,
                901,
                "grey",
                338,
                0.53,
                (4, 221),
                23,
            )
    q = breathdown(t) if t < 2116 else loupe(t)
    with plane(s, 2):
        if t < 2117.5:
            if t < 2115.71:
                r = cover(t)
                r = put(r, x=r.x - 73, y=r.y + 57, a=r.a - 27)
            else:
                r = cover(2114)
                uu = sm(2115.38, 2117.33)
                r = centeractor(r, 327 + 681 * uu, 281 - 177 * uu, 1.0 - 0.94 * uu, -39 + 124 * uu)
            with cel(0.91, 6):
                keyact(s, r, key="dayrim", side=1, rim="f8ffff", edge=2.1, shade=0.11)
        if t < 2122:
            with cel(1.0, 7.0):
                pressblue(
                    s,
                    299 + 271 * u,
                    337,
                    179 + 252 * u,
                    sm(2121.1, 2117.6),
                    t * 0.36,
                    481,
                    "318efb",
                    1.0,
                )
        if t < 2137.5:
            sp = pulse(2131.4, 1.4) + pulse(2116.6, 1.34)
            if t >= 2132.5:
                dragink(s, q, -71, -18, -1, 2, 0.45 * b, "glass", 2.41)
            with cel(1.0, 4.1 * sp):
                keyact(
                    s,
                    q,
                    key=gradekey("dayrim", "milk", 0.61),
                    edge=3.04,
                    rim="f4fefa",
                    side=1,
                    op=0.84,
                    gaze=0.87,
                    pitch=-0.29,
                    shade=0.07,
                    smile=0.17,
                    power=0.51,
                )
            if t < 2131.21:
                if t < 2116:
                    glovecrest(s, q, 1, "0ccaff", 0.91, 1, 0.88, 118)
                else:
                    knucklestorm(s, q, sm(2131.14, 2130))
                if t <= 2115.91:
                    blastgust(s, (346, 348), "58caff", 1.47, 0.82)
            if t >= 2132.57:
                windline(s, 32, 4.1, -4, 0.29 * b, 336, "eeeedf", (92, 351), 1.61)
        if t >= 2133.8:
            cloud(318 + 429 * w, 489, 132, 0.56 * b, "242231", "b8c0c9", 71, 22, 0.46)
        glow(1111, 56, 279, "fafff8", 0.26, 148)
    with plane(s, 3):
        dust(s, 216, 547, 1.0, 0.34, 0.56, "e9f6ff", 1.39, -63)
        ash(s, 31, 190, 0.71, 1, "160d11", 0.56)
    if t < 2116:
        s.shader = rip(3, 0.91, 0)
    if t > 2132.5 and t < 2136:
        s.shader = rip(152, 0.64 * b, 76)


def followthrough(s, q, arm, t):
    # The retreating hook exposes its underside for roughly two fields. Treat
    # this exposure with a travelling slit, not an extra articulated limb.
    if t < 2085.34 or t > 2104.31:
        return
    back = max((z for z in salvo if z[0] < t - 0.29), key=lambda z: z[0])
    tm, i, x, y, loft = back
    v = cl((t - tm) / 1.64)
    if v == 1:
        return
    a = cl(1.13 - v * 0.71) * sm(2085.3, 2088.8, t) * sm(2104.27, 2102.8, t)
    if a < 0.02:
        return
    sg = 1 if i else -1
    rd = random.Random(int(19.0 * tm))
    cp = polar(142 + 43 * sin(tm), 61 if i else -54)
    center = (x + 26 + 134 * v**2, y + cp[1] * v + sg * 17)
    elbow = (724 + 181 * v, 276 + loft * 1.27 + sg * 146 * v)
    old = bindhand(striker(tm), i, center, angle(elbow, center) + 90, 64, elbow=elbow)
    a *= cl(dist(center, q.hand(i)) / 142, 0.25, 1)
    # Thin the interior details of the receding hand in the direction of travel.
    with cel(a * 0.56, 3.31):
        armcel(old, i, 2, gradekey("snow", "tan", 0.47), "fff4df", 1, 3.71, 0.016)
    n = left(unit(center, elbow))
    b = sg * (47 + abs(loft) * 0.33)
    finish = off(elbow, 179, sg * 86)
    for j in range(52):
        w = rd.uniform(-45, 45)
        c = rd.choice(("ead9c5", "efddc9", "fffaed", "282127", "43242a", "eff6ff"))
        a0 = rd.uniform(-0.17, 0.49)
        r0 = add(ip(center, elbow, a0), times(n, w))
        r1 = add(ip(elbow, finish, rd.uniform(-0.34, 1.34)), times(n, w * rd.uniform(0.55, 1.47)))
        if j == 0:
            slash(center, finish, b, 77, "d9b6a5", a * 0.31)
        else:
            slash(r0, r1, b * (1.0 - a0), rd.uniform(0.81, 8.1), c, rd.uniform(0.19, 0.64) * a)


def skirmish(s, x, y, n0, weight, full):
    # Dense flash core appears one field ahead of the arc of blue dust.
    if weight < 0.03:
        return
    rd = random.Random(int(n0 * 20))
    with tr(x, y, 1.0, -11.7):
        w = weight * full
        if w > 0.1:
            glow(0, 0, 141, "1b91ff", 0.42 * w, 87)
            glow(8, -3, 44, "c9fcff", 0.54 * w, 25)
        for j in range(49):
            a = rd.uniform(57, 307)
            r = rd.uniform(62, 207)
            d = rd.uniform(0.53, 0.83)
            col = rd.choice(("76b7ff", "24334a", "a5f3ff", "070c10", "1e6bff", "ffffff"))
            slash(
                polar(r * d, a),
                polar(r, a - 1.9),
                rd.uniform(-7, 7),
                rd.uniform(1.38, 7.11),
                col,
                w * rd.uniform(0.51, 1.0),
            )
            if not j % 2:
                b = polar(r * 1.19, a + 3)
                blade(
                    b,
                    off(b, *polar(rd.uniform(3.0, 17.0), a + 7)),
                    rd.uniform(1.0, 4.36),
                    "08101f",
                    0.91 * w,
                )


def knucklestorm(s, q, z):
    t = s.F
    ht = q.hand(1, 0, -47)
    bat = q.limb(1)
    a = angle(bat, ht)
    with tr(*ht, cl(dist(ht, bat) / 239, 0.61, 1.24), a):
        k = cos(0.54 * t)
        p0 = sin(0.33 * t)
        w = sin(0.71 * t)
        wave = [
            (-407, -39 + 19 * w),
            (-371, -28),
            (-354, 19 + 9 * w),
            (-317, 39 + 17 * w),
            (-269, 31 - 12 * k),
            (-229, -25 - 15 * w),
            (-165, -13 + 21 * p0),
            (-138, -31 + 13 * p0),
            (-131, -59),
            (-90, -71 + 11 * k),
            (-35, -41),
            (-2, -33),
        ]
        strand(s, wave, 18.1, "25cfff", 128, z, 0.68, "071329", 0.83, 1.0)
        strand(
            s,
            [
                (-263, 33),
                (-212, 11 * k),
                (-178, 31 + 13 * w),
                (-144, 13 * w),
                (-113, 17 - 22 * w),
                (-65, 19 + 11 * w),
                (-26, 21),
            ],
            10.0,
            "3ac8fd",
            247,
            z,
            0.34,
            "04080d",
            1.0,
        )
        for i in range(6):
            aa = wave[3 + i]
            blade(aa, off(aa, -23 - 13 * k, -9 + 15 * cos(i + t * 0.34)), 2.71, "4acfff", z * 0.81)
    coronaedge(s, q, 1, "0bcaff", 0.91 * z, 1.04, 118)
