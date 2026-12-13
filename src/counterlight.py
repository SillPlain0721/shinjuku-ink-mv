"""第 6 幕 ｜ 转身下落、手部透视、苍·凝聚。"""

import random
from afterglow import gojo_half
from blocking import gojo_pose, bindhand, shiftarm
from boundary import cyanmot
from celluloid import dust, dyes, gradekey, windline
from choreo import put
from ensemble import circ, godlimb
from lens import cel, plane
from math import cos, sin
from noir import WH
from paint import add, blade, cl, fill, glow, ip, mix, off, oval, polar, pulse, rad, seg, sm, tr
from performers import focuspt
from portent import disintegrate
from reversal import inkspray
from studio import track
from summon import avatar
from violet import ash
from weather import cloud, halo, iceflare
from window import bluescreen, curtain

plum = ("030418", "130a31", "764267", "d08aa1", "ecc0c4", "fdf4ea")


def frisbee(s):
    t = s.F
    u = 1.0 - (1.0 - sm(2476, 2487)) ** 2
    v = sm(2485, 2491)
    h = sm(2491, 2497)
    s.lens(0, 14 - 17 * u, 1.12 - 0.131 * u, -3.7 + 4.91 * u, 0.67)
    s.blur(
        38 * pulse(2486.52, 0.85),
        -96 * pulse(2478.41, 1.11),
        -0.12 * pulse(2478.1, 1.11) + 0.019 * h,
        1.3 * pulse(2478, 1.2),
        754,
        323,
    )
    s.vign = 0.25
    s.edge = 1.27
    s.tone = 0.18
    s.bloom = 0.28
    bluescreen(s, 501, 194 + 71 * u, 8 - 9 * u, 0.91, 3.14 * (1 - u) + 0.157 * t, 0.91, True)
    xp, yp, z, a = track(
        2476,
        (837, 662, 1.311, -37),
        2478,
        (869, 519, 1.01, -49),
        2480,
        (823, 439, 0.859, -51),
        2486,
        (764, 372, 0.556, -43),
        2495,
        (821, 331, 0.522, -37),
        2497,
        (831, 316, 0.489, -34),
    )
    k = sm(2476, 2486)
    l = sm(2483, 2496)
    r0 = sm(2486, 2494)
    b = gojo_pose(
        (776, 381, 0.553, 0.43, 843 + 2 * l, 490 - 13 * l, -11 + 13 * l),
        (740 + 14 * k, 341 - 21 * k + 4 * l, -23 + 11 * k, 0.78 - 0.42 * r0, 1.04),
        (
            836 + 19 * k,
            284 - 12 * k,
            804 + 83 * k + 14 * l,
            233 - 43 * k + 18 * l,
            1.23,
            -33 + 51 * k + 6 * l,
            "fist",
            2,
        ),
        (656 - 26 * k, 461 - 53 * k, 571, 453, 1.0, -114, "drop", 0),
        (
            957 + 9 * k,
            391 + 41 * k + 29 * l,
            1049 + 37 * k,
            292 + 57 * k + 78 * l,
            -133 + 4 * k + 29 * l,
            1.0,
            -1,
            1.22,
        ),
        (
            931 - 56 * k + 8 * l,
            562 + 34 * k - 83 * l,
            884 - 72 * k + 84 * l,
            674 + 32 * k - 52 * l,
            15 + 17 * k + 6 * l,
            1.11,
            -1,
            1.24,
        ),
        d=-1,
        twist=-43 - 14 * k,
        seat=0.33,
        wind=-91,
        back=True,
        rag=0.86,
        tail=False,
    )
    b = put(b, x=xp, y=yp, s=z, a=a)
    with plane(s, 1):
        with cel(0.44, 17.0):
            oval(906, 491, 169, 37, "090a11")
    with plane(s, 2):
        gojo_half(
            s,
            b,
            1,
            key=gradekey("silver", "sunlight", 0.34),
            gaze=0.91,
            op=0.81,
            pitch=-0.17,
            shade=0.04,
            edge=4.36,
            rim="f1f7ff",
            side=1,
            smile=0.21,
        )
        if t > 2484.44:
            age = sm(2485, 2492)
            x, y, z0, r = track(
                2484,
                (-364, 172, 0.37, -16),
                2486,
                (97, 264, 0.471, -9),
                2488,
                (481, 294, 0.499, -3),
                2490,
                (516, 298, 0.571, -5),
                2494,
                (478, 319, 0.85, -9.8),
                2496,
                (462, 263, 1.39, -21),
                2497,
                (516, 151, 1.76, -27),
            )
            q = gojo_pose(
                (473, 303, 0.711, 0.41, 423, 412, 14),
                (514, 304, 38, 0.71, 1.02),
                (309, 274, 199, 323, 0.97, -126, "fist", 1),
                (634, 332, 713, 395, 0.89, 126, "fist", 2),
                (251, 482, 171, 621, 13, 0.98, -1, 1.23),
                (591, 422, 441, 519, -11, 1.0, 1, 1.39),
                wind=71,
                seat=0.11,
                wide=1.23,
                twist=-2,
            )
            q = put(q, x=x, y=y, s=z0, a=q.a + r)
            if t > 2487.87:
                q = bindhand(
                    q,
                    1,
                    ip(q.hand(1), b.skull(61, -6), sm(2487.62, 2489.2, t) * 0.93),
                    106,
                    m=68,
                    elbow=off(ip(q.top(1), b.skull(61, -6), 0.49), -14, 27 - 21 * h),
                )
            else:
                with cel(1.0 - age * 0.69, 6.21):
                    for i in range(4):
                        with tr(-i * 81 + 18, -11 * i):
                            windline(
                                s, 73, 1.1, 3, 0.21 * (1.0 - age), 8191, "9b384d", (173, 476), 2.41
                            )
            with cel(0.99, 5.84 * (1.0 - age), effect=disintegrate(645, 0.91 * pulse(2487.14, 0.89))):
                avatar(
                    s,
                    q,
                    key=plum,
                    side=-1,
                    rim="ffcede",
                    edge=4.31,
                    shade=0.043,
                    tiger=True,
                    bark=0.27 + 0.13 * h,
                )
            if t >= 2493:
                glow(x, 446, 281, "ab1bf9", h * 0.11)
            if t >= 2487.71:
                focuspt(s, *q.hand(1), 33, "ffd5bc", (0.71 - 0.26 * v) * sm(2488, 2489), 0.31, 177)
        glow(683, 536, 408, "2177ff", 0.27, 156)
    with plane(s, 3):
        windline(s, 41, 1.12, -69, 0.29 * (1.0 - u), 773, "d7ebff", (65, 282), 1.21)
        iceflare(s, 1233, 131, 384, 0.61, "f0feff", 947, -1, 0.53)
        dust(s, 137, 813, 1.14, 0.77, 0.58, "faffff", 2.11, 131)
        glow(701, 631, 346, "0e46ef", 0.21)


