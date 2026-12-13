"""第 3 幕 ｜ 宿傩蓄势、五条悟抬颏、斩线掠过等分镜。"""

import paint as p
import random
from blocking import gojo_pose, sukuna_pose, airspeed, armcel, dragink, keyact, shiftarm, shreds
from celluloid import dust, windline
from choreo import pose, put
from concrete import rip, slate
from dataclasses import replace
from district import hail, highrise
from kinetics import glintplate, streakfield
from lens import plane
from math import cos, sin
from metropolis import face4, skyline
from noir import K, WH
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
    norm,
    off,
    pulse,
    seg,
    sm,
    tint,
    tr,
)
from pavement import fractures, plumetrail
from pencil import D110, D140, D180, D200, D220, D90, DARK, PAPER, cuts, lightpen, slash, teeth
from performers import focuspt
from studio import rot, track
from viaduct import deepair
from violet import ash
from weather import cloud, halo, iceflare, sky


def tremor(s, top=0.34):
    return top * max(
        (
            pulse(n, w)
            for n, w in (
                (1344.1, 0.81),
                (1346, 0.73),
                (1349.7, 1.11),
                (1351.28, 0.7),
                (1355.3, 0.94),
                (1358.5, 0.89),
                (1365, 1.12),
                (1369, 0.84),
                (1379, 1.07),
                (1383.6, 0.71),
                (1388, 1.21),
            )
        ),
        default=0.0,
    )


# 镜头 056 · 宿傩蓄势。60 fps 第 2644 至 2669 帧。
def windup(s):
    t = s.F
    cut0 = sm(1322, 1326.4)
    s.lens(108 * (1 - cut0) - 36 * s.u, 26 * (1 - cut0), 1.09, -5.4 + 3 * s.u, 0.43)
    s.tone = 0.23
    s.edge = 0.65
    s.grain = 0.57
    s.vign = 0.23
    s.blur(-70 * (1 - cut0), 28 * (1 - cut0), 0.031 * (1 - cut0), -1.2 * (1 - cut0))
    s.bgblur = 1.74
    s.midblur = 1.39
    with plane(s, 0):
        sky(
            s,
            ("00132d", "36669d", "ffffff", "e4effb", "fffef9"),
            -222,
            -149,
            1,
            0,
            0.96,
            (1227, 618, 571, 0.66),
            0.53,
            0.23,
            45,
        )
        skyline(s, "roof", -523 + 819 * s.u, 882, 1.24, 4, 1, False, 1.01, 0.86, -9)
    with plane(s, 1):
        for j in (-1, 0):
            skyline(
                s,
                "glass" if j == -1 else "dark",
                197 * j + 1156 * s.u + 1709 * j - 95,
                926 - 79 * s.u - 29 * j,
                1.14,
                22 + 5 * j,
                0,
                True,
                1.06,
                0.97,
                -9,
            )
        airspeed(s, 28, 1, 0.34, -13, 0.88, "f2faff", 0, 1.63)
        glow(961, 545, 376, WH, 0.31, 144)
        hail(s, (585, 215), 131, 0.4 + 0.25 * s.u, 0.74, 417, "iron", 274, 1, (0, 360), 14, 0.13)
    q0 = sukuna_pose(
        (680, 236, 0.89, -0.79, 672, 418, 4),
        (638, 169, -17, -0.67, 1.02),
        (493, 309, 413, 291, 1.0, -87, "talon", 0),
        (856, 321, 765, 416, 1.03, -122, "fist", 2),
        (594, 594, 681, 723, 9, 1.0, 1, 1.12, 1),
        (872, 451, 793, 629, 41, 0.96, 1, 1.15),
        wind=134,
        twist=-11,
        seat=-0.46,
        lift=0.45,
    )
    q1 = sukuna_pose(
        (632, 215, 0.93, -0.4, 655, 395, -12),
        (608, 145, -12, -0.25, 1.02),
        (513, 316, 597, 397, 1.32, 11, "fist", 2, -1, 0.82),
        (764, 286, 639, 341, 1.12, -125, "grip", 3, 1, 0.73),
        (556, 569, 598, 638, 24, 0.81, -1, 1.29, 1),
        (861, 457, 767, 587, 13, 0.94, 1, 1.12),
        wind=103,
        twist=-16,
        seat=0.27,
        lift=0.13,
    )
    q2 = sukuna_pose(
        (615, 204, 1.005, -0.37, 635, 396, -7),
        (602, 145, -12, -0.24, 1.05),
        (493, 347, 546, 368, 1.37, 5, "fist", 2, 1, 0.62),
        (759, 255, 596, 291, 1.21, -116, "grip", 3, 1, 0.33),
        (529, 582, 612, 636, 14, 0.8, 1, 1.37, 1),
        (838, 453, 706, 604, 16, 0.9, 1, 1.16),
        wind=62,
        twist=-13,
        seat=0.14,
        lift=0.17,
    )
    q = pose(1322, q0, 1326, q1, 1327.2, q1, 1329, q2, 1335, q2, lead=0.29, drag=0.16)
    q = put(q, x=q.x + 678 * (1 - cut0) - 57 * sm(1328, 1335), y=q.y - 99 * (1 - cut0) + 33)
    with plane(s, 2):
        if t < 1326:
            dragink(s, q, 137, -36, -4, 2, 0.47 * (1 - cut0), "grey")
        helper = {} if t < 1324 else dict(omit=(0, 1), extra=interseal)
        if t >= 1324:
            q = locked(q)
        keyact(
            s,
            q,
            key="silver",
            side=1,
            blue=0.33,
            edge=4.2,
            op=0.83,
            mark=0.69,
            power=0.64,
            shade=0.06,
            pitch=0.42,
            gaze=-0.26,
            fury=1.08,
            smile=0.39,
            fringe=0.83,
            **helper,
        )
        if t < 1327:
            for j in range(41):
                rd = random.Random(8 + j)
                x = rd.uniform(-134, 167) + q.x
                y = rd.uniform(-111, 434) + q.y
                blade(
                    (x, y), (x + 351, y - 119), rd.uniform(1.0, 16.0), "060912", 0.89 * (1 - cut0), -4
                )
    with plane(s, 3):
        dust(s, 131, 14, 1.26, 4, 0.79, WH, 7.0, -9)
        ash(s, 48, 441, 5.0, 1, "15161a", 0.9)
    if t < 1326.5:
        s.shader = rip(28, (1 - cut0) * 3.41, 611)


