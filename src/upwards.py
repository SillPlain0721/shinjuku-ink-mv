"""第 7 幕 ｜ 抬头看向天际、苍与赫的轨迹、空中截击。"""

import random
from altitude import curvedspine
from blocking import gojo_pose, sukuna_pose, keyact
from celluloid import dust, dyes
from choreo import pose
from counterlight import paleazure
from district import airbox, highrise, pebble, tiledroof
from lens import cel, plane
from manifest import sweepink
from math import cos, pi, sin
from metropolis import face4, perspective
from paint import blade, cl, draw, fill, glow, grad, ip, line, off, oval, polar, pulse, seg, sm, tr
from pencil import join, sl, slash
from performers import focuspt
from studio import track
from summon import avatar
from weather import cloud, halo, iceflare, sky, texturize

corbel = ("000104", "03040a", "0c0b10", "211f24", "4b4c51", "ada5a3")
birch = ("070711", "28282f", "7e7564", "b5ac9b", "f4f4df", "fffff6")


def skytowers(s, X, Y, fac, slip, flare0, exit):
    # Stack three wipe plates in the foreground, one vanishing cluster in the back.
    t = s.F
    s.bgblur = 1.01 + 2.4 * slip
    s.midblur = 0.41 + 1.8 * slip
    with plane(s, 0):
        sky(
            s,
            ("061a32", "305d88", "fffef1", "dee5e9", "fffef4"),
            x=-362 + X * 0.097,
            y=-167 + Y * 0.12,
            k=1.14,
            sy=1.01,
            sun=(561, 628, 326, 0.51),
            mist=0.145,
            side=-0.046,
            seed=17,
        )
        with tr(X * 0.21, Y * 0.31, 1.0, 2.4):
            face4([(91, 411), (174, 475), (182, 1031), (-122, 931)], "ink", 14, 13, 20, 1)
            face4([(174, 475), (231, 484), (279, 987), (182, 1031)], "grey", 14, 6, 20, 1, 1)
            draw("M87 453L96 351 107 418 129 437Z", "040a10")
            for i in range(4):
                x = 552 - 39 * i
                y = 502 + 37 * i
                w = 93 + 79 * i
                face4(
                    [(x, y), (x + w, y), (x + w + 6, y + 66), (x - 4, y + 66)],
                    "ink",
                    16 + i,
                    8 + 7 * i,
                    4,
                    5,
                    0.53,
                )
                draw([(x, y), (x + w, y), (x + w + 1, y + 22), (x - 2, y + 22)], "050407")
                seg(x, y + 26, x + w, y + 26, "c6c0b6", 3.91, 0.49)
            face4([(348, 647), (822, 647), (937, 961), (256, 961)], corbel, 3, 31, 9, 3, 0.32)
            face4([(110, 601), (291, 612), (237, 959), (-17, 939)], "deep", 66, 8, 19, 6, 0.25)
            glow(731, 554, 316, "fff0d1", 0.47, 139)
            glow(399, 603, 184, "fff8e6", 0.51, 121)
        if X < -490:
            # The first two buildings slip past each other before the view clears.
            with tr(2121 + X * 0.76, 0, 1.0, 0.31):
                face4([(-129, 269), (128, 271), (192, 853), (-194, 850)], "grey", 4, 19, 38, 3, 0.1)
                face4([(128, 271), (164, 311), (247, 821), (192, 853)], "deep", 4, 4, 38, 3)
    with plane(s, 1):
        dust(s, 331, 541, 0.87, 0.42, 0.84, "fcfbf1", 1.0, -81)
        with tr(X * 0.71, Y * 0.57, 1.0, 0.65):
            face4([(889, 121), (1168, 132), (1334, 971), (973, 953)], "grey", 43, 11, 34, 7, 0.32)
            face4([(849, 221), (889, 121), (973, 953), (919, 983)], birch, 42, 6, 34, 4, 0.04)
            seg(889, 121, 973, 953, "09050c", 8.0)
            for i in range(1, 6):
                seg(889 + 46 * i, 121 + 2 * i, 973 + 60 * i, 952 + 3 * i, "000005", 5.5)
            for j in range(2, 33, 2):
                seg(889 + 2.47 * j, 121 + 24.42 * j, 1168 + j * 4.9, 132 + 24.69 * j, "07050c", 4)
            # Broken reflective edges washing toward the sun
            glow(902, 654, 98, "f8d9a8", 0.25, 271)
        if X < -740:
            with tr(2774 + X * 1.34, -39, 1.0, 1):
                face4([(-146, 131), (169, 127), (261, 911), (-196, 919)], corbel, 91, 16, 33, 1, 0.2)
                face4([(-187, 184), (-146, 131), (-196, 919), (-324, 941)], "deep", 62, 5, 33, 0, 0.4)
                for j in range(26):
                    off0 = 138 + j * 28
                    seg(-141 - j * 1.83, off0, 171 + 3.29 * j, off0 - 5, "0a0a09", 11.0)
                    seg(-137 - j * 1.83, off0 - 4, 171 + 3.29 * j, off0 - 9, "f3f2ec", 3.5, 0.389)
        if t >= 2858.5:
            f0 = sm(2858.61, 2860.71)
            with tr(868 + X * 0.71, 307 + Y * 0.57, 1.0, 0.7):
                draw(
                    "M5 -5L-13 -12 -1 -14 -18 -28 -2 -16 12 -23 21 -4 32 -8 16 7 21 26 12 21 -4 19 -24 32 -9 13 -37 13Z",
                    "090710",
                    o=f0,
                )
                rd = random.Random(8)
                for j in range(44):
                    x = -rd.uniform(8, 131) * f0
                    y = rd.uniform(-27, 31)
                    blade(
                        (rd.uniform(-5, 17), rd.uniform(-11, 17)),
                        (x, y),
                        rd.uniform(0.9, 7.3),
                        rd.choice(["483c36", "948a82", "1d1817"]),
                        rd.uniform(0.19, 0.71),
                    )
                for j in range(9):
                    rx = (-9 - j * 9.4) * f0
                    yy = sin(t * 0.16 + j * 91) * 8
                    cloud(
                        rx, yy, 30 + j * 0.47, 0.8 * f0, "302a28", "d7ccc1", 31 + j, 32 * sin(j), 0.56
                    )
                    pebble(rx, yy, 2.41 + 0.95 * sin(j + 1), 156 + j, "asphalt", j, 0.91)
                glow(-15, 4, 44, "fff9eb", 0.43 * pulse(2860.4, 1.81))
    # Front wipe starts on the right edge and runs across frame.
    s.foreblur = 1.1 + 3.11 * slip
    with plane(s, 3, scale=0.93):
        if t < 2842.4:
            # Near black wall already at camera left, exits right.
            d = track(2839, 643, 2840, 1523, 2841.8, 2548)
            with tr(d, 0):
                face4([(94, -164), (984, -209), (1319, 881), (0, 921)], corbel, 26, 23, 21, 0, 0.81)
                draw("M92 -168L361 -171 223 951 -4 949Z", "000002")
        X0 = track(
            2839,
            -3967,
            2840,
            -3335,
            2841,
            -2941,
            2842,
            -2371,
            2843,
            -1932,
            2844,
            -1571,
            2845,
            -1238,
            2847,
            -861,
            2849,
            -584,
            2851,
            -378,
            2855,
            -149,
            2859,
            -63,
            2865,
            -22,
            2876,
            -2,
            2906,
            23,
        )
        with tr(X0, Y, 1.0, -0.91):
            draw("M910 -221L1899 -237 2082 1093 1083 1031Z", "020204")
            face4([(922, -167), (986, -222), (1193, 949), (1109, 963)], birch, 33, 5, 37, 4, -0.47)
            face4([(986, -222), (1941, -239), (2243, 993), (1193, 949)], corbel, 35, 27, 34, 1, 0.4)
            draw("M989 -212L1134 -210 1395 968 1192 964Z", "000003", o=0.91)
            draw("M1347 -226L1976 -237 2241 963 1588 932Z", "000003", o=0.93)
            draw(
                "M925 -142L975 -199 1103 471 1050 419Z",
                grad(979, 73, 1056, 481, "fffae9", ("ffffff", 0.03)),
                o=0.78,
            )
            for j in range(6):
                seg(920 + j * 13, -161 - j * 12, 1102 + 18 * j, 957 - j * 6, "100b0b", 2.3)
            if t < 2855:
                for j in range(5):
                    for i in range(18):
                        a1, b1 = 1091 + j * 44 + i * 8, 21 + i * 43 - j * 4
                        draw(
                            [(a1, b1), (a1 + 31, b1 - 4), (a1 + 37, b1 + 21), (a1 + 5, b1 + 26)],
                            "aaa9a5",
                            o=0.56 * sm(2855, 2853),
                        )
            glow(1011, 113, 47, "fff7de", 0.31, 219)
        if X > -721:
            lx = X * 0.946
            with tr(lx, Y * 1.13, 1.0, 0.7):
                face4([(-408, -220), (413, -199), (89, 943), (-717, 947)], corbel, 62, 26, 39, 6, 0.24)
                face4([(212, -161), (397, -139), (51, 951), (-187, 947)], "glass", 33, 11, 42, 2, -0.82)
                draw(
                    "M213 -161L397 -139 50 951 -187 947Z",
                    grad(312, 15, 37, 661, "fffef5", "cfdfec", ("94abb9", 0.2), ("52a9d9", 0.19)),
                    o=0.94,
                )
                for j in range(4):
                    x = 214 + j * 60
                    y = -162 + j * 7
                    p0 = (x, y)
                    p1 = (-187 + j * 78, 947)
                    seg(*p0, *p1, "0b0c10", 18)
                    seg(*p0, *p1, "7c756b", 13, 0.94)
                    seg(x + 5, y, p1[0] + 8, 947, "08080d", 4.0)
                    seg(x - 4, y, p1[0] - 6, 947, "f1e7d6", 3.0, 0.69)
                    if j >= 3:
                        continue
                    for i in range(1, 39):
                        f = i / 39
                        a = x * (1 - f) + p1[0] * f
                        b = y * (1 - f) + 947 * f
                        seg(a + 7, b, a + 51 + 18 * f, b + 19 - 12 * f, "11141c", 2.21, 0.81)
                glow(209, 88, 182, "fff6e1", 0.64, 231)
                focuspt(s, 304, 12, 187, "fff5db", 0.63, 1.71, 0)
                glow(-7, 704, 156, "295eba", 0.37)


