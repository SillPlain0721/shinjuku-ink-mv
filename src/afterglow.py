"""第 6 幕 ｜ 膝部卸力、断袖飞起、神将俯视。"""

import numpy as np
import paint as p
import random
from blocking import gojo_pose, keyact
from celluloid import dust, dyes, gradekey
from crosslight import rainpavement
from energy import boltpaths
from figure import gojo_rig
from gestures import band, gesture
from halo8 import axle
from lens import cel, plane
from math import cos, sin
from noir import G, K, WH, scratch
from paint import angle, blade, clip, dist, draw, fill, glow, grad, ip, line, oval, pulse, seg, sm, tr
from pencil import (
    D110,
    D140,
    D180,
    D200,
    D220,
    D36,
    D64,
    D90,
    DARK,
    PAPER,
    cuts,
    lightpen,
    sl,
    slash,
    teeth,
)
from performers import focuspt
from portent import disintegrate
from reversal import inkspray
from studio import track
from summon import avatar, crown
from vertigo import onhead
from weather import cloud, halo, iceflare


def seamed(q, i=0, stitch=0):
    # Paint the upper sleeve as part of its original bending arm. The shadow at
    # the free edge will be replaced by the cyan reconstruction several cuts later.
    u = q.shoulder(i)
    e = q.arms[i].e
    k = 1 if i else -1
    ln = max(31, dist(u, e))
    rr = q.topR(i)
    with tr(*u, k * rr, angle(u, e) - 90, ln / 152.0):
        hull = draw(
            "M-42 4L-33 -23 -22 -32 1 -36 31 -24 43 -7 47 17 38 53 39 67 37 81 40 91 29 104 6 113 -19 104 -37 98 -41 93 -44 89 -36 82 -43 52Z",
            grad(-42, 51, 47, 62, D36, D64, DARK, K, D36),
            K,
            2.33,
        )
        with clip(hull):
            draw("M-42 -41L42 -36 52 -9 18 -2 7 9 19 -22 -12 -3 -22 27 -24 3 -43 19Z", DARK)
            draw(
                "M-37 51L-27 19 -23 41 -9 16 -14 46 4 27 -23 68 -19 45 -34 66 M-19 81L5 52 2 63 21 45 -7 91 -1 73 -23 87Z",
                G,
                o=0.49,
            )
            for j in range(5):
                slash((-28 + 12 * j, 51 - 7 * j), (-11 + 11 * j, 3 + 6 * j), 6, 2, D90 if j % 2 else K)
            teeth((-37, 54), (-26, 23), 22, -19, 16, 0.97, D180, 0.64, 13)
            teeth((21, 47), (31, 66), 24, -117, 11, 0.91, D140, 0.67, 68)
            sl("M32 8L21 17 31 12 21 23 M-31 78L-16 54 4 39 M-3 66L14 42 36 18", D140, 1.24)
            draw(
                "M-49 94L-31 83 -28 92 -24 79 -17 85 -11 88 0 89 6 72 5 84 20 87 26 81 33 90 57 84 58 134 -55 122Z",
                D36,
                K,
                1.33,
            )
            sl("M-44 79Q-19 101 41 74 M-41 73Q-16 96 40 71", PAPER, 1.43)
            scratch(-32, 79, 19, 57, 19, 1, 1.62, 0.51, D220, 0.7)
        sl("M-43 25L-42 50 -39 66 M27 -19L36 -6 39 19", D220, 2.11)
        draw(
            "M-37 94L-25 99 -12 99 -4 96 17 90 40 84 33 93 36 96 28 106 16 109 7 116 -22 108Z",
            DARK,
            K,
            1.93,
        )
        if stitch:
            sl("M-38 98L-25 109 -21 104 5 117 19 111 32 103 36 92", PAPER, 2.31, stitch)


def gojo_half(s, q, i=0, small=False, stitch=0.0, **kw):
    keyact(s, q, omit=(i,), **kw)
    with dyes(
        kw.get("key", "tan"),
        kw.get("rim", "fffbed"),
        kw.get("side", -1),
        kw.get("edge", 3.21),
        kw.get("shade", 0.04),
        shine=0.91,
    ):
        with q.canvas():
            seamed(q, i, stitch)
            q.shoulderblend(i)


