"""环境与气氛 ｜ 楼群透视、屋面、立面及天际线。"""

import numpy as np
import paint as p
import random
from PIL import Image as I, ImageDraw as Dr
from functools import lru_cache
from math import ceil
from paint import Matrix, intersection, line, mat, rgb, safe, seg, tr
from scenery import BI, alpha, dye, fit, mixc, shape, tt
from studio import cross, minus
from weather import mount, noise2

citycolors = {
    # ink, ribs, panes, lit pane, reflection, brightest
    "day": ("030711", "0e1821", "465157", "687277", "adb0ab", "d3d7c9"),
    "roof": ("010607", "0a1416", "213235", "515e5c", "a0a59a", "e1e1cf"),
    "street": ("0c0c13", "2a2a31", "4e575c", "808886", "c1bebb", "eae9db"),
    "dawn": ("0f0811", "2b1a20", "503331", "865244", "d39868", "ffe99e"),
    "dusk": ("01030a", "040d19", "102235", "2e4351", "86a4ab", "e8efdc"),
    "glass": ("020611", "0e1829", "1c3243", "43596b", "7a95a4", "c4dfeb"),
    "dark": ("000104", "040913", "0d171f", "1b2d3a", "2c4d60", "4c797f"),
    "deep": ("010204", "080b12", "11151e", "1e2128", "464044", "586d75"),
    "grey": ("000308", "14171c", "41464b", "6d7273", "939796", "d1d3d0"),
    "ink": ("000002", "050505", "111010", "252427", "4d4d4b", "c1bcad"),
    "night": ("000002", "000710", "091421", "193644", "458192", "a2d3df"),
    "carmine": ("020104", "090205", "1d070b", "360e14", "6d0c15", "c83231"),
    "phantom": ("000001", "020104", "0a040c", "3f0719", "9a1034", "ffe1df"),
    "amethyst": ("030513", "0e0c29", "2e2761", "4a5fae", "bc78f0", "edc6fa"),
    "clay": ("100c0f", "30252a", "594d43", "978266", "d0b283", "f7deab"),
    "iron": ("020509", "0d1318", "282b31", "3a4147", "656677", "918f94"),
    "warm": ("100c11", "28252a", "585459", "999391", "ccc4b4", "fff3cf"),
    "fog": ("4c4f55", "6c7076", "828880", "b5b4a9", "dddbcc", "fffdf0"),
    "bright": ("43404a", "746e70", "97938f", "bab9b0", "e2dbcb", "fffbea"),
}


def citykeys(v):
    return citycolors[v] if isinstance(v, str) else v


def makepersp(quad):
    # Unit page to a quadrilateral, clockwise. In screen space the far corners may
    # be outside the visible field, hence no rounding and no singular vanishing points.
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = quad
    a = x1 - x2
    b = x3 - x2
    c = x0 - x1 + x2 - x3
    d = y1 - y2
    e = y3 - y2
    f = y0 - y1 + y2 - y3
    den = safe(a * e - b * d)
    g = (c * e - b * f) / den
    h = (a * f - c * d) / den
    return Matrix(
        x1 * (1 + g) - x0, x3 * (1 + h) - x0, x0, y1 * (1 + g) - y0, y3 * (1 + h) - y0, y0, g, h, 1
    )


def invmat(m):
    a, b, c, d, e, f, g, h, i = m.m
    q = safe(a * e - b * d)
    return (
        (e * i - f * h) / q,
        (c * h - b * i) / q,
        (b * f - c * e) / q,
        (f * g - d * i) / q,
        (a * i - c * g) / q,
        (c * d - f * a) / q,
        (d * h - e * g) / q,
        (b * g - a * h) / q,
    )


def perspective(img, corners, alpha0=1, filter0=BI):
    if alpha0 <= 0.001:
        return
    buf = p.C.im
    pts = p.C.m.points(corners, *p.C.org)
    if len(pts) < 4:
        return
    clip0 = intersection(pts, *buf.size, 1)
    if not clip0:
        return
    x, y, r, b = clip0
    if abs(cross(minus(pts[1], pts[0]), minus(pts[3], pts[0]))) < 1.0:
        return
    m = mat(-x, -y) @ makepersp(pts[:4]) @ mat(s=1 / img.width, sy=1 / img.height)
    if img.mode != "RGBA":
        img = img.convert("RGBA")
    frag = img.transform((r - x, b - y), I.Transform.PERSPECTIVE, invmat(m), filter0)
    buf.alpha_composite(alpha(frag, alpha0), (x, y))


