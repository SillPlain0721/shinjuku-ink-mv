"""第 3 幕 ｜ 掀起混凝土、投掷、碎墙压镜。"""

import numpy as np
import random
from PIL import Image as I
from blocking import gojo_pose, sukuna_pose, keyact, shreds
from celluloid import dust
from choreo import pose, put
from district import hail, highrise, pebble
from energy import boltpaths
from kinetics import glintplate, streakfield
from lens import cel, plane
from math import cos, pi, sin
from metropolis import skyline
from noir import WH
from paint import (
    add,
    angle,
    clip,
    draw,
    fill,
    glow,
    grad,
    ip,
    line,
    off,
    oval,
    pulse,
    rad,
    seg,
    sm,
    tint,
    tr,
)
from pavement import fractures
from pencil import slash
from studio import left, times, track, unit
from viaduct import deepair
from weather import cloud, iceflare, sky, texturize

slate = "101315"
plaster = "bfbeb1"


def ragcut(a, b, key=710, depth=17, steps=19, d=1):
    r = random.Random(key)
    u = unit(a, b)
    perp = times(left(u), d)
    pts = [a]
    for i in range(steps):
        p0 = ip(a, b, (i + r.uniform(0.14, 0.86)) / steps)
        h = r.uniform(-1.2, 0.3) if i % 5 else r.uniform(-0.1, 0.99)
        pts.append(add(p0, times(perp, h * depth)))
        if i % 5 == 1:
            pts.append(add(pts[-1], times(perp, depth * r.uniform(0.41, 1.1))))
    pts.append(b)
    return pts


