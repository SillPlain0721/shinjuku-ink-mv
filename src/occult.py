"""第 7 幕 ｜ 暗处双眼、赫·起势、高举手臂等分镜。"""

import random
from celluloid import dust
from ensemble import circ
from lens import cel, plane
from math import cos, pi, sin
from noir import WH
from paint import add, blade, cl, clip, draw, fill, glow, grad, ip, off, oval, polar, pulse, rad, sm, tr
from pencil import join, sl, slash
from performers import focuspt
from pin import brightpin
from repel import scarstar
from studio import bez, minus, point, track
from vertigo import dissolve
from weather import cloud, iceflare, sky


def icecrystal(s, z, t, d, k=1.0):
    # This iris plate is clipped by the moving lid. Circular pupil remains
    # almost round under glare, as in the character photograph.
    rd = random.Random(147 if d == 1 else 289)
    with tr(334 - 8 * z, 330 + 24 * z, 0.914, -2 * d):
        oval(
            0,
            0,
            96,
            93,
            rad(
                -1,
                9,
                101,
                "001429",
                "0a74bd",
                "149fe1",
                "60feff",
                "3aeaff",
                "006295",
                "001327",
                stops=(0, 0.18, 0.29, 0.66, 0.83, 0.92, 1),
            ),
            "0485d8",
            2.7,
        )
        oval(0, 0, 93, 91, None, "b7f5ff", 1.61)
        with clip([(93 * cos(pi * j / 65), 91 * sin(pi * j / 65)) for j in range(130)]):
            for j in range(256):
                phi = 360 * j / 256 + 3.2 * cos(0.2 * t + 71 * j)
                r = rd.uniform(17, 66)
                r1 = rd.uniform(61, 111)
                col = rd.choice(("007bb7", "008bc1", "65f4ff", "ddffff", "cffeff", "0598c2"))
                slash(
                    polar(r, phi),
                    polar(r1, phi + rd.uniform(-8, 8)),
                    rd.uniform(-6.1, 7.1),
                    rd.uniform(0.67, 4.61),
                    col,
                    rd.uniform(0.26, 0.94),
                )
            for j in range(38):
                phi = 91 + j * 137.13
                r0 = rd.uniform(26, 89)
                pt0 = polar(r0, phi)
                pts = [
                    pt0,
                    polar(r0 * 0.78, phi + 9),
                    polar(r0 * 0.83, phi + 2),
                    polar(r0 * 0.71, phi - 11),
                    polar(r0 * 0.93, phi - 4),
                ]
                draw(pts, "87ffff" if j % 2 else "1abfff", o=0.8)
            for j in range(17):
                circ(
                    0,
                    0,
                    rd.uniform(40, 91),
                    rd.randrange(183),
                    rd.randrange(18, 76),
                    rd.uniform(0.81, 3.16),
                    "c3ffff" if j % 2 else "00a1ed",
                    0.77,
                    j * 31,
                    0.89,
                    0.77,
                    2.14,
                )
            for j in range(89):
                x, y = polar(rd.uniform(26, 83), rd.randrange(360) + t * 0.036)
                rr = cl(rd.paretovariate(1.52), 0.61, 6.73)
                oval(x, y, rr, rr * 0.87, "eaffff", o=0.72 + 0.23 * sin(j + 121 * t))
                if j % 7 == 1:
                    glow(x, y, 18, "ffffff", 0.61)
            oval(0, 0, 25, 26, None, "a8ffff", 1.24)
            oval(0, 0, 20.7, 20.6, rad(1, 14, 26, "0a3861", "022144", "020e29"), "0585c6", 1.77)
            oval(1, -1, 13.3, 13.4, "000b19")
            oval(7, 8, 2.61, 2.71, "21a3de")
            # Disjoint specular shapes and a short four-point sun
            with tr(-37 + 9 * sin(t * 0.12), 31 + 3 * d, 0.91, -23):
                draw("M-19 6L-16 -3 -11 -11 4 -14 16 -6 19 2 8 11 -3 14 -16 12Z", WH)
                oval(23, 13, 3.1, 4.3, "b3fbff")
                oval(-23, -14, 5.3, 5.8, "ffffff")
                for j in range(4):
                    blade((-1, 0), polar(29 if j % 2 else 76, 90 * j + 11), 6, WH, 0.71)
                glow(-4, -3, 37, "ffffff", 0.91)
            glow(44, 46, 51, "b4ffff", 0.86)
            glow(23, 61, 28, "ffffff", 0.73)
            oval(27, 47, 8.17, 5.78, WH)
            fill(
                grad(
                    0,
                    -21,
                    4,
                    71,
                    ("030c24", 0.64),
                    ("10306a", 0.26),
                    ("36ebff", 0.06),
                    ("66ffff", 0.13),
                )
            )
            a = 71 + 5 * sin(0.17 * t + d)
            blade(polar(57, a), polar(37, a - 101), 3.16, "c2fffe", 0.84)
        sl("M-72 61Q-54 84 -24 89 M8 89Q39 87 61 68", "9efefe", 3.11)
        glow(1, 59, 122, "40e6ff", 0.21, 64)
        focuspt(s, -29, 36, 97, "7bf5ff", 0.23 * k, 0.77, 97)