def stratofigure(s, x, y, r, v, guardian=0):
    with tr(x, y, r / 52.0, (-8 - 7 * v) if not guardian else -3.0 + 3 * v):
        if not guardian:
            draw(
                "M-7 -52Q-4 -57 1 -51L9 -25 18 -33 24 -30 22 -23 28 -13 17 -7 13 9 36 21 12 26 19 43 14 46 3 29 -13 48 -22 54 -21 46 -16 27 -33 31 -21 7 -15 -9 -11 -23Z",
                "100e13",
                "ffebd5",
                4.41,
            )
            draw("M-17 2L11 -3 29 17 1 23 -22 31Z", "f9e4c2")
            oval(9, -23, 11, 10, "b0a493", "241c18", 2.3)
            seg(-5, -50, 0, -22, "ebe7d9", 5.0)
        else:
            draw(
                "M-84 -29L-54 -21 -39 -27 -21 -51 -3 -33 6 -38 44 -24 61 -39 65 -36 46 -9 79 12 56 17 84 27 52 37 31 18 27 31 7 44 -20 32 -42 36 -28 17 -64 7 -91 -2Z",
                "100c11",
                "ffe8ce",
                2.2,
            )
            draw(
                "M-42 -21L-31 -23 -22 -39 -14 -26 5 -29 26 -17 14 8 -19 25 -37 4 -49 1Z",
                "eae2d5",
                "121324",
                4.6,
            )
            sl("M-47 0L-52 -31 -81 -22 -67 -6M-7 -22L-24 14 -41 32 M9 7L33 19 57 31", "fffbf3", 5.1)
            oval(-19, -34, 23, 11, None, "fce7b8", 3.7)
            for j in range(8):
                oval(-19 + 23 * cos(pi * j / 4), -34 + 11 * sin(pi * j / 4), 3.0, 4.0, "fffbe9")