def pier(s, phase, scale=1.0):
    # Vary the view by relocating each corner of the deck and the direction of the exposed edge.
    def corners0():
        a = track(
            0,
            (-366, 17, -7, -288, 354, -167, -32, 156, -41, 139),
            0.59,
            (-317, 86, -17, -238, 339, -209, 6, 136, 16, 119),
            1.0,
            (-283, 151, 16, -193, 291, -291, 62, 121, 91, 139),
            1.42,
            (-216, 192, -212, -291, 27, -377, 112, 103, 181, 87),
            f=phase,
        )
        return [a[i : i + 2] for i in range(0, 10, 2)]

    A, B, C, D, H = corners0()

    def grid(u, v):
        return ip(ip(A, D, u), ip(B, C, u), v)

    def side(u, v):
        return add(grid(u, 0), times(H, v))

    def flank(u, v):
        return add(grid(1, u), times(H, v))

    ink0 = "080d11"
    m = "5f6568"
    L = "eeeeea"
    # Rear web, long side wall
    edge0 = ragcut(side(0, 0.87), side(1, 1.11), 829, 17, 27)
    edge1 = ragcut(grid(0, 0), grid(1, 0), 991, 8, 25)
    edge2 = ragcut(B, C, 921, 9, 31)
    r = random.Random(713)
    draw(
        [D, C, flank(1, 0.81), side(1, 1.11)],
        grad(*D, *side(1, 1.0), "939795", "424443", ink0),
        ink0,
        3,
    )
    draw(
        edge0 + list(reversed(edge1)),
        grad(*A, *side(1, 0.71), "454c51", "8b918d", "585f5f", "171b1e"),
        ink0,
        3.1,
    )
    for i in range(7):
        seg(*flank(0.16 * i, 0), *flank(0.16 * i, 0.8), ink0, 1.32)
        seg(*flank(0.16 * i + 0.013, 0), *flank(0.16 * i + 0.013, 0.7), plaster, 1.26, 0.51)
    for i in range(3):
        line([flank(0, 0.05 + 0.31 * i), flank(1, 0.05 + 0.31 * i)], ink0, 1.24)
    for i in range(79):
        u = r.uniform(0.024, 0.979)
        w = 0.03 + u * 0.1
        a = side(u, 0)
        b = side(u, r.uniform(0.14, 0.78))
        line(boltpaths(a, b, i + 81, 0.081, 2), ink0, r.uniform(0.59, 2.3), 0.73)
        if i % 5 == 0:
            line(
                [a, side(u - 0.03, 0.29), side(u, 0.49), side(u + w * 0.3, 0.4), side(u + w, 0.41)],
                ink0,
                1.69,
            )
        if i % 12 == 0:
            a = side(u, 0.27)
            b = side(u + w, 0.4)
            draw([a, b, side(u + w, 0.51), side(u + 0.016, 0.53)], ink0, o=0.77)
    for u in (0.12, 0.229, 0.27, 0.33, 0.71):
        a = side(u, 0.04)
        b = side(u, -0.19)
        line([a, b, off(b, 7, -7)], ink0, 2.7)
    for j in (-1, 1):
        for k0 in range(4):
            line(
                boltpaths(
                    side(0.43, 0.53), side(0.5 + 0.39 * j, 0.36 + 0.067 * k0), 777 + 7 * k0, 0.09, 3
                ),
                ink0,
                1.7,
            )
    # Paving with orthogonal screentone
    quad = edge1 + [C] + edge2[::-1]
    draw(quad, grad(*A, *C, "c8cfd1", "eeefe7", "b2b8b6", m), ink0, 3.1)
    draw([grid(0.46, 0), grid(0.52, 0), grid(0.52, 1), grid(0.46, 1)], m)
    for u in (0.46, 0.51, 0.53, 0.93, 0.99):
        seg(*grid(u, 0), *grid(u, 1), ink0, 1.0)
    with clip(quad):
        for j in range(63):
            u = (j + 1) / 65
            line(
                [grid(0, u), grid(0.4, u + 0.023), grid(1.0, u)],
                ink0,
                1.1,
                0.39 if j % 3 == 0 else 0.13,
            )
        for j in range(324):
            u = r.random()
            v = r.random()
            a = grid(u, v)
            b = grid(u + r.uniform(-0.021, 0.06), v + 0.007)
            seg(*a, *b, r.choice(("1a2123", "ffffff")), r.uniform(0.5, 2.35), r.random() * 0.89)
        for j, (u, v) in enumerate(
            ((0.24, 0.27), (0.57, 0.74), (0.32, 0.77), (0.65, 0.83), (0.89, 0.2))
        ):
            x, y = grid(u, v)
            fractures(s, x, y, 56 if j == 1 else 24, j + 412, slate, L, 0.56, 0.84, 7, 9)
            if j == 1:
                for k0 in range(4):
                    ax, ay = grid(u + 0.11 * cos(k0 * 41), v + sin(k0) * 0.16)
                    pebble(ax, ay, 13 + k0 * 1.81, -39, "grey", k0 + 292, 1.35)
        for j in range(17):
            a = grid(r.random(), 0.924 + r.random() * 0.07)
            b = grid(r.random(), 1.0)
            line(boltpaths(a, b, 77 + j, 0.053, 4), slate, 1.52)
    rider(s, grid(0.277, 0.61), phase)
    for u in (0, 1.0):
        h = off(times(H, -0.31), -4.61, -19)
        aa = grid(u, 0.05)
        b = grid(u, 1.0)
        for j in range(38):
            v = 0.05 + j * 0.0255
            pt = grid(u, v)
            seg(*pt, *add(pt, h), ink0, 2.36)
            seg(*off(pt, 2, 0), *off(add(pt, h), 2, 0), L, 0.84)
        for k0 in (0, 0.84, 1):
            seg(*add(aa, times(h, k0)), *add(b, times(h, k0)), ink0, 3.2 if k0 == 1 else 1.2)
        seg(*off(add(aa, h), 0, -2), *off(add(b, h), 0, -2), L, 2.4)
    texturize(s, 0.43, 33)


