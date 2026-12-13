"""第 4 幕 ｜ 暗处低语、宿傩结契、斩击及颈等分镜。"""

import paint as p
import random
from blocking import gojo_pose, sukuna_pose, keyact, section, shiftarm
from celluloid import dust, dyes, gradekey, iris
from choreo import pose, put
from ensemble import incantpose, palms
from gestures import gesture
from kinetics import strand
from lens import plane
from math import cos, sin
from noir import WH
from paint import blade, cl, fill, glow, grad, ip, off, oval, polar, pulse, seg, sm, tr
from pencil import slash, teeth
from reliquary import purplewire
from studio import track
from violet import ash, redsky
from weather import halo, iceflare

marrow = ("010105", "06070a", "221b25", "604346", "aa7770", "ffd3bf")


def oathback(s, gojo):
    s.grain = 0.61
    s.tone = 0.23
    s.vign = 0.37
    s.bloom = 0.19
    s.edge = 0.83
    with plane(s, 0):
        fill("01020a" if gojo else "08010b")
        x, y = (1046, 227) if gojo else (814, 496)
        purplewire(s, x, y, 341, 36, 1.18, 0.63, 1, "7727bf" if gojo else "ff32d1")
        purplewire(s, x, y, 96, 746, 1.18, 0.6, 1, "4866f7" if gojo else "ffa7f1")
    with plane(s, 1):
        glow(929 if gojo else 129, 544, 438, "7626f6" if gojo else "e91576", 0.061)
        dust(s, 93, 841, 0.9, 1.1, 0.38, "a657fd", 3.17, 11)


# 镜头 073 · 暗处低语。60 fps 第 3222 至 3249 帧。
def whisper(s):
    t = s.F
    u = sm(1611, 1617)
    v = sm(1614.8, 1620)
    s.lens(-73 * (1 - u), 11, 1.06 - 0.039 * u, 0.51 - 1.63 * u, 0.43)
    s.blur(8 * (1 - u), 0, -0.064 * s.arrive, 0, 445, 311)
    oathback(s, True)
    x, y, z, r, h = track(
        1611,
        (36, 192, 5.51, 9, 0.73),
        1613,
        (143, 241, 4.61, 9, 0.6),
        1615,
        (259, 283, 3.97, 13, 0.49),
        1617,
        (304, 315, 3.71, 11, 0.48),
        1624.5,
        (346, 309, 3.63, 9, 0.47),
    )
    px, py, a = track(
        1611,
        (1962, 1798, 71),
        1615,
        (981, 1271, 26),
        1616,
        (884, 989, 26),
        1619,
        (905, 845, 21),
        1623,
        (902, 829, 18),
        1624.5,
        (908, 821, 18),
    )
    q = gojo_pose(
        (x - 233, y + 433, z / 0.633, 0.59, x - 319, y + 1817, -13),
        (x, y, r, h, 1.0),
        (313, 1263, px, py, 0.748, a, "sign", 3, 1, -0.062),
        (1343, 1174, 1278, 1643, 1.0, 133, "fist", 0),
        twist=-7,
        wind=-66,
        seat=0.71,
    )
    with plane(s, 2):
        with dyes(
            ("000001", "000307", "070c15", "0e1d2e", "2b3b52", "7e93a4"),
            "c1ecff",
            1,
            8.8,
            0.071,
            blue=0.0,
            shine=0.93,
        ):
            q.draw(
                lower=False,
                omit=(0,),
                gaze=0.46,
                pitch=0.12,
                op=0.91,
                smile=0.74,
                say=0.34,
                fury=1.07,
                power=0.48,
            )
            fill(grad(113, 152, 651, 381, ("000006", 0.87), ("000511", 0.29), ("020a0e", 0.0)), 0.94)
        p.macroeye = True
        iris(s, q, 0.46, 0.94, 1.07, 0.12, 0.94, 27, 0.84, False)
        p.macroeye = False
        with dyes(
            ("000204", "04080b", "0d141e", "263543", "4f6576", "9eacb0"),
            "e4f9ff",
            1,
            5.16,
            0.17,
            shine=0.89,
        ):
            section(q, 0, 2)
            fill(grad(588, 751, 821, 247, ("010108", 0.85), ("02030a", 0.06)), 0.84)
    with plane(s, 3):
        purplewire(s, 706, 367, 19, 743, 2.53, 0.9, 0, "bc1bff")
        for j in range(2):
            yy = (188 + j * 436) + 54 * sin(0.43 * t + j)
            xx = -487 + 1003 * ((t * 0.044 + j * 0.71) % 1)
            blade((xx, yy), (xx + 847, yy + 26), 5, "ab0dff", 0.76, 5)
            blade((xx + 48, yy), (xx + 404, yy + 6), 1.6, "f0c4ff", 0.91, 6)
        fill(grad(0, 78, 57, 453, ("000000", 0.31), ("000000", 0)), 0.84)