def slicedface(s, t):
    # independent rear lumina and window mullions; radial impact fractures are painted only after contact.
    def front(dx, dy, tilt, hit):
        with tr(dx, dy, 1, tilt):
            face4([(22, -318), (787, -329), (719, 891), (65, 821)], "day", 7, 21, 26, 2, 0.04, 1, 2)
            face4([(751, -314), (851, -317), (826, 823), (728, 858)], "dark", 185, 4, 24, 5, 0.1)
            for j in range(7):
                xx = 35 + 116 * j
                w = 9 - 3 * (j % 2)
                seg(xx, -71, xx - 13, 809, "151419", w, 0.84)
                seg(xx + w * 0.6, -77, xx - 13 + w * 0.61, 816, "e0dfd1", 1.54)
            for j in range(13):
                yy = j * 69 - 13
                seg(43, yy, 741, yy + 11, "090b11", 5.43)
                seg(43, yy + 3, 741, yy + 14, "b4bcba", 2.3, 0.63)
                seg(43, yy + 11, 739, yy + 22, "06090d", 2.88)
            draw(
                [(36, -116), (756, -192), (716, 843), (68, 867)],
                grad(
                    154,
                    -183,
                    319,
                    763,
                    ("ffffff", 0.78),
                    ("fff9da", 0.36),
                    ("0a0b0b", 0.19),
                    ("070b10", 0.87),
                ),
                o=0.97,
            )
            for j in range(79):
                rd = random.Random(16 + j)
                x = rd.uniform(46, 671)
                y = rd.uniform(-111, 376)
                if j % 3 == 1:
                    seg(x, y, x + rd.uniform(11, 37), y + 0.1, "e7eff2", rd.uniform(1.01, 4.0), 0.71)
            if hit:
                for i in range(5):
                    x0 = 193 + i * 84
                    y0 = 543 - 78 * i
                    fractures(s, x0, y0, 121 * hit, 45 + i, "2a2929", "f8ffff", 1.1, 0.76, 7, 6)

    t2 = sm(1337.71, 1342.91)
    if t < 1340:
        front(-57 + 56 * t2, -71, 2.1, 0)
    else:
        a = sm(1340, 1353)
        with clip([(-148, -150), (921, -132), (-98, 779), (-156, 768)]):
            front(-26 - 29 * a, -91 + 41 * a, 0.61 + 4.1 * a, 1.0)
        with clip([(-98, 779), (921, -132), (934, 733)]):
            front(11, -84 + 17 * a, 1.8, 1.0)
        for n in range(5):
            x = 126 + 89 * n
            y = 581 - 79 * n
            hail(s, (x, y), 29, 0.49 * a, 0.38, 96 + n, "grey", 625, 1.0, (-137, 29), 19, 0.01)


