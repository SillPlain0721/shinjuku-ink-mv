"""第 8 幕 ｜ 宿傩倚墙。"""

import random
from arms import axis
from blocking import sukuna_pose, armcel, keyact, shiftarm
from choreo import pose, put
from dataclasses import replace
from energy import boltpaths
from lens import cel, plane
from math import sin
from noir import K, scratch
from paint import (
    add,
    angle,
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
    sm,
    tr,
)
from pencil import (
    D110,
    D140,
    D180,
    D200,
    D220,
    D36,
    D64,
    D90,
    DARK,
    PAPER,
    cuts,
    join,
    quill,
    sl,
    slash,
    tear,
    teeth,
)
from performers import focuspt
from studio import point, track
from vertigo import onhead
from violet import ash
from wasteland import (
    arcprism,
    brickdust,
    copper,
    firemotes,
    majorfracture,
    ochre,
    plates,
    steelbar,
    sunburn,
    sunface,
    sunveil,
)
from weather import haze, iceflare, texturize


def lanternyard(s, slide, sag):
    # Left is the exposed west side of the open shell.
    with plane(s, 0):
        with tr(slide * 0.53, sag * 0.44):
            fill(grad(45, 61, 679, 832, "fffef6", "fffce4", "fffad1", "ffcd7a", "af6741", "632c2a"))
            rd = random.Random(160)
            for j in range(15):
                x = rd.uniform(-191, 712)
                y = -157 + 32 * j
                k = rd.uniform(66, 379)
                plates(
                    x,
                    y,
                    k,
                    k * rd.uniform(0.18, 0.51),
                    rd.uniform(-36, 41),
                    seed=131 + j,
                    key=ochre,
                    dr=-1 if j % 2 else 1,
                )
            steelbar([(217, -107), (237, 27), (209, 171), (134, 301), (83, 327)], 18, sunburn)
            steelbar([(19, 86), (171, 153), (314, 161), (528, 121)], 12, ochre)
            for i, (x, y, w, h, roll) in enumerate(
                [
                    (413, 15, 407, 162, 4),
                    (79, 203, 311, 184, 27),
                    (647, 34, 131, 271, 19),
                    (377, 201, 408, 159, 9),
                    (608, 178, 211, 273, -11),
                    (124, 151, 361, 171, 2),
                    (286, 271, 211, 68, 13),
                ]
            ):
                plates(x, y, w, h, roll, 212 + i, ochre, (-1) ** i, 0.97, 2)
            brickdust(s, -187, 314, 962, 557, 298, 47, ochre, 364)
            draw("M12 629L209 532 362 541 193 557 201 567Z", "bd7540", o=0.37)
            for j in range(11):
                x = rd.uniform(12, 649)
                y = rd.uniform(427, 721)
                majorfracture(
                    (x, y),
                    (x + rd.uniform(-114, 141), y + rd.uniform(-89, 77)),
                    1.71,
                    "642321",
                    "fff2c5",
                    91 + j,
                    2,
                    0.81,
                )
            for j in range(3):
                with tr(93 + 121 * j, 259 + 27 * j, 1, 11 - 23 * j):
                    steelbar(
                        [(25, -108), (23, -67), (11, -16), (0, 51), (17, 101), (33, 130)],
                        9,
                        sunburn,
                        0.83,
                    )
            steelbar(
                [(-107, 321), (-21, 311), (76, 332), (231, 419), (381, 412), (483, 362), (706, 417)],
                14,
                ochre,
            )
            steelbar([(-89, 429), (81, 469), (242, 381), (487, 399), (710, 441)], 17, sunburn)
            steelbar([(-146, 523), (57, 538), (103, 549), (269, 551)], 19, ochre)
            steelbar([(-146, 566), (91, 601), (207, 644), (367, 696), (461, 691)], 7, ochre)
            glow(176, 233, 474, "ffda7d", 0.49, 246)
            glow(119, 111, 509, "fffdf6", 0.89, 261)
            texturize(s, 0.16, 42)
        glow(-11, 301, 383, "fff7da", 0.66, 894)
        sunveil(s, 83, 57, 427, 0.86, 0)