# 镜头 074 · 宿傩结契。60 fps 第 3250 至 3275 帧。
def chant(s):
    t = s.F
    u = sm(1625, 1632)
    s.lens(0, 23, 1.018, 1.67 - u, 0.54)
    s.blur(-14 * s.arrive, 0, -0.096 * s.arrive, 0, 650, 346)
    oathback(s, False)
    x, y, z, h, a = track(
        1625,
        (905, 125, 4.15, -0.38, -14),
        1627,
        (882, 163, 3.38, -0.43, -12),
        1630,
        (794, 171, 2.74, -0.46, -17),
        1637.5,
        (786, 157, 2.61, -0.42, -18),
    )
    xp, yp, v, ang = track(
        1625,
        (637, 6, 4.36, 6),
        1627,
        (540, 136, 3.69, 6),
        1630,
        (394, 194, 2.99, -6),
        1637.5,
        (349, 206, 2.81, -9),
    )
    q = sukuna_pose(
        (x + 127, y + 277, z / 0.769, -0.72, x + 139, y + 1207, -14),
        (x, y, a, h, 1.0),
        wind=87,
        twist=-5,
        seat=-0.71,
    )
    q = incantpose(q, (xp, yp), v, ang)
    q = shiftarm(q, 1, e=(1016, 741), lvl=2)
    q = shiftarm(q, 0, e=(114, 953), lvl=2)
    with plane(s, 2):
        keyact(
            s,
            q,
            key=("000002", "080408", "180d13", "2d181d", "5a3030", "c07563"),
            rim="ff9490",
            edge=3.6,
            side=-1,
            body=False,
            shade=0.23,
            gaze=-0.81,
            fury=1.17,
            pitch=-0.09,
            op=0.81,
            smile=0.59,
            say=0.39,
            power=0.48,
            mark=0.69,
            blue=0.0,
            eyes=False,
        )
        fill(grad(1210, 53, 635, 374, ("020103", 0.92), ("020104", 0.49), ("020106", 0)), 0.89)
        p.macroeye = True
        iris(s, q, -0.81, 0.81, 1.17, -0.09, 0.77, 11, 0.71, False)
        p.macroeye = False
        with dyes(marrow, "fffefd", -1, 5.76, 0.18, shine=0.98):
            palms(xp, yp, v, ang)
    with plane(s, 3):
        fill(grad(1287, 343, 547, 554, ("010109", 0.87), ("000005", 0.39), ("000002", 0)), 0.71)
        fill(grad(343, 716, 371, 473, ("010000", 0.79), ("020003", 0)))
        dust(s, 111, 81, 1.2, 1.1, 0.49, "a51a84", 1.16, 41)