def drawingpull(t):
    pre = gojo_pose(
        (946, 578, 1.09, -0.78, 1097, 827, 9),
        (817, 515, -27, -1.0, 1.08),
        (787, 682, 717, 677, 0.94, -19, "guard", 0),
        (997, 434, 1007, 305, 0.99, -21, "point", 2, 1, 0.92),
        wind=91,
        twist=17,
        seat=-0.83,
    )
    raised = gojo_pose(
        (961, 411, 1.11, -0.85, 1044, 673, -27),
        (879, 327, -20, -0.98, 1.02),
        (853, 542, 805, 497, 0.83, -34, "fist", 0),
        (1027, 302, 954, 187, 0.92, 24, "point", 0, 1, 0.93),
        wind=77,
        twist=19,
        seat=-0.82,
    )
    windup0 = gojo_pose(
        (1020, 445, 1.17, -0.6, 1104, 685, -12),
        (939, 378, -16, -0.91, 1.06),
        (891, 591, 829, 534, 0.97, -19, "fist", 0),
        (1156, 318, 1172, 215, 1.0, 21, "point", 2, 1, 0.67),
        wind=29,
        twist=-12,
        seat=-0.7,
    )
    cast = gojo_pose(
        (935, 433, 1.29, -0.18, 1007, 692, 6),
        (989, 349, -6, -0.55, 1.1),
        (583, 291, 376, 426, 1.29, -122, "whip", 2, -1, 0.76),
        (1111, 634, 925, 597, 1.09, -83, "fist", 2, -1, 0.66),
        wind=91,
        twist=11,
        seat=-0.46,
    )
    follow = gojo_pose(
        (956, 421, 1.28, -0.32, 1037, 693, -4),
        (966, 365, -12, -0.64, 1.17),
        (554, 257, 333, 399, 1.25, -136, "whip", 2, -1, 0.66),
        (1116, 679, 878, 591, 1.06, -62, "fist", 2, -1, 0.33),
        wind=83,
        twist=19,
        seat=-0.51,
    )
    q = pose(
        1264,
        pre,
        1269.56,
        raised,
        1273.8,
        raised,
        1276.25,
        windup0,
        1278,
        raised,
        1278.5,
        raised,
        1280,
        cast,
        1282,
        cast,
        1286,
        follow,
        1288,
        follow,
        f=t,
        drag=0.27,
        lead=0.01,
    )
    if t >= 1278.5 and t < 1280:
        # Bring the passing hand across the shoulder in an overhead arc.
        x, y = track(1278.5, (954, 206), 1279, (736, 61), 1279.5, (403, 134), 1280, (289, 456), f=t)
        ex, ey = track(1278.5, (1011, 308), 1279, (880, 211), 1279.5, (628, 231), 1280, (513, 351), f=t)
        if t >= 1279:
            q = gojo_pose(
                (979, 421, 1.24, -0.51, 1037, 693, -4),
                (991, 341, -17, -0.62, 1.09),
                (ex, ey, x, y, 1.35, angle((ex, ey), (x, y)) + 90, "whip", 2, -1, 0.85),
                (1113, 682, 923, 621, 1.12, -72, "fist", 2, -1, 0.66),
                wind=81,
                twist=13,
                seat=-0.46,
            )
    return q


def rip(kind, amp=1, cutoff=0):
    # Warp the drawn intermediary cel along the wipe. No source image enters this path.
    def bendpic(im, s):
        if amp < 0.002:
            return im
        src = np.asarray(im)
        h, w = src.shape[:2]
        rf = np.random.default_rng(round(s.F * 2))
        v = np.arange(h, dtype=np.float32) / s.scale
        a = (
            rf.standard_normal(h) * 3
            + 10 * np.sin(v * 0.089 + kind)
            + 19 * np.sin(v * 0.028 - kind * 0.5)
        )
        a += rf.standard_normal(h) * 7 * (np.cos(v * 0.24) > 0)
        if cutoff:
            xmask = np.arange(w) / s.scale
            mask = np.clip((xmask[None, :] - cutoff) * 0.023, 0, 1)
            if 1279.6 < s.F < 1284.8:
                mask *= np.clip((880 - xmask[None, :]) * 0.009, 0, 1)
                mask = mask * np.exp(-(((v[:, None] - 590 + xmask[None, :] * 0.468) / 128) ** 4))
            a = a[:, None] * mask
        else:
            a = a[:, None]
        x = np.round(np.arange(w)[None, :] - s.scale * a * amp).astype("i")
        return I.fromarray(src[np.arange(h)[:, None], x.clip(0, w - 1)])

    return bendpic