def panelwall(s, slide, sag):
    with plane(s, 1):
        with tr(slide, sag):
            shadow = draw(
                "M671 -231L1661 -211 1521 1081 527 963Z",
                grad(631, 121, 1284, 414, "e4d4b6", "a78f79", "48333b", "2f1c29", "1d1520"),
                "2c151e",
                4.76,
            )
            with clip(shadow):
                # A fine screen over the dry wall, scored by panel joints and flying debris.
                rd = random.Random(315)
                for j in range(203):
                    xx = 557 + j * 6.11
                    w = rd.uniform(0.57, 1.83)
                    yy = rd.uniform(-216, -58)
                    p0 = (xx, yy)
                    p1 = (xx - 111 - j * 0.37, 970)
                    line([p0, off(ip(p0, p1, 0.67), rd.uniform(-4, 3), 0), p1], "211823", w, 0.31)
                    if j % 11 == 1:
                        slash(off(p0, 2, 0), off(p1, 3, 0), 3, 1.81, "e2c3ac", 0.34)
                glow(991, 249, 394, "69252b", 0.19, 327)
                glow(739, 77, 291, "ffeecc", 0.33, 312)
                for i, x in enumerate([711, 1174, 1351]):
                    a0 = (x, -204)
                    b = (x - 191, 968)
                    path0 = boltpaths(a0, b, i + 72, 0.006, 4)
                    line([off(o, 5, 4) for o in path0], "ebc3a5", 2.17, 0.28)
                    line(path0, "240e16", 3.55, 0.81)
                for j in range(4):
                    pt = (631, -361 + j * 327)
                    tip = off(pt, 799, 408)
                    path0 = boltpaths(pt, tip, 737 + j, 0.003, 5)
                    line([off(o, 2, -2) for o in path0], "a76c56", 2.6, 0.41)
                    line(path0, "230c18", 3.77, 0.81)
                for i in range(156):
                    xx = rd.uniform(491, 1461)
                    yy = rd.uniform(-41, 981)
                    r0 = rd.uniform(0.74, 5.61)
                    slash(
                        (xx, yy),
                        (xx - 1, yy + r0 + rd.uniform(1.1, 17)),
                        1.7,
                        r0 * 0.69,
                        "1e0b17",
                        0.43,
                    )
                majorfracture((703, 133), (812, 296), 3.21, "300819", "c27856", 451, 4, 0.81)
                majorfracture((1124, 113), (1061, 242), 2.41, "350e1a", "d88859", 42)
                majorfracture((1031, 188), (1189, 271), 2.38, "240916", "a5634c", 429)
                majorfracture((654, 404), (997, 751), 1.84, "110816", "aa7263", 29, 3, 0.5)
                draw(
                    "M591 631L1327 403 1326 833 613 951Z",
                    grad(721, 671, 751, 922, ("37151d", 0.01), ("170b13", 0.73)),
                )
            draw(
                "M608 -103L692 -162 611 391 624 517 561 766 481 908 463 771 569 441Z",
                grad(596, 232, 657, 246, "fffce4", "f7d69d", "ac7758", "543844"),
                "471f27",
                2.41,
            )
            sl(
                "M675 -49L644 153 552 791 M620 183L626 153 639 102 M565 366L613 317 586 458 M622 279L632 212 657 251",
                "782d20",
                2.17,
            )
            glow(704, 21, 317, "ffd68b", 0.21, 417)
            texturize(s, 0.56, 399)