def crimsonstage(s, x=676, y=657, k=1, shade0="99000f", fleck0=0.64):
    s.edge = 0.81
    s.tone = 0.22
    s.vign = 0.38
    s.grain = 0.61
    s.bloom = 0.179
    with plane(s, 0):
        fill("020003")
        redsky(s, x, y, 0.741 * k, 0.016, "060104", shade0)
        fill(grad(637, 2, 641, 751, ("010000", 0.51), ("000000", 0.13), ("000001", 0.19)), 0.89)
    with plane(s, 1):
        dust(s, 103, 612, 0.91, 1.42, 0.42 * fleck0, "f85c68", 0.36, -44)
        ash(s, 48, 1634, 1.58, 1, "14050a", 0.71)


def inkspray(
    s, base, seconds, ang=-152, mag=1, shape0=0.37, c1="ba0626", c2="430008", seed=71, n=208, weight=1
):
    if seconds <= -0.001 or weight < 0.008:
        return
    # Brush-flecks, not a mist layer. Scatter follows the angle of the cutting line.
    r = random.Random(seed)
    with tr(*base, mag, ang):
        for j in range(n):
            v = r.uniform(381, 1741)
            phase = seconds + r.uniform(-0.036, 0.104)
            a = r.gauss(0, shape0 * 32)
            siz = r.paretovariate(1.94) * r.uniform(0.61, 3.43)
            l = cl(siz, 0.72, 6.81)
            h = cl(siz * 2.17, 1, 21)
            t = phase**0.83 if phase > 0.0 else 0.0
            x, y = polar(t * v, a)
            y -= 431 * phase**2
            y += r.gauss(0, 23)
            k = weight * sm(0.83, 0.38, t) * sm(0, 0.046, phase)
            if k < 0.02:
                continue
            p0 = (x, y)
            hue = c1 if j % 3 else c2
            if j % 4:
                blade(p0, off(p0, *polar(h + v * 0.016, a + 6)), l, hue, k, l * 0.29)
            else:
                oval(x, y, l, 0.69 * l, hue, o=k)
                blade(p0, off(p0, *polar(h * 2.3, a + 4)), 0.67 * l, hue, k)
            if j % 14 == 3:
                blade(off(p0, l, -0.74 * l), off(p0, h, 0.33 * l), 1.11, "ff493e", k * 0.9)


