"""第 6 幕 ｜ 垂直坠落。"""

import paint as p
import random
from afterglow import gojo_half
from blocking import gojo_pose
from celluloid import dust, dyes
from choreo import put
from district import airbox, tiledroof
from functools import lru_cache
from lens import cel, plane
from manifest import sweepink
from metropolis import citykeys, face4, perspective
from noir import K
from paint import add, angle, box, draw, fill, glow, grad, ip, line, mat, off, oval, pulse, seg, sm, tr
from pencil import D140, D200, D220, D36, D64, D90, DARK, ribboncurve, sl, teeth
from portent import disintegrate
from scenery import savebrush
from studio import bez, minus, times
from summon import avatar
from weather import halo, iceflare, mount, texturize


@lru_cache(3)
def wardplan(seed=31, key="street"):
    W = 2880
    with savebrush():
        p.begin(11, W, W)
        p.SCALE = W / 2392
        p.C.m = mat(W / 2, W / 2, p.SCALE)
        cs = citykeys(key)
        cc = citykeys("bright" if key == "street" else "warm")
        ink = cs[0]
        sun = cs[-1]
        fill(grad(-714, 147, 987, 771, cs[1], cs[0], cs[1]))
        rng = random.Random(seed)
        for i in range(-3, 4):
            y = 353 * i
            for j in range(-3, 4):
                x = 443 * j
                w, h = 356, 271
                # Street breaks, curbs and crossing marks
                seg(x - 186, y + 179, x - 17, y + 179, "e8c251", 0.91, 0.46)
                for z in range(5):
                    for dx in (-1, 1):
                        xx = x + dx * (157 + z * 4)
                        seg(xx, y + 166, xx, y + 191, sun, 2.65, 0.93)
                        xx = x + 198 + z * 5
                        seg(xx, y - 133, xx, y - 111, sun, 2.39, 0.73)
                pts = [
                    (x - 160, y - 133),
                    (x + 163, y - 133),
                    (x + 178, y - 121),
                    (x + 178, y + 124),
                    (x + 164, y + 138),
                    (x - 166, y + 138),
                    (x - 181, y + 122),
                    (x - 181, y - 119),
                ]
                draw(pts, grad(x - 221, y - 58, x + 117, y + 71, cs[3], cs[4], cs[2]), cs[4], 2.41)
                for l in range(3):
                    tx = x + 171
                    ty = y + rng.uniform(-106, 103)
                    seg(tx, ty, tx - 8, ty + 4, cs[1], 2)
                    oval(tx, ty, 2.61, 2.36, sun)
                for n in range(21):
                    X = x - 167 + n * 16.4
                    seg(X, y - 132, X, y + 136, cs[1], 0.93, 0.31)
                for b in range(rng.randint(2, 6)):
                    carx = x + rng.uniform(-129, 129)
                    cary = y + rng.choice([152, 189, 201])
                    with tr(carx, cary, rng.uniform(0.84, 1.25)):
                        box(-14, -4, 24, 9, "03030a", 0.56)
                        box(-8, -3, 17, 7, rng.choice([cs[3], cs[4], cs[5], cs[2], cs[0]]))
                        box(-6, -2, 5, 5, ink)
                        box(4, -2, 3, 5, ink)
                mode = rng.randrange(4)
                blocks = (
                    [(-163, -115, 319, 229)]
                    if mode == 0
                    else [(-157, -116, 141, 229), (7, -116, 149, 219)]
                    if mode == 1
                    else [(-151, -117, 198, 225), (65, -114, 88, 97), (73, -2, 77, 111)]
                    if mode == 2
                    else [(-157, -113, 310, 102), (-156, 8, 201, 97), (65, 4, 94, 102)]
                )
                for j1, (x1, y1, w1, h1) in enumerate(blocks):
                    X0 = x + x1
                    Y0 = y + y1
                    colr = rng.choice(
                        [
                            key,
                            key,
                            "grey" if key == "street" else "clay",
                            "bright" if key == "street" else "warm",
                        ]
                    )
                    height0 = rng.uniform(8, 23)
                    dx = (X0 + w1 * 0.5) * 0.012
                    dy = (Y0 + h1 * 0.5) * 0.012 + 3
                    box(X0 - 15, Y0 - 8, w1, h1, cs[0], 0.36)
                    qp = [(X0, Y0), (X0 + w1, Y0), (X0 + w1, Y0 + h1), (X0, Y0 + h1)]
                    airbox(qp, (-dx, -dy), colr)
                    tile = tiledroof(colr, (i * 2 + j * 13 + 44 + j1 * 14) % 6)
                    perspective(tile, qp)
                    if mode == 0 or j1 == 0:
                        draw(qp, cc[4], o=0.33)
                        for l in range(2):
                            x2 = X0 + w1 * (0.08 + 0.22 * l)
                            y2 = Y0 + h1 * 0.11
                            w2 = 0.17 * w1
                            h2 = h1 * 0.31
                            airbox(
                                [(x2, y2), (x2 + w2, y2), (x2 + w2, y2 + h2), (x2, y2 + h2)],
                                (-dx * 0.66, -dy * 0.61),
                                key,
                            )
                        if mode == 0:
                            for l in range(5):
                                if not l % 2:
                                    seg(X0 + 33, Y0 + 141 + l * 5, X0 + 171, Y0 + 141 + l * 5, cs[1], 4)
                                seg(X0 + 32, Y0 + 139 + l * 5, X0 + 169, Y0 + 139 + l * 5, cc[4], 1.86)
                            for l in range(4):
                                x2 = X0 + 224 + l * 19
                                y2 = Y0 + 186
                                oval(x2, y2, 8.11, 8.11, cs[2], cs[1], 2.0)
                                oval(x2 + 1, y2 - 1, 6.61, 6.61, cs[1], cs[3], 1.21)
                    if rng.random() < 0.3:
                        draw(qp, cs[0], o=0.41)
                    line(qp + [qp[0]], cs[1], 1.43)
        return p.result()