def brakeform(t):
    u = sm(2377.6, 2383, t)
    v = sm(2384.55, 2387.72, t)
    w = sm(2386.09, 2387.94, t)
    brake = sm(2381.3, 2383.6, t)
    q = gojo_pose(
        (632 - 6 * u, 195 + 56 * u - 14 * v, 0.89, -0.051 + 0.14 * v, 615 + 15 * u, 463 - 36 * u, 4),
        (
            636 - 4 * u + 12 * v,
            159 + 134 * u - 69 * w + 9 * brake,
            -3 - u * 6 + v * 17,
            -0.041 - 0.061 * w,
            1.14 - 0.18 * u + 0.17 * w,
        ),
        (
            461 - 59 * u + 42 * w,
            219 - 17 * u + 32 * v,
            548 - 170 * u + 68 * v,
            303 - 31 * u + 42 * v,
            1.09,
            141 + 66 * u - 33 * v,
            "fist",
            2,
        ),
        (
            807 + 40 * u - 28 * w,
            217 - 39 * u + 3 * v,
            722 + 147 * u - 21 * v,
            304 - 32 * u - 21 * v,
            1.08,
            223 - 83 * u + 28 * v,
            "fist",
            2,
        ),
        (536 - 33 * u, 571 - 66 * u, 532 - 46 * brake, 579 - 43 * u, 23, 0.73, -1, 1.28),
        (737 + 22 * u, 559 - 62 * u, 728 + 44 * brake, 573 - 51 * u, -18, 0.8, 1, 1.29),
        wind=-66 + 53 * u,
        wide=1.14,
        twist=3 - 6 * w,
        seat=0.11,
        tail=False,
        rag=0.81,
    )
    return q


def kneels(s):
    t = s.F
    u = sm(2377, 2383)
    v = sm(2386, 2388)
    e = sm(2381.61, 2383.76)
    x, y, z, a = track(
        2377,
        (0, -42, 3.31, -1.0),
        2378,
        (0, 26, 2.37, -0.91),
        2381,
        (5, -9, 1.16, -1.63),
        2383,
        (9, 6, 0.89, -1.0),
        2386,
        (-4, 6, 0.83, -0.88),
        2387,
        (-46, 16, 1.11, -1.63),
        2388,
        (-18, 37, 1.62, -6),
        2390,
        (23, 67, 1.53, -7),
    )
    s.lens(x, y, z, a, 0.37, 6.44)
    k = pulse(2387.16, 0.56)
    s.blur(2.0, (1 - u) * -41 + 0.96 * v, 0.16 * k - 0.14 * (1 - u), -0.31, 614, 361)
    s.edge = 0.71
    s.vign = 0.33
    s.bloom = 0.29
    s.tone = 0.19
    rainpavement(s, -27, -94 + 158 * e, 1.17, 0.91)
    b = brakeform(t)
    with plane(s, 1):
        with cel(0.61, 15.7):
            oval(651, 484 - 41 * u, 217, 100, "010305")
        for j in range(2):
            d = 2 * j - 1
            x1 = 636 + d * (186 - 8 * e)
            if t >= 2381:
                h = sm(2381, 2383)
                cloud(
                    x1,
                    636 - 104 * e,
                    96,
                    0.82 * sm(2388, 2383) * h,
                    "283036",
                    "fff5e5",
                    151 + j,
                    11 * u,
                    0.56,
                )
                for l in range(8):
                    px = x1 + d * l * 18
                    cloud(
                        px,
                        596 - 56 * e + 49 * l,
                        53 + 13 * h,
                        0.49 * e,
                        "363939",
                        "c4ced0",
                        519 + l % 3,
                        -57 * h,
                        0.69,
                    )
                for l in range(11):
                    blade(
                        (x1 + 7 * l, 546),
                        (x1 + 17 * l + d * 91, 907),
                        1.31 + sin(l),
                        "eff1ef",
                        e * 0.21,
                    )
    with plane(s, 2):
        bowed = t < 2387.5
        keyact(
            s,
            b,
            key="milk",
            side=1,
            rim="fbfff8",
            edge=4.0,
            gaze=-0.54,
            pitch=0.98 - 0.86 * sm(2387.35, 2389),
            shade=0.068,
            power=0.14 + 0.31 * v,
            op=0.32 + 0.66 * sm(2387.2, 2388.7),
            smile=-0.12,
            highkey=True,
            noface=bowed,
            extra=breakcrown if bowed else None,
        )
        with dyes("milk", "fbfff8", 1, 2.5, 0.07):
            foldedboots(b)
        arrestmist(s, b, t)
        if v:
            x1 = 439 - 23 * v
            blade((x1 - 37, -371), (x1 + 89, 853), 6.47, "03070c", v)
            blade((x1 - 42, -371), (x1 + 84, 853), 2.21, "fff8ef", v)
            glow(x1 + 28, 341, 70, "f4faf9", 0.57 * v, 478)
    with plane(s, 3):
        dust(s, 177, 633, 0.87, 0.83, 0.61, "edf8ff", 1.81, -62)
        if v:
            glow(91, 342, 392, "dfeef4", 0.19 * v)
    s.soft = 1.63 * pulse(2388.03, 0.56)