# 镜头 075 · 斩击及颈。60 fps 第 3276 至 3319 帧。
def jugular(s):
    t = s.F
    v = sm(1638, 1645)
    j = pulse(1643.43, 1.29)
    z = sm(1656, 1660)
    s.lens(0, 1, 1.029, -0.9 + 1.31 * v, 0.76, 1.24)
    s.soft = sm(1644, 1638) * 1.77 + 3.11 * z + 0.9 * pulse(1648, 0.91)
    s.blur(89 * pulse(1640, 1.91), 1.0, 0.026 * pulse(1643, 1.17), 0.0, 632, 424)
    crimsonstage(s, 696, 619, 1.08)
    x, y, a, h = track(
        1638,
        (-117, 206, 11, 0.85),
        1639,
        (-56, 217, 8, 0.75),
        1641,
        (458, 206, 6, 0.58),
        1642,
        (615, 206, 6, 0.47),
        1644,
        (742, 223, 6, 0.44),
        1646,
        (769, 243, 7, 0.38),
        1657,
        (769, 239, 9, 0.46),
        1660,
        (703, 294, 14, 0.66),
    )
    q = gojo_pose(
        (x - 84, y + 249, 2.41, 0.62, x - 209, y + 784, 3),
        (x + 11, y - 3, a + 3.2, h + 0.27, 1.19),
        twist=11,
        wind=-51,
        seat=0.58,
    )
    bx, by = x - 117, y + 167
    with plane(s, 2):
        keyact(
            s,
            q,
            key=("000002", "060409", "21191a", "46373b", "966d69", "d8b2a1"),
            rim="96c4de",
            side=1,
            edge=3.3,
            body=False,
            eyes=False,
            shade=0.27,
            op=0.74 + 0.19 * v,
            smile=-0.66,
            gaze=0.42,
            pitch=0.28,
            fury=0.84,
            say=0.09,
            highkey=True,
        )
        fill(
            grad(
                x - 129, y - 93, x - 167, y + 118, ("000104", 0.88), ("02040b", 0.54), ("00030b", 0.0)
            ),
            0.97,
        )
        iris(s, q, 0.42, 0.74 + 0.19 * v, 0.84, 0.28, 0.56, 11, 0.76, False)
        if t >= 1643.1:
            slash((bx - 99, by - 63), (bx + 161, by + 92), -3, 8.0, "160308", 0.93)
            slash((bx - 76, by - 47), (bx + 133, by + 81), 0.6, 3.71, "ac0c23", 0.93)
            teeth((bx - 57, by - 32), (bx + 72, by + 47), 12, 128, 25, 1.74, "4a050e", 0.83, 84)
            inkspray(
                s,
                (bx + 61, by + 19),
                0.031 * (t - 1643.17),
                -153,
                0.92,
                0.51,
                "990016",
                "52000b",
                seed=611,
                n=169,
            )
            inkspray(
                s,
                (bx + 39, by + 15),
                0.028 * (t - 1644.1),
                -167,
                0.87,
                0.21,
                "a1051b",
                "300212",
                seed=713,
                n=87,
            )
    with plane(s, 3):
        if 1642.5 <= t < 1646:
            a1 = (-71, 19)
            a2 = (1376, 873)
            wd = track(1642, 3, 1643, 6, 1644, 18, 1645, 8, 1646, 1)
            if t < 1644:
                seg(*a1, *a2, WH, wd * 1.33)
                seg(*a1, *a2, "08060a", wd)
            else:
                if t < 1645:
                    seg(*a1, *a2, WH, wd * 2.11)
                seg(*a1, *a2, "020000", wd, sm(1646, 1644))
        ash(s, 24, 61, 1.0, 1, "060304", 0.79)
    if 1642 <= t < 1645:
        s.light = []
        s.edge = 0
        s.tone = 0.041
        s.vign = 0.053
        s.negative = (0, 124 if t < 1644 else 98, 0.98, t < 1644)
        s.white = 0.09 if t < 1644 else 0


# 镜头 076 · 承受斩击。60 fps 第 3320 至 3337 帧。
def recoil(s):
    t = s.F
    v = sm(1660.45, 1663.94)
    h = sm(1666.31, 1669)
    s.lens(36 * (1 - v), -6, 1.06 - 0.031 * v, -0.6 - 1.39 * h, 0.81)
    s.blur(-63 * (1 - v) + 11 * h, 21 * h, 0.02 * (1 - v), -1 * h, 560, 378)
    s.soft = 2.21 * (1 - v) + 2.71 * h
    crimsonstage(s, 648, 651, 0.942)
    q = gojo_pose(
        (481, 484, 2.91, 0.71, 159, 1038, 14),
        (739 - 81 * (1 - v), 271 + 34 * (1 - v), 23, 0.85, 1.08),
        (
            636,
            979,
            289 + 327 * v - 167 * h,
            871 - 283 * v + 97 * h,
            0.94,
            -19 + 6 * v - 19 * h,
            "back",
            3,
            1,
            0.14,
        ),
        (832, 815, 943, 1184, 0.92, 102, "fist", 0),
        twist=-9,
        seat=0.63,
        wind=-61,
    )
    with plane(s, 2):
        keyact(
            s,
            q,
            key=marrow,
            body=False,
            shade=0.21,
            side=1,
            rim="d4f2ff",
            op=0.93,
            gaze=0.34,
            power=0.46,
            smile=-0.53,
            say=0.06,
            pitch=0.34,
            fury=0.87,
            highkey=True,
        )
        if v > 0.01:
            fill(grad(612, 819, 514, 376, ("060104", 0.44), ("000000", 0)), 0.84)
            inkspray(
                s, (478, 459), 0.36 + 0.14 * v, -151, 0.63, 0.61, "810615", "49010a", 492, 61, 0.38
            )
    with plane(s, 3):
        ash(s, 34, 31, 1.4, 1, "020206", 0.71)


