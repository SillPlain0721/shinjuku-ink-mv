"""第 3 幕 ｜ 紫光贯穿街区。"""

import numpy as np
import random
from district import hail, highrise
from kinetics import glitter, streakfield
from lens import plane
from math import cos, sin
from noir import WH
from paint import (
    add,
    blade,
    dist,
    draw,
    fill,
    glow,
    grad,
    ip,
    line,
    mix,
    off,
    oval,
    polar,
    rad,
    seg,
    sm,
    tr,
)
from pencil import join, slash
from studio import track
from weather import cloud, halo


def centerburst(s, x, y, t, hue="c119ff", dark="060115", ray="7416ff"):
    rd = random.Random(117)
    with tr(x, y, 1, 2):
        for j in range(57):
            angle0 = rd.uniform(-175, 84)
            v = (t - 1093) / 22
            r = rd.uniform(57, 236) + 233 * (1 - cos(v * 0.91))
            L = rd.uniform(216, 1238) + v * rd.uniform(-172, 120)
            w = r / 5.1 if j % 3 else 2.73
            phi = angle0 + 0.4 * cos(t + j * 21.0)
            q = polar(r * 0.45, phi)
            u = polar(0.76 * L, phi)
            e = polar(L, phi + 0.43 * sin(7 * j))
            b = polar(r * 0.82, phi - 2.8 + 3 * sin(0.26 * t + 3.6 * j))
            m = polar(r * 1.12, phi + 0.58)
            c0 = hue if j % 3 == 2 else dark if j % 3 else ray
            draw(
                [q, b, m, ip(m, e, 0.61), e, polar(r + 0.08 * L, phi + 1.1), polar(0.51 * r, phi + 6)],
                c0,
                o=0.69 if c0 != dark else 0.94,
            )
            blade(q, u, w * 0.27, c0, 0.87, 2.3 * sin(j))
        for j in range(45):
            phi = rd.uniform(-21, 56)
            g = sin(j * 13.9 - t * 0.37)
            d = 188 + 126 * g + v * 436
            r = rd.uniform(44, 196)
            a = polar(31 + abs(g) * 111, phi)
            b = polar(d, phi + g * 8)
            e = polar(d + 471 + 233 * g, phi - 4)
            q = polar(d + 37, phi + 4)
            draw(join(a, (*b, *e), (*q, *a)), dark)
            slash(b, e, r * 0.33, r * 0.17, dark)
            et = ip(a, e, 0.76)
            slash(a, et, r * 0.09, r * 0.064, ray, 0.74)
            slash(a, off(e, 7, 5), r * 0.096, r * 0.021, WH, 0.51)


