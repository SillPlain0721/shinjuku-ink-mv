"""环境与气氛 ｜ 断墙、断面、钢筋、灰尘、碎砖与火星。"""

import paint as p
import random
from district import pebble
from energy import boltpaths
from math import cos, sin
from metropolis import citykeys
from paint import (
    add,
    angle,
    blade,
    cl,
    clip,
    dist,
    draw,
    glow,
    grad,
    ip,
    line,
    off,
    oval,
    polar,
    seg,
    tint,
    tr,
)
from pencil import slash, teeth
from performers import focuspt
from studio import left, minus, times, unit

rust = ("260f1a", "532025", "863937", "b36542", "d89d6b", "fff0c2")
sunburn = ("34141b", "814227", "ae6633", "d28541", "f8c770", "ffffcd")
ochre = ("481e21", "915230", "b06f3f", "e09d51", "ffe08c", "fffbe5")
brick = ("241323", "57262c", "8c3e32", "b15d43", "c59265", "ffe0a0")
boneash = ("231421", "51212a", "985541", "c48660", "dfaf77", "fff3c4")
copper = ("06071a", "180c21", "5c252c", "943733", "da7540", "ffdc8d")
sunface = ("040311", "1c1020", "441426", "a13228", "e98143", "fff0a4")


def shatterface(points, seed, depth=4.7, count=11, d=0.28):
    rd = random.Random(seed)
    full = []
    for j, a in enumerate(points):
        b = points[(j + 1) % len(points)]
        N = max(2, round(dist(a, b) * count / 211))
        full.append(a)
        u = unit(a, b)
        v = times(left(u), depth)
        for i in range(N):
            g = (i + rd.uniform(0.14, 0.86)) / N
            p0 = ip(a, b, g)
            h = rd.uniform(-0.36, 0.31)
            if i % 4 == j % 4 and j % 2:
                full.extend(
                    (
                        add(p0, times(v, h)),
                        add(add(p0, times(v, rd.uniform(0.31, 1.73))), times(u, depth * 0.8)),
                    )
                )
            else:
                full.append(add(p0, times(v, h)))
    return full


def majorfracture(p0, p1, w=1.67, ink="421525", lite="d37f4c", seed=41, splinters=3, k=1.0):
    path0 = boltpaths(p0, p1, seed, 0.104, 4)
    rd = random.Random(seed)
    line([off(m, 2, 2.21) for m in path0], lite, w * 0.91, 0.66 * k)
    line(path0, ink, w, k)
    for j in range(splinters):
        i = rd.randint(1, len(path0) - 3)
        a = path0[i]
        d = polar(rd.uniform(14, 51), angle(p0, p1) + rd.choice((-1, 1)) * rd.uniform(37, 76))
        r = add(a, d)
        b = ip(path0[i], path0[i + 2], 0.41)
        c = off(a, w * rd.uniform(1.6, 3.11), w * 0.91)
        draw([a, b, c], ink, o=0.89 * k)
        if j % 2:
            line(boltpaths(a, r, 91 + seed, 0.08, 2), ink, w * 0.71, 0.87 * k)
            slash(c, add(c, times(d, 0.69)), 1, w * 0.49, ink, 0.88 * k)


def hatchface(pts, scale, seed, ink="150b16", high="f3ae6b", amount=0.64):
    rd = random.Random(seed + 7)
    for i, a in enumerate(pts):
        b = pts[(i + 1) % len(pts)]
        d = dist(a, b)
        n = round(d / rd.uniform(4, 8))
        if n < 2:
            continue
        aa = angle(a, b)
        phi = rd.uniform(24, 153) + aa
        L = rd.uniform(9, 38) * scale
        if i % 3:
            teeth(a, b, L, phi, n, rd.uniform(0.96, 2.46) * scale, ink, amount, seed * i + 31)
            if i % 4 == 1:
                teeth(a, b, L * 0.71, phi - 62, n + 2, 0.81 * scale, ink, amount * 0.87, seed * i + 61)
        if i % 2 == 0:
            slash(a, ip(a, b, 0.7), -1.1, rd.uniform(2.4, 4.31) * scale, ink, amount)
            slash(off(a, 3, 4), off(b, 3, 7), 0.73, 1.7 * scale, ink, amount)
        if i == 2:
            slash(a, b, -1.1, 2.87 * scale, high, amount)


