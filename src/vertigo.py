"""第 5 幕 ｜ 术式过载、红色巷道、血迹与阴影等分镜。"""

import paint as p
import random
import rotation as rotink
from PIL import Image as I
from blocking import gojo_pose, keyact
from celluloid import castface, dust, gradekey
from choreo import put
from copy import copy as shallow
from hell import cardinal, frontprayer, prayer
from highstreet import redavenue
from lens import cel, finish_frame, plane
from math import cos, sin
from noir import K, scratch
from paint import blade, cl, clip, draw, fill, glow, grad, layer, off, oval, pulse, sm, tr
from pavement import centeractor
from pencil import join, sl, slash, taper, teeth
from violet import ash
from weather import halo, iceflare


def dissolve(s, A, B, u):
    if u <= 0.003:
        A(s)
        return
    if u >= 0.997:
        B(s)
        return
    other = shallow(s)
    other.planes = [None] * 4
    other.light = []
    B(other)
    im1 = finish_frame(other)
    A(s)
    last = s.final

    def mixexposure(im, sc):
        return I.blend(last(im, sc) if last else im, im1, u)

    s.final = mixexposure


def onhead(q):
    return tr(*q.skull(), q.s * q.d * q.headscale, q.a + q.d * q.head[2], q.s * q.headscale)


def streaks(q, pitch, black="08070a", amount=1.0, seed=888, spill=1, wipe=0):
    if amount < 0.005:
        return
    from inkhead import Planes

    d, z, h = rotink.refer(q, pitch)
    F = Planes(True, z, h, 0, 0.75)
    # The film runs from either nostril to the upper lip and breaks
    # into hanging droplets. Tracks the tilted head, thinning after the wipe.
    nx, ny = F.nostrils
    mx, my = F.lipx, F.lipy
    k = cl(amount * (1.0 - 0.79 * wipe))
    rd = random.Random(seed)
    with onhead(q), tr(0, 0, d, 0, 1):
        with clip(F.projection()):
            with layer(k):
                for s0 in (-1, 1):
                    a = off((nx, ny), s0 * (8 + 2.8 * z), -3.0)
                    b = off((mx, my), s0 * (11 - 3 * z), 0.06)
                    c = off(F.chin, s0 * (13 - 3 * z) + 2.23, z * 3.0)
                    slash(off(a, -5, 0), off(a, 4, 1.41), -2.9, 2.5, black)
                    draw(
                        join(
                            off(a, -3.41, 0),
                            off(a, 3.94, -1),
                            off(a, 4.4, 6),
                            off(a, 2.4, 4.65),
                            off(b, 5.4, 1),
                            off(b, 3.4, -1),
                            off(b, -3, 2),
                            off(a, -2.4, 7),
                        ).close(),
                        black,
                        o=spill,
                    )
                    taper(off(a, -1.71, -0.13), off(c, -2.19, 1.3), 5.27, black, spill, s0 * 4.11, 1.04)
                    taper(off(b, -3.0, 3.84), off(c, -3.9, 1.3), 4.71, black, spill, 0.11 * s0, 2.26)
                    sl(join(off(a, -0.64, 0.63), (*off(b, 1.0, 4), *c)), "804248", 1.06, 0.68 * spill)
                    teeth(off(a, -5.1, -1.2), off(a, 3.51, -3.15), 11, 94, 8, 0.78, K, 0.91, 3171 + s0)
                    scratch(*off(b, 2, 7), 7, 73, 8, 0.76, 1.22, 2.0, K, 0.81, 6732 + s0)
                if 2017 <= p.F < 2060:
                    draw(
                        join(
                            (nx - 11, ny - 7),
                            (nx + 1, ny - 2),
                            (nx + 9, ny - 11),
                            (mx + 5, my - 7),
                            (mx + 15, my - 2),
                            (mx - 8, my),
                            (mx - 4, my - 9),
                        ).close(),
                        black,
                    )
                for j in range(154):
                    m = rd.choice((-1, 1))
                    x = rd.gauss(11 + 12 * wipe, 8 + 9 * wipe) * m
                    y = rd.gauss(17, 22)
                    if not (-10 < y < 69 and abs(x) < 48 - z * m * 23):
                        continue
                    w = rd.uniform(0.22, 1.53)
                    a = off((nx, ny), x, y)
                    blade(
                        a,
                        off(a, rd.uniform(-1.03, 1.33), rd.uniform(1, 4.67) * w),
                        w,
                        black,
                        rd.uniform(0.61, 1.0),
                        0.27,
                    )
                    if j % 4 == 0:
                        oval(*a, w, w * 0.83, black, o=0.86)
                if wipe > 0.02:
                    for j in range(16):
                        a = off((mx, my), rd.uniform(-29, -9), rd.uniform(-11, 7))
                        blade(
                            a,
                            off(a, -rd.uniform(24, 81), -24 * rd.random()),
                            rd.uniform(0.56, 2.37),
                            black,
                            cl(0.23 + 0.7 * wipe),
                            1.41,
                        )
        if spill > 0.7 and 1985 <= p.F < 2002:
            for j in range(3):
                a = off(F.chin, (j - 1) * 9.7, -1.98)
                b = off(a, 3 + 3 * sin(j), 13 + 6 * cos(j * 2.11) + 3 * sin(7 * p.T))
                blade(a, b, 1.43, black, k)
                oval(*b, 1.34, 1.81, black, o=k)