def bracing(t):
    # He recoils. A second movement in the shoulder absorbs his weight.
    return pose(
        3041,
        sukuna_pose(
            (474, 36, 1.34, 0.42, 411, 303, 4),
            (516, -92, 14, 0.23, 1.11),
            (306, 216, 298, 434, 1.01, 186, "grip", 2),
            (659, 143, 705, 302, 1.0, 152, "curl", 0),
            (328, 534, 266, 871, -26),
            (716, 624, 814, 791, 20),
            wind=-46,
            rag=1,
            twist=23,
            lift=0.21,
        ),
        3051,
        sukuna_pose(
            (499, 149, 1.239, 0.51, 437, 393, 17),
            (554, 32, 12, 0.21, 1.091),
            (329, 339, 344, 526, 1.03, 176, "fist", 2),
            (647, 312, 713, 418, 0.973, 146, "curl", 0),
            (359, 628, 314, 932, -11),
            (743, 661, 871, 904, 41),
            wind=-61,
            rag=1,
            twist=8,
            seat=0.43,
            lift=0.18,
        ),
        3059,
        sukuna_pose(
            (551, 210, 1.196, 0.43, 499, 438, 4),
            (599, 103, 17, 0.19, 1.073),
            (375, 424, 457, 583, 1.11, 157, "fist", 2),
            (683, 335, 789, 511, 0.91, 166, "grip", 0),
            (349, 681, 416, 993, -14),
            (767, 724, 991, 911, 21),
            wind=-39,
            rag=1,
            twist=-9,
            seat=0.53,
            lift=0.26,
        ),
        3066,
        sukuna_pose(
            (551, 219, 1.213, 0.41, 488, 448, 4),
            (614, 109, 19, 0.19, 1.117),
            (386, 443, 521, 589, 1.04, 141, "fist", 2),
            (686, 359, 745, 536, 0.93, 147, "grip", 0),
            (371, 712, 439, 1011, -27),
            (781, 717, 943, 941, 14),
            wind=-44,
            rag=1,
            twist=-17,
            seat=0.44,
            lift=0.19,
        ),
        3068,
        sukuna_pose(
            (571, 219, 1.216, 0.27, 482, 451, 11),
            (629, 113, 14, 0.09, 1.116),
            (396, 439, 482, 631, 1.11, 149, "fist", 2),
            (778, 254, 905, 362, 1.0, 142, "back", 0, -1, 0.34),
            (381, 718, 428, 991, -23),
            (768, 729, 947, 931, 23),
            wind=-38,
            rag=1,
            twist=-11,
            seat=0.37,
            lift=0.16,
        ),
        3070.5,
        sukuna_pose(
            (614, 234, 1.27, 0.346, 489, 459, 19),
            (668, 128, 22, 0.16, 1.079),
            (356, 445, 361, 671, 1.11, 187, "fist", 2),
            (907, 114, 1016, 225, 0.99, 128, "none", 0, -1, 0.611),
            (385, 713, 429, 981, -21),
            (775, 698, 952, 928, 29),
            wind=-53,
            rag=1,
            twist=-9,
            seat=0.44,
            lift=0.14,
        ),
        3074,
        sukuna_pose(
            (645, 275, 1.27, 0.41, 498, 496, 21),
            (705, 204, 24, 0.23, 1.069),
            (389, 462, 343, 681, 1.12, 185, "back", 2),
            (928, 147, 1018, 271, 0.97, 134, "none", 0, -1, 0.55),
            (368, 726, 424, 985, -26),
            (765, 713, 930, 927, 16),
            wind=-74,
            rag=1,
            twist=-6,
            seat=0.47,
            lift=0.143,
        ),
        3080,
        sukuna_pose(
            (640, 289, 1.27, 0.39, 499, 519, 24),
            (704, 215, 26, 0.29, 1.07),
            (391, 485, 347, 678, 1.1, 189, "grip", 2),
            (930, 154, 1018, 271, 0.96, 131, "none", 0, -1, 0.55),
            (361, 723, 411, 973, -29),
            (765, 718, 948, 911, 19),
            wind=-49,
            rag=1,
            twist=-4,
            seat=0.37,
            lift=0.132,
        ),
        3087,
        sukuna_pose(
            (639, 268, 1.27, 0.401, 497, 491, 23),
            (696, 189, 24, 0.26, 1.078),
            (410, 465, 394, 676, 1.07, 181, "grip", 2),
            (925, 147, 1018, 271, 0.96, 132, "none", 0, -1, 0.55),
            (379, 717, 427, 985, -26),
            (775, 722, 932, 924, 19),
            wind=-41,
            rag=1,
            twist=-5,
            seat=0.417,
            lift=0.14,
        ),
        3110,
        sukuna_pose(
            (623, 259, 1.27, 0.42, 511, 482, 21),
            (696, 172, 20, 0.214, 1.063),
            (416, 459, 385, 666, 1.06, 183, "grip", 2),
            (920, 146, 1018, 271, 0.965, 132, "none", 0, -1, 0.55),
            (404, 714, 477, 981, -31),
            (767, 717, 939, 941, 14),
            wind=-27,
            rag=1,
            twist=-6,
            seat=0.41,
            lift=0.09,
        ),
        f=t,
        flow=0.81,
        lead=0.031,
        drag=0.16,
    )