def dodge(s):
    t = s.F
    u = sm(1335, 1338.42)
    v = sm(1338.93, 1342.7)
    x, y, z, a, vw = track(
        1335,
        (563, 296, 2.61, -13, -0.13),
        1337,
        (618, 289, 2.43, -6, -0.14),
        1338,
        (668, 279, 2.37, -1, -0.12),
        1339,
        (694, 273, 2.34, 1, -0.08),
        1340,
        (807, 276, 2.49, 7, -0.09),
        1342,
        (866, 258, 2.36, 13, -0.13),
        1343,
        (874, 248, 2.28, 16, -0.14),
        1352.5,
        (836, 258, 2.41, 14, -0.29),
    )
    s.lens(-28 * u, 32 - 14 * v, 1.02, 0.81 - 2.61 * v, 0.7, 2.2)
    s.vign = 0.27
    s.grain = 0.57
    s.edge = 0.47
    s.bloom = 0.19
    s.tone = 0.17
    s.bgblur = 1.04
    s.soft = tremor(s, 4.21) + 2.96 * sm(1346, 1351)
    with plane(s, 0):
        sky(s, "tower", -243, -139, 1.06, 0, 1.02, None, 0.33, 0.07, 163)
        skyline(s, "day", 69 - 123 * u - 134 * v, 806, 1.1, 4, 0, True, 0.88, 0.87, 0)
        highrise(1136 - 76 * u, 392, 62, 538, 0.09, 0.99, 0.19, 0.27, -0.21, "glass", "grey", 13)
    with plane(s, 1):
        slicedface(s, t)
        glow(174, 0, 541, WH, 0.35)
        fill(grad(76, 124, 907, 61, ("fffdee", 0.36), ("fffdf4", 0.17), ("fcf5ef", 0)))
        if t >= 1341:
            ash(s, 161, 784, 1.67)
    with plane(s, 2):
        import windcut

        windcut.lean(s, x, y, z, a, u, v)
        if t >= 1338:
            ex = track(1338, 533, 1339, 576, 1340, 724, 1343, 722, 1353, 688)
            sx = track(1338, -33, 1339, -14, 1340, -33, 1343, -91, 1353, -102)
            w = track(1338, 26, 1339, 24, 1340, 18, 1342, 11, 1343, 13, 1353, 11)
            a0 = (sx, 791)
            b0 = (ex, -92)
            if t < 1343:
                seg(*a0, *b0, "fffef9", w * 2.55)
                seg(*a0, *b0, "020308", w * 1.89)
            else:
                with clip([(0, 800), (0, -100), (611, -104), (609, 811)]):
                    line([a0, b0], slate, w * 1.14)
                    line([off(a0, 7, 4), off(b0, 7, 4)], "fffef2", 1.04)
        if t > 1341:
            hail(s, (441, 267), 91, (t - 1342) * 0.039, 0.42, 9, "dark", 837, 1.0, (-188, -52), 16)
    with plane(s, 3):
        dust(s, 133, 812, 1.08, 1.0, 0.73, WH, 3.64, -42)
        if t > 1342:
            iceflare(s, 537, 608, 151, 0.32, WH, 162, 1, 0.1)
            fill(
                grad(-10, 121, 1152, 627, ("e7f4ff", 0.17), ("d7ecff", 0.10), ("dff3ff", 0)),
                0.54 + 0.36 * pulse(1346, 1.3),
            )
            if t > 1351:
                s.blur(-51 * sm(1351.14, 1352.58), 11, 0, 1, 641, 260)
                windline(s, 146, 4.7, -11, 0.53 * sm(1351.07, 1352.46), 432, "0d1017", (41, 194), 3.4)
    if 1340 <= t < 1343:
        s.light = []
        s.bloom = 0
        s.grain = 0.33
        s.edge = 0.0
        if t >= 1341:
            with plane(s, 3):
                glintplate(s, (719, 174), 0.66, 46 + int(t), t >= 1342, False)
        with plane(s, 3):
            # A moving black strip cuts the negative across the right eye for 3 exposures.
            q = 766 + 91 * sm(1340.88, 1342.43)
            draw(
                [(q, -131), (1371, -146), (1468, 883), (q - 122, 831)],
                grad(q - 19, 231, q + 156, 261, ("000000", 0), ("000000", 0.38), ("000000", 0.91)),
                o=0.93 if t < 1341.5 else 0.68,
            )
        s.negative = (0, 129 if t < 1341 else 142, 6.43, t >= 1342)
        s.blur(0, 0, 0.102 + sm(1340, 1341.6) * 0.098, 0, 575, 337)