def arcthrow(s):
    t = s.F
    drop = sm(1264, 1269)
    curl = sm(1277.9, 1280)
    tail = sm(1280, 1284)
    shove = pulse(1279.4, 1.64)
    rush = sm(1266, 1262)
    s.lens(
        59 * rush + 12 * sin(0.51 * t),
        -12 * drop + 18 * tail,
        1.03 + 0.04 * tail,
        -7.2 * rush + 1.68 * shove,
        0.61,
    )
    s.tone = 0.29
    s.grain = 0.52
    s.vign = 0.22
    s.bloom = 0.24
    s.edge = 0.37 + shove * 0.63
    s.blur(104 * rush + 24 * shove, -21 * pulse(1267.5, 1.96), 0.021 * rush, shove * 3.9, 473, 381)
    with plane(s, 0):
        sky(s, deepair, -218, -131, 1.03, 0, 0.991, (563, 712, 501, 0.29), 0.33, 0.06, 331)
        glow(421, 686, 582, WH, 0.81, 129)
        skyline(s, "dusk", -291 + 441 * rush, 823, 1.38, 7, 1, True, 0.92, 0.83, -2.1)
    with plane(s, 1):
        skyline(s, "glass", -84 + 435 * rush - 61 * tail, 822, 1.04, 3, 0, True, 0.73, 0.93, -2.2)
        glow(502, 699, 613, "effeff", 0.59, 92)
        if 1264 < t < 1283.5:
            x, y, k, r, v = track(
                1264,
                (561, 1311, 0.71, 4, 0),
                1267,
                (571, 859, 0.99, -14, 0.02),
                1269,
                (504, 604, 1.0, -6, 0.13),
                1271,
                (462, 451, 0.94, -3, 0.29),
                1274,
                (455, 389, 0.995, -3, 0.57),
                1278,
                (412, 391, 1.04, -8, 0.78),
                1280,
                (389, 378, 1.071, -14, 0.96),
                1281.5,
                (257, 387, 1.19, -19, 1.11),
                1282.5,
                (-209, 409, 1.49, -14, 1.42),
                1283.5,
                (-1037, 512, 1.69, -1, 1.42),
            )
            with cel(1, sm(1269.5, 1266) * 3.3 + sm(1281, 1283) * 4.51):
                with tr(x, y, k, r):
                    pier(s, v)
            iceflare(s, x + 33, y + 177, 171, 0.89 * sm(1266, 1269) * sm(1276, 1271), WH, 214, -1, 0.37)
            hail(s, (x, y + 134), 64, 0.031 * (t - 1265), 0.36, 11, "grey", 451, 0.8, (-124, 31), 21)
        if t > 1276:
            for j in range(3):
                r = 109 + (t - 1277) * 39 + j * 32
                oval(
                    655 - (t - 1279) * 48,
                    428,
                    r * 0.42,
                    r * 1.24,
                    None,
                    "59b4fb",
                    4.81,
                    0.37 * sm(1276, 1280) * sm(1287, 1281),
                    blur=6.0,
                )
    with plane(s, 2):
        if t > 1263.65:
            q = drawingpull(t)
            z = sm(1266, 1264)
            q = put(q, y=q.y + 482 * z, x=q.x + 86 * z)
            with cel(
                1.0, 3.64 * max(pulse(1266.4, 2.81), pulse(1275.5, 1.77), pulse(1277.3, 1.0), shove)
            ):
                keyact(
                    s,
                    q,
                    key="backs",
                    rim="fffaef",
                    edge=3.6,
                    side=-1,
                    blue=0.0,
                    shade=0.09,
                    op=0.92,
                    gaze=-0.71,
                    smile=0.24 + 0.6 * curl,
                    fury=0.98,
                    pitch=0.11,
                    power=0.081 + curl * 0.21,
                )
        if t > 1279:
            iceflare(s, 842, 597, 189, 0.24 + 0.29 * curl, WH, 206, 1, 0.12)
            with cel(0.7 * sm(1283, 1279.5), 1.12):
                shreds(s, 131, 534, -36, 22, 0.67, 519, 381, "edfbff")
    with plane(s, 3):
        dust(s, 344, 73, 1.13, 1.89, 0.76, WH, 1.63, -49)
        glow(686, 603, 141, "d9f5ff", 0.27)
    if 1278.71 < t < 1284.7:
        s.shader = rip(
            64,
            track(1278.6, 0.04, 1279, 1.66, 1280, 0.81, 1281, 0.65, 1282, 0.71, 1284.7, 0),
            684 if t <= 1279.5 else 8,
        )