# 镜头 132 · 膝部卸力。60 fps 第 4754 至 4779 帧。
def knees(s):
    kneels(s)


def flyingcuff(x, y, z, spin):
    # Defocused cuff, frayed sleeve edge, a clenched knuckle row and the wristband.
    with tr(x, y, z, spin):
        draw(
            "M-88 -18L-31 -25 -9 -33 14 -26 28 -27 31 -17 27 -11 38 -16 32 -6 36 4 33 13 31 12 29 24 -2 23 -35 15 -68 6 -96 11Z",
            grad(-46, -28, -16, 24, D36, D110, D36, K),
            K,
            1.87,
        )
        with tr(3, 2, 0.75, 12):
            draw(
                "M-29 -16L8 -39 31 -23 43 7 41 31 31 67 29 94 11 94 -16 93 -26 76 -28 64 -43 29 -47 17Z",
                grad(-41, -26, 26, 103, D64, DARK, D110, D36, K),
                K,
                2.11,
            )
            cuts(
                (-11, -22, 14, 48, 3.21, 4),
                (-37, 5, -19, 53, 2.73, 6),
                (12, 23, 21, 74, 2.67, -6),
                c=D140,
            )
            with tr(6, 85, 1, -7):
                band(0, 0, 1.11, 2.0)
                with tr(0, 2, 0.93, 179.0):
                    gesture(0, 0, 0.74, 0, "fist", 1, 1)
        cuts(
            (-77, -16, 1, -25, 2.31, 1),
            (-44, -9, 11, -16, 1.82, 4),
            (13, 5, 29, 62, 3.21, -3),
            (-4, 31, 8, 76, 2.91, -4),
            c=D140,
        )
        sl("M-81 -21L-32 -19 21 -31 M13 81L28 76", D220, 2.71, 0.67)