# 镜头 041 · 紫光贯穿街区。60 fps 第 2188 至 2223 帧。
def eruption(s):
    t = s.F
    u = s.u
    v = sm(1094, 1111.5)
    x, y = track(1094, (236, 94), 1098, (198, 85), 1104, (167, 67), 1111.5, (144, 66))
    s.lens(-39 * u, -19 * u, 1.021 - 0.011 * u, -8.3 + 3.7 * u, 2.0, 5.31)
    s.grain = 0.39
    s.tone = 0.21
    s.bloom = 0.63
    s.vign = 0.14
    s.edge = 0.88 + 0.73 * s.trauma
    s.blur(-14 * sm(1103, 1094), -5, 0.005 + 0.046 * sm(1097, 1094), -0.41, x, y)
    s.base = "100a2b"

    # Split-toned colour timing. Keep the crushed darks in the inner city and blow
    # the edges of the plate towards violet on the negative.
    def purplegrade(im, state):
        s = np.arange(256.0)

        def lut(f):
            return np.clip(f, 0, 255).astype("uint8").tolist()

        return im.point(lut(1.23 * s - 21) + lut(1.24 * s - 18) + lut(1.29 * s - 15))

    s.after = purplegrade
    with plane(s, 0):
        fill(grad(70, -90, 792, 669, "fffbff", "b483ef", "301583", "050312"))
        for j in range(14):
            i = 141 * j - 341
            cloud(
                i,
                91 - 84 * cos(j * 4.1 + u),
                374,
                0.83,
                "301260",
                "edabf6",
                j % 4 + 1,
                -15 + 21 * u,
                0.66,
            )
        with tr(x, y, 1, -9):
            rd = random.Random(73)
            for j in range(9):
                x0 = (j - 2) * 183
                a = rd.uniform(-0.72, 0.79)
                draw(
                    [(x0 * 0.07, -21), (x0 * 0.083 + 14, -21), (x0 + 61, 1221), (x0 - 18, 1221)],
                    grad(x0 * 0.07, 0, x0, 1031, "fff6ff", "eb95f6", "693470"),
                )
                seg(x0 * 0.08, 99, x0 + 13, 1078, "490e78", 4.3)
                for i in range(8):
                    y0 = 91 + 0.47 * 112 * i - 26 * u + (i * i * 3)
                    X = x0 * (0.13 + 0.071 * i)
                    w = 22 + 4 * i
                    highrise(
                        X,
                        y0,
                        w,
                        w * 1.6,
                        0.18,
                        0.68,
                        0.28,
                        0.17,
                        0.01,
                        "purplesun" if j <= 2 else "purpleraid",
                        "purplesun",
                        i + 6 * j,
                        1,
                        False,
                    )
        halo(s, x, y, 733, "cf78fa", 0.29, 0.78, 0.32)
    with plane(s, 1):
        with tr(-71 * u, -69 * u, 1, -1.11):
            rd = random.Random(280)
            for i in range(18):
                x0 = rd.uniform(154, 1595)
                y0 = rd.uniform(135, 371)
                highrise(
                    x0,
                    y0,
                    rd.uniform(94, 189),
                    rd.uniform(271, 594),
                    rd.uniform(-0.07, 0.23),
                    0.89,
                    0.25,
                    (-18 + x0 * 0.19) / 364,
                    rd.uniform(-0.12, 0.03),
                    "purpleraid",
                    "purplesun",
                    30 + i,
                    1,
                )
        with tr(x, y, 1, 0, 0.57):
            oval(
                0,
                0,
                957,
                957,
                rad(
                    0,
                    0,
                    957,
                    "fff7ff",
                    ("f9d7ff", 0.71),
                    ("ffa3ff", 0.36),
                    ("d08bfc", 0.17),
                    ("9f3fff", 0),
                ),
            )
        centerburst(s, x, y, t)
        for j in range(12):
            a = 250 + 74 * j + 94 * v
            b = 257 + 62 * sin(7 * j + u)
            cloud(a, b, 182 + 71 * u, 0.81, "0b0643", "eac8ff", 3 + j % 4, 19 + 61 * u, 0.73)
        for i in range(18):
            a = i * 4.6
            r = 521 + 211 * u + 239 * sin(i * 3.7 + u * 0.3)
            e = add((x, y), polar(r, a))
            slash((x, y), e, 56 * cos(11 * i + u), 19, "cb39ff" if i % 4 == 1 else "16094a", 0.71)
        hail(
            s,
            (x + 163, y + 34),
            161,
            0.31 + s.age * 1.41,
            0.81,
            121,
            "purplesun",
            231.0,
            1.0,
            (-42, 53),
            37,
        )
        halo(s, x, y, 315, "ffa6ff", 0.81, 1.0, 0.73)
    with plane(s, 2, 1.17):
        # Closest set of offices. They each have a separate acceleration and shear,
        # so the leading edge can occlude a roof, release it, then shear it apart.
        blocks = [
            (1158, 141, 196, 511, 0.13, 0.91, 0.15, 0.21, 0.07, 22),
            (916, 236, 256, 553, 0.19, 0.81, 0.17, 0.31, 0.0, 16),
            (1337, 262, 287, 672, 0.21, 0.83, 0.19, 0.26, 0.09, 84),
            (593, 365, 243, 542, 0.24, 0.81, 0.16, 0.19, -0.09, 7),
            (883, 437, 214, 441, 0.27, 0.71, 0.27, 0.23, -0.16, 42),
            (1398, 429, 336, 693, 0.23, 0.73, 0.286, 0.41, -0.07, 52),
            (1117, 477, 244, 612, 0.29, 0.78, 0.29, 0.19, -0.15, 54),
            (359, 527, 217, 381, 0.27, 0.79, 0.28, 0.19, -0.18, 64),
            (44, 426, 199, 471, 0.33, 0.79, 0.26, 0.17, -0.23, 37),
            (1276, 703, 366, 682, 0.23, 0.72, 0.31, 0.37, -0.14, 22),
            (811, 709, 279, 577, 0.19, 0.81, 0.34, 0.26, -0.16, 7),
            (616, 839, 326, 458, 0.34, 0.81, 0.36, 0.16, -0.19, 81),
            (1520, 929, 457, 603, 0.28, 0.81, 0.39, 0.35, -0.05, 11),
        ]
        rupture(s, x, y)
        skyfallink(s, x, y, u)
        for j, (x0, y0, w, h, tilt, ratio, long, sx, slope, seed) in enumerate(blocks):
            sp = 0.87 + 0.21 * (y0 / 677)
            k = 1.0 - 0.288 * u
            x1 = mix(x0, 569 + (x0 - 948) * 0.74, u * sp)
            y1 = y0 * (1 - 0.24 * u) - 67 * u
            b = sm(1096.7 + j * 0.81, 1101 + j * 0.86)
            x1 += 53 * b * sp * cos(j * 8)
            y1 += 41 * b * cos(j * 4)
            if j == 3:
                x1 -= 37 * b
                y1 += 34 * b
            if j in (0, 1, 2, 4, 5, 6):
                y1 += 64 + 71 * u
                x1 += 84
            if j == 7:
                x1 -= 46
            if j == 8:
                y1 -= 106
            if j in (5, 6):
                long += 0.061
            key = ("purpleraid" if x0 < 1042 else "purpleink") if j not in (7, 8, 11) else "purplesun"
            highrise(
                x1,
                y1,
                w * k,
                h * 0.951,
                tilt - 0.09 * b,
                ratio,
                long,
                sx,
                slope + 0.13 * b * cos(j * 4),
                key,
                "purplesun" if j not in (0, 2, 5) else "purpleraid",
                seed,
            )
            if x1 < 786:
                with tr(x1, y1, 1, -13):
                    glow(0, 0, w, "f9b9ff", 0.63, w * 0.36)
            if b > 0.02 and j in (3, 6, 1, 7):
                for m in range(4):
                    r = w * (0.78 + 0.33 * sin(j + m * 72)) * (0.14 + 0.77 * b)
                    cloud(
                        x1 - w * 0.39 + 89 * m + 37 * b,
                        y1 + 60 + 26 * cos(j + m) - 91 * b,
                        r,
                        0.78 * b,
                        "190b3f",
                        "ffdcff",
                        3 + (m + j) % 4,
                        41 * j - 28 * u,
                        0.84,
                    )
        for i in range(16):
            phi0 = i * 1.4 + 6.0
            d = 311 + u * 246
            a = add((x, y), polar(d * 0.51, phi0))
            e = add((x, y), polar(614 + cos(67 * i) * 215 + 37 * v, phi0))
            if i % 4 == 0 or phi0 < 9 or v > 0.61 and i % 2:
                w = 5 + 7 * v * (0.79 + 0.64 * sin(i * 31))
                blade(a, e, w, "100528" if i % 3 else "370da9", 0.89, 16 * sin(i * 9))
                blade(off(a, -1, 14), off(e, -13, 16), w * 0.27, "070319", 0.83, 16 * sin(i * 9))
        hail(
            s,
            (x + 147, y + 61),
            158,
            0.24 + s.age * 0.86,
            0.99,
            191,
            "purpleraid",
            336,
            1.0,
            (-29, 66),
            26,
            0.42,
        )
        with tr(x, y, 1, 0, 0.81):
            oval(
                0,
                0,
                684,
                684,
                rad(0, 0, 684, ("fffaff", 0.84), ("efbfff", 0.37), ("a655ff", 0.12), ("8406ff", 0)),
            )
        railstation(t, u)
        for jj in range(13):
            xx = 113 + jj * 6 + 19 * u
            yy = 51 + 89 * sin(jj * 4 + u * 0.54) + 76 * u
            pos = (x + xx, y + yy)
            slash((x + 27, y + 21), pos, 33, 48 + 18 * cos(jj * 6.71), "0a0069", 0.61)
            slash(pos, off(pos, 146 + 51 * cos(jj * 3.0), -71 + 3 * jj), -31, 8, "0e004c", 0.83)
        with tr(x, y, 1, 0):
            rd = random.Random(822)
            for j in range(24):
                mo = (j % 11) % 3 * 1.7
                aa = rd.uniform(-71, 93)
                ll = rd.uniform(146, 700)
                ang = aa + 31 * sin(u * 0.48 + 11 * j)
                at = polar(71 + 31 * sin(j * 9 + t), aa)
                to = polar(ll * (0.8 + 0.63 * u), ang)
                with tr(*at, 1, ang):
                    ln = dist(at, to)
                    hi = (8 + rd.random() * 27) * (1 - 0.61 * u)
                    bend = rd.uniform(-31, 44)
                    slash((1, 2), (ln, 11), bend, hi, "17003b", 0.7)
                    slash(
                        (3, -7),
                        (ln * 0.83, 2),
                        bend,
                        hi * 0.62,
                        "f112ff" if j % 2 == 0 else "3310a1",
                        0.84,
                    )
                    slash((4, -9), (ln * 0.79, -3), bend, hi * 0.22, "ffabff", 0.77)
            glow(10, 1, 361, "fb48ff", 0.64)
            glitter(s, (99, 141), 22 + 14 * sin(t * 0.8), "f332ff", 0.94, 31, 193, 0.4)
            glitter(s, (-51, 79), 36 + 9 * cos(t * 0.56), "fb68ff", 0.73, 27, 201, 0.48)
        glow(x + 48, y + 16, 184, "ff13eb", 0.63)
        glow(x + 295, y + 169, 144, "d200ff", 0.46)
        glitter(s, (x, y), 92 + 12 * sin(t * 0.616), "fe08fa", 1.32, 7.91, 637, 0.34)
    with plane(s, 3):
        s.foreblur = 2.47
        hail(
            s,
            (x + 114, y + 66),
            47,
            0.21 + s.age * 1.32,
            1.36,
            138,
            "purpleraid",
            473,
            1.0,
            (-31, 69),
            38,
            0.69,
        )
        streakfield(s, x, y, 87, 1.7, 511, 0.85, "7122ff", 0.61, 1.14, 114, 1478)
        if v > 0.29:
            with tr(x, y, 1, 33):
                glow(523, 61, 642, "7102ff", v * 0.51, 79)
                blade((0, 0), (1446, -161), 96, "700df6", v * 0.49)
                blade((63, 67), (1331, -142), 28, "ba38ff", v * 0.41)
        fill(grad(0, 337, 1342, 477, ("fff7fe", 0.08), ("af00ff", 0), ("060429", 0.2)))
        fill(
            grad(
                20,
                45,
                1011,
                418,
                ("fff3ff", 0.086),
                ("ee66ff", 0.016),
                ("4100ff", 0.094),
                ("000016", 0.21),
            )
        )
        s.mark(x - 31, y, 172, "ffbeff", 0.67, 0.83, 371)


