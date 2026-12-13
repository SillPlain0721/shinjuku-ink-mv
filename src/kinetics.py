"""画笔与空间 ｜ 速度线、粒子、辉光及咒力轮廓。"""

import numpy as np
import paint as p
import random
from PIL import Image as I
from arms import A
from celluloid import dust, player
from energy import strata
from figure import gojo_rig
from lens import cel, gauss, plane
from math import cos, pi, sin
from noir import WH
from paint import (
    Canvas,
    add,
    angle,
    blade,
    cl,
    dist,
    draw,
    fill,
    flare,
    glow,
    grad,
    ip,
    line,
    mat,
    mix,
    off,
    oval,
    polar,
    rad,
    rgb,
    seg,
    tint,
    tr,
)
from pencil import slash
from performers import focuspt, gradebook
from scenery import savebrush
from stride import L
from studio import bez, left, minus, times, unit
from weather import halo, mount

ULTRAVIOLET = "a937ff"
SCARLET = "fc1732"
gradebook.update(
    {
        "mauve": ("020007", "0b0614", "23162d", "54344d", "8e617b", "c098d0"),
        "lilac": ("000009", "080714", "241b33", "54476a", "84759f", "ebd9ff"),
        "ray": ("010007", "050613", "161236", "3b3b6f", "876ae1", "ffefff"),
        "violetash": ("000006", "05040e", "151222", "3d364d", "705e82", "c6bedc"),
        "tan": ("070909", "13151a", "373836", "746e62", "b7b3a2", "f7efd6"),
        "paperink": ("000104", "06080a", "44474c", "9e9fa2", "c8c8c8", "f7f8fd"),
    }
)


def streakfield(
    s,
    x,
    y,
    n=111,
    v=1,
    seed=290,
    ratio=0.74,
    c="58beff",
    k=0.7,
    stretch=1,
    low=37,
    high=816,
    cone=0,
    angle0=0,
):
    # Anisotropic travelling radial lines. Recycled behind the matte, with a trail
    # that folds toward the vanishing point. Exits accelerate in depth.
    rd = random.Random(seed)
    for j in range(n):
        d = rd.random()
        a = angle0 + (180 * (j % 2) + rd.gauss(0, cone) if cone else rd.uniform(0, 360))
        w = rd.uniform(0.91, 1.73)
        f = (s.t * v * rd.uniform(0.58, 1.44) + d) % 1.0
        r = low + (high - low) * f**1.94
        length = (r - low + 0.1) * rd.uniform(0.13, 0.86) * stretch
        x1, y1 = polar(r, a)
        x1 += x
        y1 = y1 * ratio + y
        x0, y0 = polar(r - length, a)
        x0 += x
        y0 = y0 * ratio + y
        if min(x1, x0) > 1333 or max(x1, x0) < -51 or min(y1, y0) > 765 or max(y1, y0) < -50:
            continue
        h = max(0.44, rd.uniform(0.55, 3.1) * (r / 552) ** 0.71)
        v0 = cl((0.21 + sin(f * pi) * 0.88) * rd.uniform(0.19, 1) * k)
        if j % 6 == 0:
            blade((x0, y0), (x1, y1), h * 4, c, v0 * 0.31, 0)
        blade((x0, y0), (x1, y1), h, c, v0, 0.13)
        if j % 7 == 2:
            slash(ip((x0, y0), (x1, y1), 0.21), (x1, y1), 0, h * 0.67, "fffcff", v0)


