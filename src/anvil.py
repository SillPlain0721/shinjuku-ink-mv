"""第 5 幕 ｜ 黑场切点、黑闪·压拳、黑闪·命中。"""

import random
from blocking import gojo_pose, sukuna_pose, bindhand, section
from celluloid import dust, dyes, gradekey
from crosslight import rainpavement
from energy import boltpaths
from kinetics import coronaedge, glintplate, strand
from lens import cel, plane
from math import cos, pi, sin
from noir import K, WH
from paint import add, blade, draw, fill, glow, grad, ip, line, off, polar, pulse, seg, sm, tint, tr
from pencil import slash
from performers import focuspt
from pin import emberfan, redbounce
from studio import left, times, track, unit
from weather import iceflare, texturize


# 镜头 121 · 黑闪·压拳。60 fps 第 4428 至 4439 帧。专用原画见 downlight.py。
def blackprep(s):
    t = s.F
    u = sm(2214, 2219.82)
    v = sm(2216, 2218.6)
    m = track(2214, 0, 2216, 0.16, 2217, 0.35, 2218, 0.69, 2219, 0.92, 2220, 1.0)
    z1 = 2.42 + 3.2 * m
    q = gojo_pose(
        (1221 + 279 * m, 187 - 71 * u, z1, -0.67, 1541 + 341 * m, 321 + 281 * m, -21),
        (1194 + 671 * m, 244 + 68 * m, 15 - 18 * u, -0.61, 1.39),
        (
            1107 + 230 * m,
            82 - 160 * u,
            704 + 51 * m,
            263 - 79 * m,
            0.97 + 0.32 * u,
            -151 - 8 * m,
            "punch",
            1,
            -1,
            0.13,
        ),
        (1553, 366, 1663, 701, 0.9, 168, "fist", 0),
        twist=-31 + 38 * m,
        seat=-0.52,
        rag=0.79,
        tail=False,
    )
    s.lens(
        -9 + 7 * m,
        4 - 13 * m - 121 * sm(2217.44, 2219.6),
        1 + 0.13 * u + 0.42 * sm(2217.45, 2219.64),
        0.03 - 4 * u,
        0.39,
    )
    s.edge = 0.77
    s.vign = 0.37
    s.bloom = 0.29
    s.tone = 0.19
    rainpavement(s, 29, 43, 0.89, 0.12)
    with plane(s, 1):
        fill(grad(12, 41, 148, 576, "090610", "080711", "010205"), 0.91)
        glow(507, 73, 512, "ae001f", 0.12)
        dust(s, 135, 833, 1.47, 0.97, 0.57, "ff374e", 2.43, -53)
    with plane(s, 2):
        with dyes(gradekey("steel", "cypress", v), "ffe3d9", -1, 4.41, 0.38, shine=0.88):
            section(q, 0, 2)
            section(q, 0, 3)
        if t < 2219:
            import downlight

            downlight.trackface(t)
        redbounce(s, 0.94 - 0.48 * v, 1.0)
        c = tint("1cbeff", "f00431", v)
        x, y = q.hand(0, 0, -61)
        coronaedge(s, q, 0, c, 0.93, 0.87, 231)
        w = 24 + 38 * u
        with tr(x, y, 1.0 + 0.71 * m, -10 + 11 * m):
            g = cos(0.69 * t)
            strand(
                s,
                [
                    (-54, -481),
                    (-72, -309),
                    (14, -275),
                    (-13 + 16 * g, -189),
                    (49, -117),
                    (46, -51),
                    (85, -66),
                    (141, -28),
                    (128, 18),
                    (46, 81),
                ],
                w,
                c,
                913,
                0.91,
                0.57,
                "020715",
                1,
                1.06,
            )
            if v > 0.02:
                for j in range(7):
                    a = j * 137.51 + t * 6
                    tech = boltpaths(
                        polar(115, a), polar(231 + 52 * sin(j * 4.67), a + 5), j * 51 + int(t), 0.18, 3
                    )
                    line(tech, "120002", 6.73, v)
                    line(tech, "f60023", 3.71, v)
            focuspt(s, -124, 14, 201, "ff4128", 0.44 + 0.39 * v, 0.71, 19)
            if v > 0.12:
                glow(0, 16, 284, "e90923", v * 0.36)
    with plane(s, 3):
        iceflare(s, 856 - 233 * u, 131 + 33 * u, 175, 0.41, "ff1738", 788, -1, 0.17)
        dust(s, 43, 188, 1.18, 0.87, 0.54, "fc4b70", 2.11, -33)