# 镜头 133 · 断袖飞起。60 fps 第 4780 至 4823 帧。
def loss(s):
    t = s.F
    u = sm(2390, 2396)
    v = sm(2396, 2412)
    h = sm(2392, 2394)
    z1 = 1.83 + 0.238 * u + 0.14 * v
    x = 679 + 51 * u + 44 * v
    y = 586 - 317 * u - 29 * v
    q = gojo_pose(
        (x, y, z1, 0.11, x - 58 - 93 * u, y + 422 + 21 * v, 12 + 9 * v),
        (x + 84 + 44 * v, y - 51 - 41 * u - 4 * v, 19 + 5 * v, -0.33 + 0.21 * u, 1.07),
        (209 - 48 * u, 739 - 539 * u - 123 * v, -182, 171, 1.0, -91, "grip", 2),
        (1021 + 97 * u, y + 274 - 37 * v, 981 + 114 * u, 971, 0.94, 168, "drop", 0),
        wind=67 - 23 * v,
        twist=2 + 8 * u + 3 * v,
        seat=-0.26,
        tail=False,
        rag=0.88,
    )
    s.lens(13 - 16 * u, 47 - 29 * v, 0.921 - 0.065 * u + 0.013 * v, -2.7 + 1.11 * v, 0.21)
    s.edge = 0.77
    s.tone = 0.14
    s.grain = 0.41
    s.vign = 0.019
    s.bloom = 0.13
    s.midblur = 3.71
    s.foreblur = 1.16
    with plane(s, 0):
        fill("f4fbff")
    with plane(s, 1):
        with dyes("shade", "ecfaff", -1, 1.71):
            flyingcuff(
                287 - 126 * u - 52 * v, 508 - 301 * u - 99 * v, 1.18 - 0.23 * v, -21 + 37 * u + 122 * v
            )
    with plane(s, 2):
        gojo_half(
            s,
            q,
            key=gradekey("dayrim", "steel", 0.32),
            side=-1,
            rim="cdfbff",
            edge=6.61,
            gaze=-0.73 + 0.21 * v,
            op=1.17,
            power=0.23,
            pitch=0.26 - 0.13 * v,
            smile=-0.091,
            say=0.03 + v * 0.087,
            fury=0.68,
            shade=0.11,
        )
        x0, y0 = ip(q.top(0), q.limb(0), 0.65)
        if t >= 2390:
            inkspray(
                s,
                (x0, y0),
                min(0.51, (t - 2390) / 31),
                -108,
                0.89,
                0.46,
                "811c2a",
                "1f222d",
                139,
                137,
                1.0 - 0.81 * v,
            )
            dust(s, 177, 61, 0.91, 0.87, 0.63, "fbffec", 1.73, 12)
        if t < 2390.9:
            seg(311, -190, 538, 933, "060506", 2.64)
        if t > 2393:
            glow(x0 - 69, y0 + 14, 241, "c7f5ff", 0.23)
            glow(x - 31, y - 107, 462, "9be1ff", 0.11 + 0.06 * v, 361)
    with plane(s, 3):
        dust(s, 114, 18, 0.84, 0.54, 0.51, "bcefff", 3.7, -78)
        if t > 2392:
            iceflare(s, 229, 561, 449, 0.17, "f3ffff", 486, 1, 0.51)
    if t < 2392:
        s.light = []
        s.edge = 0.0
        s.bloom = 0.04
        s.tone = 0.04
        s.negative = (0, 107, 1.43, 1)
        s.vign = 0.74
    elif t < 2393:
        s.light = []
        s.white = 0.39
        s.negative = (0, 98, 2.89, 0)
        s.edge = 0