# 镜头 057 · 五条悟抬颏。60 fps 第 2670 至 2675 帧。专用原画见 windcut.py。
def whiplash(s):
    dodge(s)


# 镜头 058 · 斩线掠过。60 fps 第 2676 至 2705 帧。专用原画见 windcut.py。
def rift(s):
    dodge(s)


def wardoff(t):
    cat1 = gojo_pose(
        (827, 262, 2.2, -0.53, 906, 808, 2),
        (718, 99, -21, -0.44, 1.05),
        (409, 629, 651, 779, 1.11, 105, "open", 2, -1, 0.73),
        (1154, 650, 1112, 891, 0.86, 171, "fist", 0),
        wind=59,
        twist=8,
        seat=-0.24,
    )
    cat2 = gojo_pose(
        (835, 252, 2.1, -0.36, 858, 791, 8),
        (737, 113, -14, -0.43, 0.95),
        (458, 518, 843, 489, 1.1, 102, "talon", 2, -1, 0.76),
        (1089, 671, 1197, 903, 0.94, 173, "fist", 0),
        wind=31,
        twist=6,
        seat=-0.22,
    )
    cat3 = gojo_pose(
        (855, 280, 2.18, -0.37, 879, 813, 7),
        (727, 104, -16, -0.42, 1.03),
        (465, 484, 884, 315, 1.05, 63, "cast", 2, -1, 0.71),
        (1080, 691, 1142, 920, 0.93, 158, "fist", 0),
        wind=82,
        twist=9,
        seat=-0.22,
    )
    cat4 = gojo_pose(
        (877, 244, 2.16, -0.39, 881, 808, 8),
        (742, 90, -21, -0.51, 1.01),
        (458, 513, 912, 289, 1.12, 66, "cast", 2, -1, 0.8),
        (1113, 688, 1199, 890, 0.91, 165, "fist", 0),
        wind=66,
        twist=8,
        seat=-0.22,
    )
    C = pose(
        1355,
        cat1,
        1356,
        cat2,
        1357,
        cat3,
        1358,
        cat4,
        1360.6,
        cat3,
        1366.8,
        cat4,
        f=t,
        lead=0.13,
        drag=0.29,
    )
    A = sukuna_pose(
        (1, 715, 2.64, -0.87, -106, 1309, 18),
        (33, 476, 23, 2, 1.06),
        (412, 846, 662, 771, 0.98, 31, "fist", 0),
        (366, 766, 465, 709, 0.95, 63, "punch", 2, -1),
        wind=-125,
        twist=-6,
        seat=-0.7,
        back=True,
    )
    B = sukuna_pose(
        (63, 687, 2.66, -0.72, -71, 1263, 23),
        (69, 401, 12, 2, 1.12),
        (534, 919, 768, 706, 0.94, 21, "fist", 0),
        (411, 732, 603, 641, 1.06, 51, "punch", 2, -1),
        wind=-155,
        twist=-5,
        seat=-0.85,
        back=True,
    )
    D = sukuna_pose(
        (68, 669, 2.64, -0.74, -45, 1226, 15),
        (51, 409, 16, 2, 1.09),
        (592, 888, 819, 759, 0.88, 23, "fist", 0),
        (418, 552, 766, 369, 0.86, 65, "punch", 2, -1),
        wind=-108,
        twist=-8,
        seat=-0.64,
        back=True,
    )
    E = sukuna_pose(
        (43, 696, 2.56, -0.69, -53, 1273, 14),
        (39, 429, 22, 2, 1.07),
        (593, 854, 843, 749, 0.89, 28, "fist", 0),
        (425, 549, 785, 372, 0.89, 64, "punch", 2, -1),
        wind=-82,
        twist=-15,
        seat=-0.43,
        back=True,
    )
    R = pose(1355, A, 1356, B, 1357, D, 1358, E, 1360.6, D, 1366.8, E, f=t, drag=0.24, lead=0.11)
    if t >= 1357:
        pt = C.hand(0, 0, 0)
        R = shiftarm(R, 1, w=off(pt, -123, 59), ang=66 + 3 * sin(t * 1.11))
    return C, R