def cutlid(s, op, side, x=640, y=360):
    # Arc-length driven lid. The outside corner snaps up before the inner lid.
    t = s.F
    r = sm(2740.3, 2746)
    k = sm(2743, 2754)
    roll = 0.3 * sin(s.t * 3) * side
    with tr(x, y - 361, side, roll, 1.0):
        a = (195, 409 - 14 * op)
        c = (517, 294 - 19 * op)
        b = (285, 395 - 79 * op)
        d = (432, 353 - 55 * op)
        b0 = (245 + 11 * op, 417 + 66 * op)
        d0 = (426 + 29 * op, 361 + 118 * op)
        e = off(a, 12, 8 + 24 * op)
        h0 = join(a, (*b, *d, *c), (*d0, *b0, *e), (195, 417 + 7 * op), a).close()
        with clip(h0):
            draw(h0, rad(346, 324, 198, "77efff", "26cdea", "0b87af", "053357", "010512"))
            icecrystal(s, k, t, side, k)
            fill(
                grad(
                    221,
                    443,
                    526,
                    289,
                    ("030c18", 0.48),
                    ("42e9ff", 0),
                    ("3cb8ff", 0.07),
                    ("020811", 0.62),
                )
            )
            glow(404, 422, 111, "2cd4ff", 0.39, 34)
            glow(297, 373, 111, "b9ffff", 0.34, 51)
            for j in range(27):
                v = 0.43 + j * 0.021
                ox, oy = bez(a, b, d, c, v)
                blade((ox, oy), off((ox, oy), 47 + 23 * sin(j * 7), 29), 1.54, "041522", 0.43)
        path1 = join(a, (*b, *d, *c))
        sl(path1, "010a17", 8.63, 0.81)
        for j in range(6):
            v = 0.21 + 0.12 * j
            x0, y0 = bez(a, b, d, c, v)
            x1, y1 = bez(a, b, d, c, v + 0.129)
            slash((x0, y0), (x1 + 7, y1 - 1), -2, 1.77, "d3fcff" if j % 3 else "2468a4", r)
        rng = random.Random(681 + side)
        for j in range(31):
            f = rng.uniform(0.03, 0.99)
            xx, yy = bez(a, b, d, c, f)
            bend = rng.uniform(-3.1, 5.6)
            length = rng.uniform(13, 46)
            blade(
                (xx, yy - 6),
                (xx + length * 0.77, yy - rng.uniform(12, 41)),
                rng.uniform(0.78, 2.01),
                "5dc6f2" if j % 3 else "eeffff",
                (0.21 + 0.67 * op) * r * rng.uniform(0.26, 0.91),
                bend,
            )
            if j % 9 == 0:
                glow(xx + 5, yy - 11, 27, "91e8ff", 0.53 * r)
        lower0 = join(c, (*d0, *b0, *e))
        sl(lower0, "2f83a8", 2.01, 0.77 * r)
        for k1, wid, col in ((0.017, 6.61, "3fe4ff"), (0.06, 3.11, WH), (0.29, 1.84, "5fbcfc")):
            p1 = bez(c, d0, b0, e, k1)
            p2 = bez(c, d0, b0, e, k1 + 0.31)
            p3 = bez(c, d0, b0, e, k1 + 0.155)
            p3 = add(p3, minus(p3, ip(p1, p2, 0.5)))
            sl(join(p1, (*p3, *p2)), col, wid, r)
        if op > 0.05:
            glow(367, 343, 196, "008bf5", 0.24 * op, 93)
            glow(352, 358, 137, "12eaff", 0.39 * op, 81)
            glow(493, 321, 67, "36f6ff", 0.27 * op)
            focuspt(s, 341, 369, 254, "0295fb", 0.63 * op, 0.57, 569)
            glow(351, 364, 471, "00bbff", 0.14 * op, 11)
            if op > 0.25:
                glow(281, 374, 38, "ffffff", 0.37 * op)
                glow(369, 397, 29, "ffffff", 0.53 * op)
                glow(472, 337, 51, "99ffff", 0.41 * op)
            glow(339, 377, 164, "39efff", 0.28 * op, 27)
            glow(316, 388, 71, "86ffff", 0.28 * op)
            oval(396, 306, 3.67, 2.94, WH, o=r)
            blade((482, 302), (521, 259), 3.7, "85fbff", r, 4.0)
        if not k:
            glow(479, 329, 186, "19e6fc", pulse(2744, 2.1) * 0.71, 36)