def redcut(s, pt, seed, phi=0, heavy=0.6, white=0, scale0=1, fall=0.35):
    # Bezier sweep with a knotted middle, nested line weights, forks on the edge.
    rd = random.Random(seed)
    with tr(*pt, scale0, phi):
        for j in range(7):
            a = (j * 71.1 + rd.uniform(-19, 19)) if j else rd.uniform(-8.0, 8.0)
            ll = rd.uniform(139, 563) if j else 1274
            w = (
                rd.uniform(1.73, 9.18) * (0.76 + heavy)
                if j
                else (31 + 22 * heavy)
                if s.F >= 2249
                else (21 + 16 * heavy)
                * (
                    0.4
                    + 0.63
                    * track(
                        2224,
                        1.0,
                        2228,
                        0.63,
                        2230,
                        0.15,
                        2232,
                        0.49,
                        2234,
                        0.87,
                        2236,
                        0.93,
                        2238,
                        0.67,
                        2242,
                        1.0,
                    )
                )
            )
            dx = rd.uniform(-113, 113)
            with tr(0, 0, 1, a):
                pts = boltpaths(
                    (0, 0), (ll, dx), seed + j * 39, 0.087 if j == 0 else 0.24, 4 if j == 0 else 3
                )
                for i, b in enumerate(pts):
                    g = i / (len(pts) - 1)
                    pts[i] = off(b, 0, -sin(g * pi) * 62 * fall)
                nx = len(pts)
                if j != 0:
                    b0 = rd.randrange(2, nx - 2)
                    fork = boltpaths(
                        pts[b0], off(pts[b0], ll * 0.53, rd.uniform(-172, 152)), seed + 31 * j, 0.14, 3
                    )
                    line(fork, "090204", w * 0.8 + 0.83, heavy)
                    line(fork, "ff1131", w * 0.35 + 0.43, 0.91 * heavy)
                patha = []
                pathb = []
                for i, b in enumerate(pts):
                    g = i / (nx - 1)
                    dx, dy = left(unit(pts[max(i - 1, 0)], pts[min(i + 1, nx - 1)]))
                    r = w * ((0.96 - 0.76 * g) ** 0.7) * rd.uniform(0.26, 1) * (0.23 + sm(0, 0.14, g))
                    patha.append(off(b, -dx * r, -dy * r))
                    pathb.append(off(b, dx * r, dy * r))
                body = patha + pathb[::-1]
                draw(body, "060106", "b00424", 2.9, heavy)
                a1 = [ip(b, a, 0.87) for a, b in zip(patha, pathb)]
                b1 = [ip(b, a, 0.28) for a, b in zip(patha, pathb)]
                draw(a1 + b1[::-1], "f40421", "27010a", 1.0, heavy)
                if white > 0.002:
                    glow(*pts[nx // 3], 241, "ff2131", 0.33 * white, 76)
                    draw(
                        [ip(a, b, 0.31) for a, b in zip(a1, b1)]
                        + [ip(a, b, 0.83) for a, b in zip(a1, b1)][::-1],
                        "ffece7",
                        "ffaa98",
                        1.67,
                        white,
                    )
                    line(pts, "fffbf9", 0.13 * w, white)
                if j == 0:
                    for i in (3, 6, 9):
                        a = pathb[i]
                        blade(
                            a,
                            off(a, rd.uniform(127, 574), rd.uniform(-34, 34)),
                            1.37,
                            "fc0239",
                            heavy * 0.78,
                        )
                else:
                    for l in range(2):
                        rr = rd.uniform(2.11, 16.8)
                        x, y = off(pts[rd.randrange(1, nx - 1)], -19, 33 * (l * 2 - 1))
                        if j % 3 == 0:
                            glow(x, y, rr * 3, "fc0028", heavy * 0.69)
                        draw(
                            [
                                (
                                    x + rr * cos(k * pi / 8),
                                    y + rr * 0.74 * sin(k * pi / 8) + rd.uniform(-2.1, 2.1),
                                )
                                for k in range(16)
                            ],
                            "ffb49d" if white > 0.64 else "ef092b",
                            "270205",
                            2.33,
                            heavy,
                        )


def kneelhit(t):
    u = sm(2220, 2226, t)
    v = sm(2225, 2244, t)
    p1 = sm(2220, 2223, t)
    w = 1 - (1 - sm(2220, 2224, t)) ** 3
    cx, cy = 787 + 71 * u + 36 * v, 308 - 27 * u + 22 * v
    sukuna = sukuna_pose(
        (
            876 + 92 * u,
            99 - 24 * u + 51 * v,
            1.63 + 0.09 * u,
            -0.56,
            856 + 79 * u + 65 * v,
            452 + 29 * u + 15 * v,
            12 - 21 * u,
        ),
        (883 + 76 * u + 7 * v, 39 - 11 * u + 93 * v, -37 - 9 * v, -0.72 + 0.11 * v, 1.12),
        (
            622 + 19 * u,
            13 - 34 * u + 32 * v,
            462 + 31 * u,
            19 - 24 * u + 13 * v,
            1.04,
            -114,
            "grip",
            0,
            -1,
            0.14,
        ),
        (1090 + 34 * u, 337 - 3 * v, 987 + 14 * u + 11 * v, 589, 1.22, 211, "drop", 2, -1),
        (664, 663, 799, 1118, 51, 1.0, -1, 1.2),
        (1251, 681, 1377, 1081, 9, 1.0, 1),
        twist=14 + 23 * u,
        wind=93 - 33 * v,
        seat=-0.29,
        rag=0.88,
        lift=0.21,
    )
    gojo = gojo_pose(
        (263 + 123 * w, 473 - 74 * w + 27 * v, 1.593 + 0.16 * u, 0.63, 194 + 18 * v, 878 - 23 * w, -18),
        (384 + 86 * w + 7 * v, 381 - 81 * w + 27 * v, 12 - 16 * w - 11 * v, 0.88 - 0.05 * w, 1.01),
        (102 + 45 * w, 524 - 6 * u, 93 + 58 * w, 723 - 14 * u, 1.14, 171, "fist", 0),
        (498 + 107 * w, 453 - 29 * w, 526 + 176 * w, 412 - 66 * w, 1.22, 61, "fist", 2, 1),
        twist=23 - 34 * w,
        wind=-74 + 55 * v,
        back=True,
        rag=0.81,
        seat=0.32,
        tail=False,
    )
    gojo = bindhand(
        gojo,
        1,
        (cx - 115 + 115 * w, cy + 46 - 46 * w),
        59 - 8 * u,
        m=71,
        elbow=(554 + 58 * w, 482 - 75 * w + 3 * v),
    )
    return gojo, sukuna, gojo.hand(1, 0, -73)


def anvilflash(s):
    t = s.F
    u = sm(2220, 2226)
    v = sm(2228, 2245)
    k = pulse(2225, 0.76)
    s.edge = 0.81 + 0.47 * pulse(2229, 0.45)
    s.tone = 0.27
    s.vign = 0.37
    s.bloom = 0.29
    x, y, z, a = track(
        2220,
        (161, -25, 1.11, -5),
        2221,
        (83, 31, 0.97, -1),
        2222,
        (-11, 34, 1.06, 3),
        2223,
        (53, 32, 0.956, 1),
        2224,
        (36, 41, 1.13, 4.7),
        2225,
        (5, 24, 1.07, -3.1),
        2227,
        (-81, 44, 0.99, -7.73),
        2233,
        (-79, 48, 1.0, -8.5),
        2242,
        (-81, 53, 1.031, -8.91),
        2248,
        (-63, 75, 1.051, -9.1),
    )
    s.lens(x, y, z, a, 1.32, 12.0)
    s.blur(57 * k, 44 * k, 0.16 * k, 4 * k, 764, 353)
    with plane(s, 0):
        fill(grad(258, 4, 71, 681, "110912", "0e0a10", "010104"))
        draw(
            "M-292 -118L1427 -279 1547 -133 -247 118Z",
            grad(14, -44, 56, 172, "12151a", "303937", "10131a"),
            K,
            3.0,
        )
        seg(-212, 123, 1481, -112, "796328", 4.0, 0.58)
        texturize(s, 0.23, 63)
    with plane(s, 1):
        dust(s, 243, 816, 1.36, 0.72, 0.41, "ae6176", 2.51, -17)
        glow(843, 136, 719, "c50d33", 0.17)
    b, q, pt = kneelhit(t)
    hard = t < 2224
    with plane(s, 2):
        import impactpaper

        pt = off(pt, 101.0, -37.7)
        impactpaper.collide(s, pt, v, hard)
        if not hard:
            fill(grad(600, 411, 1360, 311, ("39031c", 0), ("79001a", 0.04), ("b80129", 0.19)), 0.93)
            glow(*pt, 337, "cc0050", 0.21, 244)
        # Save the point of contact through the dolly and rake the contour over it.
        x0, y0 = pt
        for n in range(12):
            vv = polar(135 + n * 7, n * 135)
            slash(
                off(pt, *times(vv, 0.17)),
                add(pt, vv),
                sin(n * 16) * 9,
                2.7 + (n % 5) * 1.3,
                "050109",
                0.77,
            )
        if hard:
            neg = int(t) % 2
            glintplate(s, pt, 0.275 + 0.116 * neg, 324 + int(t), False, 2221.5 < t < 2223)
            with tr(x0, y0, 1, (-32 if t < 2221 else 16 if t < 2222 else -23 if t < 2223 else 19)):
                draw("M23 17L-323 13 -518 49 -1073 31 -492 -17 -329 -31 -164 -3 -29 -12Z", "ffffff")
                for j in range(10):
                    a = 137 * j + 51.0
                    blade((0, 0), polar(751, a), 1.19 + j * 0.52, WH, 0.86)
        else:
            glow(x0, y0, 566, "da012a", 0.24)
            focuspt(s, x0, y0, 301, "ff103a", 0.43 + 0.25 * pulse(2228, 0.42), 0.83, 644)
            if t < 2228:
                glow(x0 - 57, y0, 376, "ff4767", 0.48 * sm(2228, 2224))
            aa = track(
                2224,
                181,
                2226,
                172,
                2227,
                181,
                2228,
                124,
                2229,
                147,
                2230,
                188,
                2231,
                188,
                2232,
                192,
                2233,
                183,
                2234,
                189,
                2235,
                143,
                2239,
                132,
                2242,
                144,
                2247,
                127,
            )
            pop = track(
                2224,
                0.77,
                2226,
                0.92,
                2227,
                0.28,
                2228,
                0.53,
                2229,
                1.0,
                2230,
                0.41,
                2234,
                0.52,
                2235,
                0.97,
                2243,
                0.91,
            )
            with cel(1.0, max(0.0, k * 14.6)):
                redcut(
                    s,
                    pt,
                    118 + (int(t - 2220) // 2) * 27,
                    aa,
                    0.78 + 0.22 * pop,
                    sm(2238, 2242),
                    1.08,
                    -0.33,
                )
            if t > 2230:
                focuspt(s, *off(pt, -246, 156), 172, "fa0632", sm(2231, 2239) * 0.69, 0.83, 89)
    if hard:
        s.negative = (0, 152 if not neg else 153, 15, neg)
        s.edge = 0
        s.light = []
        s.vign = 0.0
        s.tone = 0.04
        s.grain = 0.24
        cx, cy = s.cam.matrix(2).mapXY(*pt)
        s.blur(-10 + 34 * neg, 4, 0.114 + 0.072 * neg, -0.85, cx - 42, cy + 29)
        s.mark(cx, cy, 252, "f30104", 0.83, 0.77, 411)
        if not neg:
            s.mark(cx - 176, cy + 94, 347, "f9000c", 0.45, 0.41, 0)
        if not neg:
            s.mark(268, 327, 591, "ea020b", 0.31, 0.64, 0)
    else:
        with plane(s, 3):
            dust(s, 116, 42, 0.84, 1.46, 0.56, "f25651", 1.37, -47)
            emberfan(s, *pt, 1.57, 0.43, 491, 11, 1, 72, 26, range0=433)
            if t > 2237:
                iceflare(s, 498, 391, 175, sm(2238, 2242) * 0.49, "ef1635", 531)
        if t > 2226 and t < 2231:
            s.glitch = 0.22
        if t >= 2240:
            shift = sm(2240, 2244)
            s.white = 0.224 * shift
            with plane(s, 3):
                glow(*pt, 514, "ff5665", 0.49 * shift, 327)
                glow(x0 - 43, y0 + 14, 314, "fff6e8", 0.61 * shift, 98)


# 镜头 122 · 黑闪·命中。60 fps 第 4440 至 4485 帧。专用原画见 impactpaper.py。
def blackflash(s):
    anvilflash(s)


# 镜头 120 · 黑场切点。60 fps 第 4424 至 4427 帧。
def blackout(s):
    with plane(s, 0):
        fill("000000")