# 镜头 077 · 反转术式。60 fps 第 3338 至 3365 帧。
def reversal(s):
    t = s.F
    u = sm(1669, 1674)
    v = sm(1672, 1679)
    s.lens(-31 * (1 - u), 31 * (1 - u), 1.04 + 0.36 * (1 - u), 2.9 * (1 - u), 0.64)
    s.soft = sm(1673, 1669) * 3.48
    s.blur(-16 * s.arrive, 3.0, -0.079 * s.arrive, -0.84 * s.arrive)
    crimsonstage(s, 657, 692, 1.31, "d00516")
    q1 = gojo_pose(
        (648, 387, 1.91, 0.27, 801, 812, 7),
        (626, 227, -20, 0.23, 1.04),
        (297, 611, 496, 397, 1.02, 81, "comb", 3, 1, 0.32),
        (1021, 309, 1239, 521, 1.0, 141, "fist", 0),
        wind=93,
        twist=-31,
    )
    q2 = gojo_pose(
        (676, 281, 1.79, 0.19, 671, 711, 8),
        (648, 173, -18, 0.15, 1.03),
        (239, 622, 403, 322, 0.94, 38, "comb", 3, 1, 0.31),
        (1087, 399, 1224, 703, 1.05, 152, "fist", 0),
        wind=97,
        twist=21,
    )
    q3 = gojo_pose(
        (661, 291, 1.74, 0.11, 674, 732, 9),
        (676, 164, -7, 0.24, 1.09),
        (246, 567, 302, 316, 0.917, 13, "comb", 3, 1, 0.17),
        (1071, 447, 1171, 713, 1.04, 155, "fist", 0),
        wind=113,
        twist=16,
    )
    q = pose(
        1669, q1, 1670, q1, 1673.47, q2, 1679.4, q3, 1683, q3, lead=0.15, delay=(0.16, 0.41), drag=0.31
    )
    wx, wy, roll = track(
        1669,
        (519, 403, 81),
        1670,
        (543, 419, 83),
        1671,
        (489, 382, 69),
        1672,
        (434, 339, 53),
        1673,
        (394, 305, 49),
        1674.5,
        (344, 301, 37),
        1676.5,
        (303, 319, 21),
        1679,
        (285, 351, 17),
        1682.5,
        (277, 379, 13),
    )
    q = shiftarm(q, 0, w=(wx, wy), ang=roll)
    q = put(q, tail=False)
    with plane(s, 2):
        keyact(
            s,
            q,
            key=gradekey("silver", "cypress", 0.54),
            shade=0.19,
            body=True,
            side=1,
            rim="f0eee7",
            op=0.95,
            power=0.84,
            fury=0.97,
            pitch=0.68,
            smile=0.56 * v,
            gaze=0.36,
            highkey=True,
        )
        k = sm(1670.37, 1672.11) * sm(1679.8, 1676.01)
        if k:
            a0 = q.hand(0, -3, -105)
            x, y = 592 - 14 * v, 340 - 22 * v
            pts = [
                off(
                    ip(a0, (x, y), j * 0.1),
                    18 * sin(1.74 * j + 0.66 * t) * sin(0.31416 * j),
                    21 * cos(j * 2.1 + 0.52 * t) * sin(0.31416 * j),
                )
                for j in range(11)
            ]
            if t < 1674:
                strand(
                    s,
                    [
                        off(a0, -304, 49),
                        off(a0, -266, -9),
                        off(a0, -239, -19),
                        off(a0, -188, -6),
                        off(a0, -172, 16),
                        off(a0, -105, 11),
                        off(a0, -76, 36),
                        a0,
                    ],
                    4.2,
                    "14dfff",
                    919,
                    k * sm(1674, 1672),
                    0.88,
                    "001126",
                    1,
                    2,
                )
            strand(s, pts, 4.3, "18cfff", 448, k, 0.89, "031021", 1, 2.0)
            halo(s, *a0, 56, "21bfff", 0.41 * k, 0.68, 0.56 * k)
            glow(x, y, 77, "36e5ff", k * 0.39)
    with plane(s, 3):
        iceflare(s, 1283, 344, 319, 0.78 * v, "ff988d", 516, -1, 0.19)
        dust(s, 176, 117, 0.87, 1.26, 0.68, "ffaba7", 1.31, 19)
        ash(s, 41, 554, 1.2)