def eyesout(s):
    t = s.F
    u = 1.0 - (1.0 - sm(2738, 2754)) ** 1.68
    v = sm(2749, 2764)
    r = sm(2740.7, 2744.5)
    h = sm(2740.3, 2754)
    s.lens(0, -7, 1.31 - 0.29 * u - 0.123 * v, -0.29 + 0.21 * u, 0.073)
    s.vign = 0.349
    s.edge = 1.48
    s.bloom = 0.43
    s.grain = 0.24
    s.tone = 0.097
    with plane(s, 0):
        fill("000000")
    with plane(s, 1):
        glow(640, 359, 697, "0462bb", 0.096 * r, 71)
        for j in range(64):
            x0 = (147 * j + 9 * sin(j)) % 1321
            y0 = (954 - 17 * (t - 2738) + 176 * j) % 861
            blade(
                (x0, y0),
                (x0 + 3, y0 - 7),
                0.81 + 1.3 * (j % 3),
                "ef503b",
                r * (0.16 + 0.19 * sin(j * 0.174) ** 2),
            )
    with plane(s, 2):
        with cel(sm(2740, 2744)):
            for i in (-1, 1):
                op = (
                    0.097 * sm(2740.4, 2743)
                    + 0.89 * sm(2742.76 + 0.11 * i, 2752.41)
                    + 0.017 * sin(0.12 * t)
                )
                cutlid(s, op, i)
    with plane(s, 3):
        for j in range(19):
            a = (323 * j + 12.1 * t) % 1339
            b = (937 - 18.73 * (t - 2739) + j * 133) % 831
            with tr(a, b, 1, 21 + 11 * sin(j)):
                blade((0, 0), (3, -7 - 13 * (j % 3)), 1.7 + 1.21 * (j % 4), "ffc0a8", 0.66 * r)
                if j % 2:
                    glow(0, -5, 13, "e72130", 0.36 * r, 31)
        glow(601, 357, 957, "1668c9", 0.076 * h, 23)


# 镜头 152 · 暗处双眼。60 fps 第 5476 至 5521 帧。
def twinlights(s):
    if s.F < 2757.6:
        eyesout(s)
    else:
        dissolve(s, eyesout, crimson, sm(2757.6, 2765))


def powderblue(s, v=0, red=0, offy=0, x0=0):
    with plane(s, 0):
        key = ("070819", "42688f", "fcfdff", "eaeefa", "fffdfb")
        sky(
            s,
            key,
            -226 + x0 - 39 * v,
            -193 + offy + 9 * v,
            1.031,
            -0.69,
            0.981,
            mist=0.87,
            seed=36,
            side=0.027,
        )
        fill(
            grad(
                631,
                -76,
                613,
                698,
                ("030519", 0.71),
                ("111324", 0.47),
                ("161b27", 0.087),
                ("f5ffff", 0.41),
                ("fcfaff", 0.93),
                ("fff5ed", 0.83),
                stops=(0, 0.22, 0.39, 0.5, 0.7, 1),
            )
        )
        glow(83, 547, 607, "ffffff", 0.49)
        if red > 0.003:
            fill(grad(631, -44, 636, 654, "1b0009", "4d0616", "dc797d", "fde3df"), 0.73 * red)
    with plane(s, 1):
        for j in range(11):
            x0 = 45 + 141 * j - 41 * v - 0.01 * j**2
            y = 193 + 51 * sin(j * 2.41) + offy
            cloud(
                x0,
                y,
                241 + 61 * sin(j * 91),
                0.59 if j % 3 else 0.3,
                "526080" if j % 2 else "707891",
                "eff3ff",
                j * 67 + 7,
                7 * sin(j) + 3 * v,
                0.26,
            )
        for j in range(7):
            x1 = 121 + 199 * j - 66 * v
            y1 = 281 + 33 * cos(j * 87.1) + offy
            cloud(
                x1,
                y1,
                204 + 37 * sin(48 * j),
                0.41,
                "c0ccd8",
                "ffffff",
                j * 7 + 101,
                7 * sin(j) + 5 * v,
                0.14,
            )
        if red > 0.003:
            fill("5f0005", 0.21 * red)
        dust(s, 91, 813, 0.73, 0.71, 0.47, "f3fdff", 1.53, 173)
        glow(-23, 261, 389, "fbecf5", 0.41 * (1.0 - red), 262)