def plates(x, y, span, rise, a=0, seed=17, key=boneash, dr=-1, bright=1.0, splinters=1):
    # Broad slabs. The uneven top is drawn first as a planar fracture, then side
    # shadows project down to meet the same broken edge.
    if (
        span < 4
        or rise < 4
        or p.C.quickReject(
            (x - span - rise, y - rise - span * 0.79, span * 2 + rise * 2, rise * 2 + span * 1.58)
        )
    ):
        return
    rd = random.Random(seed)
    c0, c1, c2, c3, c4, c5 = citykeys(key)
    with tr(x, y, dr, a, 1.0):
        w = span * 0.5
        h = rise
        rough = min(7, span * 0.034)
        e0 = (-w, -0.11 * h)
        e1 = (-rd.uniform(0.36, 0.87) * w, -rd.uniform(0.37, 0.62) * h)
        e2 = (w * rd.uniform(0.47, 0.97), -h * rd.uniform(0.45, 0.61))
        e3 = (w, -h * rd.uniform(0.15, 0.37))
        e4 = (w * rd.uniform(0.44, 0.97), h * 0.014)
        e5 = (-w * rd.uniform(0.16, 0.81), h * 0.097)
        f0 = off(e0, rd.uniform(-0.1, 0.21) * w, h * 0.54)
        f3 = off(e3, -rd.uniform(-0.13, 0.26) * w, h * 0.61)
        f4 = off(e4, rd.uniform(-0.26, 0.14) * w, h * rd.uniform(0.41, 0.67))
        f5 = off(e5, rd.uniform(-0.17, 0.21) * w, h * 0.54)
        main = [e5, e4, f4, f5]
        lhs = [e0, e5, f5, f0]
        rhs = [e4, e3, f3, f4]
        stroke = cl(span / 71.0, 0.79, 4.78)
        for i, pts in enumerate((lhs, rhs, main)):
            pat = shatterface(pts, seed + i, rough, 9)
            side = draw(
                pat,
                grad(
                    -w * 0.3,
                    -h * 0.11,
                    w * 0.21,
                    h * 0.58,
                    *[(c4, c3, c1, c0), (c2, c1, c1, c0), (c3, c2, c1, c0)][i],
                ),
                c0,
                stroke * 0.82,
            )
            if span < 52:
                continue
            M = ip(pts[0], pts[2], 0.49)
            with clip(side):
                hatchface(pts, cl(span / 232.0, 0.52, 1.14), seed + 73 * i, c0, c4, 0.8)
                if i == 2:
                    for j in range(2 + seed % 3):
                        f = rd.uniform(0.03, 0.97)
                        a0 = ip(pts[0], pts[1], f)
                        e = off(a0, rd.uniform(-23, 25), rd.uniform(0.21, 1.17) * h)
                        line1 = boltpaths(a0, e, seed + j * 37, 0.11, 3)
                        draw(
                            [a0, off(a0, rd.uniform(7, 19), 0.41)] + line1[::-1],
                            c0,
                            o=rd.uniform(0.19, 0.63),
                        )
                        line([off(v, -1, 0) for v in line1], c4, stroke * 0.49, 0.61)
                        line(line1, c0, stroke * 0.61)
                for j in range(11):
                    q = ip(
                        ip(pts[0], pts[2], rd.random()), ip(pts[1], pts[3], rd.random()), rd.random()
                    )
                    slash(
                        q,
                        off(q, rd.uniform(2.0, 19), rd.uniform(-4.0, 6)),
                        0.16,
                        rd.uniform(0.48, 2.31),
                        c0,
                        0.59,
                    )
            seg(*pts[1], *pts[2], c0, stroke * 1.07)
        top = [e0, e1, e2, e3, e4, e5]
        pt = shatterface(top, seed + 418, rough, 8)
        fill0 = grad(
            -w * 0.51,
            -h * 0.6,
            w * 0.61,
            0.14 * h,
            tint(c4, "ffffff", 0.81 * bright),
            tint(c5, "ffffff", 0.61 * bright),
            tint(c4, c5, bright * 0.43),
        )
        face0 = draw(pt, fill0, c0, stroke)
        with clip(face0):
            if span >= 72:
                for j in range(11 + int(span / 16)):
                    xx = rd.uniform(-w, w)
                    yy = rd.uniform(-h * 0.61, 0.17 * h)
                    L = rd.uniform(0.012, 0.23) * w
                    if j % 8 == 1:
                        draw(
                            [
                                (xx, yy),
                                (xx + L * 0.49, yy - 4),
                                (xx + L, yy - 2),
                                (xx + L * 1.13, yy + 4),
                            ],
                            c4,
                            c1,
                            0.69,
                        )
                    elif j % 3:
                        slash(
                            (xx, yy),
                            (xx + L, yy + rd.uniform(-2, 4)),
                            0.76,
                            rd.uniform(0.71, 3.6),
                            c1,
                            rd.uniform(0.56, 0.97),
                        )
                if splinters:
                    for j in range(splinters):
                        a0 = rd.choice(top)
                        f0 = ip(a0, (0, -h * 0.17), rd.uniform(0.19, 0.59))
                        line1 = boltpaths(a0, f0, seed + 71 * j, 0.173, 3)
                        line(line1, c1, stroke * 0.79)
                        draw([a0, line1[1], line1[3], off(a0, 1, -7)], c0)
                for i in range(3, 6):
                    a0, b = top[i], top[(i + 1) % 6]
                    teeth(
                        a0,
                        b,
                        rd.uniform(3.1, 11.0),
                        angle(a0, b) + 26,
                        int(dist(a0, b) * 0.24) + 1,
                        1.46,
                        c0,
                        0.68,
                        seed + i,
                    )
        slash(e1, e2, 0.93, stroke * 0.79, "fffedf", 0.94)
        if span > 47:
            seg(*e4, *e5, c1, stroke * 0.97)
            for q in [e0, e1, e2, e3, e4, e5]:
                for i in range(2):
                    b = off(q, rd.uniform(-9, 14), rd.uniform(-9, 11))
                    slash(q, b, 0.61, stroke * 0.49, c0, 0.88)


