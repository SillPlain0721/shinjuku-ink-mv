"""第 7 幕 ｜ 宿傩的瞳孔、魔虚罗追击。"""

import random
from aftermath import gravel, ivory
from altitude import curvedspine
from blocking import gojo_pose
from celluloid import dust, dyes, gradekey, windline
from choreo import pose
from lens import cel, plane
from manifest import sweepink
from math import cos, sin
from paint import blade, draw, fill, glow, grad, off, pulse, sm, tr
from portent import disintegrate
from summon import avatar
from violet import ash
from weather import cloud, haze, iceflare, texturize


def granite(s, offy=0, white=0.31, ashblue=0.0):
    with plane(s, 0):
        keys0 = gradekey(ivory, gravel, ashblue)
        fill(grad(671, -21, 417, 776, *keys0))
        with tr(0, offy):
            texturize(s, 0.79, 431)
            rd = random.Random(61)
            for j in range(1001):
                x = rd.randint(-117, 1458)
                y = rd.randint(-231, 932)
                w = min(4.11, rd.paretovariate(1.7) * 0.73)
                blade(
                    (x, y),
                    (x + rd.uniform(1.1, 34), y + rd.uniform(9, 26)),
                    w,
                    "262334" if j % 3 else "dfd6c6",
                    rd.uniform(0.18, 0.6),
                )
            draw("M-243 -274L1722 -211 1694 519 -211 -23Z", "090a11", o=0.41)
            glow(136, 717, 1051, "ffffec", white, 514)
            glow(89, 621, 474, "faf1dc", white, 317)
    with plane(s, 1):
        dust(s, 119, 631, 1.06, 0.81, 0.61, "fff7f1", 2.51, 28)
        ash(s, 68, 641, 0.52, 1, "120e14", 0.69)


# 镜头 156 · 宿傩的瞳孔。60 fps 第 5626 至 5651 帧。专用原画见 shockeye.py。
def pupils(s):
    t = s.F
    u = sm(2813, 2817)
    v = sm(2816, 2826)
    s.lens(0, -6 * u, 1.031 - 0.036 * v, 1.0 * v, 0.21)
    s.soft = 7.49 * (1.0 - sm(2813, 2816)) + 3.74 * pulse(2819.19, 1.24)
    s.tone = 0.66
    s.edge = 0.91
    s.bloom = 0.163
    s.grain = 0.57
    s.vign = 0.162
    s.adapt = 1.013 + 0.075 * (1.0 - u)
    s.blur(-13 * (1 - u), 7 * (1.0 - u), -0.041 * pulse(2814.4, 1.43), 0.49 * (1.0 - u), 503, 410)
    granite(s, -7.0 * v, 0.31, 0.3)
    with plane(s, 2):
        import shockeye

        shockeye.startled(s)
    with plane(s, 3):
        dust(s, 74, 736, 0.7, 0.61, 0.54, "fffaf0", 3.81, -133)
        cloud(1221, 363 + 137 * v, 483, 0.43, "11171f", "928986", 411, t * 0.73, 0.89)
        glow(236, 619, 461, "ffeab1", 0.16, 471)