# 镜头 134 · 神将俯视。60 fps 第 4824 至 4853 帧。
def witness(s):
    t = s.F
    u = sm(2412, 2419)
    v = sm(2422.79, 2425.32)
    s.lens(13 * u, 23, 1.14 - 0.12 * u, -6.1 + 4 * u, 0.43)
    s.edge = 0.94
    s.vign = 0.123
    s.tone = 0.14
    s.bloom = 0.32
    s.soft = 10.4 * pulse(2415, 1.44)
    s.midblur = 2.0 + 4 * v
    with plane(s, 0):
        fill(grad(219, -142, 476, 619, "050817", "07274b", "387aab", "c6e4f4", "ffffff"))
        glow(1218, 237, 757, "f0f8ff", 0.82)
    with plane(s, 1):
        with cel(1.0 - v):
            axle(s, 501 + 16 * u, -153 + 148 * u, 317, 5, 0.71, 21 + 13 * u, 3, shine=0.33)
        dust(s, 169, 516, 0.64, 0.89, 0.63, "deffff", 1.51, 33)
    x = 588 - 47 * u
    y = 16 + 311 * u
    q = gojo_rig(
        x + 116, y + 371, 3.91, -23, 1, -0.42, (7, 241, 4), (-12, -86, 2, 1.18), wide=1.24, view=-0.39
    )
    with plane(s, 2):
        with cel(1 - v * 0.96, effect=disintegrate(634, v, -1)):
            avatar(
                s,
                q,
                key="steel",
                side=1,
                rim="ffeace",
                edge=3.17,
                shade=0.44,
                bark=0.01 + 0.47 * u,
                lower=0,
                head=0,
            )
            with dyes(
                "steel",
                "d9effe",
                1,
                2.31,
                tonal=lambda x0, y0: np.clip(0.54 - 0.89 * x0 - 0.61 * y0, 0.05, 0.77),
            ):
                with tr(x, y, 3.51, -14 - 8 * u):
                    crown(-0.69, 0.29 * u, 2.0 * u, 1.0)
            with tr(743, 371, 1.0, -31.0 - 11.0 * u):
                draw("M-466 113Q-336 11 -106 4 L729 -51 137 12Q-319 31 -466 113Z", "fcfffe")
                glow(41, 19, 663, "faffff", 0.78, 78)
                for j in range(6):
                    a0 = 31 + j * 61
                    path = boltpaths(
                        (a0, 0), (a0 + 36, -91 - 121 * sin(j * 0.65)), j * 79 + 86, 0.114, 3
                    )
                    line(path, "fbfeff", 5.61)
                    line(path, "74c4f8", 1.41)
                blade((-631, 59), (657, -22), 6.61, "fefffe")
            focuspt(s, 537, 531, 286, "edf8ff", 0.56, 0.74)
        if v > 0.18:
            s.light = []
            with tr(241, -329, 1.09, 58):
                for i in range(234):
                    rd = random.Random(i + 766)
                    x0 = rd.uniform(-51, 796)
                    y0 = rd.uniform(-327, 386)
                    ll = rd.uniform(41, 741)
                    blade(
                        (x0, y0),
                        (x0 + ll, y0 + rd.uniform(-19, 23)),
                        rd.uniform(1, 66) * 4.4 * v * (1 - 0.97 * v),
                        "11151c" if i % 4 else WH,
                        min(0.91, 1.33 * v),
                        4,
                    )
    with plane(s, 3):
        dust(s, 241, 744, 0.87, 0.82, 0.74, "ffffff", 2.04, -41)
        halo(s, 1191, 157, 617, "ebf6ff", 0.23, 0.77, 0.11)
    s.blur(-21 * v, -81 * v, -0.074 * v, -0.8 * v, 563, 353)


def breakcrown(q):
    # The bowed head presents the crown. Undercut recedes first,
    # revealing the orbit before the following frontal key.
    from locks7 import rear, Hair

    t = p.F
    k = sm(2377, 2383, t)
    tip = sm(2385.1, 2387.49, t)
    with onhead(q):
        if tip > 0.11:
            with tr(0, 112 - 47 * tip, 1.01, 0, 0.36 + 0.31 * tip):
                draw(
                    "M-87 -54L85 -61 80 1 55 64 17 86 -18 83 -62 53 -81 7Z",
                    grad(0, -36, 4, 66, K, D36, D64, D90),
                    K,
                    1.94,
                )
                for d in (-1, 1):
                    with tr(39 * d, 17, d, -6 * d, 1):
                        draw("M-26 2Q-7 -9 24 -7Q8 8 -17 6Z", WH, K, 1.68)
                        oval(1, -1, 6.8, 6.4, D180, K, 0.99)
                        oval(1, -1, 2.23, 2.46, DARK)
                        cuts((-26, 3, 28, -9, 2.24, -9), (-26, -4, 26, -18, 2.68, -7))
                        teeth((9, 7), (26, -5), 11, -31, 9, 0.79, K)
                        teeth((-12, 18), (6, 12), 5, -60, 9, 0.73, D36)
                slash((-8, 37), (6, 39), -2.0, 1.71, K)
                slash((-18, 56), (19, 54), -2.0, 1.84, K)
        s0 = 0.916 + 0.019 * k
        with tr(0.4 + 6.2 * tip, 4.0 - 25 * tip, s0, 173 + 7.9 * k, 0.877 - 0.41 * tip):
            rear(True, -q.wind, -0.24, 0.23)
        if tip > 0.01:
            H = Hair(True, q.wind, 0.49, 0, 1)
            with tr(0, 0, 1.0, 0, 0.74 + 0.26 * (1 - tip)):
                for j in range(14):
                    x = (j - 6.5) * 11
                    H.lock(
                        (x * 0.67, -21 - 27 * tip),
                        (x, 59 - 41 * tip),
                        (
                            x * 1.19 + 7 * sin(j * 6.12),
                            115 - 66 * tip + 8 * sin(j * 2.31) - abs(x) * 0.51,
                        ),
                        8,
                        0.6,
                        0.82,
                        H.base,
                        71 + j,
                    )