# 镜头 137 · 转身下落。60 fps 第 4952 至 4993 帧。
def skyfall(s):
    frisbee(s)


# 镜头 138 · 手部透视。60 fps 第 4994 至 5019 帧。
def trajectory(s):
    t = s.F
    u = sm(2497, 2499.35)
    v = sm(2501, 2508)
    sp = pulse(2498.03, 0.75)
    c0 = sm(2497, 2498.89)
    j = pulse(2499.6, 0.73)
    s.lens(-9 * u, 12 * v, 1.07 - 0.073 * u + 0.02 * v, -4.3 + 5.4 * u + 2 * v, 0.42, 4.97)
    s.blur(76 * sp - 24 * j, 81 * sp + 7 * j, -0.084 * sp, 1.9 * sp, 493, 247)
    s.vign = 0.22
    s.edge = 1.1
    s.tone = 0.17
    s.bloom = 0.36
    s.soft = 5.21 * pulse(2502.63, 1.28)
    bluescreen(s, 318, -168, 34.1, 1.41, t * 0.14, 0.93, True)
    with plane(s, 1):
        with tr(523, 488, 1, -26):
            glow(0, 0, 426, "fffef5", 0.89, 782)
            glow(-12, 0, 256, "ffffff", 0.91, 546)
        seg(313, -23, 354, 1055, "01040c", 8, 0.47)
        seg(319, -23, 363, 1055, "fbffff", 6, 0.79)
        iceflare(s, 394, 83, 219, 0.94, "e4faff", 618, 1.6, 0.79)
    if t > 2497:
        b = gojo_pose(
            (796, 486, 1.738, 0.71, 492, 828, 27),
            (947, 361, 36, 2, 1.214),
            (486, 621, 508, 779, 0.96, 155, "guard", 0),
            (1041, 761, 1211, 941, 1.0, 157, "drop", 0),
            twist=8,
            seat=0.42,
            wind=113,
            back=True,
            rag=0.87,
            tail=False,
        )
        b = put(
            b,
            x=b.x + 297 * (1 - c0) - 48 * v - 17 * j,
            y=b.y + 592 * (1 - c0) - 29 * v + 21 * j,
            a=b.a - 11 * (1 - c0) + 2.7 * j - 1.71 * v,
        )
        target = (576 - 34 * v + 13 * j, 408 - 33 * v + 19 * j)
        fade = 1.0 - sm(2497, 2498.96)
        hit = off(target, -461 * fade, -525 * fade)
        q = gojo_pose(
            (91, -749, 3.03, 0.17, 0, -97, 33),
            (-198, -781, 23, 0.26, 1.0),
            (36, -416, 71, -117, 1.0, 164, "fist", 1),
            (304, -43, 401, 216, 1.26, 139, "fist", 3, -1),
            twist=31,
            wind=86,
        )
        q = bindhand(q, 1, hit, 139, m=72, elbow=(-28 - 427 * fade, -256 - 493 * fade - 24 * v))
        with plane(s, 2):
            with cel(0.98, 14.8 * sp):
                with dyes(gradekey(plum, "silver", 0.64), "ffedfe", -1, 4.3, 0.02):
                    with q.canvas():
                        godlimb(q, 1, True)
                    glow(*off(hit, -141, -128), 393, "fbe4fd", 0.26)
            with cel(0.99, 11.9 * sp):
                gojo_half(
                    s,
                    b,
                    1,
                    key=gradekey("steel", "silver", 0.76),
                    edge=4.16,
                    shade=0.31,
                    side=1,
                    rim="fffef7",
                    gaze=0.94,
                    power=0.26,
                    op=0.77,
                    body=False,
                )
            if u > 0.27:
                for j in range(24):
                    xy = off(hit, -76 + 108 * cos(j * 72), -86 * sin(j * 91))
                    to = off(xy, 211 + 412 * cos(j), 421 + 246 * sin(j * 31))
                    blade(
                        xy,
                        to,
                        1.24 + (j % 4) * 0.66,
                        "e2e8ef" if j % 3 else "0a0a0d",
                        0.81 * (1.0 - v),
                        1.2,
                    )
                glow(*hit, 194, "f4efff", 0.26 * (1.0 - v))
                inkspray(
                    s,
                    hit,
                    max(0.001, min(0.361, (t - 2498.2) * 0.033)),
                    -111,
                    0.87,
                    0.66,
                    "06101d",
                    "191017",
                    633,
                    84,
                    0.61,
                )
    with plane(s, 3):
        dust(s, 404, 691, 0.94, 0.94, 0.69, "f6ffff", 2.28, -71)
        ash(s, 57, 43, 0.73, 1, "070712", 0.71)