def crimson(s):
    t = s.F
    u = sm(2758, 2766)
    v = sm(2763, 2771)
    w = sm(2776.9, 2780)
    r = sm(2764, 2775)
    b = sm(2769, 2774) * sm(2779, 2775)
    f = sm(2770.9, 2774.2)
    g = pulse(2774, 2.41)
    s.vign = 0.23
    s.tone = 0.16
    s.bloom = 0.31
    s.edge = 0.81 + 0.41 * g
    s.grain = 0.41
    s.lens(0, 5 * w, 1.0 + 0.013 * b, 1.0 - u - 0.51 * w, 0.23, 1.44)
    s.blur(-9 * pulse(2763, 1.31), 21 * w, -0.041 * pulse(2763, 1.81), 0.61 * w, 637, 321)
    powderblue(s, v, 0.33 * b, -39, 61)
    with plane(s, 1):
        if r > 0.01:
            for j1 in range(7):
                a = j1 * 51 + 71
                x, y = point((635, 391), 323 + 71 * cos(j1 * 7), a)
                cloud(x + 48 * r, y, 229, 0.41 * b, "970013", "ff5559", j1 * 71 + 81, 45 * r + a, 0.51)
            glow(665, 313, 593, "ff1b0e", 0.24 * b)
        iceflare(s, -17, 198, 429, 0.57, "fbfaff", 313, 1, 0.29)
    import ascend

    with plane(s, 2):
        pt = ascend.call(t, b)
        if t >= 2764:
            fingertip = pt
            gl = sm(2773, 2768)
            glow(*fingertip, 44, "fffde9", 0.71 * gl)
            glow(*fingertip, 12, "ffffff", 0.81 * gl)
            focuspt(s, *fingertip, 77, "fff9c7", 0.41 * gl, 0.61, 36)
        if t >= 2765:
            hx, hy = off(pt, 1, -32 - 19 * sm(2772, 2766) + 17 * w)
            rd = random.Random(139)
            for i in range(27):
                phi = rd.uniform(0, 361)
                rr = (rd.uniform(1.14, 1.56) - (t - 2764) * 0.098 + rd.uniform(-0.31, 0.16)) % 1.0
                rr = cl(rr)
                if i % 5 == 0:
                    phi = 11.0 if i % 2 else 192
                m0 = point((hx, hy), 1196 * rr, phi)
                m1 = point(m0, rd.uniform(17, 94), phi)
                if rr > 0.21:
                    vv = rd.uniform(2.11, 8.31)
                    blade(m0, m1, vv + 3.76, "27020a", 0.81 * (1 - w))
                    blade(m0, m1, vv, "f6180c", 0.99 * (1 - w))
                    glow(*m0, 36, "e11611", 0.37 * r, 17)
            if f > 0.01:
                if g > 0.06:
                    for j1 in range(16):
                        a = j1 * 22.5 + 5 + 2.81 * t
                        rr = rd.uniform(111.0, 724.0) * g * sm(2771.7, 2774)
                        if j1 % 3:
                            rr *= 0.31 + 0.29 * sin(j1 + t) ** 2
                        blade((hx, hy), point((hx, hy), rr, a), 4.17, "740004", b)
                        blade((hx, hy), point((hx, hy), rr * 0.96, a), 2.41, "ff150d", b)
                    focuspt(s, hx, hy, 179, "ff1708", 0.67 * b, 0.76, 251)
                    glow(hx, hy, 104, "ff1000", 0.43 * g)
                scarstar(s, (hx, hy), f * 0.86, 0.42 * g, 0.69 * b, 82, -33 + 0.51 * t)
                brightpin(s, hx, hy, 14.1 * f, f, 317, 0.0)
    with plane(s, 3):
        dust(s, 157, 51, 0.94, 0.71, 0.39, "ffe5ce", 1.41, -61)
        if b > 0.01:
            cloud(481 + 139 * b, 641, 373, 0.31 * b, "a10219", "f82213", 117, 91 + 57 * b, 0.26)
            glow(549, 344, 384, "db0808", 0.18 * b)


# 镜头 153 · 赫·起势。60 fps 第 5522 至 5559 帧。专用原画见 ascend.py。
def redshift(s):
    if s.F < 2765:
        dissolve(s, eyesout, crimson, sm(2757.6, 2765))
    else:
        crimson(s)