# 镜头 053 · 掀起混凝土。60 fps 第 2524 至 2563 帧。
def overturn(s):
    arcthrow(s)


# 镜头 054 · 投掷。60 fps 第 2564 至 2575 帧。
def pitch(s):
    arcthrow(s)


def sectionwall(s):
    # The guard posts, the long girder, and the concrete face share one vanishing point.
    r = random.Random(4457)
    a, b, c = slate, "5d6160", "ddddcf"
    L, R = (838, 121), (1544, 56)
    top = [(835, 103), (941, 128), (1054, 119), (1290, 88), (1438, 54), (1699, -65)]
    dd = [(-153, 924), (-101, 963), (-88, 1002), (-61, 1092), (-63, 1092), (-62, 1142)]

    def sideat(j, u):
        return add(top[j], times(dd[j], u))

    for j in range(5):
        aa, bb = top[j : j + 2]
        cc = sideat(j + 1, 1.0)
        gg = sideat(j, 1.0)
        key = ["8a8f8d", "646a68", "3c3b3e", "25282a", "111117"][j]
        q = ragcut(aa, bb, 119 + j, 7, 16)
        draw(
            q + [cc, gg],
            grad(*aa, *gg, tint(key, "fffdf5", 0.33), key, key, tint(key, "020305", 0.51)),
            a,
            3.47,
        )
        line(q, c, 3.4)
        with clip([aa, bb, cc, gg]):
            for i in range(227):
                u = r.random()
                n = r.uniform(0.09, 1.01)
                v = r.uniform(0, 1 - n)
                x = sideat(j, u)
                y = sideat(j + 1, u)
                slash(
                    ip(x, y, v),
                    ip(x, y, v + n),
                    r.uniform(-2, 2),
                    r.uniform(0.7, 2.7),
                    a if i % 4 else c,
                    r.uniform(0.08, 0.71) if j >= 2 else 0.12,
                )
            if j == 0 or j == 1:
                for i in range(9):
                    k = (i + 1) / 10.0
                    seg(*sideat(j, k), *sideat(j + 1, k), a, 1.2)
                    seg(*sideat(j, k + 0.004), *sideat(j + 1, k + 0.004), c, 0.92, 0.63)
            else:
                for i in range(5):
                    k = (i + 1) / 6.0
                    for u in (0.13, 0.72):
                        p0 = ip(sideat(j, k), sideat(j + 1, k), u)
                        oval(*p0, 6.71, 8.53, "202226", a, 2.18)
                        oval(*p0, 4.91, 5.73, key, c, 0.97)
            for i in range(13):
                pt = ip(aa, bb, r.random())
                end = ip(gg, cc, r.random())
                line(
                    boltpaths(pt, ip(pt, end, r.uniform(0.02, 0.17)), j * 719 + i, 0.115, 3),
                    a,
                    r.uniform(1.04, 3.34),
                )
        seg(*aa, *gg, c, 3.8 if not j else 1.72, 0.72)
        seg(*ip(aa, bb, 0.075), *ip(gg, cc, 0.075), a, 4.7)
        seg(*ip(aa, bb, 0.1), *ip(gg, cc, 0.1), c, 1.74)
    for i in range(75):
        p0 = sideat(0, i * 0.0125)
        p1 = off(p0, -42, -22)
        seg(*p0, *p1, a, 3.9)
        seg(*p0, *p1, c, 1.23)
    seg(*off(top[0], -41, -24), *off(sideat(0, 0.93), -42, -22), a, 8.74)
    seg(*off(top[0], -41, -24), *off(sideat(0, 0.93), -42, -22), c, 4.68)
    texturize(s, 0.43, 352)