# 镜头 158、159 共用同一段仰拍，60 fps 第 5678 至 5811 帧。
def updraft(s):
    t = s.F
    v = sm(2858.3, 2868.31)
    u = sm(2839, 2853)
    X = track(
        2839,
        -1988,
        2841,
        -1617,
        2844,
        -1178,
        2847,
        -842,
        2851,
        -374,
        2855,
        -149,
        2859,
        -63,
        2865,
        -22,
        2876,
        -2,
        2906,
        23,
    )
    Y = track(2839, 27, 2845, -5, 2855, -35, 2866, 5, 2874, 10, 2897, 12, 2906, -3)
    slip = sm(2857, 2839)
    k = pulse(2859.2, 1.19)
    flight = pulse(2879.6, 1.36)
    s.lens(1.73 * sin(t * 0.14), Y * 0.21, 1.01 + 0.021 * u + 0.006 * k, 1.41 - 0.87 * u, 0.26, 1.6)
    s.blur(59 * slip + 13 * k, -4 * slip + 17 * flight, 0.011 * k, 0.49 * flight + 0.54 * k, 437, 326)
    s.soft = 3.11 * k + 3.41 * flight
    s.vign = 0.26
    s.edge = 0.31 + flight * 0.57
    s.bloom = 0.188 + 0.12 * flight
    s.tone = 0.063
    s.grain = 0.36
    skytowers(s, X, Y, 1.0, slip, 1.0, v)
    with plane(s, 2):
        a = 491 + X * 0.133
        y = 252 + 0.2 * Y + 4 * cos(0.061 * t)
        mask0 = sm(2840, 2841) * sm(2843.14, 2842.41) + sm(2849.55, 2850.64)
        redpower = cl(0.51 + 0.26 * cos(t * 0.41) + 0.31 * s.drum) * mask0
        if mask0 > 0:
            stratofigure(s, a + 10.0, y + 83 + 4 * sin(0.13 * t), 10.83, v)
        iceflare(s, a, y, 139, 0.87 * redpower, "ff4421", 264, 1, 0.14)
        focuspt(s, a, y, 71, "ff2933", 0.546 * redpower, 0.88, 111)
        glow(a, y, 21, "ff392b", 1.6 * redpower, 8)
        glow(a, y, 8, "ffffff", 1.15 * redpower, 5)
        with tr(a, y, 1.0, -14):
            slash((0, 3), (0, 51), -1, 4.0, "f92635", 0.23 * mask0)
            glow(0, 23, 17, "fc3249", 0.21 * mask0, 31)
        if t >= 2859:
            d = track(2859, 815, 2861, 782, 2866, 742, 2877, 687, 2894, 657, 2906, 629)
            h = track(2859, 302, 2863, 303, 2877, 303, 2889, 303, 2906, 300)
            rd = random.Random(441)
            for j in range(27):
                f = rd.uniform(0.02, 1.0)
                r = (842 - d) * f
                g = sm(2890, 2860)
                blade(
                    (d + 9, h + rd.uniform(-7, 7)),
                    (d + r, h + rd.uniform(-4, 6)),
                    rd.uniform(0.45, 3.71),
                    "fffde8",
                    rd.uniform(0.1, 0.61) * g,
                )
            glow(d + 16, h, 52, "fffcda", 0.81 * g, 11)
            stratofigure(s, d, h, 15.0 - 3 * sm(2859, 2903), v, 1)
            focuspt(s, d - 8, h - 3, 37, "ffffed", 0.31 + g * 0.47, 0.71, 74)
    # The approaching blue sphere is nearer than even the mirror facade.
    with plane(s, 3, scale=1.32):
        if t >= 2877.31:
            xb, yb, r = track(
                2877.4,
                (1627, 348, 248),
                2878,
                (1261, 452, 176),
                2879,
                (877, 638, 153),
                2880,
                (602, 688, 126),
                2882,
                (281, 622, 86),
                2884,
                (124, 527, 55),
                2886,
                (123, 438, 45),
                2889,
                (168, 362, 36),
                2894,
                (281, 293, 24),
                2899,
                (354, 267, 16),
                2904,
                (409, 262, 10),
                2906,
                (436, 256, 9),
            )
            with cel(1.0, 1.0 + flight * 5.9):
                glow(xb, yb, r * 3.21, "faf7ee", 0.37, r * 2.31)
                for j in range(8):
                    a0 = j * 45 + t * 3
                    off0 = polar(1.31 * r + 42, a0)
                    cloud(
                        xb + off0[0],
                        yb + off0[1],
                        64 + r * 1.47,
                        0.39,
                        "eeefe6",
                        "ffffff",
                        j + 2,
                        a0 + 91,
                        0.72,
                    )
                paleazure(s, xb, yb, r, 0.95, 0.86, 7 * t, 92, "0778ee", "1ad1ff")
                glow(xb, yb, r * 0.94, "ffffff", 0.65)
            halo(s, xb, yb, r * 2.4, "93f7ff", 0.33, 1.21, 0.41)
            if 2882 < t < 2891:
                # Reflected blue fleck on the opposite glass facade
                with plane(s, 3, scale=0.86):
                    x0 = 148 - xb
                    glow(x0, yb - 9, r * 1.6, "77dbff", 0.8)
                    glow(x0, yb - 9, r * 0.94, "ffffff", 0.97)
    with plane(s, 3, scale=0.8):
        dust(s, 126, 17, 0.71, 0.41, 0.57, "fdf2da", 1.6, -72)
        if t > 2877.4:
            focuspt(s, xb, yb, max(54, r * 4.7), "faf5e6", 0.43, 1.07, 147)
            if xb < 280:
                glow(xb, yb, r * 1.8, "45cedf", 0.13)
        iceflare(s, 201, 641, 211, 0.2, "fffadf", 1301, 1, 0.43)