def verticalfire(s):
    t = s.F
    u = sm(2780, 2782)
    v = sm(2781, 2787)
    r = sm(2789.33, 2791)
    w = sm(2790, 2796)
    g = sm(2790, 2792) * sm(2796, 2792)
    h = pulse(2793.1, 1.46)
    s.lens(
        -1 - 11 * h,
        -4 + 7 * v + 19 * h,
        1.026 + 0.107 * h - 0.034 * v,
        1.11 - 1.43 * v + 1.46 * g,
        0.29,
        5.7,
    )
    s.blur(9 * h, 54 * h, -0.051 * h, 1.76 * g, 639, 111)
    s.tone = 0.14
    s.vign = 0.17
    s.edge = 0.91 + 0.81 * h
    s.bloom = 0.29 + 0.09 * r
    s.grain = 0.39
    powderblue(s, v + 0.37 * w, 0.99 * g, 27 * v + 53 * w, -89 + 117 * w)
    s.soft = 3.43 * g
    with plane(s, 1):
        fill(grad(226, 91, 244, 667, ("0d1a38", 0.24), ("18273c", 0.19), ("7286a6", 0.077)))
    xx, yy = track(
        2780,
        (651, 236),
        2781,
        (648, 131),
        2782,
        (642, 87),
        2783.1,
        (642, 83),
        2789,
        (642, 84),
        2792,
        (639, 84),
        2796,
        (654, 94),
        2813,
        (641, 91),
    )
    import ascend

    with plane(s, 2):
        tip = ascend.release(t, xx, yy, g)
        glow(*tip, 29, "fff9d5", 0.52)
        glow(*tip, 9.7, WH, 0.84)
        glow(xx + 34, yy + 72, 39, "fff1d5", 0.51)
        focuspt(s, *tip, 102, "fffec5", 0.47, 0.93, 63)
        if t >= 2781.6 and t < 2791.1:
            x0, y0 = off(tip, -0.21, -47 + 3 * sin(t))
            brightpin(s, x0, y0 - 139 * r, 13 * sm(2781.6, 2783.71), sm(2781.6, 2782.91), 89)
            if r:
                with tr(x0, y0):
                    draw("M-2 23L-11 -86 -6 -353 3 -416 6 -221 12 -31Z", "f20712", o=r)
                    glow(0, -16, 22, "ff5646", 0.81 * r, 191)
        if t > 2788.26:
            h0 = cl((t - 2788.26) / 8.0)
            r0 = 114 + 1131 * h0**1.47
            opacity = sm(2788.3, 2790) * sm(2804, 2797)
            with tr(xx, 61):
                oval(0, 3, r0, 0.21 * r0, None, "edf8ff" if g < 0.3 else "ff7541", 2.1, 0.63 * opacity)
                with cel(0.51 * opacity, 5.16):
                    oval(0, 3, r0, 0.21 * r0, None, "aae0ff" if g < 0.3 else "ff6049", 11.0)
                if t >= 2794:
                    oval(0, 1, 237, 0.21 * 237, None, "eff8ff", 3.76, 0.23 * sm(2801, 2794))
                    if t < 2801:
                        with cel(0.33 * sm(2801, 2795), 8.1):
                            oval(0, 0, r0 * 0.83, r0 * 0.17, None, "b2dfff", 15.0)
        if t >= 2790 and t < 2806:
            z = sm(2790, 2794) * sm(2806, 2798)
            for j1 in range(11):
                yy0 = yy + ((t - 2791) * 59.1 + j1 * 96) % 729
                xx0 = xx + 79 * cos(8 * j1)
                blade(
                    (xx0, yy0),
                    off((xx0, yy0), 17 + 41 * cos(3 * j1), -199 + 61 * sin(j1)),
                    2.4,
                    "a0060a",
                    0.76 * z,
                    9,
                )
    with plane(s, 3):
        dust(s, 172, 618, 1.26, 0.74, 0.38, "fffcf7", 2.31, -41)
        iceflare(s, 0, 301, 503, 0.34, "fff6ea", 51, 1, 0.63)
        if g > 0.011:
            fill(grad(33, 6, -11, 569, "44000a", "57000d", ("bf0511", 0.16)), 0.49 * g)


# 镜头 154 · 高举手臂。60 fps 第 5560 至 5581 帧。专用原画见 ascend.py。
def loft(s):
    verticalfire(s)


# 镜头 155 · 赫·升空。60 fps 第 5582 至 5625 帧。专用原画见 ascend.py。
def zenith(s):
    verticalfire(s)