def steelbar(path0, width=8, tone=rust, heat=1.0):
    c0, c1, c2, c3, c4, c5 = tone
    line([off(q, 1, width * 0.21) for q in path0], c0, width + 2.7, 0.91)
    line(path0, c0, width + 2.1)
    line(path0, c3, width)
    line([off(q, 0, -width * 0.16) for q in path0], c4, width * 0.46)
    line([off(q, -width * 0.22, -width * 0.29) for q in path0], c5, width * 0.27, heat)
    for i, q in enumerate(path0[:-1]):
        a = path0[i + 1]
        n = int(dist(q, a) / max(5, width * 0.96))
        xx = times(left(unit(q, a)), width * 0.41)
        for j in range(n):
            p0 = ip(q, a, (0.1 + j) / n)
            p1 = ip(q, a, (0.4 + j) / n)
            seg(*minus(p0, xx), *add(p1, xx), c1, width * 0.17, 0.91)


def brickdust(s, x, y, w, h, n, scale, key, seed=16, shadow=1.0):
    rd = random.Random(seed)
    for j in range(n):
        x0 = x + w * rd.random()
        y0 = y + h * rd.random()
        u = min(0.83, rd.paretovariate(1.37) * 0.089)
        r0 = scale * u
        if r0 < 0.73:
            continue
        if shadow:
            draw(
                [
                    (x0 - r0, y0),
                    (x0 + 2.85 * r0, y0 + r0 * 0.86),
                    (x0 + 2.1 * r0, y0 + 1.17 * r0),
                    (x0, y0 + 0.84 * r0),
                ],
                citykeys(key)[0],
                o=0.54 * shadow,
            )
        pebble(x0, y0, r0, rd.uniform(-41, 61), key, seed * j, 0.61 + rd.uniform(-0.24, 0.57))