goldash = ("0a080c", "1b1717", "57504d", "8a8378", "bcb4a3", "fff8df")
gossamer = ("040205", "121114", "3d3737", "77716c", "d6cdb9", "fffeee")


def frostcity(s, x0, y0, z=1.0, v=0):
    # Scattered light and two sets of verticals. The corner tower under/remains
    # very pale so the airborne girl's skirt and the red stream read sharply.
    s.bgblur = 5.6
    s.midblur = 3.56
    with plane(s, 0):
        fill("18161b")
        with tr(x0 * 0.46, y0 * 0.44, z, -4.0):
            rd = random.Random(611)
            for j in range(18):
                x = -144 + 93 * j
                h = rd.uniform(254.0, 784.0)
                highrise(
                    x,
                    258 - h * 0.73,
                    rd.uniform(93, 211),
                    h + 421,
                    0.07,
                    0.91,
                    0.27,
                    0.28,
                    0.16,
                    goldash,
                    gossamer,
                    j + 40,
                    1,
                    False,
                )
            for j, (x, y, w, h) in enumerate(
                [
                    (-27, 179, 241, 1137),
                    (224, 126, 327, 911),
                    (130, 413, 228, 691),
                    (382, 398, 347, 789),
                    (567, 319, 209, 692),
                    (783, 134, 239, 711),
                    (983, 6, 217, 914),
                    (1247, 131, 201, 931),
                ]
            ):
                highrise(
                    x,
                    y,
                    w,
                    h,
                    0.026,
                    0.91,
                    0.34,
                    0.23,
                    -0.31,
                    "warm" if j % 3 else "ink",
                    gossamer,
                    j + 66,
                    0,
                    True,
                )
            glow(319, 87, 432, "ffedcd", 0.36, 232)
    with plane(s, 1):
        with tr(x0, y0, z, 1.31):
            highrise(104, -409, 184, 791, 0.12, 0.89, 0.31, 0.24, -0.17, goldash, "warm", 121, 0)
            highrise(884, -239, 206, 927, 0.06, 0.89, 0.31, -0.23, 0.09, "warm", goldash, 99)
            highrise(745, 64, 111, 438, 0.05, 0.91, 0.37, -0.23, 0.17, goldash, "ink", 44)
            # Dark mass running down screen right
            highrise(1326, 224, 339, 782, -0.11, 0.86, 0.37, -0.21, 0.14, "ink", goldash, 164)
            highrise(1184, 373, 374, 733, -0.07, 0.87, 0.41, -0.27, 0.07, "warm", "ink", 321)
            highrise(198, 495, 176, 412, 0.24, 0.93, 0.37, 0.31, -0.52, goldash, gossamer, 91)
            # Mauve concrete and sun-washed mullions on the bridge tower
            a = (733, 241)
            b = (981, 287)
            c = (873, 356)
            d = (623, 302)
            a0 = (783, 862)
            b0 = (964, 878)
            c0 = (899, 981)
            d0 = (679, 933)
            face4([d, c, c0, d0], gossamer, 185, 19, 47, 6)
            face4([b, c, c0, b0], corbel, 184, 7, 32, 4)
            perspective(tiledroof(gossamer, 2), [a, b, c, d])
            line([a, b, c, d, a], "211b1a", 4.0)
            for j in range(21):
                f = j / 20
                aa = ip(d, c, f)
                bb = ip(d0, c0, f)
                line([aa, bb], "b7afa0", 10.0)
                line([aa, bb], "e5deca", 7.0)
                line([off(aa, 3, 0), off(bb, 3, 0)], "fff9e7", 3.0)
            for j in range(4):
                o = (736 + j * 43, 264 + j * 8)
                airbox([o, off(o, 31, 6), off(o, 14, 17), off(o, -17, 11)], (-1, 17), goldash)
            glow(709, 316, 237, "ffefd2", 0.31, 131)
            glow(448, 24, 271, "fffce6", 0.37)
            texturize(s, 0.21, 923)


