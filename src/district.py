"""环境与气氛 ｜ 俯拍屋顶、水箱、机组与落石。"""

import numpy as np
import paint as p
import random
from PIL import Image as I, ImageDraw as Dr
from functools import lru_cache
from math import cos
from metropolis import citycolors, citykeys, face4, perspective
from paint import add, blade, cl, dist, draw, grad, ip, line, off, polar, seg, sm, tr
from pencil import join, sl, slash, teeth
from scenery import dye, fit
from studio import minus, times

citycolors.update(
    {
        "purpleraid": ("060119", "0c0729", "20134c", "633b9f", "d07ed9", "f6d6fe"),
        "purplesun": ("0c0529", "2c1757", "573378", "ab79c3", "edbefc", "fffcff"),
        "purpleink": ("01000a", "050118", "100331", "1a0b5c", "7134b8", "bfb5ff"),
        "asphalt": ("040611", "111421", "343840", "51585e", "898a83", "dbd9cf"),
        "earth": ("0c0709", "211716", "49362d", "65574d", "968675", "f4d9ac"),
        "orange": ("100509", "290c09", "542617", "975334", "f18742", "ffd886"),
        "iron": ("080a11", "1d2124", "4b4945", "615d54", "b9b08f", "fffdda"),
        "violetsky": ("050218", "130926", "443951", "6d6575", "af9fac", "d8cfd8"),
    }
)


@lru_cache(32)
def tiledroof(key, s):
    w, h = 448, 352
    rng = random.Random(s)
    pic = I.new("L", (w, h), 131)
    g = Dr.Draw(pic)

    def rect(x, y, x1, y1, c):
        if x1 >= x and y1 >= y:
            g.rectangle((x, y, x1, y1), c)

    def pen(x, y, x1, y1, c, v=1):
        g.line((x, y, x1, y1), c, width=v)

    nx = rng.randint(10, 18)
    ny = rng.randint(8, 14)
    dw = w / nx
    dh = h / ny
    for iy in range(ny):
        for j in range(nx):
            x = round(dw * j)
            y = round(dh * iy)
            x1 = round(x + dw)
            y1 = round(y + dh)
            c = rng.randint(123, 178) + round(27 * cos(j * 9 + iy * 5))
            rect(x, y, x1, y1, c)
            pen(x, y, x1, y, 34, 2)
            pen(x, y, x, y1, 74, 2)
            pen(x + 2, y + 2, x1 - 1, y + 2, 201, 1)
            if rng.random() < 0.14:
                rect(x + 1, y + 4, x1 - 4, y1 - 2, c - 32)
    for i in range(230):
        x = rng.randint(0, w)
        y = rng.randint(0, h)
        pen(x, y, x + rng.randint(-34, 20), y + rng.randint(-6, 20), rng.randint(43, 253))
    for i in range(2):
        x = rng.randrange(23, 201)
        y = rng.randrange(92, 257)
        for dy in [0, 11, 20]:
            for d, c, b in [(2, 37, 7), (0, 185, 4), (-1, 245, 1)]:
                g.line([(13, y + d + dy), (x + d, y + d + dy), (x + d, 15)], fill=c, width=b)
    for a, c in [(2, 11), (5, 238), (8, 154), (11, 43), (14, 69)]:
        g.rectangle((a, a, w - a - 1, h - a - 1), None, c, width=3)
    r = np.random.default_rng(s + 101)
    pic = I.fromarray(fit(np.asarray(pic, dtype="f") + r.normal(0, 9, (h, w))))
    return dye(pic, citykeys(key)).convert("RGBA")


def airbox(top, vec, style="day", shadow=0.31):
    ink, sill, mid, pane, h, r = citykeys(style)
    base = [add(x, vec) for x in top]
    draw([*top[:2], base[1], base[0]], mid, ink, 1.23)
    draw([top[3], top[0], base[0], base[3]], pane, ink, 1.08)
    draw([top[1], top[2], base[2], base[1]], sill, ink, 1.67)
    draw([top[2], top[3], base[3], base[2]], grad(*top[3], *base[2], pane, mid, sill), ink, 1.27)
    seg(*top[3], *base[3], h, 1.63)
    draw(top, grad(*top[0], *top[2], r, h, pane), ink, 1.41)
    if dist(*top[:2]) > 19:
        for j in range(4):
            a = ip(top[2], base[2], 0.16 + 0.23 * j)
            b = ip(top[3], base[3], 0.16 + 0.23 * j)
            seg(*ip(a, b, 0.17), *ip(a, b, 0.69), ink, 1.36)
        seg(*top[0], *top[3], r, 1.67)