# 镜头 078 · 掌心愈合。60 fps 第 3366 至 3385 帧。
def heal(s):
    t = s.F
    x, y, a, g, k = track(
        1683,
        (-79, 719, 1, 0.38, 0.93),
        1684,
        (458, 816, 6, 0.43, 0.52),
        1685,
        (644, 849, 16, 0.24, 0.28),
        1686,
        (621, 863, 26, 0.17, 0.09),
        1687,
        (599, 868, 33, 0.03, 0.06),
        1689.52,
        (527, 868, 37, -0.04, 0.11),
        1690,
        (494, 849, 36, -0.06, 0.11),
        1691,
        (26, 809, 7, 0.01, 0.59),
        1692.5,
        (-197, 825, 1, 0.23, 0.77),
    )
    s.lens(0, 0, 1, 1.14, 0.21)
    s.blur(-21 * pulse(1691, 0.57), 0, 0)
    crimsonstage(s, 754, 638, 0.84, "d1060a")
    with plane(s, 2):
        with dyes(gradekey("backs", "cypress", 0.61), "ffeae1", 1, 6.6, 0.18, shine=0.86):
            with tr(x, y, 4.91 + 0.54 * g, a, 5.66):
                gesture(
                    0,
                    0,
                    1,
                    0,
                    "back",
                    1,
                    True,
                    g,
                    (0.12 * k + 0.036, 0.37 * k, 0.41 * k, 0.55 * k + 0.19, 0.77 * k + 0.33),
                )
        fill(grad(642, 811, 672, 217, ("160504", 0.53), ("160902", 0)))
    with plane(s, 3):
        ash(s, 41, 782, 2, 1, "020205", 1.47)


# 镜头 079 · 再次结印。60 fps 第 3386 至 3403 帧。
def returnseal(s):
    t = s.F
    v = sm(1693.91, 1697.1)
    s.lens(0, 7, 1.04 - 0.02 * v, 1.3 - v, 0.64)
    s.blur(12 * pulse(1695, 1.2), 0, 0)
    s.soft = 3.1 * pulse(1695.1, 1.39)
    crimsonstage(s, 763, 663, 0.91, "ad0914")
    x = 192 + 142 * v
    q = gojo_pose(
        (x - 116, 709, 5.16, 0.43, x - 92, 1922, -4),
        (x, 303, -17, 0.42, 1.05),
        (342, 1142, 783 - 104 * v, 839, 0.841, -2 - 7 * v, "sign", 3, 1, 0.11 - 0.17 * v),
        (1136, 1094, 1255, 1516, 0.9, 174, "fist", 0),
        twist=7,
        seat=0.43,
        wind=-83,
    )
    with plane(s, 2):
        keyact(
            s,
            q,
            key=gradekey("shade", "cypress", 0.64),
            shade=0.16,
            body=False,
            rim="fffaf3",
            side=1,
            edge=7.31,
            gaze=0.46,
            op=0.91,
            fury=1.16,
            pitch=0.21,
            smile=0.79,
            say=0.17,
            highkey=True,
            power=0.56,
        )
        fill(grad(432, 779, 462, 281, ("010103", 0.62), ("010103", 0.23), ("030305", 0)))
        fill(grad(-41, 351, 394, 269, ("000108", 0.78), ("000406", 0.0)))
    with plane(s, 3):
        ash(s, 34, 716, 1.61, 1, "140106", 0.91)
        glow(637, 341, 449, "e9efff", 0.04)