def rupture(s, x, y):
    # A wash front narrows as it pulls away from the camera. Dark curls trail
    # each advancing spall front, with a spray of tiny flecks over their edges.
    t = s.F
    u = sm(1093.5, 1112, t)
    rd = random.Random(1619)
    start = (x, y)
    with tr(x, y, 1.0, 0):

        def lobe(phi, r, w, k, descent, pitch, drift):
            # ellipse cross-section opened toward the vanishing point
            with tr(0, 0, 1, phi):
                oo = 9 * sin(t * 0.27 + phi)
                rise = -descent + oo
                e = (r, rise * 0.3 + pitch)
                ctrl = (r * 0.33, rise * 1.16)
                a0 = (11, 8)
                deep = "070539" if not drift else "100456"
                draw(
                    join(
                        (107, -15),
                        (0.21 * r, rise - 5, 0.46 * r, rise * 0.62 + 0.3 * pitch),
                        (0.54 * r, rise * 0.61, r * 0.83, rise * 0.23 + pitch * 0.78),
                        e,
                        (0.75 * r, rise * 0.26 + pitch * 0.93),
                        (0.41 * r, rise * 0.92 + w, 0.29 * r, rise * 0.57 + w * 1.26),
                        (r * 0.25, rise * 0.54 + w * 0.98),
                        (0.19 * r, rise * 0.27 + w, 77, 9),
                    ).close(),
                    deep,
                    o=k * 0.69,
                )
                for j in range(16):
                    f = rd.uniform(0.42, 1.16)
                    endx = r * f
                    off1 = rd.uniform(-1.06, 1.03)
                    tx = endx / r
                    yp = 2 * tx * (1 - tx) * rise + tx * tx * e[1] + w * off1 * (0.37 + 0.53 * tx)
                    org = (rd.uniform(91, 169), rd.uniform(-24, 21) + off1 * w * 0.26)
                    tip = (endx, yp)
                    z = rd.uniform(0.51, 1.01)
                    dark = deep if j % 3 == 1 else "000127" if j % 3 == 0 else "140266"
                    ink = dark if j < 13 else "6d04e8"
                    slop = rise * 0.86 * f * f + off1 * 18
                    slash(
                        org,
                        tip,
                        slop,
                        rd.uniform(0.15, 0.34) * w if j < 12 else rd.uniform(1, 6),
                        ink,
                        k * z,
                    )
                    alpha = k * rd.uniform(0.48, 0.86)
                    for h in range(2):
                        d = rd.uniform(5, 31) - 13
                        slash(
                            off(org, 8, d * 0.32),
                            off(tip, d, d),
                            slop + d * 0.3,
                            rd.uniform(0.92, 4.14),
                            dark,
                            alpha,
                        )
                    if j % 3 == 1:
                        pp = off(tip, -13, 11)
                        draw([pp, off(pp, 15, -3), off(pp, 34, 2), off(pp, 28, 4)], deep, o=0.91 * k)
                if drift:
                    slash((47, 42), off(e, -18, 19), rise * 1.21, 28, "ed28ff", 0.64 * k)
                    slash((43, 40), off(e, -23, 20), rise * 1.21, 6, "ffb9ff", 0.79 * k)
                    slash((84, 28), off(e, 78, -7), rise * 0.91, 4, "a514ff", 0.87 * k)

        lobe(19 - 5 * u, 1087 - 121 * u, 86 - 39 * u, 1.0, 121.0, 14 + 61 * u, 0)
        lobe(5 + 7 * u, 784 - 211 * u, 72 - 16 * u, 0.98, 89.0, -71, 0)
        lobe(67 - 3 * u, 605 + 133 * u, 92 + 48 * u, sm(1094, 1100, t) * 0.95, 64.0, -51, 0)
        lobe(37 + 6 * u, 793 + 191 * u, 79 + 18 * u, 0.59 + 0.4 * u, 82.0 + 39 * u, 10, 1)
        for j in range(14):
            phi = rd.uniform(5, 31)
            d = rd.uniform(549, 1093) - 314 * u
            a = polar(rd.uniform(112, 234), phi + 21)
            slash(a, polar(d, phi), rd.uniform(53, 128), rd.uniform(2, 8.41), "030118", 0.91)
        for j in range(48):
            phi = rd.uniform(-21, 96)
            r = 96 + ((154 * j + 417 * u) % 736)
            z = rd.uniform(3.61, 28.71) * (0.51 + 0.62 * r / 720)
            q = polar(r, phi)
            with tr(*q, z / 12, 37 * j + 98 * u):
                draw(
                    [(-10, -3), (-6, -9), (8, -12), (14, 4), (3, 14), (-9, 6)], "0f052c", "04021b", 1.28
                )
                draw("M-10 -3L-6 -9 8 -12 1 -3 -3 3Z", "ffa9f5")
                draw("M-10 -3L-3 3 3 14 -9 6Z", "a87aec")
                slash((-3, 3), (8, -11), 0, 1.3, "fff0ff")
        if u < 0.38:
            k = sm(0.38, 0.06, u)
            for j in range(22):
                theta = rd.uniform(-147, 164)
                a = polar(44, theta)
                e = polar(rd.uniform(314, 896), theta + 24)
                slash(
                    a,
                    e,
                    rd.uniform(-121, -47),
                    rd.uniform(4, 32),
                    "17055f" if j % 4 else "ab01fa",
                    0.93 * k,
                )
            glow(-118, -81, 531, "ffe1ff", 0.79 * k)
            glow(-38, -91, 453, "ffffff", 0.86 * k)
        glow(0, 0, 264, "ff16ed", 0.59)
        glow(0, 0, 119, "ffeafa", 0.63)