def highrise(
    x,
    y,
    w,
    h,
    tilt=-0.33,
    ratio=0.61,
    long=0.31,
    sx=0.16,
    slope=-0.19,
    key="glass",
    glare=None,
    seed=17,
    smaller=0,
    details=True,
):
    # Roof diagonal slopes down back-left; wall fall line points toward the spectator.
    if w < 3 or h < 3:
        return
    dx = h * tilt
    if p.C.quickReject((min(x, x + dx) - w * 1.33, y - w * 0.84, abs(dx) + w * 2.66, h + 2.55 * w)):
        return
    ink0, sill, mid, pane, hi, gl = citykeys(key)
    glare = glare or key
    r = random.Random(seed)
    a = (x - w * 0.5, y - w * slope * 0.5)
    b = (x + w * 0.5, y + w * slope * 0.5)
    du = (w * sx, w * long)
    d = add(a, du)
    c = add(b, du)
    top = [a, b, c, d]
    center = ip(a, c, 0.5)
    bot = [
        add((x + dx + w * sx * 0.5, y + h + w * long * 0.5), times(minus(q, center), ratio))
        for q in top
    ]
    idx = seed % 7
    grid = 6 if w < 128 else 13
    rows = 13 if w < 134 else 22
    k = 0 if smaller else 1
    sh = 1 if sx >= 0 else -1
    if sx >= 0:
        face4(
            [a, d, bot[3], bot[0]], glare, seed + 7, max(5, grid - 3), rows, (idx + 2) % 7, 0.06, k, 1.4
        )
    else:
        face4(
            [c, b, bot[1], bot[2]], glare, seed + 7, max(5, grid - 3), rows, (idx + 2) % 7, 0.11, k, 1.4
        )
    face4([d, c, bot[2], bot[3]], key, seed % 8 + 14, grid, rows, idx, 0.16, k, 1.7)
    # High-contrast highlights under overhangs and trusses
    if seed % 3 == 1:
        for i in range(rows):
            f = i / rows
            x0 = ip(d, bot[3], f)
            x1 = ip(c, bot[2], f)
            line([x0, x1], ink0, cl(h / rows * 0.32, 0.81, 11))
            line([x0, x1], pane, cl(h / rows * 0.086, 0.61, 3.1))
    if seed % 9 == 1:
        for j in range(5):
            u = ip(d, bot[3], 0.2 * j)
            v = ip(c, bot[2], 0.2 * j)
            e = ip(c, bot[2], 0.2 * (j + 1))
            f = ip(d, bot[3], 0.2 * (j + 1))
            seg(*u, *e, ink0, 2.61)
            seg(*v, *f, ink0, 2.16)
    if w > 54:
        perspective(tiledroof(glare, seed % 6), top)
    else:
        draw(top, grad(*a, *c, hi, pane, mid), ink0, 1.2)
    line(top + [a], ink0, 1.71)
    seg(*a, *d, gl, 1.78)
    seg(*d, *c, hi, 2.03)
    seg(*d, *bot[3], hi, 1.91)
    seg(*c, *bot[2], ink0, 1.68)
    if not details or w < 61:
        return

    def point0(u, v):
        return ip(ip(a, b, u), ip(d, c, u), v)

    for j in range(1 + int(seed % 3 != 0)):
        u0 = r.uniform(0.09, 0.21) + j * 0.42
        v0 = r.uniform(0.21, 0.43)
        u1 = u0 + r.uniform(0.12, 0.29)
        v1 = v0 + r.uniform(0.21, 0.41)
        lift = w * (r.uniform(0.066, 0.173) if not j else 0.052)
        vec = (lift * tilt, lift)
        lid = [minus(point0(u, v), vec) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
        airbox(lid, vec, key)
        if j == 0 and not seed % 2:
            q = ip(lid[0], lid[2], 0.35)
            m = off(q, -tilt * 0.32 * w, -0.32 * w)
            seg(*q, *m, ink0, cl(w * 0.009, 1.16, 3.3))
            seg(*q, *ip(q, m, 0.48), gl, 0.87)
            for h0 in (0.21, 0.37, 0.51, 0.63):
                x0, y0 = ip(q, m, h0)
                seg(x0 - 4.1, y0, x0 + 4.1, y0 + slope * 8, ink0, 1.3)
    if not seed % 3:
        for i in range(11):
            x0 = ip(a, d, i / 11)
            seg(*x0, *off(x0, -tilt * 9, -9), ink0, 1.17)
        seg(*off(a, -tilt * 9, -9), *off(d, -tilt * 9, -9), ink0, 1.11)


def pebble(x, y, r, a=0, key="asphalt", seed=0, sy=1, rebar=0):
    if r < 0.6 or p.C.quickReject((x - 3 * r, y - 3 * r, 6 * r, 6 * r)):
        return
    ink, sill, mid, b, h, li = citykeys(key)
    rd = random.Random(seed)
    with tr(x, y, r / 20, a, r * sy / 20):
        w = cl(27 / r, 1.16, 3.1)
        if rebar:
            for i in range(rebar):
                u = 8 - 7 * i
                v = rd.uniform(-89, -27)
                q = join((u, -8), (u - 1, -22), (u + rd.uniform(-9, 19), v))
                line(q, ink, w * 1.41)
        root = [
            (-18, rd.uniform(-18, 0)),
            (-7, -19),
            (rd.uniform(1, 16), rd.uniform(-18, -13)),
            (21, -6),
            (17, 14),
            (4, rd.uniform(15, 23)),
            (-16, 13),
        ]
        draw(root, grad(-6, -19, 14, 19, b, sill, ink, ink), ink, w)
        draw(
            [root[0], root[1], root[2], root[3], (9, 1), (-9, -1)],
            grad(-14, 1, 11, -7, li, h, b),
            ink,
            0.68 * w,
        )
        draw([root[0], (-9, -1), (4, 20), root[-1]], mid, ink, 0.74 * w)
        if r > 14:
            sl(
                "M-9 -10L-5 -6 2 -11 7 -8 M12 3L13 9 11 14 M-11 0L-8 8 -10 7 -6 14 M0 2L5 7 6 17",
                ink,
                0.93,
            )
            teeth((-12, -3), (-7, -13), 9, -41, 5, 0.66, ink)
            slash((-12, -13), (7, -15), -4, 1.13, li)


def hail(
    s, pt, n=37, age=None, z=1, seed=441, cs="asphalt", g=228, vel=1, fan=(0, 360), rmax=31, streak=0
):
    # Same rock shape for every sample. No flicker from view culling.
    rng = random.Random(seed)
    t = (s.age if age == None else age) * vel
    for j in range(n):
        phase = rng.uniform(-0.34, 0.17)
        phi = rng.uniform(*fan)
        speed = rng.uniform(387, 1371) * z
        r = rng.paretovariate(1.19)
        size = min(r * 0.107, rng.uniform(0.36, 1.4)) * rmax * z
        drift = rng.uniform(-2.9, 2.9)
        spin = rng.uniform(-392, 402)
        a0 = rng.uniform(-180, 180)
        sy = rng.uniform(0.36, 1.72)
        age0 = t - phase
        d = speed * max(0.0, age0)
        x, y = add(pt, polar(d, phi))
        y += g * age0**2
        mag = sm(0, 0.11, age0) * cl(0.63 + 0.37 * drift * age0, 0.09, 1.6)
        if (
            mag < 0.06
            or size * mag < 0.52
            or x < -61 - size
            or y < -61 - size
            or x > 1341 + size
            or y > 781 + size
        ):
            continue
        if streak:
            blade(
                (x, y), off((x, y), *polar(-speed * 0.073, phi)), size * 0.53, citykeys(cs)[1], streak
            )
        pebble(
            x,
            y,
            size * mag,
            a0 + spin * age0,
            cs,
            j * 511 + seed,
            sy,
            1 if j % 11 == 5 and size > 19 else 0,
        )
