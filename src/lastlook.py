"""第 8 幕 ｜ 五条悟从烟中走出。"""

from celluloid import dust
from lens import cel, plane
from math import cos, sin
from paint import fill, glow, grad, oval, sm, tr
from pencil import slash
from performers import focuspt
from violet import ash
from wasteland import firemotes, sunveil
from weather import cloud, iceflare, sky


def ashespart(s, u, v, d):
    with plane(s, 0):
        sky(
            s,
            ("050b24", "2362a2", "fffef3", "f0dbdf", "ffebce"),
            -411 - 33 * v,
            -291 + 27 * u,
            1.27,
            8.11,
            1.14,
            (1017, 551, 411, 0.61),
            0.817,
            0.44,
            66,
        )
        fill(
            grad(211, 31, 811, 681, ("011947", 0.71), ("084372", 0.34), ("f8d8ce", 0.83), ("fffff1", 1))
        )
        glow(1027, 441, 714, "fffcdb", 0.43, 317)
        glow(79, 632, 376, "fbfaf5", 0.81, 411)
        fill(grad(643, 34, 686, 691, "171328", "4d4042", "956744", "d49668"), 1.0 - u)
    with plane(s, 1):
        for j in range(14):
            x0 = (119 * j + 119 * u) % 1781 - 196
            y0 = 541 + 61 * cos(0.758 * j) - x0 * 0.251
            for v0, key in ((1 - u, ("6c574c", "ffe4c7")), (u, ("818b9f", "fffef5"))):
                cloud(
                    x0,
                    y0,
                    326 + 129 * sin(j * 371),
                    (0.29 + 0.19 * u) * v0,
                    *key,
                    j + 301,
                    -17 + 11 * sin(j),
                    0.41,
                )
        glow(761, 317, 343, "c27243", 0.34 * d, 753)
        sunveil(s, 1443, 143, 647, 0.95, 0)
        glow(1261, 349, 418, "fffbf1", 0.97 * u, 681)
        dust(s, 267, 821, 1.13, 0.51, 0.51, "fdf7ef", 1.1, -102)
        ash(s, 81, 50, 0.43, 1, "1a181c", 0.81)


def solitary(s, u, v, d):
    from sunrise import portrait

    portrait(u, v)
    t = s.F
    pulse0 = sm(3181, 3234, t)
    # The blue catches the pupil only once the billowing dust clears.
    glow(304, 342, 12.4, "79ecff", 0.18 * pulse0, 10.0)
    glow(560, 137, 171, "fffbcd", 0.093 * pulse0, 111.0)


def sunring(s, q, u, d):
    # First hot window at 3176, second a half beat later; long horizontal ghosts
    # sit at different depths from the cinders and the resolving face.
    x = 1253 - 13 * u
    y = 511 + 4 * u
    if q > 0.002:
        iceflare(s, x, y, 729, q * 1.23, "ffdfbd", 1534, -1, 0.34)
        focuspt(s, x, y, 237, "fff3d6", 0.91 * q, 0.81, 1657)
        glow(x, y, 391, "ffad64", 0.69 * q, 94)
        glow(x, y, 124, "fff8dc", 0.91 * q, 41)
        glow(x, y, 87, "ffffff", q, 21)
        slash((431, y), (1461, y), -0.11, 1.37, "fff6dd", q * 0.15)
        with cel(0.25 * d * q + 0.11 * q, 11.4):
            with tr(891 + 34 * u, 513, 1, 1.3):
                oval(
                    0,
                    0,
                    346,
                    184,
                    None,
                    grad(-271, 0, 249, 0, "ffd29c", "fff0c6", ("ffad51", 0.11)),
                    16,
                )
                oval(-6, 2, 337, 177, None, "ffcea4", 3.4)
        for j in range(5):
            xx = x - 941 - 56 * j
            glow(xx, y + 3 * sin(j * 7), 29 if j else 67, "ffd7af", (0.27 if j else 0.47) * q, 24)
            if j == 0:
                glow(xx, y, 23, "fffdec", 0.61 * q, 11)