def nadircity(s, x=660, y=361, z=0.93, a=31, rise=0.0, key="street", seed=31):
    with plane(s, 0):
        with tr(x, y, z, a):
            fill(citykeys(key)[1])
            mount(wardplan(seed, key), -1196, -1196, 2392 / 2880)
            fill("080c17", 0.18)
    with plane(s, 1):
        with tr(x, y, z, a):
            for i, (xx, yy, w, h, dx, dy, depth) in enumerate(
                [
                    (621, -571, 337, 252, 417, -191, 1.26),
                    (-899, 11, 344, 333, -267, 113, 1.17),
                    (-261, -311, 263, 171, -37, -207, 1.11),
                    (285, 97, 283, 226, 203, 193, 1.23),
                    (216, -627, 387, 231, 314, -311, 1.17),
                    (-661, 283, 247, 187, -147, 271, 1.29),
                ]
            ):
                bases = [(xx, yy), (xx + w, yy), (xx + w, yy + h), (xx, yy + h)]
                sh = ip(bases[0], bases[2], 0.5)
                tops = [add(off(sh, dx * rise, dy * rise), times(minus(p0, sh), depth)) for p0 in bases]
                for j in range(4):
                    n = (j + 1) % 4
                    if (
                        (j == 0 and yy > 0)
                        or (j == 2 and yy < 0)
                        or (j == 1 and xx < 0)
                        or (j == 3 and xx > 0)
                    ):
                        face4(
                            [tops[j], tops[n], bases[n], bases[j]],
                            "grey" if key == "street" else key,
                            419 + i,
                            12,
                            27,
                            i,
                            0.07,
                        )
                perspective(tiledroof(key, i), tops)
                line(tops[:] + tops[:1], "303039", 1.81)
            texturize(s, 0.16, 72)
        with tr(648, 302, 1, -9):
            face4([(-138, -583), (-14, -617), (55, 137), (-46, 161)], "grey", 674, 15, 55, 6, 0.14)
            face4([(-14, -617), (149, -539), (184, 93), (55, 137)], "iron", 679, 11, 55, 3, 0.16)
            seg(-13, -613, 54, 139, "b6b9bd", 4, 0.88)
            seg(-99, -511, -11, 129, "242936", 3, 0.58)
            seg(137, -483, 148, 93, "8d969a", 4.12, 0.59)
            fill(grad(-116, 59, 446, 643, ("1a2739", 0), ("8e99a6", 0.16), ("e0e0d7", 0.33)))