def incinerated(q):
    # Clean arm in light. The far one is progressively lost in dense charcoal.
    with q.canvas():
        v = q.arms[0]
        a = q.arms[1]
        with axis(a.e, a.w, 146, 1.01, a.scale, 1):
            ink = draw(
                "M-19 -9L-27 -4 -28 14 -32 26 -34 48 -32 61 -30 84 -25 103 -24 121 -21 149 -15 152 -9 158 4 156 11 160 19 150 23 126 24 106 29 84 31 63 34 41 29 21 20 5 8 1Z",
                grad(4, 3, 5, 142, D140, D110, D64, D36, K, K),
                K,
                1.67,
                0.91,
            )
            with clip(ink):
                draw(
                    "M-24 -5L-17 8 -13 18 -29 28 -23 51 -30 63 -21 52 -13 56 -18 63 -8 62 -20 83 -7 79 2 71 27 84 14 48 18 54 30 39 17 36 24 31 8 24 12 20 3 17 -3 7Z",
                    D140,
                    o=0.8,
                )
                for j in range(9):
                    yy = 19 + 15 * j
                    sl(
                        join(
                            (-37, yy + 11),
                            (-17, yy + 5),
                            (-10, yy + 6),
                            (23, yy),
                            (4, yy + 8),
                            (28, yy + 2),
                        ),
                        K,
                        1.49 + 0.7 * sin(j * 0.95),
                        0.98,
                    )
                    teeth(
                        (-28, yy + 6), (9, yy + 6), 23, -23, 10 if j < 5 else 17, 1.17, K, 0.98, 915 + j
                    )
                teeth((-11, 93), (26, 80), 27, 58, 15, 1.34, K, 0.87, 124)
                sl(
                    "M-23 32L-24 59 -18 81 -18 100 M18 54L26 67 15 83 M-9 78L21 72 18 81 M-22 121L-4 118 -13 125 22 104 M12 133L23 119",
                    D36,
                    2.74,
                )
                quill(
                    (-19, 6, 3, 20, 2.4, 6),
                    (-30, 32, -23, 50, 2.4, -4),
                    (-27, 79, -18, 65, 1.69, -2),
                    (9, 128, 22, 119, 1.94, 1),
                    (-13, 142, -8, 139, 1.08, 1),
                    c=D180,
                )
            sl(
                "M-16 -7L-27 -4 -27 13 -31 27 -33 46 M-32 53L-30 75 -24 103 M-23 112L-21 132",
                PAPER,
                1.7,
                0.89,
            )
        with axis(v.e, v.w, 146, 1.0, 1.0, -1):
            q0 = draw(
                "M-25 11L-31 27 -35 42 -33 63 -28 81 -21 99 -18 128 -11 126 4 130 21 126 21 114 25 91 32 64 34 32 27 22 14 17 3 23 -12 17Z",
                grad(-32, 39, 33, 46, D180, PAPER, D220, D200, D140, D90),
                o=0.78,
            )
            with clip(q0):
                draw(
                    "M-32 88L-18 62 -12 43 -14 66 -1 44 20 39 24 19 34 26 24 54 9 67 -10 72 -19 89 -11 124 -27 84Z M21 58L19 83 11 96 20 93 13 114 -6 131 26 135 34 51Z",
                    D110,
                )
                sl("M-22 20L-8 45 -11 34 0 42 M19 57L11 85 11 78 5 94 M-31 82L-21 95 -13 125", K, 1.49)
                slash((-8, 25), (2, 110), -6.1, 1.86, D180)
            scratch(-10, 67, 17, -22, 14, 0.82, 0.91, 1.3, K, 0.78, 63)
            teeth((-29, 73), (26, 61), 27, 113, 11, 1.67, DARK)
            cuts((-31, 93, -14, 59, 1.84, 3), (1, 72, 27, 43, 1.57), (16, 75, 31, 69, 1.1))
            teeth((-19, 113), (18, 108), 11, 137, 10, 0.81, K, 0.88)
        with tr(*q.hip[:2], 1.0, q.hip[2]):
            tear(-38, 62, 0.83, -31, K)
            tear(13, 121, 0.71, -26, D36)
            for i in range(4):
                with tr(-46 + 23 * i, 64 + 27 * i, 1, -4.1 * i):
                    teeth((-26, 5), (54, -21), 16 + 6 * i, -23, 23, 1.46, DARK, 0.88, 94 + i)
                    slash((1, 14), (62, -23), 1, 2.1, DARK)
            slash((0, 46), (117, 93), -21, 3.1, K)
            slash((39, 121), (-56, 179), -31, 2.7, K)