def airbornepiece(s, t):
    # exposure matte for the cut. Transform the upper and lower halves independently.
    k = sm(1305.5, 1321.5)
    path0 = [
        (-330, -501),
        (2192, -501),
        (2087, 351),
        (1615, 399),
        (1288, 431),
        (1194, 439),
        (1017, 461),
        (932, 470),
        (864, 437),
        (767, 387),
        (746, 369),
        (-330, 369),
    ]
    slit = path0[3:-1]
    if t < 1302:
        sectionwall(s)
        return
    d = sm(1302, 1304)
    for side in (0, 1):
        with tr(
            -5 * k if side else 6 * k, -69 * k if side else 41 * k, 1.0, (1.16 if side else -0.37) * k
        ):
            draw([*slit[1:-1], *[off(a, 0, 14 if side else -13) for a in slit[1:-1][::-1]]], "07070a")
            with clip(path0, not side):
                sectionwall(s)
            line(slit[1:], "060810", 6.4, d)
            line([off(a, 0, -2.42 if side else 3.33) for a in slit], "ece9de", 2.4, 0.65 * d)
    if k > 0.02:
        hail(s, (842, 416), 118, k * 0.61, 0.58, 231, "grey", 316, 0.71, (-204, -41), 26, 0.076)
        if t > 1315.6:
            a = sm(1315.61, 1320.83)
            for j in range(5):
                cloud(
                    1398 - 311 * a + 151 * sin(5 * j),
                    413 + 29 * j,
                    112 + 114 * a,
                    0.67 * a,
                    "0c1116",
                    "49484a",
                    j,
                    17 * a,
                )