def tunnel(s, x=641, y=374, hue="207bff", c0="03020c", c1="100719", seed=983, vol=0.61, k=1, tilt0=0):
    fill(c0)
    with tr(x, y, 1, tilt0, 0.64):
        oval(0, 0, 1420, 1420, rad(0, 0, 1420, c1, c1, ("05051a", 0.43), (c0, 0)))
        rd = random.Random(seed)
        with cel(vol, 9):
            for j in range(64):
                aa = rd.uniform(-180, 180) + 29 * sin(j * 9 + s.t * 1.44)
                a = rd.gauss(0, 19) + (180 if j % 3 == 1 else 0) + 13 * sin(s.t * 4 + j)
                phi = mix(a, aa, 0.2 if j % 3 else 0.91)
                r = 400 + 519 * rd.random()
                g = (j * 0.617 + s.t * 0.41) % 1.0
                q = polar(56 + 21 * rd.random(), phi)
                ep = polar(r, phi + 0.67)
                base = rd.uniform(2.0, 16.0)
                col0 = WH if j % 6 == 0 else hue
                amp = cl(0.81 * abs(cos(j * 6.91 + s.t * 4.18)))
                poly = [q, polar(0.56 * r, phi - 3), polar(r * 1.13, phi), polar(0.68 * r, phi + 4.5)]
                draw(poly, grad(*q, *ep, (c1, 0), (hue, 0.24), (col0, 0.51), (c0, 0)), o=amp)
                blade(q, ep, base, hue, amp * 0.72)
                if j % 6 == 0:
                    blade(ip(q, ep, 0.41), ep, base * 0.33, WH, amp)
        streakfield(s, 0, 0, 137, 1.91, seed + 57, 0.81, hue, 0.76 * vol, 1.43, 41, 1031)
    halo(s, x, y, 441, hue, 0.14 * k, 0.49, 0.11 * k)
    dust(s, 167, seed + 11, 0.73, 2.02, 0.62 * vol, "916eff", 1.72)


def glitter(s, pt, r=72, hue="b147ff", k=1, ax=0, streak=520, sun=0, slow=0.25):
    if k < 0.005 or r < 1:
        return
    x, y = pt
    z = 87.1 * s.t * slow
    c = tint(hue, WH, 0.57)
    with tr(x, y, r / 89, ax):
        glow(0, 0, 172, hue, 0.61 * k)
        glow(0, 0, 88, hue, 0.73 * k)
        for j in range(8):
            phi = 45 * j + ax * 0.1
            w = (5.41 if j % 2 else 12.3) * (1 + 0.16 * sin(0.21 * z + j))
            length = (177 if j % 2 == 0 else 81) * (0.81 + 0.21 * sin(0.3 * z + j * 2))
            blade(polar(28, phi + 180), polar(length, phi), w, hue, 0.96 * k)
            blade(polar(26, phi + 180), polar(length * 0.77, phi), w * 0.32, c, 0.89 * k)
            if j % 2 == 0:
                blade(polar(14, phi + 180), polar(length * 0.96, phi), 1.13, WH, 0.93 * k)
        poly = [
            polar((13 + 5 * sin(0.42 * z + i * 1.7)) * (1 if j % 2 else 2.73), 22.5 * j)
            for j, i in enumerate(range(16))
        ]
        draw(poly, WH, o=0.89 * k)
        glow(0, 0, 27, WH, 0.91 * k)
        if sun:
            with tr(0, 0, 1, z * 1.33):
                for j in range(11):
                    phi = 31 * j + 0.49 * sin(11 * j)
                    q = polar(24, phi)
                    ln = polar((168 + 71 * cos(j * 3.67)) * sun, phi)
                    blade(q, ln, 1.6 + abs(sin(j * 9.41)) * 1.7, WH, k * 0.68, 0)
            oval(0, 0, 6.3, 6.3, WH)
        flare(0, 0, 164, hue, k * 0.71, 2.61)
    focuspt(s, x, y, r * 2.26, hue, 1.1 * k, 0.72, streak)
    focuspt(s, x, y, r * 0.59, c, k * 0.69, 0.95, streak * 0.48)