# 镜头 059 · 肩前交锋。60 fps 第 2706 至 2733 帧。
def follow(s):
    t = s.F
    v = sm(1353, 1355.7)
    j = pulse(1357, 1.1)
    hit = pulse(1358.7, 1.63)
    s.lens(
        1 + 26 * (1 - v) - 26 * hit,
        3 + 172 * (1 - v) - 8 * hit,
        1.024 + 0.714 * (1 - v),
        1.16 - 3 * v,
        0.94,
    )
    s.grain = 0.49
    s.tone = 0.184
    s.edge = 0.48
    s.vign = 0.19
    s.soft = tremor(s, 4.7)
    s.bloom = 0.27
    s.blur(-19 * j, 14 * pulse(1356, 1.3), -0.066 * pulse(1354, 1.47), -1.34 * pulse(1356.5, 0.6))
    C, R = wardoff(t)
    with plane(s, 0):
        sky(s, deepair, -229, -175, 1.0, 0, 0.94, (7, 677, 631, 0.42), 0.24, -0.04, 368)
    with plane(s, 1):
        dust(s, 143, 96, 0.83, 1.63, 0.67, WH, 4.61, -23)
        glow(662, 508, 429, "b9e5ff", 0.34)
    with plane(s, 2):
        keyact(
            s,
            C,
            key="backs",
            blue=0.0,
            power=1.21,
            op=1.0,
            fury=0.81,
            pitch=0.26,
            gaze=-0.65,
            smile=-0.33,
            say=0.26,
            streak=91,
            rim="eaeaff",
            edge=5.6,
            side=-1,
            shade=0.04,
        )
        if t >= 1355.51:
            # The trailing hand is on the dark side of the shot. The near cuff crosses the guard.
            keyact(s, R, key="shade", blue=0.31, side=1, edge=4.86, shade=0.14, omit=(1,))
            armcel(R, 1, 0, key="backs", edge=3.44, side=1, shade=0.02)
            if t >= 1356.75:
                x, y = C.hand(0, 0, 0)
                slash((x - 108, y + 33), (x + 9, y + 74), -32, 4.6, "171b20", 0.88)
                shreds(s, x - 23, y - 13, -163, 19, 0.65 * hit, 483, 177, "fffcd9")
                airspeed(s, 66, 1, 0.37 * hit, -22, 0.27)
                if t < 1360:
                    halo(s, x - 31, y, 136, WH, 0.21 * hit, 1.31, 0.34 * hit)
    with plane(s, 3):
        if 1357 < t < 1360:
            streakfield(s, 839, 307, 84, 1.14, 66, 1.0, "ffffff", 0.83 * hit, 1.47, 56, 646)
            glow(655, 161, 398, WH, 0.35 * hit)
            glow(801, 269, 228, "fff1d1", 0.24 * hit)
        dust(s, 55, 49, 1.16, 0.54, 0.54, WH, 4.11, -48)
        if t > 1357:
            iceflare(s, 1068, 646, 91, 0.19, WH, 123, 1, 0.21)


# 镜头 060 · 六眼侧写。60 fps 第 2734 至 2753 帧。专用原画见 blueglint.py。
def listen(s):
    t = s.F
    u = sm(1367, 1370.61)
    s.lens(0, 0, 1.01, -1.71 + u * 2, 0.22)
    s.tone = 0.19
    s.vign = 0.22
    s.grain = 0.57
    s.soft = tremor(s, 4.26)
    s.bloom = 0.22
    s.edge = 0.21
    s.blur(46 * pulse(1368, 1.62), 0, 0, 0, 391, 351)
    with plane(s, 0):
        sky(s, "tower", -241, -161, 1.04, 0, 1.0, (92, 613, 487, 0.61), 0.31, 0.0, 15)
    with plane(s, 1):
        glow(107, 518, 401, WH, 0.66)
    with plane(s, 2):
        import blueglint

        blueglint.glint(s)
    with plane(s, 3):
        dust(s, 82, 813, 0.96, 1.1, 0.53, WH, 2.8, -31)
        glow(69, 594, 336, WH, u * 0.29)