def railstation(t, u):
    # Cantilevered barrel vault, two ribs under strain. Forced perspective fan.
    from memoryink import quills

    with tr(208 - 41 * u, 527 - 171 * u, 1.0 - 0.19 * u, -6.1 + 3 * u):

        def rail(v):
            w = 1 + 0.31 * v
            x = 15 + 71 * v
            y = 37 + 225 * v
            return [
                (x - 134 * w, y + 57 * w),
                (x - 131 * w, y + 26 * w),
                (x - 104 * w, y - 5 * w),
                (x - 55 * w, y - 29 * w),
                (x + 11 * w, y - 36 * w),
                (x + 61 * w, y - 30 * w),
                (x + 108 * w, y - 8 * w),
                (x + 121 * w, y + 11 * w),
                (x + 128 * w, y + 75 * w),
            ]

        a0 = rail(0)
        a1 = rail(1.52)
        draw(
            [*a0, *a1[::-1]],
            grad(-101, 91, 176, 31, "ffe5ff", "ffdbff", "8e72c4", "494090", "16154c", "06051b"),
            "070516",
            3.1,
        )
        black = "12082d"
        for n, (a, b) in enumerate(zip(a0, a1)):
            if n < 8:
                for k in range(5):
                    e = ip(a, a0[n + 1], k / 5)
                    f = ip(b, a1[n + 1], k / 5)
                    line([e, f], black, 3.14 if k == 0 else 1.61, 0.83)
                    if n >= 2:
                        line([off(e, -2), off(f, -4)], "f0ccff", 2.51 if k else 4.61, 0.83)
                line([a, b], black, 3.61)
        for i in range(7):
            a = i * 0.226
            line(rail(a), black, 4.8 if i in (0, 1, 4, 5) else 1.96)
            line(rail(a - 0.018), "fef4ff", 1.94)
        for j in range(5):
            points = rail(j * 0.084)
            a = points[0]
            b = points[4]
            c = points[8]
            line([a, off(b, -66, -39 - j * 3), b, off(b, 32, -45), off(c, -42, -67), c], black, 4.3)
            line(
                [
                    off(a, 3),
                    off(b, -65, -34),
                    off(b, 2, 7),
                    off(b, 31, -41),
                    off(c, -44, -62),
                    off(c, 4),
                ],
                "ffeaff",
                2.13,
            )
        draw(
            "M-94 21L-71 -66 -24 -73 -16 -49 16 -31 10 -14 -34 -39 -36 -21Z",
            grad(-71, -66, -44, -12, "ffdbff", "a783cb", "381757"),
            black,
            2.7,
        )
        quills(
            "M-82 -43L-76 -12 -73 -61 -29 -47 M-31 -66L-33 -40 M-45 -57L-41 -34 M-59 -24L-61 -48 -69 -25 M11 5L4 -43 26 -13 34 11 M1 52L-15 -8",
            1.68,
            black,
        )
        glow(-27, -53, 214, "ffdcff", 0.5)
        glow(-27, -53, 81, "ffeefd", 0.83)