def dartpose(t):
    return pose(
        2906,
        gojo_pose(
            (337, 214, 0.99, 0.36, 441, 339, -11),
            (471, 331, -32, 0.34, 1.29),
            (174, 312, 107, 481, 1.0, 207, "fist", 2),
            (474, 109, 574, 51, 0.87, 59, "grip", 1),
            (376, 523, 291, 417, 11, 0.64, -1, 1.11),
            (548, 518, 492, 377, 71, 0.84, 1, 1.23),
            twist=-29,
            seat=-0.11,
            wind=-61,
            wide=1.19,
        ),
        2917,
        gojo_pose(
            (379, 213, 1.02, 0.33, 466, 351, -18),
            (485, 318, -33, 0.34, 1.31),
            (213, 327, 139, 481, 1.03, 209, "fist", 2),
            (529, 131, 610, 52, 0.93, 45, "grip", 1),
            (417, 544, 321, 471, 9, 0.87, -1, 1.21),
            (548, 531, 510, 388, 42, 0.78, 1, 1.07),
            twist=-31,
            seat=-0.02,
            wind=-74,
            wide=1.21,
        ),
        2938,
        gojo_pose(
            (393, 218, 1.057, 0.28, 464, 347, -21),
            (496, 329, -41, 0.37, 1.28),
            (232, 314, 161, 464, 1.07, 211, "fist", 2),
            (559, 99, 659, 51, 0.97, 67, "grip", 1),
            (444, 551, 338, 459, 21, 0.73, -1, 1.16),
            (557, 511, 551, 389, 64, 0.71, 1, 1.09),
            twist=-28,
            seat=-0.04,
            wind=-79,
            wide=1.19,
        ),
        f=t,
        flow=0.81,
        drag=0.1,
    )