def paleazure(s, x, y, r=101, charge=1, heat=1, ang=0, seed=67, core="1b9eff", out="27eaff"):
    # A reflected arc first, then close the luminous body over the knuckles.
    if r < 1 or charge < 0.001:
        return
    a = charge
    with tr(x, y, r / 100.0, ang):
        phase = s.F * 11.7 + seed
        if heat > 0.01:
            oval(
                0,
                0,
                98,
                98,
                rad(0, -13, 105, "faffff", "e5faff", "beddfc", "1f9aff", "2bcafd"),
                o=cl(heat),
            )
            glow(0, 0, 129, "b4ebff", 0.49 * heat)
        rng = random.Random(seed)
        for j in range(18):
            theta = j * 137 + phase * (0.61 + 0.097 * (j % 7))
            r0 = 69 + 13 * sin(7.54 * j) + 21 * a + 4.11 * sin(0.37 * s.F + j)
            l0 = rng.uniform(51, 218)
            w = rng.uniform(3.4, 14.7)
            rx = rng.uniform(0.33, 1.0)
            if j < 10:
                rx = 1.0
            if j % 6 == 0:
                r0 *= 0.631
            circ(0, 0, r0 - 1.31, theta, l0 + 5, w * 1.41, core, 0.81 * a, j * 31, rx, 1.36, 4.3)
            circ(
                0,
                0,
                r0,
                theta,
                l0,
                w * 0.89,
                "c9f8ff" if j % 3 else WH,
                0.97 * a,
                j * 31,
                rx,
                1.11,
                3.1,
            )
            if j % 2:
                circ(0, 0, r0 + 21, theta + 11, l0 * 0.71, 1.3, out, a, j * 31, rx, 1.04, 5.7)
            if j < 7:
                x0, y0 = polar(r0 + 4, theta + 17)
                glow(x0, y0, 44, out, 0.49 * a)
                glow(x0, y0, 17, "ffffff", 0.81 * a)
        if heat > 0.001:
            glow(0, 0, 107, "e4f7ff", heat * 0.81, 109)
            for j in range(9):
                pt = polar(53 + 23 * sin(j * 8.121), phase * 0.7 + j * 129)
                glow(*pt, 78, "c5efff", 0.47 * heat)
        focuspt(s, 0, 0, 239, core, 0.57 * a, 0.93, 184)
        focuspt(s, 0, 0, 131, out, 0.61 * a, 0.91, 0)
        focuspt(s, -29, -6, 121, WH, 0.66 * heat, 0.83, 164)
        if a > 0.29:
            for j in range(52):
                r1 = 106 + rng.paretovariate(1.21) * 11
                pt = polar(r1, phase * 0.37 + 83 * j)
                ph = phase * 0.37 + 83 * j + 41
                blade(
                    pt,
                    add(pt, polar(rng.uniform(5.4, 23.3), ph)),
                    rng.uniform(1.2, 3.41),
                    WH if j % 3 else out,
                    a,
                )