def skyfallink(s, x, y, u):
    with tr(0, 0, 1, 0):
        for i in range(29):
            a = 7.9 + 7.17 * i % 23
            e = add((x, y), polar((954 + 182 * sin(i * 19)) * (1 - 0.45 * u), a))
            start = add((x, y), polar(62 + (167 * i) % 489, a + 6))
            slash(start, e, -43 + 48 * cos(i * 1.33), 7 + 11 * sin(i * 3.57) ** 2, "080024", 0.83)
        for j in range(23):
            r = 201 + (j * 127 + u * 643) % 853
            a = 8 + 32 * cos(j * 3.252)
            h = add((x, y), polar(r, a))
            trail = add((x, y), polar(r - 136 - 174 * sin(j * 7.91), a + 14))
            slash(trail, h, -34, 3 + 5 * sin(j * 3.21) ** 2, "0c0054", 0.71)
    # Bright steam above rooftops where the blast shears two structures
    for j in range(5):
        x0 = x + 158 + j * 38 + 24 * cos(3 * j + u * 2)
        y0 = y + 222 + j * 49 - 63 * u
        cloud(x0, y0, 144 + 55 * u, 0.56, "141454", "fcbfff", 3 + j, 14 - 25 * u, 0.81)
        glow(x0, y0, 233, "8800ff", 0.21)
        if j < 3:
            glow(x0 + 92, y0 - 23, 94, "ea00ff", 0.48)