def strand(s, points, r, hue, seed=33, k=1, shape0=0.35, core="030511", animate=1, wiggle=1):
    # Calligraphic mesh around a bent limb. Tangent lengths decay rapidly at tip.
    if k < 0.01:
        return
    n = len(points)
    t = s.t
    rd = random.Random(seed)
    path0 = []
    left0 = []
    right0 = []
    for j in range(n - 1):
        u = points[max(0, j - 1)]
        a = points[j]
        b = points[j + 1]
        e = points[min(n - 1, j + 2)]
        p1 = add(a, times(minus(b, u), 0.18))
        p2 = add(b, times(minus(a, e), 0.18))
        for i in range(6):
            phase = (j + (i / 6)) / (n - 1)
            ph = phase * pi
            a0 = bez(a, p1, p2, b, i / 6)
            dx, dy = left(unit(a, b))
            tau = t * 21.8 * animate + seed + 17 * phase
            d = (
                0.36
                * r
                * (
                    0.73 * sin(tau - 11 * phase)
                    + 0.34 * sin(tau * 1.74 + 13 * phase)
                    + 0.17 * cos(tau * 1.34 - 34.3 * phase)
                    + rd.uniform(-0.16, 0.16)
                )
                * sin(ph)
            )
            path0.append(off(a0, dx * d * wiggle, dy * d * wiggle))
    path0.append(points[-1])
    for i, a0 in enumerate(path0):
        f = i / (len(path0) - 1)
        phi = f * 39.7 + t * 17.36 * animate + seed * 5.6
        m = sin(f * pi) ** 0.64
        r0 = r * m * (0.85 + 0.24 * cos(phi) + 0.16 * sin(phi * 1.39) + rd.uniform(-0.11, 0.13))
        nrm = left(unit(path0[max(0, i - 1)], path0[min(len(path0) - 1, i + 1)]))
        left0.append(add(a0, times(nrm, r0)))
        right0.append(add(a0, times(nrm, -r0 * (1 + 0.21 * cos(phi)))))
    body = left0 + right0[::-1]
    line(body, hue, max(0.96, r * 0.76), 0.19 * k)
    draw(body, (hue, shape0), hue, max(1.24, r * 0.22), k)
    for j, path1 in enumerate([left0, right0]):
        line(path1, core, max(0.91, r * 0.071), k * 0.87)
        for i in range(0, len(path1) - 3, 3):
            if (i + 5 * j + seed) % 5 == 1:
                continue
            seg(*path1[i], *path1[i + 1], WH, r * 0.049 + 1.09, k * 0.71)
            if i % 6 == 3 and r > 13:
                slash(path1[i], path1[i + 3], r * 0.23, r * 0.13, core, 0.72 * k)
    if r > 5:
        middle = path0[len(path0) // 2]
        focuspt(s, *middle, r * 2.3, hue, k * 0.26, 1.21)


def corona(s, x, y, sz, col0, seed=678, k=1, rear=False, ang=0, dir=1):
    # Reverse the direction of winding from one fist to the other.
    t = s.t
    size = sz
    v = 12 * sin(t * 14 + seed)
    with tr(x, y, sz / 174 * dir, ang, sz / 174):
        if not rear:
            glow(0, 0, 173, col0, 0.56 * k, 124)
            glow(0, 0, 71, col0, 0.49 * k, 63)
        for j in range(5 if rear else 3):
            dt0 = p.F * 0.42 + seed + j * 1.73
            ax = sin(dt0)
            pos = (19 * cos(3 * j), 34 * ax)
            endx = (-105 + 43 * cos(t * 6.74 + 4 * j) + 21 * v) if j == 1 else (-90 + 61 * ax + v * 3)
            if j == 0:
                a = [
                    (-87, -121),
                    (14, -103),
                    (68 + 4 * ax, -64),
                    (46, -20 + v),
                    (91, 32),
                    (41, 58),
                    (-41, 76 + v),
                    (-12, 98),
                    (-91, 55),
                    (-68, 22),
                    (-91, 6),
                    (-141, -21),
                    (-153, -74),
                ]
            elif j == 1:
                a = [
                    (49, 40),
                    (-67, 71),
                    (-101, 7),
                    (-81, -47),
                    (-107, -112),
                    (-61 + v * 2, -174),
                    (-83, -253 + v),
                    (-155 + v, -291),
                    (-59 + 3 * v, -367),
                    (endx, -478),
                ]
            elif j == 2:
                a = [
                    (41, 54),
                    (113, 12),
                    (95, -34),
                    (187, -84),
                    (152, -169),
                    (224, -193),
                    (216 + v, -254),
                    (269, -266 + v),
                ]
            else:
                a = [(11, 21), (-55, 71), (92, 95 + v), (71, 178), (endx, 227 + v)]
            if rear:
                a = [off(u, -26 * j + 51, 39 + 24 * ax) for u in a]
            strand(
                s,
                a,
                (12.1 if j != 1 else 19.5) * (1.53 if not rear else 1.52),
                col0,
                seed + 17 * j,
                k * (0.53 if rear else 0.98),
                0.28,
                "080117",
                1,
                1.7,
            )
        if not rear:
            strata(s, (0, 0), 124, col0, 0.51 * k, seed)
            focuspt(s, 0, 0, 131, col0, 0.617 * k, 0.78, 269)


def glintplate(s, pt, rd=1, init=101, reverse=False, star=True, hue=0):
    # Hand-drawn jagged silhouette, scratched nibs, double contour and inky shoulders.
    x, y = pt
    ink0 = "000002"
    paper = "fffeff"
    if reverse:
        ink0, paper = paper, ink0
    rng = random.Random(init)
    with tr(x, y, rd):
        if star:
            for n in range(13):
                phi = rng.randrange(360)
                length = rng.uniform(193, 1141)
                w = rng.uniform(5, 89)
                draw(
                    [
                        polar(1, phi),
                        polar(w, phi - 88),
                        polar(0.23 * length, phi + 8),
                        polar(length, phi),
                        polar(w, phi + 77),
                    ],
                    paper,
                    o=0.96,
                )
            oval(0, 0, 46, 46, paper)
        for n in range(219):
            phi = rng.uniform(-180, 180)
            dist0 = rng.uniform(56, 653)
            high = dist0 + rng.uniform(17, 334)
            r = rng.paretovariate(1.7) * 1.41
            blade(
                polar(dist0, phi),
                polar(high, phi),
                r,
                ink0 if n % 6 == 1 else paper,
                0.86,
                rng.uniform(-4, 4),
            )
            if n % 8 == 0:
                oval(*polar(dist0, phi), r * 2.9, r * 1.3, paper)


def prismatic(
    s,
    pt=(640, 360),
    inverse=False,
    strength=1,
    seed=31,
    star=True,
    sep=101,
    key=0,
    handdraw=True,
    forced=True,
):
    if not (s.reverse or forced):
        return
    s.light = []
    s.grain = 0.41
    s.tone = 0.08
    s.edge = 0
    s.vign = 0.11
    s.bloom = 0
    s.soft = 0
    if handdraw:
        with plane(s, 3, 1.31):
            # Bright on the underlying exposure, then invert as a single plate.
            glintplate(s, pt, strength, seed + int(s.late), False, star)
    s.blur(0, 0, 0.124 * strength, 0, *pt)
    s.negative = (key, sep, 7.4, inverse)


def mystic(s, x, y, z, a, v, side=1, wind=73, step=0, pose0=0, fall=0):
    # Open tunic and closed right arm coiling across the ribs.
    t = s.F
    r = cl(step)
    sh = ip((-187, 81), (-111, 148), r)
    oe = ip((122, 148), (122, 61), r)
    pos = ip((-104, 172), (4, 39), r)
    w = ip((-87, 217), (-8, 83), r)
    if pose0:
        sh, oe, pos, w = pose0
    arms = (
        A(*sh, *pos, 1.04 + 0.12 * r, 0, "snap", 3, -1, 0.08 + 0.59 * r, shot=-22 + 44 * r),
        A(*oe, *w, 0.86, -4, "guard", 2, 1, 0.38, shot=-104 + 76 * r),
    )
    leg = (L(-43, 427, 31, 641, 18, 1.07, 1, 1.14), L(181, 317, 94, 473, 41, 0.94, 1, 0.9))
    q = gojo_rig(
        x,
        y,
        z,
        a,
        side,
        v * 0.64,
        (-41 + 61 * r, 245, 14 * r),
        (23 * v, -89 + 15 * r, -6 - 16 * r),
        arms,
        leg,
        tilt=-4 + 24 * r,
        tail=False,
        wind=wind,
        coat=1,
        seat=-0.16,
        view=v,
    )
    return q


def hybrid(s, actor, **kw):
    # Hue changes only inside the reserved greys. The pearly ink rim never clips the
    # black contour even at the peak of the flash.
    return player(
        s,
        actor,
        **{
            "key": "lilac",
            "rim": "f7e5ff",
            "edge": 4.0,
            "side": 1,
            "shade": 0.2,
            "shine": 0.92,
            "gaze": 0.64,
            "op": 0.72,
            "pitch": 0.25,
            "fury": 0.94,
            "smile": 0.13,
            "power": 0.46,
            **kw,
        },
    )


def coronaedge(s, q, i, hue="20caff", weight=0.8, expansion=1.0, seed=54):
    # Turbulent front near the actual ink edge of the hand. Perturbations are
    # local to the knuckles and cannot move the underlying hand drawing.
    if weight < 0.005:
        return
    x, y = q.hand(i, 0, -51)
    r = max(17.0, q.arms[i].scale * q.s * (1 if q.is_gojo else 0.84) * 136)
    if p.C.quickReject((x - r, y - r, r * 2, r * 2)):
        return
    size = 384
    z = size / (2 * r)
    with savebrush():
        p.C = Canvas(I.new("RGBA", (size, size)), mat(size / 2, size / 2, z) @ mat(-x, -y))
        p.SCALE = z
        q.showarm(i, 3)
        mask = p.C.im.getchannel(3)
        if not mask.getbbox():
            return
        buff = mask.filter(gauss(9.83 * expansion))
    yy, xx = np.mgrid[:size, :size].astype("f")
    t = s.F * 0.428 + seed
    salt = 0.52 + 0.76 * np.sin(xx * 0.0271 + yy * 0.0177 + t * 0.746) ** 2
    dx = (
        6.2 * np.sin(yy * 0.054 + t)
        + 3.71 * np.sin(yy * 0.077 + xx * 0.054 + t * 1.7)
        + 2.4 * np.cos(yy * 0.18 - xx * 0.021 + t * 2.37)
    ) * salt
    dy = (
        6.8 * np.cos(xx * 0.058 - t * 0.67)
        + 4.7 * np.sin(xx * 0.09 + yy * 0.042 - t)
        + 1.22 * np.sin(yy * 0.24 - t * 1.81)
    ) * salt
    a = np.asarray(buff, "f")[
        (yy + dy).astype("i").clip(0, size - 1), (xx + dx).astype("i").clip(0, size - 1)
    ]
    # A very thin line of black ink and luminous edge. Pigment is in the wash.
    steam = np.clip((a - 2) / 9, 0, 1)
    dark = np.clip(1.33 - abs(a - 22) / 14.0, 0, 1)
    glint = np.clip(1.0 - abs(a - 11) / 10.0, 0, 1)
    core = np.clip(a / 184.0, 0, 1)
    key = np.asarray(rgb(hue), "f")
    cb = key * 0.17 + np.asarray((1.2, 2.0, 4.0))
    cold = key[0] < key[2]
    black = np.asarray((0.0, 7.0, 13.0) if cold else (50.0, 1.0, 3.0))
    sheet = 0.48 + 0.18 * np.cos(xx * 0.037 + yy * 0.022 + t)
    tinting = 0.12 + sheet**2 * 0.66
    op = np.clip(
        steam * (tinting * core + (0.87 + 0.105 * np.sin(xx * 0.034 + t)) * (1 - core)) + dark * 0.31,
        0,
        1,
    )
    col = np.empty((size, size, 4), np.uint8)
    level = key[None, None, :] + glint[:, :, None] * (255 - key[None, None, :]) * 0.68
    col[:, :, :3] = np.clip(level * (1.0 - dark[:, :, None]) + dark[:, :, None] * black, 0, 255).astype(
        "u1"
    )
    col[:, :, 3] = np.clip(op * weight * 255, 0, 255).astype("u1")
    edge = I.fromarray((np.clip((1.0 - core) * steam, 0, 1) * 255).astype("u1")).filter(gauss(8.7))
    bloom = I.new("RGBA", (size, size), rgb(hue))
    bloom.putalpha(edge.point(lambda v: round(v * weight * 0.83)))
    bloom.alpha_composite(I.fromarray(col))
    mount(bloom, x - r, y - r, 1 / z)
    focuspt(s, x, y, 0.637 * r, hue, weight * 0.29, 0.91)


def glovecrest(s, q, i, hue="23caff", weight=0.9, sign=1, length=1, seed=453):
    cx, cy = q.hand(i, 0, -64)
    ex, ey = q.limb(i)
    coronaedge(s, q, i, hue, weight, 1.08, seed)
    if not length:
        return
    d = dist((cx, cy), (ex, ey))
    if d < 10:
        return
    with tr(cx, cy, d / 260, angle((ex, ey), (cx, cy)), d / 260 * sign):
        w = sin(s.F * 0.86 + seed)
        k = cos(s.F * 0.75 + seed)
        chain = [
            (-323 * length, -22),
            (-266 * length, -24 + 21 * k),
            (-239 * length, -56 + 18 * k),
            (-185 * length, -29 + w * 14),
            (-122 * length, -66 + 18 * w),
            (-105 * length, -11),
            (-73 * length, -3),
            (-33, -23 + 8 * k),
            (8, -33),
        ]
        strand(s, chain, 16, hue, seed, weight, 0.57, "001327", 1.1, 1.26)
        for j in range(7):
            x0 = -263 + 29 * j
            y0 = -38 + 22 * sin(0.81 * s.F + j)
            slash((x0, y0), (x0 + 23, y0 - 6), -6.0, 2.14, hue, weight * 0.66)