def sunveil(s, x, y, w, k=0.73, front=1):
    # Light breaking through the gap in the broken shell.
    with tr(x, y, 1.0, 0):
        glow(0, 0, w * 1.21, "ff8536", k * 0.66, w * 0.89)
        glow(0, 0, w * 0.91, "ffdb6d", k * 0.81, w * 0.79)
        glow(0, 0, w * 0.67, "ffffd5", k * 0.91, w * 0.61)
        glow(-0.1 * w, 0, w * 0.39, "ffffff", k * 0.96, w * 0.54)
        if front:
            focuspt(s, 0, 0, w * 0.96, "ff9e3e", k * 0.81, 1.1)
            focuspt(s, 0, 0, w * 0.62, "ffe594", k * 0.87, 1.0, 911)
            focuspt(s, 0, -0.1 * w, w * 0.52, "fffdea", k * 0.81, 1.43)
            rd = random.Random(564)
            with tr(0, 0, 1.0, 14 + 2 * sin(s.t * 0.5)):
                for j in range(46):
                    y0 = rd.uniform(-1.11, 1.41) * w
                    x0 = rd.uniform(0.44, 1.91) * w
                    blade(
                        (x0, y0),
                        (0, 0),
                        rd.uniform(0.03, 0.27) * w,
                        rd.choice(("ffe7a9", "fffbd2", "ffab61", "faf3b4")),
                        rd.uniform(0.016, 0.054) * k,
                    )


def arcprism(s, x, y, k=1, a=-11):
    # Out-of-focus prismatic reflections on the matte box
    with tr(x, y, 1, a):
        for j, c in enumerate(["fe281e", "ff9617", "f7e964", "66f4bc", "55c2fe", "ad3aff"]):
            y0 = j * 3.11
            glow(0, y0, 71, c, 0.13 * k, 17)
            slash((-27, y0 - 8), (27, y0 - 17), 16, 6.7, c, 0.41 * k)
        glow(19, -66, 37, "fff3bf", 0.21 * k, 196)
        glow(-17, -156, 49, "ffebe6", 0.17 * k, 333)
        glow(23, -196, 77, "db9c7a", 0.23 * k, 244)
        glow(33, -184, 13, "ffe9cf", 0.14 * k, 96)
        focuspt(s, 21, -106, 81, "ffa969", 0.19 * k, 2.49)


def firemotes(s, n=256, k=1, seed=156, side=1):
    rd = random.Random(seed)
    for j in range(n):
        z = rd.uniform(0.21, 1.43)
        a = -92 + side * 44 + rd.uniform(-24, 24)
        dx, dy = polar(rd.uniform(21, 121) * z, a)
        u = s.t - 100
        X = (rd.uniform(0, 1671) + dx * u + 7 * sin(3 * u + j * 7)) % 1581 - 151
        Y = (rd.uniform(-100, 1010) + dy * u + 11 * cos(u * 2.1 + j)) % 986 - 111
        if X <= -14 or X >= 1314 or Y <= -23 or Y >= 767:
            continue
        w = rd.uniform(0.37, 1.41) * z
        e = k * (0.47 + 0.41 * cos(j * 0.7 + u * 3)) * rd.uniform(0.19, 1)
        if e < 0.011:
            continue
        c = rd.choice(["ffeec4", "ffb265", "ffcf80", "faebc4", "ffc069"])
        oval(X, Y, w, 0.94 * w, c, o=e)
        if w > 1:
            blade((X, Y), off((X, Y), -dx * 0.067, -dy * 0.067), w * 0.89, c, e)
            glow(X, Y, w * 7.11, c, e * 0.43, w * 5.67)
            if e > 0.49:
                focuspt(s, X, Y, 16 * w, "ff9221", e * 0.41, 1.34)