def bloodrust(s, q):
    rd = random.Random(76)
    v = sm(3069, 3078)
    if not v:
        return
    with tr(*q.wrist(1)):
        for i in range(27):
            t = v - rd.uniform(-0.06, 0.71) + 0.87 * sm(3076, 3101)
            if t <= 0:
                continue
            x0 = rd.uniform(-134, 21) * t
            y = rd.uniform(127, 317) * t * t + rd.uniform(-26, 34)
            z = rd.uniform(1.1, 6.41)
            oval(x0, y, z, z * 1.4, "300813", o=0.81)
            slash((x0, y), (x0 - 3, y - 19), 1.4, z * 0.56, "44111c", 0.83)


# 镜头 163 · 宿傩倚墙。60 fps 第 6082 至 6219 帧。
def cinder(s):
    t = s.F
    v = sm(3043, 3066)
    u = sm(3063, 3079)
    r = sm(3077, 3110)
    k = pulse(3069.27, 1.1)
    hold = sm(3067, 3071)
    s.lens(
        -21 + 11 * v - 8 * u + 13 * r,
        31 - 11 * v - 21 * u + 9 * r,
        1.012 + 0.12 * (1.0 - v) + 0.03 * hold - 0.02 * r,
        -4.9 + 5.0 * v + 1.27 * u - 1.43 * r,
        0.33,
        0.57,
    )
    s.blur(9 * (1 - v) + 9 * k, 17 * (1 - v) - 9 * k, 0.036 * (1 - v) + 0.018 * k, -0.49 * k, 571, 249)
    s.tone = 0.23
    s.grain = 0.47
    s.bloom = 0.33
    s.vign = 0.173
    s.edge = 0.66
    s.bgblur = 0.931 + 2.6 * (1 - v)
    s.midblur = 0.56 + 1.6 * (1.0 - v)
    s.soft = max(
        0.0,
        track(
            3041,
            4.1,
            3046,
            0.36,
            3049,
            7.1,
            3052,
            0.34,
            3055,
            0.61,
            3059,
            4.9,
            3061,
            3.36,
            3065,
            0.13,
            3071,
            0.19,
            3077,
            5.1,
            3080,
            3.9,
            3084,
            0.04,
            3110,
            0.07,
        ),
    )
    s.white = cl(1.03 - norm(3041.85, 3066.1, t) ** 1.27) * 0.996
    s.adapt = 1.074 + 0.31 * (1 - v) + 0.019 * s.drum
    s.foreblur = 2.67
    lanternyard(s, -131.0 + 141 * v + 21 * u, 22.0 - 36 * v)
    # The wall shares the same camera response as the point of contact.
    panelwall(s, 14 - 9 * v + 5 * u, 39 - 44 * v + 5 * u)
    q = bracing(t)
    q = put(
        q,
        wide=1.094,
        depthlow=1.071,
        arms=(replace(q.arms[0], rag=0.35), replace(q.arms[1], rag=0.75, kind="none")),
    )
    if t >= 3070.3:
        # Brief skid, then the injured forearm stays fixed as the elbow loads.
        skid = sm(3070.53, 3074.8)
        gx, gy = ip((1016, 225), (1018, 271), skid)
        q = shiftarm(q, 1, w=(gx, gy), ang=127 + 5 * skid)

    with plane(s, 2):
        dx, dy = q.wrist(1)
        if hold:
            with cel(0.88 * hold, 7.1, offset=(32, 39)):
                armcel(q, 1, 0, key="#17040b", rim=None, edge=0, opacity=0.51 * hold)
                glow(dx + 12, dy + 18, 71, "140716", 0.57, 144)
            with cel(0.91 * hold, 1.66, offset=(6, 7)):
                armcel(q, 1, 3, key="#160414", rim=None, edge=0, opacity=0.96 * hold)
            weighttrace(s, q, hold)
            with tr(dx + 8, dy + 12):
                for j in range(5):
                    a0 = 33 + j * 73
                    if j != 2:
                        majorfracture(
                            (0, 0),
                            polar(39 + 13 * j, a0),
                            1.82,
                            "32121d",
                            "99634a",
                            583 + j,
                            2,
                            hold * 0.71,
                        )
        if k > 0.021:
            with cel(0.73 * k, 8.1, offset=(-41, 47)):
                armcel(q, 1, 0, key=copper, rim="ffddb6", edge=3.41, shade=0.26)
        # An airy shadow falls away from the contact.
        keyact(
            s,
            q,
            key=sunface,
            shade=0.04,
            edge=4.37,
            rim="fffcde",
            side=-1,
            mark=0.82,
            blue=0.027,
            op=0.62 - 0.25 * u + 0.18 * r,
            gaze=-0.58 + 0.34 * v - 0.18 * r,
            pitch=0.24 + 0.38 * u - 0.21 * r,
            narrow=0.82,
            smile=-0.15 - 0.24 * u + 0.17 * r,
            say=0.23 + 0.39 * u - 0.19 * r,
            fury=0.97,
            power=0.31 + 0.09 * u + 0.06 * r,
            streak=11.0,
            extra=incinerated,
        )
        if k > 0.24:
            with cel(0.37 * k, 6.71, offset=(18, -27)):
                armcel(q, 1, 0, key=copper, rim="ffc788", edge=5.0)
        armcel(
            q,
            0,
            2,
            key=sunface,
            rim="ffc166",
            side=-1,
            edge=4.6,
            shade=0.012,
            opacity=0.14,
            extra=lambda: embercuff(q),
        )
        bloodrust(s, q)
        sunlitthread(s, q, hold)
        x, y = q.skull()
        glow(x - 163, y - 144, 223, "ff911c", 0.72, 361)
        glow(x - 223, y - 96, 323, "ffc13f", 0.46, 191)
        glow(x - 141, y - 103, 177, "fff186", 0.43, 149)
        focuspt(s, x - 141, y - 103, 163, "fe7f21", 0.41, 0.86, 0)
        focuspt(s, x - 93, y - 61, 103, "ffa758", 0.31, 0.93, 117)
        glow(611, 693, 431, "a54530", 0.26, 391)
    with plane(s, 3):
        sunveil(s, 61, 91, 472, 1.24 + 0.21 * (1 - v))
        glow(31, 221, 323, "ffffdd", 0.72, 473)
        glow(132, 46, 421, "fff6d2", 0.47, 216)
        glow(293, 391, 376, "ffa933", 0.23, 631)
        glow(1111, 791, 441, "160d19", 0.67, 474)
        glow(1249, 11, 589, "020711", 0.58, 259)
        arcprism(s, 1110 + 51 * r, 552 - 24 * r, 0.97, -9)
        iceflare(s, 16, 266, 133, 0.31, "ffddb2", 529, 1, 0.21)
        haze(s, 337, 911, 369, 0.71, 7, 446, ("b7664e", "ffe9d1"), 0.36 + 0.26 * (1.0 - v), -1, 1)
        firemotes(s, 224, 0.87, 187, 1)
        ash(s, 26, 375, 0.61, 1, "250917", 2.51)