# 镜头 055 · 碎墙压镜。60 fps 第 2576 至 2643 帧。
def endwall(s):
    t = s.F
    u = s.u
    neg = 1299 <= t < 1307
    away = sm(1288, 1306)
    s.lens(19 - 64 * away, 7 - 9 * away, 1.028 + 0.02 * away, -0.83 + u, 0.4, 2.25)
    s.edge = 0.57
    s.vign = 0.18
    s.tone = 0.3
    s.bloom = 0.21
    s.grain = 0.54
    s.blur(0, 0, 0.019 * sm(1299, 1296), 0, 719, 371)
    with plane(s, 0):
        if neg:
            fill("000000")
        else:
            sky(s, deepair, -236, -191, 1, 0, 1.03, (467, 666, 461, 0.43), 0.22, -0.11, 727)
            glow(651, 741, 591, WH, 0.71, 231)
            fill(
                grad(0, 21, 0, 611, ("00144e", 0.63), ("0b4e95", 0.49), ("78cfff", 0.22), ("b8e3ff", 0))
            )
            skyline(s, "grey", -114 - 541 * away, 936, 1.21, 19, 1, False, 0.74, 0.6, -1.0)
    with plane(s, 1):
        if not neg:
            with cel(0.66, 2.1):
                skyline(s, "day", -365 * away, 931, 1.14, 3, 0, True, 0.97, 0.77, -2.0)
            for j in range(4):
                h = 449 + 115 * sin(j * 1.13)
                with cel(0.94, 3.47):
                    highrise(
                        199 + j * 154 - 817 * away,
                        h + 166 - 74 * away,
                        86,
                        391,
                        -0.1,
                        0.96,
                        0.19,
                        0.13,
                        -0.12,
                        "day",
                        "bright",
                        21 + j,
                        1,
                    )
        with tr(623 + 47 * u, 423 - 141 * u, 1.0 + 1.28 * u):
            draw([(-12, 48), (13, 9), (13, 344), (-12, 344)], "36393c", "0d1316", 1.0)
            for j in range(39):
                seg(-12, 71 + j * 5, 13, 71 + j * 5, "a5a99e", 1.61)
            seg(6, 57, 11, 57, WH, 3.31)
            seg(1, 57, 3, 57, WH, 3.31)
        if not neg:
            glow(503, 679, 531, WH, 0.68, 184)
            dust(s, 273, 73, 1.18, 3.81, 0.63, WH, 2.94, -59)
            streakfield(s, 579, 549, 113, 3.11, 87, 1.0, "c0e2ff", 0.21, 1.47, 188, 1140)
    with plane(s, 2):
        if t < 1299:
            airbornepiece(s, t)
        elif t < 1307:
            with cel(0.97, 0, ("000000", "050607", "121313", "181c1d", "555a59", "eeeeed")):
                airbornepiece(s, t)
        else:
            airbornepiece(s, t)
        if not neg:
            iceflare(s, 856, 412, 114, 0.34 if t < 1298 else 0.67, WH, 134, 1, 0.13)
            glow(711, 615, 279, WH, 0.32)
        if 1298 <= t < 1304.02:
            x, y, w, ang = track(
                1298,
                (803, 372, 64, 163),
                1299,
                (829, 383, 152, 159),
                1300,
                (858, 412, 901, 129),
                1301,
                (916, 446, 1211, 117),
                1302,
                (1057, 451, 841, 73),
                1303,
                (1264, 432, 97, 21),
                1304.02,
                (1628, 389, 51, 0),
            )
            with tr(x, y, 1, ang):
                draw(
                    [
                        (-9, -4),
                        (93, -0.113 * w),
                        (412, -0.5 * w),
                        (1514, -1.34 * w),
                        (1312, w * 0.87),
                        (69, 0.17 * w),
                    ],
                    WH,
                    o=sm(1297.5, 1298.37),
                )
                slash((0, 4), (1191, 211), -37, 4.21, WH)
                if 1299 < t < 1303:
                    shreds(s, 0, 0, 1, 18, 0.63, 37, 211, WH)
            glow(x, y, 123, WH, 0.51)
        if 1315.3 < t < 1319.6:
            xx = track(1315.3, 811, 1316, 338, 1317.0, -111, 1318, -377, 1319.6, -1493)
            with tr(xx, 469 - xx * 0.145, 1, -10):
                rd = random.Random(59)
                for j in range(37):
                    yy = rd.uniform(-22, 108)
                    slash(
                        (rd.uniform(-11, 127), yy),
                        (rd.uniform(217, 872), yy + rd.uniform(-11, 11)),
                        1,
                        rd.uniform(1.0, 15.6),
                        "050915",
                        rd.uniform(0.11, 0.92),
                    )
    with plane(s, 3):
        if not neg:
            dust(s, 55, 47, 1.03, 3, 0.61, WH, 9.42, 13)
        if 1305 <= t < 1307:
            glintplate(s, (918, 426), 1.4, 32 + int(t), False, False)
            if t >= 1306:
                glow(896, 394, 629, WH, 0.48)
    if neg:
        s.light = []
        s.tone = 0.06
        s.grain = 0.21
        s.bloom = 0.01
    if 1305 <= t < 1307:
        s.negative = (0, 232 if t < 1306 else 51, 8.1, t < 1306)
        s.blur(0, 0, 0.266, 0, 911, 371)
        if t >= 1306:
            with plane(s, 1):
                fill(WH, 0.92)