def sigilflare(s, q, arm=0):
    # Crisp, forked sparks at the fingertips. The stretched tail runs toward
    # the other combatant, the drifting dust runs in the opposite direction.
    pos = q.hand(arm, 0, -63)
    v = sm(2906, 2938)
    with tr(*pos, 0.93 + v * 0.17, 3.0 - 6 * v):
        draw(
            join(
                (7, -2),
                (-21, -14, -29, -1),
                (-54, 3),
                (-40, 7),
                (-82, 34),
                (-99, 62),
                (-154, 87),
                (-101, 67),
                (-82, 71),
                (-53, 65),
                (-77, 62),
                (-82, 52),
                (-44, 23),
                (-33, 29),
                (-41, 18),
                (-19, 3),
                (3, 2),
            ).close(),
            "d91609",
        )
        draw("M-7 -6L-29 -48 -25 -19 -37 -27 -21 -9 -36 -8 -21 -2Z", "ea190b")
        rd = random.Random(39)
        for k in range(23):
            X = rd.uniform(-151, 14)
            u = sm(-14, -150, X)
            Y = -13 - 0.65 * X + rd.uniform(-21, 17)
            blade((X, Y), (X + 17 * u, Y - 8 * u), rd.uniform(0.43, 3.4), "e92113", 0.91)
        glow(-1, 0, 43, "ed270e", 0.34, 32)
        focuspt(s, -1, 1, 74, "fa0d04", 0.31 + s.drum * 0.26, 0.55, 111)