def weighttrace(s, q, hold):
    # Transfer marks on the fractured concrete follow the loaded forearm.
    load = sm(3069.87, 3072.07)
    skid = sm(3070.51, 3074.81)
    if not load:
        return
    x, y = q.wrist(1)
    rnd = random.Random(813)
    for i in range(3):
        xx = x + 5 + 9 * i
        yy = y + 21 - 12 * i
        a0 = xx + 19 * skid, yy - 53 * skid
        slash(a0, (xx, yy), 3, 5.0 - i, "300f16", 0.67 * load)
        slash(off(a0, 3, 5), (xx + 1, yy + 9), 4, 1.13, "921a13", 0.67 * load)
        if i == 1:
            slash(off(a0, 4, 0), (xx + 4, yy + 14), 3, 1.3, "f1773a", 0.47 * load)
    for j in range(7):
        a = 32 + j * 360.0 / 7
        start = point((x + 8, y + 12), 26.0, a)
        end = point(start, (61 + 46 * sin(j * 4)) * load, a + 16)
        majorfracture(start, end, 2.26, "240913", "c5703c", 641 + j * 17, 2, 0.83 * load)
        if j not in (3, 4, 5):
            for m in range(4):
                x0, y0 = off(start, rnd.uniform(-14, 14), rnd.uniform(-6, 41))
                xx = x0 - 56 * sin(j * 111 + m * 61.3) * load
                tt = sm(3070.31 + m * 0.71, 3085 + m * 2.1)
                yy = y0 - 65 * load + 453 * tt**2
                k = rnd.uniform(0.69, 5.1) * (1 - tt)
                if k > 0.5:
                    with tr(xx, yy, k, a + 411 * tt):
                        draw("M-1 -1L0 -2 2 -1 1 2 -2 1Z", "190812")
                        draw("M-1 -1L0 -2 2 -1 0 -1 -1 1Z", "efa250")
    for j in range(17):
        pt = off((x, y), rnd.uniform(-22, 68), rnd.uniform(-19, 69))
        ray = polar(6 + 19 * rnd.random(), -55)
        slash(pt, add(pt, ray), 1.1, 1.3, "2a0f18", load * 0.77)