def gojo_seen(t):
    u = sm(2427, 2439, t)
    v = sm(2439, 2443, t)
    q = gojo_pose(
        (342, 466, 0.464, 0.28, 394, 564, -34),
        (359, 434, 15, 0.71, 1.04),
        (268, 482, 244, 403, 1.04, 1, "guard", 2),
        (447, 496, 486, 527, 1.0, 143, "drop", 2),
        (475, 578, 512, 657, -11, 1.0, 1, 1.18),
        (516, 545, 571, 619, -22, 1.07, 1, 1.23),
        twist=8,
        wind=-31,
        back=True,
        rag=0.91,
        tail=False,
        seat=0.46,
    )
    return put(
        q,
        x=-32 + 319 * (1 - (1 - u) ** 3) - 137 * v,
        y=193 + 293 * (1 - (1 - u) ** 3) + 279 * v,
        a=-18 - 11 * u + 24 * v,
        s=0.361 + 0.102 * u,
    )


def fallingpair(t):
    g = 1.0 - (1.0 - sm(2429.71, 2437.6, t)) ** 3
    u = sm(2439.21, 2443, t)
    q = gojo_pose(
        (903, 317, 0.678, -0.11, 892, 412, -2),
        (872, 415, -21, -0.51, 1.37),
        (839, 167, 775, 101, 1.0, -42, "fist", 2),
        (1093, 269, 1204, 386, 1.04, 146, "open", 2),
        (791, 482, 830, 577, 56, 1.0, -1, 1.21),
        (943, 551, 878, 646, -7, 1.18, 1, 1.13),
        twist=32,
        seat=-0.21,
        wide=1.26,
        wind=61,
    )
    # Foreshorten the body towards the lens, keeping the girdle behind the shoulders.
    q = put(q, hip=(-14, 158, 9))
    q = put(
        q,
        x=922 + 162 * (1.0 - g) - 197 * u,
        y=309 + 637 * (1.0 - g) + 335 * u,
        a=q.a - 3.0 + 57 * u,
        s=0.476 + 0.18 * g + 0.051 * u,
    )
    q2 = gojo_pose(
        (472, 197, 0.46, -0.31, 458, 321, -12),
        (486, 244, 14, 0.34, 0.997),
        (371, 211, 339, 294, 1.18, 194, "talon", 3),
        (595, 186, 590, 98, 1.04, 6, "punch", 1),
        (367, 351, 354, 417, 11, 1.0, -1),
        (567, 325, 525, 411, -1, 1.0, 1, 1.32),
        twist=-17,
        wind=93,
        wide=1.24,
    )
    q2 = put(
        q2,
        x=435 + 43 * sm(2432, 2440, t),
        y=163 + 833 * (1.0 - sm(2429.7, 2435.5, t)) ** 2,
        a=q2.a + 26 * (1.0 - g) + 11 * u,
        s=0.42 + 0.083 * g,
    )
    return q, q2


def curvedspine(q, fac=1):
    # Curled neck leading into the wheel in steep perspective.
    with q.canvas():
        with tr(11, -27, 1.0, 17.0):
            a = (-24, 16)
            b = (-31, -144)
            c = (46, -231)
            d = (-66, -310)
            ribboncurve(
                a, b, c, d, 41, 41, 24, 2, grad(-23, -51, 33, -73, D64, D200, D90, D36), 1, DARK, 2.0
            )
            for j in range(10):
                u = 0.05 + j * 0.084
                m = bez(a, b, c, d, u)
                with tr(*m, 1.0 - 0.33 * u, angle(m, bez(a, b, c, d, u + 0.04)) + 90):
                    draw(
                        "M-42 -31L-19 -41 23 -41 39 -26 43 1 31 19 9 13 -28 23 -42 14Z",
                        grad(-43, -4, 44, 7, D36, D140, D200, D220, D64),
                        K,
                        3.41,
                    )
                    draw("M-42 3L-21 14 14 6 19 1 31 8 42 3 21 24 0 10 -39 23Z", D64)
                    sl("M-39 1Q-6 18 27 1 M-26 -36L7 -38", DARK, 2.0)
                    teeth((-32, 7), (-12, 23), 16, -62, 7, 1.37)