def rider(s, pt, v):
    x, y = pt
    # Inertia throws her up the falling piece of road; the toes fight for a grip.
    shadow = (x - 21, y + 28)
    with tr(*shadow, 1.0, -13, 0.27):
        oval(0, 0, 89, 58, rad(0, 0, 88, ("000613", 0.81), ("041020", 0.37), ("030815", 0)))
    rd = random.Random(242)
    for j in range(28):
        r = 0.09 + 0.1 * abs(cos(j * 14.98 + v * 1.23))
        a0 = rd.uniform(0, 2 * pi)
        o = (54 + 15 * cos(j + v * 2)) * cos(a0)
        py = 27 + 18 * sin(a0)
        seg(x + o, y + py, x + o - 15 * cos(a0), y + py + 13, "080919", max(0.87, 7.36 * r), 0.65)
    with tr(x, y, 0.94, -17 * v):
        b = pose(
            0,
            sukuna_pose(
                (7, -28, 0.183, 0.31, -10, -1, -4),
                (12, -44, 22, 0.9, 1.09),
                (-19, -20, -28, 2, 0.98, -118, "fist", 1),
                (29, -11, 32, 13, 0.98, 178, "open", 2),
                (-35, 14, -48, 44, 31, 1.06, -1),
                (-1, 26, -4, 49, 9, 1.0, 1),
                wind=56,
                twist=0,
                back=True,
                seat=0.3,
            ),
            0.59,
            sukuna_pose(
                (4, -28, 0.181, 0.23, -6, 2, -12),
                (12, -43, 22, 0.91, 1.1),
                (-26, -13, -31, 11, 0.98, -169, "open", 2),
                (33, -6, 25, 11, 1.03, 188, "drop", 0),
                (-31, 18, -43, 43, 19, 1.15, -1),
                (7, 24, 3, 47, -2, 1.0, 1),
                wind=64,
                twist=-3,
                back=True,
                seat=0.2,
            ),
            1.03,
            sukuna_pose(
                (-4, -26, 0.178, 0.21, -9, 4, 6),
                (9, -36, 29, 0.89, 1.11),
                (-27, -13, -33, 7, 1.08, -171, "open", 2),
                (27, -15, 37, 2, 1.11, 149, "guard", 0),
                (-27, 31, -46, 42, 16, 1.11, -1),
                (12, 22, 1, 46, 3, 1.0, 1),
                wind=82,
                twist=12,
                back=True,
                seat=0.36,
            ),
            1.4,
            sukuna_pose(
                (-24, -49, 0.174, 0.34, -10, -6, 19),
                (-3, -62, 13, 0.81, 1.08),
                (-49, -51, -61, -33, 1.11, -144, "cast", 2),
                (15, -33, 20, -7, 0.94, 144, "drop", 0),
                (-25, 23, -48, 41, 5, 1.03, -1),
                (6, 19, -3, 46, 9, 1.0, 1),
                wind=106,
                twist=21,
                back=True,
                seat=0.3,
            ),
            f=v,
        )
        keyact(
            s,
            b,
            key="milk",
            blue=0.39,
            edge=1.97,
            op=0.89,
            pitch=0.15,
            power=0.27,
            shade=0.04,
            shine=0.94,
        )
        if v > 0.7:
            for j in range(7):
                slash((17 + j * 2, -19), (68 + j * 2, -44 + 11 * j), -11, 1.03, "4a5466", 0.69)