def arrestmist(s, b, t):
    # Two separate curls peel back from the heels; the center stays dark.
    for j in range(2):
        d = 2 * j - 1
        on = sm(2381.5 + 0.17 * j, 2382.77 + 0.16 * j, t)
        h = sm(2382, 2387.1, t)
        if not on:
            continue
        x, y = b.sole(j, 15, 40)
        z = on * (1 - 0.55 * h)
        for i in range(6):
            v = i / 5
            px = x + d * (23 + 17 * i + 11 * h + 12 * sin(i * 0.76 + 2 * h))
            py = y + 13 + 42 * i + 31 * h
            a0 = (0.94 - 0.54 * v) * z
            cloud(
                px,
                py,
                91 + 23 * h,
                a0,
                "67747a",
                "fffff8",
                154 + j * 6 + i,
                -17 + 35 * i - 29 * h * d,
                0.55 + 0.38 * v,
            )
            cloud(
                px - 14 * d,
                py - 15,
                43 + 31 * h,
                0.84 * a0,
                "bfc7bd",
                "fffdf0",
                301 + i - 3 * j,
                61 * i + 73 * h * d,
                0.66,
            )
        for i in range(7):
            dx = d * (12 + 13 * i)
            blade(
                (x + dx * 0.7, y - 1 + 11 * sin(i)),
                (x + dx * 1.12 + d * 58, y + 116 + 93 * h + 41 * cos(i)),
                1.11 + sin(i),
                WH,
                0.31 * z,
            )


def foldedboots(q):
    # Frontal foreshortening. The folded shins are completely behind the knees.
    for j in [0, 1]:
        a = q.where(q.legs[j].knee)
        with tr(*a, 2 * j - 1, 3 if j else -3, 1):
            draw(
                "M-62 -1Q-63 21 -65 31L-58 54 -53 63 -44 68 -31 75 -9 77 0 80 28 75 47 64 59 48 64 29 59 4 46 -8 51 11 39 7 35 14 29 8 20 15 5 5 -6 12 -15 3 -27 9 -45 -2 -55 2Z",
                grad(-54, 3, 39, 76, D110, D180, D200, D180, D110, D64),
            )
            draw(
                "M-60 2L-48 23 -49 3 -41 16 -34 15 -41 18 -21 36 -35 30 -23 45 -32 38 -16 51 3 55 -13 42 24 53 32 48 15 34 41 43 41 32 49 11 55 34 49 58 18 70 5 66 -4 68 -10 65 -33 64 -49 51 -59 31Z",
                D140,
            )
            draw(
                "M-65 9L-47 28 -57 24 -36 42 -44 39 -28 54 -37 54 -11 67 -31 65 -56 51 -44 64 -17 76 -31 75 -53 63 -65 31 M64 33L56 54 34 70 40 61 25 67 40 56 29 58 45 46 44 52 55 29Z",
                D64,
            )
            sl(
                "M-64 13L-65 33 -59 52 -52 62 -29 75 -12 76 0 80 26 75 42 67 M56 53L64 31 60 9",
                DARK,
                2.43,
            )
            cuts(
                (-59, 0, -31, 24, 2.67, 5),
                (-49, 9, -1, 31, 2.53, 8),
                (-58, 30, -31, 51, 2.1, 7),
                (58, -3, 20, 29, 2.6, -13),
                (49, 23, 11, 36, 1.27, -6),
                (-61, 43, -13, 70, 2.02, 13),
                (-42, -1, -14, 16, 1.82, 3),
                (36, 57, 53, 43, 2.08, 3),
            )
            teeth((-63, 10), (-53, 39), 24, 40, 16, 1.09, D36, 0.92, 31)
            teeth((57, 22), (44, 48), 23, 144, 9, 1.11, D36, 0.82, 91)
            teeth((-28, 68), (21, 74), 23, -136, 14, 0.82, DARK, 0.73, 56)
            lightpen(
                "M-43 12L-38 23 -17 31 M-38 34L-19 51 M-20 18L-9 19 M33 25L49 15 52 12 M18 39L27 37 M55 54L63 33 61 20",
                1.9,
            )