def toppleshell(s, u, style="roof", h=1116):
    # Long vertical ribs and full-width shadows, with the bright edge changing faces.
    a = (416 - 298 * u, -156)
    b = (913 + 128 * u, -176)
    c = (1374 - 152 * u, h)
    d = (-126 + 172 * u, h)
    n = tint("65747d", "132833", u)

    def panel(v, r):
        return ip(ip(a, b, v), ip(d, c, v), r)

    for j in range(6):
        lo = j / 6
        hi = (j + 1) / 6
        alt = style if j < 4 else "glass"
        face4(
            [panel(lo, 0), panel(hi, 0), panel(hi, 1), panel(lo, 1)],
            alt,
            711 + 5 * j,
            5,
            23,
            3 if j % 2 else 2,
            0.21,
            1,
            1.64,
        )
        seg(*panel(lo, 0), *panel(lo, 1), "030508", 5.57)
        seg(*panel(lo + 0.003, 0), *panel(lo + 0.003, 1), n, 1.8)
    for i in range(24):
        v = i / 23.0
        w = 0.012 if i % 3 == 0 else 0.004
        draw([panel(0, v - w), panel(1, v - w), panel(1, v), panel(0, v)], "040606", o=0.89)
        seg(*panel(0, v), *panel(1, v), "718284", 1.16, 0.63)
    with clip([a, b, c, d]):
        for j in range(7):
            x = 1054 - j * 129 - (u - 0.49) * 868
            draw(
                [(x - 166, -230), (x - 104, -256), (x - 371, 1018), (x - 412, 974)],
                grad(x, -41, x - 312, 701, ("fffcef", 0.79), ("b7e2fd", 0.37), ("d8eaff", 0)),
                o=0.14 + 0.13 * (j % 3),
            )
        fill(grad(0, -67, 164, 681, ("040811", 0.08), ("030811", 0.18), ("000003", 0.81)))


# 镜头 061 · 楼体崩塌。60 fps 第 2754 至 2781 帧。
def collapse(s):
    t = s.F
    u = norm(1377, 1391, t)
    a = sm(1382, 1390)
    s.lens(-11 + 73 * a, 31 - 61 * a, 1.04 + 0.88 * a * a, -1.1 - 0.56 * a, 1.0)
    s.tone = 0.21
    s.grain = 0.68
    s.vign = 0.21
    s.soft = tremor(s, 2.13)
    s.bloom = 0.26
    s.edge = 0.42
    s.bgblur = 1.11
    s.blur(0, 6 * sm(1386, 1389), 0.017 + 0.15 * sm(1387.6, 1389.91), 0, 501, 506)
    with plane(s, 0):
        sky(
            s,
            ("254769", "adc9e1", "fdfdfc", "e9eefc", "ffffff"),
            -222,
            -146,
            1,
            0,
            0.98,
            (184, 188, 417, 0.57),
            0.34,
            -0.07,
            5,
        )
        glow(141, 469, 763, WH, 0.93)
    with plane(s, 1):
        toppleshell(s, u)
        fill(
            grad(
                -51,
                381,
                1281,
                338,
                ("fbfdff", 0.63),
                ("d1e6fa", 0.17),
                ("0d437e", 0.026),
                ("b1ddff", 0.14),
            )
        )
        if t <= 1387:
            iceflare(s, 434 - 281 * u, 219 + 21 * u, 415, 1.15 * sm(1389, 1383), WH, 546, 1, 0.51)
        if t <= 1388:
            iceflare(s, 529 + 211 * u, 151 + 48 * u, 104, 0.72 * sm(1388, 1380), WH, 136, 1, 0.27)
        for i in range(7):
            xx = 208 + i * 156
            cloud(
                xx, 560 - 74 * u + 66 * cos(i * 2), 276, 0.89, "0c1015", "7c858b", i, 13 + 42 * u, 1.0
            )
    with plane(s, 2, 1.06):
        for n in (0, 1):
            x = 287 + n * 647 + 13 * u
            v = sm(1386.33, 1378.67)
            glow(x, 626, 358, "fa6523", 0.53 * v)
            for j in range(4):
                cloud(
                    x + 72 * sin(j * 3.91),
                    644 - 86 * u - 71 * cos(j * 5),
                    141 + 22 * j,
                    v,
                    "462429",
                    "ff8637",
                    16 + j + 4 * n,
                    17 * u + 42 * j,
                )
            if v:
                focuspt(s, x, 591, 151, "ff6418", 0.64 * v, 0.71)
        for i in range(7):
            x = 64 + 198 * i
            y = 710 - 141 * u + 58 * sin(3 * i)
            cloud(x, y, 232 + 41 * sin(i * 7), 0.99, "0b1014", "474c4d", 7 + i, 43 * u + 0.31 * i)
            cloud(x + 103, y + 124, 249, 0.99, "060a11", "4f5a5d", 15 + i, -36 * u)
        hail(s, (662, 593), 215, 0.43 + 0.27 * u, 0.91, 664, "iron", 553, 1.31, (-181, -11), 16, 0.29)
    with plane(s, 3):
        dust(s, 416, 141, 1.7, 1.4, 0.68, "e4e4d9", 3.0, -58)
        hail(s, (561, 566), 29, 0.27 + 0.5 * u, 1.1, 739, "dark", 337, 1.38, (-171, -9), 26, 0.36)
        if u > 0.66:
            plumetrail(
                s, 433, 614, 367, 16, 6, sm(0.66, 1.0, u), 1, 1, u, ("07090b", "363b3b"), 1.64, 0.68
            )
            fill("05080c", 0.51 * sm(0.81, 1, u))
            if t >= 1388:
                # Dust between the lens and the last cloud gives a material wipe
                # directly into a shaft. Preserve texture right up to the cut.
                dd = sm(1388.4, 1390.4)
                dust(s, 51, 741, 2.8, 2.44, 0.92, "b0bdc9", 12.8 * dd + 0.56, 77)
                glow(972, 403, 372, "475163", 0.21 * dd, 192)
                glow(551, 601, 399, "4d565b", 0.13 * dd, 217)
    if t >= 1389.66:
        s.fade = sm(1389.66, 1391) * 0.24