# 镜头 157 · 魔虚罗追击。60 fps 第 5652 至 5677 帧。
def pursuit2(s):
    t = s.F
    u = sm(2826, 2829)
    v = sm(2829, 2833)
    w = sm(2832.61, 2837)
    j = pulse(2834.3, 1.33)
    s.lens(8 + 26 * v, 36 * (1.0 - u), 0.964 + 0.06 * u, -13 + 11 * u, 0.41, 4.37)
    s.tone = 0.239
    s.vign = 0.21
    s.edge = 0.87
    s.bloom = 0.16
    s.blur(19 * j, -9 * j, 0.021 * j, -1.13 * j, 607, 341)
    granite(s, 23 * u, 0.59, 0.11)
    q = pose(
        2826,
        gojo_pose(
            (433, 357, 1.36, -0.41, 371, 516, 21),
            (454, 373, -17, -0.39, 0.91),
            (211, 307, 231, 466, 1.01, 169, "fist", 0),
            (681, 474, 489, 563, 1.0, -104, "grip", 2),
            (203, 493, 321, 791, -31, 1.0, -1, 1.27),
            (531, 737, 721, 841, 61, 1.11, 1, 1.09),
            twist=8,
            seat=-0.37,
            wind=111,
        ),
        2828.4,
        gojo_pose(
            (697, 347, 1.31, -0.14, 697, 532, 11),
            (681, 361, -27, -0.39, 0.99),
            (488, 96, 311, 187, 1.03, -113, "fist", 1),
            (949, 361, 1087, 523, 0.97, 161, "fist", 2),
            (393, 481, 519, 699, -31, 0.91, -1, 1.13),
            (807, 749, 1011, 931, 71, 1.04, 1, 1.0),
            twist=19,
            seat=-0.24,
            wind=94,
        ),
        2832.9,
        gojo_pose(
            (721, 351, 1.267, -0.29, 734, 504, -4),
            (678, 353, -27, -0.51, 0.986),
            (511, 101, 293, 181, 1.0, -107, "fist", 1),
            (987, 333, 1106, 499, 1.0, 163, "fist", 2),
            (406, 489, 537, 693, -37, 0.91, -1, 1.11),
            (862, 709, 1021, 904, 71, 0.96, 1, 1.0),
            twist=14,
            seat=-0.29,
            wind=91,
        ),
        2837,
        gojo_pose(
            (739, 237, 1.39, -0.41, 879, 439, -23),
            (657, 236, -23, -0.59, 0.97),
            (444, 157, 231, 273, 0.96, -99, "fist", 1),
            (1061, 174, 1213, 341, 1.0, 171, "fist", 2),
            (429, 447, 701, 628, 31, 0.97, -1, 1.21),
            (967, 681, 1213, 864, 54, 0.91, 1, 1.0),
            twist=-8,
            seat=-0.16,
            wind=134,
        ),
        f=t,
        drag=0.31,
        lead=0.06,
    )
    if t < 2834.94 or 2835.73 <= t < 2836.61:
        with plane(s, 2):
            with cel(
                1.0 - 0.31 * w,
                1.31 * j,
                effect=disintegrate(471 + int(t), 0.76 * sm(2832.3, 2833.5), -1),
            ):
                with dyes(ivory, "fffafa", 1, 4.3, 0.09):
                    curvedspine(q)
                if t >= 2827.6:
                    sweepink(s, q, off(q.hand(0), -173, 53 + 36 * v), "fffcf0", width=0.78)
                avatar(
                    s,
                    q,
                    key=gradekey(ivory, "bonewhite", 0.37),
                    side=-1,
                    rim="fff9e6",
                    shade=0.054,
                    bark=0.37,
                    angle0=(*q.skull(99, -190), 148 * q.s, 11, 0.31, 55 + 18 * v, 1),
                    edge=4.37,
                )
            if t >= 2833:
                windline(s, 63, 1.1, 147, 0.49, 717, "dde5e5", (164, 411), 2.4)
                if t >= 2835.5:
                    for i in range(41):
                        x1 = 49 + 727 * sin(7.8 * i) ** 2
                        y1 = 336 + 211 * sin(i * 3.62)
                        dst = off((x1, y1), 438 * cos(i * 0.271) ** 2 + 381, -379 - 136 * sin(i * 1.3))
                        blade(
                            (x1, y1),
                            dst,
                            3.21 + 4.9 * sin(i) ** 2,
                            "efede1" if i % 2 else "0c0b11",
                            0.46,
                        )
                    blade((101, 271), (1078, -128), 13, "fff8ee", 0.84)
                    blade((136, 251), (477, 97), 18, "fffef8", 0.77)
                    glow(329, 123, 227, "fbefdc", 0.31, 87)
    with plane(s, 3):
        glow(461, 484, 714, "ceced9", 0.19, 196)
        glow(513, 582, 791, "fcf6e8", 0.174, 577)
        dust(s, 116, 435, 0.71, 0.87, 0.39, "eee8ed", 2.91, -81)
        iceflare(s, -7, 358, 608, 0.53, "fff6e9", 77, 1, 0.27)
        if t >= 2834:
            haze(s, 643, 702, 471, w, 6, 377, ("807d7d", "efebe5"), 0.29, -1, 1)