def embercuff(q):
    with q.canvas():
        v = q.arms[0]
        with axis(v.e, v.w, 146, 1.0, 1.0, -1):
            quill((-31, 63, -24, 89, 1.36, 1), (18, 86, 12, 122, 1.1, -2), c=D36)


def sunlitthread(s, q, k):
    # Slight, separate warm nicks on the charred edge, following their bones.
    with q.canvas():
        shoulder = q.shoulder(0)
        w = q.arms[0]
        with axis(shoulder, w.e, 144, 1, 1, -1):
            draw(
                "M-22 49L-27 57 -18 60 -24 67 -20 82 -18 74 -19 69 -11 76 -16 61 -10 64 -2 58Z",
                "430e17",
                o=0.83,
            )
            slash((8, 4), (29, 79), -6, 1.46, "ffad66", 0.74)
            slash((22, 65), (17, 112), -3, 1.72, "ec711b", 0.91)
            for j in range(8):
                slash((27, 59 + 7 * j), (13, 74 + 7 * j), -2, 0.77, "ae4c1e", 0.89)
        with axis(w.e, w.w, 146, 1, 1, -1):
            sl("M19 7L21 27 28 66 21 99 19 142 M21 49L26 75 20 88 M26 69L22 86", "f79741", 1.36, 0.51)
            teeth((14, 71), (21, 99), 13, 117, 11, 1.1, "180513", 0.78)
        with tr(*q.hip[:2], 1.0, q.hip[2]):
            rd = random.Random(11)
            for i in range(57):
                st = (rd.uniform(-90, 46), rd.uniform(36, 141))
                vv = off(st, rd.uniform(2, 12), rd.uniform(-7, -1))
                slash(st, vv, 1, rd.uniform(0.48, 1.99), "35111a", 0.81)
                if i % 4 == 1:
                    slash(off(st, 0, -2), off(vv, 0, -1), 1, 0.7, "fcc67d", 0.81)
    with onhead(q):
        # Small warm cuts through black spikes.
        quill(
            (-86, -51, -67, -83, 1.37, 5),
            (-79, -72, -61, -108, 1.23, 3),
            (-58, -65, -91, -106, 1.66, -3),
            (-41, -89, -63, -114, 1.37, -1),
            (-63, -48, -74, -79, 1.04, 6),
            (-24, -74, -39, -103, 1.71, 8),
            c="fff1c3",
            o=0.83,
        )
        quill(
            (-84, -21, -92, -44, 1.0, 2),
            (-48, -62, -77, -99, 1.57, 3),
            (-48, -74, -66, -109, 1.18, -4),
            (-49, -89, -84, -126, 1.23, 7),
            c="ffd182",
            o=0.76,
        )
        teeth((-47, 47), (-31, 52), 7, -36, 8, 0.97, "3d111a", 0.91, 813)
        slash((-49, 44), (-36, 42), -0.2, 1.0, "321226", 0.86)
        slash((-36, 35), (-27, 29), 0.5, 0.81, "3e1417", 0.83)
        slash((-27, 43), (-20, 38), 0.3, 1.12, "46100d", 0.8)
    if k:
        with tr(*q.wrist(1), 1, angle(q.arms[1].e, q.arms[1].w) - 90 + q.a):
            sl("M-24 -19L-23 -12 -21 2 -18 6 M-22 -25L-23 -20 M-7 12L-1 10", "ffe4a2", 1.36, 0.81 * k)
            cuts(
                (-23, 0, -17, -9, 1.27, 1),
                (-9, 6, 7, -2, 1.36, -1),
                (1, -10, 11, -13, 1.1, -1),
                c="60202a",
                o=k,
            )