def interseal(q):
    # Hands at the instant of the cut. One thumb locked over the inside
    # of the opposite wrist, both sleeves receding out of page.
    from memoryink import quills

    t = p.F
    v = sm(1327.3, 1329.6, t)
    at0 = off((q.x, q.y), -17 - 41 * v, 137 - 26 * v)
    with q.canvas():
        for i in (0, 1):
            q.arm(i, 1)
            q.shoulderblend(i)
            q.arm(i, 4)
    with tr(*at0, 1.0, -21 + 12 * v):
        # The upper wrist turns across the other tattoo.
        draw(
            "M-64 32L-56 19 -31 13 7 25 29 42 29 58 -7 74 -41 68 -60 55Z",
            grad(-35, 21, 0, 72, D110, D200, D140),
            K,
            2.49,
        )
        draw(
            "M-54 17Q-32 39 -46 65L-38 68Q-24 52 -45 15Z M-37 14Q-17 46 -31 69L-21 71Q-7 44 -27 15Z", K
        )
        cuts((-19, 65, 13, 67, 1.63, 3), (-54, 24, -19, 35, 1.37, 1), (-53, 50, -45, 60, 1.22, 1))
        draw(
            "M16 -41L46 -38 82 -43 88 -8 70 11 24 14Z",
            grad(44, -34, 55, 16, PAPER, D220, D110),
            K,
            2.41,
        )
        draw("M62 -40L56 -38 63 8 72 9Z M48 -36L40 -33 47 12 55 10Z", K)
        quills("M66 -32L68 -13 M74 0L60 0 M45 -26L29 -18 M-32 63L-15 63 -11 66 M23 56L14 69", 1.53, K)
        teeth((51, -22), (56, 6), 12, -146, 9, 1.4)
        # far palm wraps over thumb then index
        with tr(2 + 5 * v, 3 - 5 * v, 1.05, -4 - 7 * v):
            draw(
                "M44 -34L33 -37 24 -51 0 -54 -31 -52 -48 -38 -55 -19 -51 -11 -39 -9 -23 -21 -3 -6 -27 10 -21 22 7 26 23 17 49 11 54 -17Z",
                grad(-29, -52, 15, 16, PAPER, D220, D200, D140, D90),
                K,
                2.27,
            )
            draw(
                "M-47 -22L-39 -34 -28 -37 -14 -45 21 -43 31 -37 17 -33 5 -33 -14 -31 15 -24 22 -27 13 -8 -19 -7 -35 -18 -46 -9Z",
                D140,
            )
            draw(
                "M-52 -19L-51 -30 -29 -44 -11 -46 8 -42 13 -36 -16 -37 -33 -27 -47 -7Q-59 -7 -52 -19Z",
                grad(-39, -41, -13, -23, PAPER, D180, D220),
                K,
                1.46,
            )
            draw(
                "M-47 -7L-43 -20 -22 -33 -4 -33 7 -29 -13 -21 -23 -15 -28 2 -39 6 -46 3Z", D180, K, 1.84
            )
            quills(
                "M-50 -31L-43 -26 -34 -26 M-29 -45L-20 -36 M-44 -20L-39 -16 -33 -15 M-17 -31L-10 -24 M-14 -38L-9 -41 M-4 -50L15 -41 M27 -32L44 -22 M-27 -49Q-34 -51 -42 -43 M30 -7L19 -21 23 -11 M41 -29L45 -14 49 -9",
                1.45,
                K,
            )
            teeth((-15, -7), (-33, 0), 19, -32, 11, 1.19)
        # Knuckles foreshortened toward the viewer
        draw(
            "M-39 9Q-39 -11 -25 -23L-12 -25 -1 -15 28 -12 46 4 42 23 44 41 34 50 18 55 4 58 -11 55 -30 46 -47 27Z",
            grad(-22, -26, -3, 68, D220, D180, D140, D90),
            K,
            2.01,
        )
        draw("M-27 -12L-35 1 -31 11 -20 7 -11 -5 -17 17 16 14 36 33 41 16 12 -4 9 1 -17 -8Z", D90)
        for j in range(4):
            with tr(-27 + j * 1.64, 3 + j * 14, 1 - j * 0.074, 1 + j * 3, 0.86 - j * 0.049):
                draw(
                    "M-11 -3L-5 -9 13 -8 26 -13 44 -9 53 -3 55 4 44 8 34 7 13 12 -4 9 -13 3Z",
                    grad(11, -9, 13, 8, D220, D180, D140, D90),
                    K,
                    1.72,
                )
                quills(
                    "M3 -6L3 -2 8 3 M16 -7L13 -2 15 3 M37 1L44 2 37 5 M-9 6L-4 3 -1 4 M23 -9L27 -5",
                    1.13,
                    K,
                )
                teeth((38, 7), (46, 5), 10, -138, 5, 1.18)
                lightpen("M-9 -3L-6 -7 9 -6 M15 -7L24 -11", 1.36)
        with tr(6, -7, 1, -4 + 11 * v):
            draw(
                "M4 13L4 -2 3 -11 10 -23 16 -47 23 -65 28 -69 39 -68 44 -63 43 -50 38 -28 40 -11 43 -1 34 14Z",
                grad(13, -69, 37, -8, PAPER, D220, D180, D140),
                DARK,
                2.22,
            )
            draw("M12 -14L23 -23 25 -38 18 -47 19 -40 14 -25 6 -20 3 2 18 12Z", D110)
            quills(
                "M5 -8L14 -17 18 -29 M15 -47L26 -40 37 -38 M23 -38L26 -36 34 -35 M38 -31L34 -6 M31 -13L39 -20 M24 -60L24 -46 M17 -13L13 -3 15 8 M4 -13L5 11",
                1.61,
                K,
            )
            teeth((6, 3), (8, 12), 11, -51, 6, 1.1)
            lightpen("M25 -59L27 -65 39 -66 M21 -53L19 -46", 1.79)


def locked(q):
    v = sm(1327.3, 1329.6, p.F)
    center = off((q.x, q.y), -17 - 41 * v, 137 - 26 * v)

    def c(x, y):
        return add(center, rot((x, y), -21 + 12 * v))

    q = shiftarm(q, 0, e=off(q.limb(0), -2, 8), w=c(-34, 44), hand="none", ang=153)
    q = shiftarm(q, 1, e=off(q.limb(1), 8, 3), w=c(61, -18), hand="none", ang=-89)
    return put(q, arms=tuple(replace(a, scale=b) for a, b in zip(q.arms, (0.94, 0.96))))