# 镜头 165 · 五条悟从烟中走出。60 fps 第 6314 至 6537 帧。专用原画见 sunrise.py。
def survivor(s):
    t = s.F
    u = sm(3172, 3247)
    d = 1.0 - sm(3187, 3237)
    v = sm(3157, 3269)
    w = sm(3167, 3186)
    k = sm(3183, 3211)
    h = sm(3208, 3260)
    s.lens(11.0 - 22 * v, 17 - 14 * w - 9 * u, 1.031 - 0.026 * v, -2.17 + 0.31 * u, 0.1)
    s.tone = 0.197
    s.grain = 0.61 - 0.23 * h
    s.bloom = 0.216 - 0.043 * h
    s.edge = 0.41 + 0.23 * h
    s.vign = 0.31 - 0.16 * u
    s.bgblur = 3.61 - 1.97 * u
    s.midblur = 3.01 - 2.3 * u
    s.actblur = 2.7 * (1.0 - k) + 0.83 * (1.0 - sm(3191, 3212)) + 1.43 * sm(3189, 3157)
    s.foreblur = 0.94
    s.adapt = 1.063 + 0.12 * u
    ashespart(s, u, v, d)
    with plane(s, 2):
        solitary(s, u, v, d)
    lens0 = 0.916 * sm(3174, 3176) * sm(3179.4, 3178) + 0.92 * sm(3181, 3184) * (1.0 - 0.81 * h)
    with plane(s, 3, scale=1.0):
        fill(grad(116, -141, 548, 947, "231725", "876144", "a16f4c", "4a2119"), (0.39 - 0.18 * k) * d)
        glow(463, 387, 441, "bf7845", d * (0.27 - 0.14 * k), 399)
        for j in range(16):
            x0 = j * 96 + 81 * sin(2 * u + j * 0.13)
            y0 = 411 + 156 * sin(j * 7.13) + 89 * v
            cloud(
                x0,
                y0,
                477 + 113 * sin(37 * j),
                (0.083 - 0.044 * v) * d,
                "67402b",
                "b48251",
                771 + j,
                -18 + 4 * v,
                0.67,
            )
        # Tangential streaks of dust roll through before the first flare.
        # At the edge the sun picks up different tips of hair as focus settles.
        fog = sm(3207, 3168)
        if fog > 0.002:
            for j in range(8):
                x0 = 147 + 118 * j - 12.4 * (t - 3157) + 27 * sin(4 * j)
                y0 = 426 + 134 * sin(63 * j) - 5.2 * (t - 3157)
                cloud(
                    x0,
                    y0,
                    381 + 92 * cos(101 * j),
                    fog * (0.17 + 0.09 * sin(41 * j)),
                    "6f4832",
                    "b48865",
                    383 + j,
                    -27 + 4 * v,
                    0.37,
                )
            glow(382, 276, 333, "946947", fog * 0.19, 279)
            fill(grad(17, 514, 533, 712, ("513422", 0.56), "836146", ("c0814e", 0.38)), 0.197 * fog)
        glow(733, 831, 839, "27170d", 0.42 * d, 574)
        glow(1384, 166, 671, "ffaf6d", 0.66 * d, 491)
        glow(1411, 317, 529, "ffe3ad", 0.76 * d, 421)
        glow(1261, 131, 341, "fff9e9", 0.51 * d, 214)
        focuspt(s, 1264, 169, 493, "ff9e38", 0.49 * d, 0.94)
        focuspt(s, 1204, 114, 251, "ffdead", 0.39 * d, 0.91)
        sunring(s, lens0, u, d)
        firemotes(s, 642, 0.84 * d + 0.26, 1281, -1)
        ash(s, 61, 777, 0.59, 1, "160c11", 1.39)
        dust(s, 319, 851, 1.4, 0.71, 0.59, "fff6e6", 0, -18)
        glow(511, 711, 659, "411714", 0.31 * d, 417)
        glow(1141, 517, 431, "f49436", 0.21 * h, 337)
        glow(1234, 341, 371, "fff8ea", 0.38 * h, 357)
        # High key clouds catch the sun through the last reaches of dust.
        glow(1064, 357, 469, "fff7ea", 0.49 * h, 374)
        glow(632, 331, 231, "ffcd9d", 0.25 * u, 311)
        glow(822, 474, 116, "ffdebb", 0.31 * u, 105)
        glow(364, 607, 419, "ffd8ab", 0.18 * u, 254)
        glow(917, 899, 439, "ffc982", 0.14 * u, 751)
        glow(779, 31, 223, "fff8dc", 0.16 * h, 518)
        glow(563, 581, 652, "c48350", 0.22 * d, 534)
        glow(970, 312, 413, "ffa347", 0.25 * d, 383)
        glow(481, 252, 581, "eab678", 0.15 * d, 581)
        glow(1282, 39, 454, "ffe17a", 0.29 * d, 521)