@lru_cache(47)
def elevation(seed, style, cols=14, rows=32, fac=0, scale=24, shadow=0):
    # A hand-built kit of glass, fluted concrete, ribbons, vents and fine curtain walls.
    rd = random.Random(seed * 122 + 7)
    nx = max(2, cols)
    ny = max(3, rows)
    mode = fac % 8
    gw = scale
    rh = round(scale * [1.18, 0.77, 1.0, 0.64, 1.36, 0.91, 1.47, 1.0][mode])
    w = nx * gw
    h = ny * rh
    pic = I.new("L", (w, h), 9)
    g = Dr.Draw(pic)
    shade = rd.randint(35, 125)

    def rect(x, y, a, b, col):
        if a >= x and b >= y:
            g.rectangle((x, y, a, b), max(0, min(255, int(col))))

    def bar(x, y, a, b, col, thick=1):
        g.line((x, y, a, b), max(0, min(255, int(col))), width=max(1, round(thick)))

    stripe = rd.choice([0, 0, 4, 5, 7])
    dr = rd.choice([-1, 1])
    for j in range(ny):
        y = j * rh
        y1 = y + rh - 1
        br = rd.randint(-12, 16)
        cornice = (stripe > 0 and j % stripe == 0) or j == 0
        base = shade * 0.57 + 26 * max(0, 1 - j * 1.6 / ny) + br
        hh = round(rh * [0.82, 0.64, 0.76, 0.55, 0.85, 0.46, 0.65, 0.83][mode])
        rise = 1 + (mode in (3, 5)) + (2 if cornice else 0)
        hi = min(rh - 1, hh + rise)
        rect(0, y, w, y1, base + rd.uniform(-21, 24))
        if mode in (0, 1, 3, 5) or cornice:
            rect(0, y + hi, w, y1, base + (51 if mode in (3, 5) else -33))
            bar(0, y + hi, w, y + hi, 5)
            bar(0, y + hi + 1, w, y + hi + 1, base + 83)
        bar(0, y, w, y, 7, 1 + cornice)
        if cornice:
            bar(0, y + 3, w, y + 3, 165)
        lit = rd.random() < 0.061
        for i in range(nx):
            x = gw * i
            x1 = x + gw - 1
            fl = rd.random()
            k = shade + rd.randint(-26, 19) + br
            if lit and rd.random() < 0.64:
                k = rd.randint(153, 194)
            if fl < 0.04:
                k = rd.randint(149, 219)
            elif fl < 0.119:
                k *= 0.46
            left = 2 if mode in (1, 2, 3, 6) else 1
            rt = 3 if mode in (2, 3, 4) else 1
            rect(x + left, y + rise, x1 - rt, y + hi - 1, k)
            if rd.random() < 0.4:
                rect(x + 3, y + hi // 2 + rd.randint(-2, 3), x1 - rt, y + hi - 1, k * 0.6)
            if rd.random() < 0.22:
                rect(x + left + 2, y + rise + 1, x1 - rt - 1, y + hi * 0.53, k * 0.92 + 31)
            if rd.random() < 0.06:
                bar(x + 2, y + rise + 3, x1 - 2, y + rise + 3, rd.randint(124, 245), 2)
            if mode in (0, 2, 4):
                bar(x, y, x, y1, 11)
                bar(x + 1, y + rise, x + 1, y + hi - 1, base + 63)
            if mode in (2, 4, 6) and i % 2:
                bar(x1 - 1, y, x1 - 1, y1, 9, 3)
                bar(x1, y, x1, y1, base + 49)
            if mode == 6:
                rect(x, y, x + 4, y1, base + 63)
                bar(x + 5, y, x + 5, y1, 8)
            if mode == 7 and i % 3 == 0:
                rect(x, y, x + 8, y1, base + 35)
                bar(x + 7, y, x + 7, y1, 8)
            if mode in (2, 7) and rd.random() < 0.1:
                for jj in range(0, hi - rise, 3):
                    bar(x + 3, y + rise + jj, x1 - 2, y + rise + jj, k * 0.59)
    turn = rd.randint(2, 6)
    for i in range(0, nx, turn):
        x = i * gw
        bar(x, 0, x, h, 13, 1.9)
        if mode in (0, 2, 4, 6, 7):
            bar(x + 3, 0, x + 3, h, shade * 1.8, rd.randint(1, 3))
            bar(x + 6, 0, x + 6, h, 43)
    ar = np.asarray(pic).astype("f")
    a = noise2(w, h, 1234 + seed % 17, 6, 0.73, 0.6)
    b = noise2(w, h, 1170 + seed % 17, 16, 1.22, 0.69)
    x = np.linspace(-0.5, 0.5, w, dtype="f")[None, :]
    y = np.linspace(-0.5, 0.5, h, dtype="f")[:, None]
    # Long oblique sky reflections, dirt, and tiny moving structure on the glass.
    acc = np.clip((x + y * dr * 0.8 + 0.03 * a + 0.34) * 14, 0, 1) - np.clip(
        (x + y * dr * 0.8 + 0.009 * b + 0.17) * 19, 0, 1
    )
    v = (1.0 - 0.47 * shadow) * ((1.0 - 0.42 * y + 0.066 * a) * ar + 28 * acc + 5.8 * b + 7.71 * a - 11)
    return dye(I.fromarray(fit(v)), citykeys(style)).convert("RGBA")


def face4(q, cs="day", seed=1, nx=12, ny=27, form=0, shade=0, mode=1, outline=1):
    if p.C.quickReject(
        (
            *map(min, zip(*q)),
            max(x for x, y in q) - min(x for x, y in q),
            max(y for x, y in q) - min(y for x, y in q),
        )
    ):
        return
    pic = elevation(seed % 128, cs, nx, ny, form, 24 if mode == 1 else 12, shade)
    perspective(pic, q)
    if outline:
        key = citykeys(cs)
        line([*q, q[0]], key[0], outline)
        seg(*q[0], *q[1], key[4], outline * 0.52)
        seg(*q[1], *q[2], key[3], outline * 0.71)


def mast(d, x, y, w, colors, rnd, kind):
    ink, a, m, l, lit, hi = colors
    v = w * 0.63
    if kind in (1, 4):
        u = rnd.uniform(0.48, 1.1)
        tt(d, [(x, y), (x, y - v * 1.35 * u)], a, w * 0.064)
        tt(d, [(x, y), (x - 1, y - v * 2.7 * u)], m, w * 0.023)
        for j in range(5):
            y0 = y - v * (0.37 + j * 0.39) * u
            tt(d, [(x - w * 0.043, y0), (x + w * 0.037, y0)], ink, w * 0.036)
        d.ellipse((x - w * 0.019, y - v * 2.7 * u - 1, x + w * 0.019, y - v * 2.7 * u + 1), fill=lit)
    if kind == 4:
        shape(
            d,
            [
                (x - w * 0.51, y + 1),
                (x - w * 0.24, y - v * 0.21),
                (x + w * 0.22, y - v * 0.21),
                (x + w * 0.54, y + 2),
            ],
            m,
        )
        tt(d, [(x - w * 0.5, y), (x - w * 0.17, y - v * 0.19)], hi, 0.93)
    else:
        for j in range(rnd.randint(1, 4)):
            a0 = x + rnd.uniform(-0.41, 0.26) * w
            wt = w * rnd.uniform(0.09, 0.27)
            rh = rnd.uniform(0.031, 0.196) * w
            cc = rnd.choice([a, ink, m])
            shape(d, [(a0, y), (a0, y - rh), (a0 + wt, y - rh), (a0 + wt, y)], cc)
            tt(d, [(a0, y), (a0, y - rh), (a0 + wt, y - rh)], l, 0.88)
            if rnd.random() < 0.36:
                tt(d, [(a0 + wt * 0.5, y - rh), (a0 + wt * 0.5, y - rh * 2.3)], m, 0.91)


def offices(g, x, y, w, h, color, rd, shape0=0, mode=0):
    k0, k1, k2, k3, k4, k5 = color
    m = rd.random() * 0.61 + 0.22
    mid = x + w * m
    cap = max(2, w * 0.11)
    if shape0 == 3:
        shape(
            g,
            [
                (x + w * 0.19, y + 4),
                (x + w * 0.36, y - cap * 2),
                (x + w * 0.65, y - cap * 2),
                (x + w * 0.87, y + 5),
            ],
            k1,
        )
    mast(g, x + w * 0.5, y + 1, w, color, rd, shape0)
    story = rd.choice((0.68, 0.81, 1.0, 1.1)) * max(4.6, w / rd.uniform(6.5, 12.3))
    mode0 = rd.randrange(8)
    shade = rd.uniform(0.06, 0.5)
    for j, (a, b) in enumerate(((x, mid), (mid, x + w))):
        pale = mixc(k2, k3, shade if j else 0.07)
        glass = k1 if j else k2
        g.rectangle([a, y, b, y + h], fill=mixc(k1, k2, 0.19 if j else 0.91))
        if mode0 in (0, 3, 4):
            g.rectangle([a, y, b, y + h], fill=glass)
        nx = max(1, round((b - a) / story * 1.34))
        u = (b - a) / nx
        v = k3 if j else k4
        if mode0 % 3 == 0:
            for i in range(nx):
                tt(g, [(a + u * i, y), (a + u * i, y + h)], rd.choice([glass, k0, k1]), u * 0.48)
                if u > 2:
                    tt(g, [(a + u * i + 1, y), (a + u * i + 1, y + h)], pale, u * 0.18)
        for r in range(ceil(h / story)):
            top = y + story * r
            c0 = rd.choice([k0, k0, k1, k2])
            if mode0 % 3 != 0:
                th = story * 0.42 if mode0 in (2, 5, 7) else 1.0
                tt(g, [(a, top), (b, top)], c0, th)
                if r % 5 == 0 and mode0 in [2, 4, 5, 7]:
                    tt(g, [(a, top - 1), (b, top - 1)], pale, 1.1)
            if mode0 == 6:
                tt(
                    g,
                    [(a, top + story * 0.23), (b, top + story * 0.23)],
                    rd.choice([glass, k2]),
                    story * 0.55,
                )
            st = 1 if mode0 == 1 else rd.randrange(2, 6)
            for i in range(rd.randrange(st), nx, st):
                c0 = rd.random()
                if c0 < 0.39:
                    continue
                c = (
                    k4
                    if c0 > 0.92
                    else (k3 if c0 > 0.77 else rd.choice([v if mode0 == 6 else glass, k2, k1]))
                )
                x0 = a + u * i
                tt(
                    g,
                    [(x0, top + story * 0.61), (x0 + u * 0.67, top + story * 0.61)],
                    c,
                    story * (0.36 if mode0 in (0, 2, 4) else 0.22),
                )
        tt(g, [(b, y), (b, y + h)], k0, 1.42)
        tt(g, [(a, y), (a, y + h)], pale, 1.0)
        tt(g, [(a, y), (b, y)], k1, 1.5)
    if shape0 in (1, 4):
        for rr in range(4):
            y0 = y + story * (2 + rr * 4)
            tt(g, [(x + w * 0.05, y0), (mid, y0)], k3, 1.07)
        tt(g, [(mid - 2, y), (mid - 2, y + h)], k4, 1.0)


@lru_cache(14)
def profile(seed, style, distance=0, spire=True):
    # Horizon, transparent from the top. Ground at y=480. W=1960 x 580.
    scale = 1.55 if not distance else 1.04
    w, h = 1960, 580
    pic = I.new("RGBA", (round(w * scale), round(h * scale)))
    g = Dr.Draw(pic)
    rd = random.Random(57 + seed * 521 + distance)
    cs = tuple(rgb(k) for k in citykeys(style))
    if distance:
        cs = tuple(
            mixc(
                c, cs[4], 0.32 if style not in ("night", "ink", "dark", "carmine", "phantom") else 0.07
            )
            for c in cs
        )
    x = -30
    while x < 1960:
        wt = rd.uniform(33, 112) * (0.58 if distance else 1)
        ht = rd.uniform(84, 276) if distance else rd.uniform(75, 245)
        if x < 457 and x + wt >= 370 and spire:
            ht = 142
        if distance and rd.random() < 0.25:
            ht += rd.uniform(18, 72)
        y = 490 + 31 * distance - ht
        offices(
            g,
            x * scale,
            y * scale,
            wt * scale,
            scale * (587 - y),
            cs,
            rd,
            rd.choice([0, 0, 0, 0, 0, 1, 3]),
        )
        x += wt - rd.random() * 9
    if spire and not distance:
        offices(g, 394 * scale, 144 * scale, 52 * scale, 442 * scale, cs, rd, 4)
        offices(g, 587 * scale, 182 * scale, 71 * scale, 406 * scale, cs, rd)
        offices(g, 1378 * scale, 111 * scale, 51 * scale, 470 * scale, cs, rd, 1)
    for j in range(41):
        wt = rd.uniform(40, 148)
        ht = rd.uniform(92, 181)
        y = 590 - ht
        offices(g, rd.uniform(-80, 1960) * scale, y * scale, wt * scale, ht * scale, cs, rd, 0)
    return pic


def skyline(s, style="roof", x=0, y=735, k=1, seed=4, far=0, spire=True, sy=None, alpha0=1, a=0):
    sy = sy or k
    pic = profile(seed, style, far, spire)
    with tr(x, y, k, a, sy):
        mount(pic, -325, -480, 1960 / pic.width, 0, 580 / pic.height, opacity=alpha0)