# 镜头 135 · 垂直坠落。60 fps 第 4854 至 4885 帧。
def vertical(s):
    t = s.F
    u = 1.0 - (1.0 - sm(2427, 2438)) ** 3
    v = sm(2438, 2443)
    j = 1.0 - sm(2428.31, 2432.84)
    s.lens(-21 * u, 7 * v, 1.11 - 0.16 * u + 0.06 * v, -0.1 - 4 * u + 7.3 * v, 0.53)
    s.blur(
        -45 * pulse(2428.4, 1.16),
        -76 * pulse(2430.5, 0.97) + 73 * v,
        -0.09 * pulse(2428.31, 1.19),
        0.33 + v * 4.0,
    )
    s.tone = 0.19
    s.vign = 0.251
    s.edge = 0.897
    s.midblur = 3.7 - 2.3 * u
    s.bgblur = 2.9
    s.bloom = 0.36
    nadircity(s, 428 + 234 * u, 281 + 104 * u, 1.16 - 0.23 * u, 41.4 - 5.3 * u, 0.36 + 0.44 * u)
    with plane(s, 1):
        fill(grad(111, -144, 813, 739, ("9ab3ca", 0.135), ("e6e9ea", 0.08), ("d8e3e5", 0.19)))
        glow(1209 - 158 * u, 382, 638, "fffaf1", 0.46 * j + 0.32, 654)
        glow(212, 29, 397, "bdd9f7", 0.13 + 0.31 * j, 526)
        halo(s, 219, 89, 516, "eee9ff", 0.17 * j, 0.57, 0.23)
        if t < 2433:
            iceflare(s, 1233 - 61 * u, 143 + 181 * u, 494, sm(2433, 2427), "fffefa", 946, -1, 0.29)
    with plane(s, 2):
        q, b = fallingpair(t)
        if t > 2429.2:
            with cel(1.0, j * 8.11 + v * 5.4, effect=disintegrate(735, j * 0.73)):
                with dyes("steel", "f9fffa", 1, 3.44):
                    curvedspine(q)
                sweepink(s, q, off(q.wrist(0), -174, -48), "f4f3ee", width=0.64)
                avatar(
                    s,
                    q,
                    key="steel",
                    rim="fffaff",
                    side=1,
                    edge=5.4,
                    bark=0.19,
                    angle0=(*q.where((11, -44)), 147 * q.s, 5, 0.78, 9 * v + 18, 1),
                )
            with cel(1.0, 4.6 * j, effect=disintegrate(713, j * 0.43)):
                avatar(
                    s,
                    b,
                    key=("050714", "1f2339", "737bac", "abb7e1", "cee4fa", "f6fdff"),
                    rim="e6e6ff",
                    tiger=True,
                    edge=5.6,
                    side=1,
                    shade=0.0,
                    bark=0.67,
                )
        if t < 2442.4:
            g = gojo_seen(t)
            with cel(1.0, j * 6.7 + 9.1 * v + 1.02 + 3.92 * pulse(2433, 0.81)):
                gojo_half(
                    s,
                    g,
                    1,
                    key="milk",
                    rim="e6f4fa",
                    side=1,
                    edge=5.27,
                    shade=0.13,
                    power=0.18,
                    gaze=0.64,
                )
    with plane(s, 3, local=True):
        dust(s, 243, 211, 0.99, 0.66, 0.52, "fcfafa", 2.61, 21)
        iceflare(s, 1231 - 100 * u, 147 + 176 * u, 151, 0.36, "fffef9", 1112, -1, 0.13)
    s.white = 0.17 * sm(2431.9, 2427)
    s.adapt = 1.093 + 0.119 * j