# 镜头 160 · 空中截击。60 fps 第 5812 至 5875 帧。
def airborne(s):
    t = s.F
    v = sm(2906, 2938)
    u = sm(2906, 2917)
    k = sm(2938, 2924)
    gap = sm(2922, 2934)
    s.lens(-3 + 12 * v, -6 + 7 * u, 1.024 - 0.027 * v, 0.304 + 1.3 * v, 0.23)
    f = track(
        2906,
        7.3,
        2909,
        3.2,
        2910,
        0.01,
        2911,
        0,
        2912,
        4.1,
        2914,
        8.3,
        2917,
        2.1,
        2918,
        0,
        2922,
        0,
        2926,
        5.5,
        2928,
        4.3,
        2931,
        0.11,
        2938,
        0.11,
    )
    s.blur(3 * s.arrive, 4 * s.arrive, 0.004 * f, 0.07 * f)
    s.soft = max(0, f) * 0.91
    s.tone = 0.23
    s.edge = 0.31
    s.vign = 0.34
    s.bloom = 0.26
    s.grain = 0.41
    frostcity(s, -11 + 26 * v, -27 + 14 * v, 1.02 - 0.03 * v, v)
    q = dartpose(t)
    b = pose(
        2906,
        sukuna_pose(
            (985, 301, 0.434, -0.36, 954, 373, -9),
            (989, 263, -7, -0.68, 1.14),
            (933, 329, 910, 368, 1.26, 246, "fist", 1),
            (1001, 346, 946, 355, 1.17, -91, "sign", 2),
            (873, 464, 839, 548, -6, 0.93, -1, 1.39),
            (986, 444, 930, 518, 33, 0.9, 1, 1.1),
            twist=3,
            wind=84,
            seat=-0.51,
            rag=0.84,
        ),
        2918,
        sukuna_pose(
            (994, 301, 0.444, -0.39, 959, 374, 9),
            (983, 263, -11, -0.66, 1.09),
            (917, 352, 914, 319, 1.06, -21, "fist", 1),
            (1016, 348, 947, 349, 1.11, -73, "sign", 2),
            (869, 455, 831, 542, -11, 1.0, -1, 1.26),
            (951, 453, 911, 537, 16, 0.98, 1, 1.19),
            twist=8,
            wind=89,
            seat=-0.47,
            rag=0.84,
        ),
        2938,
        sukuna_pose(
            (1004, 305, 0.463, -0.43, 966, 381, 11),
            (981, 269, -17, -0.66, 1.12),
            (925, 347, 911, 318, 1.02, -27, "fist", 1),
            (1029, 341, 955, 338, 1.12, -99, "sign", 2),
            (876, 464, 853, 536, -14, 1.03, -1, 1.31),
            (963, 454, 921, 530, 26, 1.04, 1, 1.21),
            twist=7,
            wind=83,
            seat=-0.56,
            rag=0.84,
        ),
        f=t,
        flow=0.84,
    )
    with plane(s, 2):
        keyact(
            s,
            b,
            key=gossamer,
            rim="fff5dd",
            side=-1,
            edge=3.37,
            mark=0.93,
            gaze=-0.82,
            pitch=-0.31,
            op=0.87,
            fury=0.94,
            smile=-0.07,
            power=0.62,
            streak=6.2,
            blue=0.14,
            shade=0.19,
        )
        sigilflare(s, b, 1)
        sweepink(s, q, off(q.hand(0), -137 + 21 * v, 183.0), "fffade", width=0.49)
        with dyes(goldash, "ffffee", -1, 6, 0.13):
            curvedspine(q)
        avatar(
            s,
            q,
            key=goldash,
            side=-1,
            rim="fffce7",
            shade=0.07,
            bark=0.24,
            angle0=(303 + 63 * v, 178 - 14 * v, 103 + 4 * v, -36, 0.44, 53 + 4 * v, 3),
            edge=5.4,
            attack=0.41,
        )
        glow(332, 118, 281, "ffeccf", 0.31, 207)
        glow(214, 169, 194, "fffce1", 0.25, 469)
        glow(153, 408, 291, "fffce4", 0.27, 211)
        glow(337, 281, 261, "fbeed0", 0.19, 171)
        focuspt(s, 268 + 91 * v, 138, 277, "fffde9", 0.36, 0.54, -4)
        glow(614, 37, 157, "fff2d7", 0.16, 221)
        glow(333, 411, 227, "fff3d9", 0.1, 361)
    with plane(s, 3):
        dust(s, 417, 573, 0.77, 0.64, 0.66, "faf7ee", 1.0, 43)
        iceflare(s, 337, 72, 311, 0.31, "f1efe5", 401, 1, 0.32)
        X, Y = (581.0 - 171 * v, 332.0 + 149 * v)
        glow(X, Y, 53, "aad9ff", 0.29, 63)
        focuspt(s, X, Y, 91, "769fff", 0.24, 0.78, 0)
        for j in range(4):
            xx, yy = (X + (j - 1) * 61, Y + (j - 1) * 43)
            glow(xx, yy, 34, "ee9dff", 0.17, 21)
            glow(xx + 14, yy + 8, 23, "86f6ff", 0.23, 19)
        s.adapt = 1.039 + 0.031 * s.drum