# 镜头 139 · 苍·凝聚。60 fps 第 5020 至 5057 帧。
def cobalt(s):
    t = s.F
    u = sm(2510, 2515.3)
    v = sm(2516, 2522)
    w = sm(2526.7, 2529)
    h = sm(2515.07, 2517.11)
    j = pulse(2512.71, 1.03)
    s.lens(
        39 * (1.0 - u) - 236 * w,
        19 * u + 298 * w,
        1.46 - 0.464 * u + 0.017 * v + 1.13 * w,
        -4.71 + 7 * u + 6 * w,
        0.47,
    )
    s.blur(-37 * j, 13 * j, -0.11 * j + 0.087 * w, -3.13 * j + 2 * w, 577, 358)
    s.vign = 0.19
    s.edge = 0.93
    s.tone = 0.24
    s.bloom = 0.24 + 0.17 * h
    with plane(s, 0):
        fill("2d343d")
    curtain(
        s,
        532,
        -633,
        -8 + 12 * u,
        1.41,
        1.11,
        t * 0.069,
        0,
        0.046,
        False,
        ("04070e", "1a1c22", "35393d", "65676a", "a5a49d", "c8bea8"),
    )
    with plane(s, 1):
        glow(621, 181, 612, "b6def4", 0.117, 768)
    q = gojo_pose(
        (647, 437, 1.72, 0.49, 824, 749, -27),
        (669 - 138 * u + 14 * v, 288 + 46 * u, -3.0 - 61 * u, 0.84 - 0.69 * u, 1.21 + 0.01 * u),
        (399, 611, 238, 811, 1.0, 234, "fist", 1),
        (905, 361, 905 - 61 * u, 273 - 27 * u, 1.09, -7 - 11 * u, "punch", 2, 1),
        twist=-18 - 17 * u,
        wind=-88 + 141 * u,
        seat=0.32,
        rag=0.911,
        tail=False,
        back=False,
    )
    h1 = sm(2512.36, 2515.48)
    q = shiftarm(
        q,
        1,
        (905 + 18 * (1 - h1), 361 + 353 * (1 - h1)),
        (905 - 61 * u + 69 * (1 - h1), 273 - 27 * u + 282 * (1 - h1)),
        -7 - 11 * u + 46 * (1 - h1),
        lvl=0 if t < 2514.2 else 2,
    )
    if t < 2512.3:
        q = put(q, back=True, face=2)
    elif t < 2514.5:
        q = put(q, view=mix(0.99, q.view, sm(2512.5, 2514.5)))
    with plane(s, 2):
        gojo_half(
            s,
            q,
            key=gradekey("silver", "cypress", u * 0.39),
            rim="fffdef",
            side=1,
            edge=5.21,
            gaze=0.61,
            op=0.94,
            pitch=0.04 - 0.13 * u,
            shade=0.21,
            power=0.21 + 0.81 * u,
            streak=18,
            smile=0.24,
            fury=1.04,
            highkey=True,
        )
        pt = q.hand(1, 0, -63)
        if t >= 2515.1:
            xx, yy = off(pt, -19 * v, -11 * v)
            r = 73 + 34 * h + 43 * v
            paleazure(s, xx, yy, r, min(1.0, h * 1.18), v, -33)
            halo(s, xx - 16, yy + 24, 229, "0c9fff", 0.67 * h, 0.86, 0.261 * h)
            glow(xx + 2, yy - 5, r * 1.14, "f6ffff", 0.58 * v)
            halo(s, xx + 17, yy - 43, 471, "64b8ff", 0.47 * v, 0.94, 0.19 * h)
            glow(xx - 21, yy + 3, 169, "eef9ff", 0.74 * v, 196)
    with plane(s, 3):
        cyanmot(s, 63, 413, 1.0, 1.1, 0.87 * sm(2512, 2516), "308cff", -78)
        dust(s, 129, 742, 0.73, 0.84, 0.56, "d2efff", 2.41, -54)
        if h:
            glow(599, 131, 412, "bfd3e2", 0.23 * v)
            cloud(1123 - 211 * v, 461, 376, 0.31 * v, "394468", "d8efff", 174, 73 * v, 0.53)
            cloud(761 - 136 * v, 683, 268, 0.27 * v, "28384d", "d1faff", 874, 62 * v, 0.88)
            iceflare(s, 852, 171, 342, 0.51 * v, "e4ffff", 806, -1, 0.49)