def leadpt(s):
    t = s.F
    u = sm(1985, 1987)
    v = sm(1989, 1992)
    z = sm(1986.1, 1987.5)
    s.lens(0, 0, 1, 1.3 * (1 - u), 0.41)
    s.vign = 0.086
    s.tone = 0.14
    s.grain = 0.43
    s.bloom = 0.25
    s.edge = 0.59
    s.blur(71 * (1 - u), -69 * (1 - u), 0.111 * (1 - u), -4 * (1 - u), 678, 298)
    with plane(s, 0):
        fill("fffefa")
    with plane(s, 1):
        dust(s, 73, 126, 1.4, 0.41, 0.47, "545756", 1.26, -24)
    with plane(s, 2):
        import stagger

        stagger.whiteshock(s, u, v, z)
        fill(grad(11, 273, 831, 247, ("0e0d17", 0.34), ("252730", 0.07), ("11111c", 0)))
        glow(1236, 694, 501, "fffeff", 0.73, 461)
    with plane(s, 3):
        halo(s, 1314, 592, 356, "fffdfa", 0.69, 0.72, 0.38)
        if t > 1989:
            iceflare(s, 817, 384, 536, 0.21 * v, "f6fff8", 521, 1, 0.12)
    if 1987 <= t < 1990:
        s.light = []
        s.bloom = 0
        s.edge = 0
        s.tone = 0.11
        s.negative = (0, 108, 1.12, t < 1989)


# 镜头 100 · 术式过载。60 fps 第 3970 至 4003 帧。专用原画见 stagger.py。
def stunned(s):
    dissolve(s, leadpt, ravine, sm(1996, 2002))


def ravine(s):
    t = s.F
    u = sm(1996, 2015)
    v = sm(2009, 2017)
    s.lens(1 - 33 * u, 11 - 34 * u, 1.022 + 0.071 * u, -1.47 + 1.54 * u, 0.64)
    s.vign = 0.26
    s.tone = 0.21
    s.edge = 0.61
    s.grain = 0.41
    s.bloom = 0.23
    s.midblur = 1.39
    s.bgblur = 1.72
    s.soft = 3.67 * pulse(2006.18, 1.07) + 1.13 * pulse(2001.3, 1.89)
    redavenue(s, u)
    with plane(s, 1):
        glow(1141, 382, 296, "ff0921", 0.37, 249)
        with cel(0.69, 4.1):
            oval(727, 562, 93, 24, "080008")
        q = prayer(728 + 12 * u, 417, 0.238 + 0.014 * u, a=1.66, bodyyaw=-0.21, wind=61 - 17 * u)
        q = put(q, rag=0.24)
        keyact(
            s,
            q,
            key=gradekey("cypress", "sunset", 0.27),
            rim="ffebde",
            edge=2.61,
            shade=0.06,
            side=1,
            op=0.81,
            smile=0.59,
            blue=0.13,
            power=0.38,
            extra=frontprayer,
        )
    with plane(s, 2):
        yy = 337 + 27 * u + 4 * sin(t * 0.64)
        q = gojo_pose(
            (478 - 69 * u, yy, 1.31, 0.43, 432 - 79 * u, 599 + 27 * u, 13),
            (497 - 82 * u, yy - 86, -13, 2, 1.01),
            (281 - 71 * u, 521, 284 - 73 * u, 692, 1.0, 175, "drop", 0),
            (665 - 69 * u, 543, 614 - 75 * u, 741, 1.02, 197, "drop", 2),
            (182 - 76 * u, 877, 143 - 76 * u, 1204, 1, 0.98, -1),
            (693 - 76 * u, 781, 757 - 76 * u, 1053, 16, 1.0, 1),
            back=True,
            wind=51 - 19 * u,
            twist=4,
            seat=-0.54,
            rag=0.68,
            tail=((-31, 23), (-94, 6), (-197, 36), (-271, 156)),
        )
        q = centeractor(put(q, wide=1.13), 474 - 91 * u, 494 + 26 * u, 0.88)
        keyact(s, q, key=gradekey("cypress", "under", 0.21), edge=3.7, shade=0.17, side=1, rim="f4c5ba")
        fill(grad(541, 763, 544, 441, ("380413", 0.33), ("2a040d", 0)))
    with plane(s, 3):
        dust(s, 149, 741, 0.81, -0.51, 0.41, "ff6743", 1.26, 62)
        ash(s, 37, 88, 0.76, 1, "14020a", 0.71)


# 镜头 101 · 红色巷道。60 fps 第 4004 至 4033 帧。
def alley(s):
    dissolve(s, ravine, nadir, sm(2011, 2017))


def nadir(s):
    t = s.F
    u = sm(2011, 2026)
    v = sm(2017, 2025)
    s.lens(0, 3, 1.0 + 0.051 * u, 1.21 - 0.64 * u, 0.33)
    s.grain = 0.51
    s.vign = 0.39
    s.edge = 0.52
    s.tone = 0.21
    s.bloom = 0.16
    s.soft = 3.31 * pulse(2019.36, 1.73)
    cardinal(s, 1, 0, 534, 547, 937)
    with plane(s, 1):
        glow(514, 502, 497, "ff1934", 0.46, 341)
        ash(s, 52, 356, 1.23, -1, "070106", 0.44)
    with plane(s, 2):
        x = 694 - 24 * u
        y = 282 - 16 * u + 6 * sin(t * 0.34)
        q = castface(
            s,
            True,
            x,
            y,
            3.26,
            4 - 6 * v,
            0.029,
            torso=-0.09,
            wind=-23 + 18 * v,
            rag=0.69,
            headtilt=2,
            key=gradekey("cypress", "scarlet", 0.31),
            rim="fff4de",
            edge=4.35,
            side=1,
            shade=0.13,
            op=0.03 + 0.13 * v,
            gaze=0.21,
            pitch=0.91,
            smile=-0.29,
            fury=0.69,
            say=0.01,
            eyes=False,
            power=0.0,
        )
        streaks(q, 0.91, "080108", amount=0.94, spill=0.65)
        with onhead(q):
            from inkhead import Planes

            with clip(Planes(True, 0.029, 0.91).projection()):
                fill(
                    grad(
                        1,
                        -81,
                        -2,
                        63,
                        ("030105", 0),
                        ("080204", 0.87),
                        ("110202", 0.98),
                        ("180513", 0.33),
                    )
                )
                teeth((-84, -16), (-59, 3), 42, 81, 14, 1.1, "08030b", 0.77)
        fill(grad(682, -13, 650, 541, ("10000a", 0.25), ("100108", 0.24), ("2d050c", 0)))
    with plane(s, 3):
        fill(grad(626, 751, 648, 592, ("210110", 0.44), ("18010d", 0)))
        dust(s, 89, 141, 0.71, -0.72, 0.31, "ffb9a1", 1.11, 52)


# 镜头 102 · 血迹与阴影。60 fps 第 4034 至 4049 帧。专用原画见 stagger.py。
def blood(s):
    dissolve(s, nadir, overture2, sm(2023, 2027.6))


def overture2(s):
    t = s.F
    u = sm(2023, 2032)
    s.lens(2, 1, 1.0 + 0.037 * u, -2.36 + 2 * u, 0.43)
    s.vign = 0.46
    s.grain = 0.47
    s.tone = 0.21
    s.edge = 0.54
    s.bloom = 0.26
    cardinal(s, 0.91, 0, 416, 682, 521)
    with plane(s, 1):
        fill(grad(177, 352, 1195, 361, ("060103", 0.31), ("010004", 0.95)))
        glow(671, 462, 556, "ef1223", 0.56, 499)
    xp, yp, z = 388 - 27 * u, 544 - 123 * sm(2026, 2029), 3.61 + 0.36 * u
    with plane(s, 2):
        import hushking

        hushking.omen(s, u)
        with tr(0, 0, 1280 / 475):
            hushking.vow(t)
        fill(grad(1124, 389, 1179, 731, ("0f010b", 0), ("100410", 0.64)))
    with plane(s, 3):
        dust(s, 73, 891, 0.79, 1.12, 0.53, "ff7767", 1.11, -71)
        fill(grad(1092, 393, 1342, 329, ("0d0109", 0), ("070107", 0.75)))


# 镜头 103 · 宿傩的回应。60 fps 第 4050 至 4063 帧。专用原画见 hushking.py。
def counterpart(s):
    dissolve(s, nadir, overture2, sm(2023, 2027.6))
