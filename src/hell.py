"""第 4 幕 ｜ 闯入神龛、斩线开门、交错斩网等分镜。"""

import paint as p
import random
from arms import A
from blocking import gojo_pose, blastgust, keyact
from celluloid import dust, gradekey
from choreo import pose, put
from concrete import rip
from energy import boltpaths
from ensemble import incantpose, palms
from figure import sukuna_rig
from functools import lru_cache
from lens import cel, plane
from math import cos, floor, sin
from metropolis import perspective
from noir import WH
from paint import (
    blade,
    cl,
    draw,
    fill,
    glow,
    grad,
    line,
    off,
    oval,
    polar,
    pulse,
    rad,
    seg,
    sm,
    tint,
    tr,
)
from pencil import join, sl, slash, teeth
from performers import focuspt
from reliquary import inkgate
from scenery import savebrush, setup
from studio import track
from violet import ash
from weather import cloud, grit, texturize


def cardinal(s, glory=1, alt=0, x=697, y=761, r=1044, ink="ff0412"):
    with plane(s, 0):
        if alt == 0:
            fill(grad(0, -38, 11, 736, "110001", "490606", "9b0c09", "dc0e09", "d00606"))
            fill(rad(x, y, r, (ink, 0.51), ("880010", 0.07), ("140103", 0.51)))
        if alt == 1:
            fill(grad(0, -38, 11, 736, "170002", "64000a", "ae000a", "ef020a", "ff0105"))
            glow(x, y, r, "ff0011", 0.56 * glory, 0.73 * r)
        if alt == 2:
            fill(grad(0, -16, 38, 758, "100003", "370409", "670a0c", "a2170c", "d8240c"))
            glow(x, y, r, "ff1016", 0.33 * glory, 0.71 * r)
        texturize(s, 0.071, 4)
        dust(s, 161, 32, 0.92, 0.89, 0.26, "ff978e", 2.4, -77)


def web(s, n=8, k=1, seed=1209, x=575, y=367, spread=1, dur=3.1, thin=1, mono=0, front=1, mask0=None):
    # Blades drawn as two straight tapers sliding through a common line. They do not
    # change angle randomly every frame. A cut lasts 3-5 original exposures.
    if k < 0.01:
        return
    for j in range(n):
        v = (s.F - 1729.33) / dur + j * 0.618
        p0 = int(floor(v))
        v -= p0
        r = random.Random(j * 17427 + seed * 39 + p0)
        a = r.choice([-1, 1]) * r.uniform(16, 78)
        px, py = x + r.gauss(0, 281 * spread), y + r.gauss(0, 158 * spread)
        direction = r.choice((-1, 1))
        w = r.uniform(2.1, 6.31) * thin
        a += r.choice((0, 0, 0, 3)) * v
        alpha0 = k * cl((1 - abs(v - 0.49) * 2.0) * 4.6)
        if mask0 and mask0(px, py):
            continue
        strong = (j + p0) % 3 == 0
        with tr(px, py, direction, a, direction):
            start = 1754 * v - 1929
            end = start + 1794
            if j % 2:
                end += 327
            if mono == 1:
                seg(start, 0, end, 0, WH, w * 0.74, alpha0)
                continue
            if strong:
                blade((start, 0), (end, 0), w * 3.71, "ff7887", alpha0 * 0.29)
                blade((start, 0), (end, 0), w * 1.78, "fffafe", alpha0)
            else:
                blade((start, 0), (end, 0), w * 3.63, "68030f", alpha0 * 0.73)
                blade((start, 0), (end, 0), w * 2.61, "fed6d6", alpha0)
                blade((start, 0), (end, 0), w * 1.71, "010002", alpha0)
            q = end - 113 * (v + 0.19)
            blade((q - 156, 0), (q + 106, 0), w * 0.71, WH, alpha0)
            if j % 5 == 1:
                glow(q, 0, 128, "ff0c25", 0.41 * alpha0, 29)
                glow(q, 0, 37, "fffffc", 0.79 * alpha0, 4.31)
                if front:
                    focuspt(s, q, 0, 71, "ff9ba7", 0.34 * alpha0, 0.61, 0)


def nibburst(s, x, y, z=1, k=1, seed=242, col="040004", rays=269, rmax=392, high=None):
    # Solid triangular nibs, satellites, splayed brush. Lock the seed to 15 Hz cels.
    if k < 0.002:
        return
    t = s.F
    rd = random.Random(seed)
    with tr(x, y, z):
        for j in range(rays):
            ang = rd.gauss(-133, 67) if j % 2 == 1 else rd.uniform(0, 360)
            delta = (t * 0.137 + rd.random() + rd.random() * 0.09 * sin(t * 0.8 + j)) % 1.0
            rho = rmax * rd.uniform(0.19, 1.39) * delta**0.94
            d = rd.paretovariate(1.28)
            w = cl(d, 0.56, 9.51) * rd.uniform(0.83, 3.66) * (1 - delta**2)
            w = max(0.41, w)
            l = w * rd.uniform(1.1, 4.71)
            ax, ay = polar(rho, ang)
            c = high if high and j % 13 == 1 else col
            if j % 5:
                blade((ax, ay), off((ax, ay), *polar(l, ang + 6.3)), w, c, k, w * 0.33)
                if j % 4 == 1:
                    oval(ax, ay, w * 0.46, w * 0.6, c, o=k)
            else:
                with tr(ax, ay, w * 0.076, ang):
                    draw(
                        "M-4 0L9 -5 3 -11 17 -7 31 -14 28 -6 46 -11 39 2 62 12 33 8 21 14 10 7 3 11 0 4Z",
                        c,
                        o=k,
                    )
                    oval(44, -19, 6, 4, c, o=k)


def darkshrine(s, x, y, z, ang=0, gain=1):
    # Keep the register marks between layers registered at the long camera move.
    with cel(
        1,
        0,
        ("000002", "180d19", "462636", "986573", "bc8a8c", "f6d6bc")
        if gain > 0.5
        else ("000103", "07040b", "090712", "180e18", "392228", "ae7971"),
    ):
        inkgate(s, x, y, z, ang)
    with tr(x, y, z, ang):
        fill(grad(-47, -361, 0, 153, ("010001", 0.41), ("060002", 0), ("160313", 0.1)), 0.55)


def gatestride(s, t, black):
    v = sm(1702, 1712, t)
    drift = sm(1711, 1721, t)
    xx, yy, z = track(
        1702,
        (-1045, 313, 1.98),
        1705,
        (-174, 307, 1.33),
        1708,
        (221, 254, 0.95),
        1712,
        (323, 244, 0.82),
        1719,
        (385, 245, 0.76),
        1725,
        (405, 241, 0.77),
        1749,
        (422, 259, 0.776),
        1755,
        (597, 271, 0.82),
        1757,
        (1044, 338, 0.91),
        f=t,
    )
    q1 = gojo_pose(
        (371, 233, 0.84, 0.53, 361, 414, -19),
        (412, 168, 19, 2, 0.98),
        (205, 288, 161, 436, 1.11, 182, "drop", 2, -1),
        (529, 323, 477, 226, 1.0, -12, "sign", 2, 1),
        (208, 547, 133, 731, 6, 1.0, -1, 1.1),
        (583, 486, 623, 666, -4, 1.0, 1, 1.29),
        twist=-16,
        seat=0.48,
        wind=-111,
        back=True,
    )
    q2 = gojo_pose(
        (382, 237, 0.81, -0.42, 358, 434, 4),
        (436, 172, 16, 2, 1.04),
        (196, 283, 152, 421, 1.17, 194, "drop", 2, -1),
        (529, 337, 511, 207, 1.0, -17, "sign", 2, 1),
        (171, 553, 145, 688, 1, 1.0, -1, 1.17),
        (529, 567, 658, 702, 11, 1.11, 1, 1.33),
        wind=-67,
        twist=-9,
        seat=0.14,
        back=True,
    )
    q3 = gojo_pose(
        (373, 257, 0.84, -0.19, 331, 435, 11),
        (398, 174, 34, 2, 1.06),
        (229, 316, 179, 432, 1.08, 201, "talon", 2, -1),
        (537, 314, 588, 413, 1.11, 151, "fist", 2, 1),
        (161, 549, 101, 716, -3, 1.05, -1, 1.19),
        (523, 567, 634, 719, 11, 1.19, 1, 1.27),
        wind=-105,
        twist=-4,
        seat=0.13,
        back=True,
    )
    q = pose(1702, q1, 1714, q2, 1720, q2, 1724, q3, 1736, q3, 1754, q3, f=t, lead=0.36, drag=0.68)
    w = sm(1720, 1726, t)
    q = put(
        q,
        x=xx - 46 * v + 8 * w * sin(t * 2.16),
        y=yy + 11 * v + 4 * w * sin(t * 0.63),
        s=z,
        a=q.a + 1.4 * w * cos(t * 1.71),
    )
    if black:
        nibburst(s, xx, yy + 78, 0.85, 0.99, 771, "010001", 342, 454)
        nibburst(s, xx + 17, yy + 146, 1.24, 1.0, 1624, "000001", 181, 339)
        keyact(s, q, key="#010002", rim=None, eyes=False, edge=0)
        nibburst(s, xx, yy + 27, 0.93, 0.83, 471, "010001", 79, 423)
    else:
        keyact(
            s,
            q,
            key=gradekey("cypress", "shade", 0.41) if t < 1721 else "milk",
            rim="ffede6",
            edge=3.61,
            side=1,
            shade=0.13,
            blue=0.0,
        )
    return q


def shrinehunt(s):
    t = s.F
    u = sm(1702, 1712)
    v = sm(1711, 1725)
    w = sm(1752.5, 1757)
    black = t >= 1728
    s.lens(
        -44 * (1 - u) + 11 * v - 33 * w, 3 + 4 * u, 1.01 + 0.04 * (1 - u), -1.76 + 0.91 * u, 0.73, 2.38
    )
    s.grain = 0.58
    s.edge = 0.64
    s.vign = 0.28
    s.tone = 0.23
    s.bloom = 0.164
    s.blur(-86 * (1 - u) + 78 * w, 31 * (1 - u), -0.084 * (1 - u), 0, 521, 334)
    if t < 1721 or t >= 1728:
        cardinal(s)
    if 1721 <= t < 1723 or 1726 <= t < 1728:
        if not 1721.96 <= t < 1723 and not 1726 <= t < 1727:
            s.base = "000000"
            return
        with plane(s, 1):
            fill("000001")
            if t < 1723:
                web(s, 22, 1.0, 531, 583, 411, 0.76, 4.18, 0.74, 1)
                sl(
                    "M356 164L381 171 411 157 437 156M441 176L472 187 475 191 M222 451L237 428M523 321L538 331",
                    "b0b4b8",
                    1.4,
                )
            else:
                with tr(520, 381):
                    rd = random.Random(419)
                    for i in range(11):
                        a = rd.randint(0, 360)
                        with tr(0, 0, 1, a):
                            draw(
                                [(-617, -14), (861, -186), (967, 4), (-761, 1)],
                                grad(-626, 2, 819, -2, "010002", "000000", "404347"),
                                o=0.67,
                            )
        s.bloom = 0
        s.grain = 0.16
        s.edge = 0.0
        return
    if t >= 1723 and t < 1726:
        with plane(s, 0):
            fill("010105")
    with plane(s, 1):
        x, y, z = track(
            1702,
            (2174, 592, 1.86),
            1705,
            (1611, 486, 1.42),
            1708,
            (1341, 432, 1.32),
            1715,
            (1112, 397, 1.13),
            1720,
            (997, 409, 1.039),
            1728,
            (1008, 426, 1.04),
            1754,
            (961, 421, 1.08),
            1757,
            (762, 446, 1.26),
        )
        darkshrine(s, x - 48 * u, y - 13 * u, z * (1 - 0.16 * u), -3.1, 1.0)
        ash(s, 163, 1722, 3.0, 1, "070009", 1.3)
        fill(grad(0, -52, 0, 332, ("020004", 0.52), ("000000", 0.0)), 0.88)
    with plane(s, 2):
        q = gatestride(s, t, black)
        if t >= 1723:
            web(s, 7 if t < 1738 else 6, 1.0, 31, 488, 371, 0.89, 2.39, 0.79)
            if t < 1727:
                blastgust(s, (441, 447), WH, 0.73, 0.59, 811)
        if t >= 1720 and t < 1721:
            seg(-114, -19, 817, 444, "fffced", 2.7)
            seg(737, -24, 535, 373, WH, 1.0)
    with plane(s, 3):
        if t < 1721:
            ash(s, 58, 6117, 3.11, -1, "090007", 1.61)
            dust(s, 236, 391, 0.77, 1.61, 0.53, "f04f31", 1.23, -86)
        else:
            web(s, 2 if t < 1736 else 1, 1.0, 991, 609, 272, 1.0, 2.94, 0.91)
        fill(grad(0, 754, 3, 549, ("00010a", 0.66), ("020208", 0)), 0.91)
    if 1723 <= t < 1726:
        s.tone = 0.03
        s.bloom = 0.0
        s.vign = 0.16
        s.light = []
        s.edge = 0.13
        s.negative = (0, 61 if t < 1725 else 233, 7.4, t >= 1725)
        s.blur(0, 0, track(1723, 0.264, 1724, 0.12, 1725, 0.232), -0.39, 517, 357)
    if 1728 <= t < 1731:
        s.tone = 0.05
        s.bloom = 0.0
        s.vign = 0.05
        s.light = []
        s.edge = 0.0
        s.negative = (0, 159, 1.31, 1)
        s.white = 0.081


# 镜头 080 · 闯入神龛。60 fps 第 3404 至 3441 帧。
def incursion(s):
    shrinehunt(s)


# 镜头 081 · 斩线开门。60 fps 第 3442 至 3455 帧。
def bloodgate(s):
    shrinehunt(s)


# 镜头 082 · 交错斩网。60 fps 第 3456 至 3513 帧。
def lattice(s):
    shrinehunt(s)


@lru_cache(3)
def courtplate(cs=0, seed=328):
    # Pitted fired brick, drawn once in the plane of the floor.
    r = random.Random(seed)
    w, h = 1536, 1536
    with savebrush():
        b = setup(w, h, 1.0)
        c0, c1, c2, c3 = [
            ("370106", "610008", "9b080b", "dc170d"),
            ("180501", "491916", "964532", "e89364"),
            ("080408", "170e0e", "4f3731", "956344"),
        ][cs]
        fill(c0)
        for i in range(17):
            for j in range(17):
                x = -32 - 48 * (i % 2) + j * 96
                y = -47 + i * 96
                cc0 = tint(c1, c2, r.uniform(0.19, 1))
                ink0 = draw(
                    [(x + 1, y + 1), (x + 94, y), (x + 95, y + 94), (x, y + 96)],
                    grad(x, y, x + 61, y + 112, tint(cc0, c3, 0.18), cc0),
                    c0,
                    0.91,
                )
                seg(x + 3, y + 3, x + 93, y + 2, c3, 1.2, 0.53)
                seg(x + 3, y + 4, x + 1, y + 95, c3, 0.94, 0.38)
                for n in range(11):
                    xx = x + r.uniform(0, 95)
                    yy = y + r.uniform(0, 95)
                    blade(
                        (xx, yy),
                        (xx + r.uniform(-2, 11), yy + r.uniform(0.76, 5)),
                        r.uniform(0.61, 2.33),
                        r.choice((c3, c0, c0)),
                        r.uniform(0.22, 0.61),
                    )
                if r.random() < 0.24:
                    pt0 = (x, y + r.uniform(0, 38))
                    q0 = (x + r.uniform(34, 87), y + r.uniform(33, 87))
                    line(boltpaths(pt0, q0, seed + j + i * 33, 0.102, 3), c0, 1.14, 0.84)
                    teeth((x + 1, y + 2), (x + 41, y + 1), 16, 61, 11, 1.1, c0, 0.83, i * 71 + j)
        return grit(None, b.convert("RGB"), 0.41, 73, 57, 1.0, "overlay").convert("RGBA")


def courtyards(s, x=615, y=364, z=1.0, a=0, key=0, ratio=1, seed=328, far=0.55):
    # view trapezoid; x,y is center of the projection box
    with tr(x, y, z, a, z * ratio):
        q = [(-1432 * far, -512), (1432 * far, -512), (1553, 922), (-1553, 922)]
        fill(("520106", "2a0b09", "0b070c")[key])
        perspective(courtplate(key, seed), q)
        fill(
            grad(
                -8, -491, -8, 531, ("0e0000", 0.81), ("270207", 0.38), ("320907", 0), ("340207", 0.23)
            ),
            0.72,
        )
        if key == 0:
            fill(rad(0, 43, 872, ("ff0307", 0.24), ("710004", 0.27), ("190106", 0.53)))


def roofpoles(s, x=677, y=612, z=1, a=-21):
    with tr(x, y, z, a):
        dark = "170a0e"
        draw(
            [(-842, 0), (393, 0), (872, 524), (-938, 572)],
            grad(-10, 0, 7, 447, "77362b", "1a0912", "030204"),
            dark,
            3.4,
        )
        for i in range(23):
            x0 = -968 + i * 61
            y0 = 19 * sin(21 * i)
            with tr(x0, y0, 1, -6 + 2 * sin(i * 4.6)):
                draw(
                    "M-29 6Q-27 -32 1 -32Q24 -31 23 -8 L46 476 -1 482Z",
                    grad(-24, 59, 24, 49, "be7960", "843628", "371014", dark),
                    dark,
                    2.41,
                )
                for j in range(5):
                    yy = 7 + j * 83
                    sl(join((-26 + 7 * j, yy), (4 + 6 * j, yy - 19, 27 + 6 * j, yy)), dark, 4.61)
                    slash((-26 + 7 * j, yy + 3), (27 + 6 * j, yy + 3), -19, 1.74, "dc8a67")
                    teeth(
                        (-18 + 7 * j, yy + 4),
                        (-2 + 7 * j, yy + 8),
                        27,
                        71,
                        7,
                        0.76,
                        dark,
                        0.71,
                        7 + j * 5,
                    )
                slash((-26, 3), (-1, 405), -6, 3.29, "a65441")
                slash((-27, -4), (16, -31), -11, 2.1, "ffd3ac")
        fill(grad(-11, -16, 5, 204, ("070307", 0), ("060307", 0.43), ("010104", 0.89)), 0.92)


def prayer(x, y, z, gojo=False, a=0, bodyyaw=0, front=True, high=0, rag=0, wind=-29):
    q = sukuna_rig(
        x,
        y,
        z,
        a,
        1,
        bodyyaw,
        head=(-3, -94, high, 1.11),
        view=0 if front else 2,
        back=not front,
        wind=wind,
        seat=0.1,
        rag=rag,
    )
    if front:
        q = incantpose(q, q.where((0, 17 if 1782 <= p.F < 1799 else 4)), 0.93 * z, a)
    else:
        q = put(q, arms=(A(-156, 123, -85, 91, 1, -3, "fist", 0), A(162, 141, 97, 67, 1, 4, "grip", 0)))
    return q


def frontprayer(q):
    with q.canvas():
        palms(0, 17 if 1782 <= p.F < 1799 else 4, 0.93, 0)


# 镜头 083 · 俯瞰领域。60 fps 第 3514 至 3563 帧。
def above(s):
    t = s.F
    u = sm(1757, 1767)
    v = sm(1764, 1781.3)
    s.lens(-54 * (1 - u), 16, 1.02, -2.7 + 2.7 * u, 0.71)
    s.vign = 0.34
    s.grain = 0.6
    s.tone = 0.26
    s.edge = 0.56
    s.bloom = 0.16
    s.blur(64 * (1 - u), 6, -0.031 * (1 - u), 1.73 * (1 - u))
    s.midblur = 1.31 * (1 - u)
    with plane(s, 0):
        courtyards(s, 716 - 278 * u, 381, 1.16, -4 + 2 * u, 0, 1.0, 917, 0.42)
        glow(634, 453, 773, "e11b15", 0.27, 527)
        texturize(s, 0.27, 412)
        fill(grad(640, 0, 623, 721, ("260104", 0.41), ("080102", 0), ("c91411", 0.21)))
    with plane(s, 1):
        x, y = track(
            1757,
            (899, 177),
            1758,
            (814, 149),
            1763,
            (572, 173),
            1768,
            (427, 183),
            1778,
            (411, 149),
            1782,
            (403, 145),
        )
        z = 0.4 - 0.017 * u + 0.008 * cos(t * 2.13)
        q = gojo_pose(
            (418, 191, 0.43, 0.13, 409, 264, 13),
            (437, 164, 17, 0.16, 1.09),
            (331, 212, 306, 273, 1.14, 201, "talon", 2, -1),
            (478, 228, 511, 296, 1.11, 155, "talon", 2, 1),
            (326, 333, 315, 387, -18, 1.04, -1),
            (507, 325, 579, 326, 6, 1.0, 1),
            wind=-92,
            twist=14,
            seat=0.29,
            rag=0.32,
        )
        q = put(q, x=x, y=y, s=z)
        with cel(0.78, 6.0):
            oval(x + 17, y + 158, 142, 42, "2c0003")
        nibburst(s, x, y, 0.51, 0.86, 517, "070105", 238, 347)
        keyact(
            s,
            q,
            key=gradekey("nightred", "sil", 0.32),
            shade=0.17,
            rim="8f4039",
            op=0.66,
            edge=1.6,
            power=0.24,
        )
        nibburst(s, x - 42, y + 55, 0.46, 0.87, 617, "020001", 123, 226)
        web(s, 3, 1.0, 498, 477, 219, 0.81, 2.68, 0.69)
    with plane(s, 2):
        x1 = 377 + 439 * u + 37 * v
        roofpoles(s, x1 - 86, 521 - 39 * u, 1.13, -24)
        q = prayer(
            x1,
            305 - 83 * u - 0.92 * v,
            0.95 + 0.034 * v,
            a=3.7,
            bodyyaw=0.41,
            front=False,
            high=1.4,
            wind=27,
        )
        keyact(
            s,
            q,
            key=gradekey("sunset", "cypress", 0.48),
            rim="ffb684",
            edge=2.67,
            blue=0.04,
            side=-1,
            shade=0.19,
        )
        fill(grad(738, 189, 730, 734, ("100606", 0), ("120506", 0.11), ("070006", 0.86)))
    with plane(s, 3):
        web(s, 5, 1, 812, 581, 376, 1.0, 3.49, 0.83)
        dust(s, 119, 46, 0.91, 1.7, 0.76, "fc7a62", 1.0, 17)
        ash(s, 41, 144, 3.0, 1, "0a0206", 0.61)


# 镜头 084 · 宿傩垂眸。60 fps 第 3564 至 3597 帧。
def sentry(s):
    t = s.F
    u = sm(1782, 1786.4)
    z = sm(1787, 1799)
    x, y, k = track(
        1782,
        (648, 533, 1.93),
        1785,
        (654, 469, 2.21),
        1790,
        (647, 408, 2.42),
        1794,
        (632, 343, 2.83),
        1796,
        (633, 261, 3.48),
        1798,
        (637, 112, 4.75),
        1799,
        (641, 66, 5.22),
    )
    s.lens(0, 0, 1.0, 0, 0.41)
    s.tone = 0.22
    s.grain = 0.43
    s.edge = 0.38
    s.vign = 0.43
    s.bloom = 0.21
    s.blur(0, -9 * s.arrive - 8 * sm(1793, 1798), 0.026 * s.arrive + 0.017 * sm(1794, 1798))
    with plane(s, 0):
        fill("010001")
    with plane(s, 1):
        web(s, 5, 0.91 * u, 141, 642, 317, 1.3, 4.36, 0.91)
        glow(700, 357, 531, "840e21", 0.067 * u)
    q = prayer(x, y, k, high=1.11, wind=7)
    with plane(s, 2):
        keyact(
            s,
            q,
            key=("000002", "120309", "361115", "781c2a", "d86361", "f6aea1"),
            body=False,
            op=0.13 + 0.46 * sm(1786, 1798),
            gaze=-0.13,
            pitch=0.43,
            fury=0.86,
            say=0.03,
            smile=0.41,
            blue=0.0,
            extra=frontprayer,
            power=0.23 * sm(1786, 1798),
            mark=0.61,
            fringe=0.11,
            shade=0.0,
            side=-1,
            rim="ffd7cb",
            edge=4.51,
        )
        fill(
            grad(
                611,
                y - 281,
                612,
                y + 174,
                ("000000", 0.89),
                ("020001", 0.48),
                ("100203", 0),
                ("020005", 0.25),
            ),
            0.93 - 0.24 * u,
        )
        fill(grad(611, 739, 612, 362, ("000001", 0.99), ("030106", 0)), 0.99 - 0.41 * u)
        fill(rad(x, y, 816, ("020103", 0), ("020001", 0.29), ("010002", 1)), 0.92)
        glow(x, y + 116, 221, "ff6855", 0.14 * sm(1792, 1798), 267)
    with plane(s, 3):
        web(s, 4, 0.83 * sm(1798, 1791), 911, 674, 351, 1.29, 4.1, 0.91)
        if t > 1794:
            s.mark(556 + 52 * z, y + 18, 111, "ff6142", 0.29 * sm(1794, 1799), 0.73, 381)
        dust(s, 81, 54, 0.91, 1.0, 0.33, "f19a81", 1.3, -81)
    s.fade = 0.19 * (1 - u)


def scarwarp(s):
    t = s.F
    ready = gojo_pose(
        (673, 183, 0.99, 0.05, 683, 437, -6),
        (657, 99, -4, -0.08, 1.07),
        (511, 311, 457, 441, 1.11, 191, "talon", 2, -1, 0.68),
        (837, 303, 883, 442, 1.03, 159, "talon", 2, 1, 0.71),
        (497, 587, 449, 781, -8, 1.05, -1),
        (875, 591, 923, 764, 7, 1.0, 1),
        wind=63,
        twist=4,
        rag=0.61,
    )
    prep = gojo_pose(
        (561, 257, 0.99, 0.53, 709, 446, -17),
        (519, 198, -26, -0.54, 1.13),
        (418, 321, 376, 443, 1.06, 221, "fist", 0),
        (795, 196, 945, 175, 1.17, 76, "talon", 2, 1, 0.79),
        (462, 534, 366, 711, -14, 1.1, -1, 1.11, 1),
        (901, 542, 944, 743, 24, 1.04, 1),
        wind=103,
        twist=-17,
        seat=0.39,
        rag=0.66,
    )
    takeoff = gojo_pose(
        (566, 271, 0.98, -0.75, 766, 378, -46),
        (504, 206, -17, -0.93, 1.09),
        (463, 356, 528, 445, 0.94, 159, "drive", 0),
        (816, 234, 967, 227, 1.13, 118, "fist", 2),
        (626, 493, 721, 563, 17, 1.19, -1, 1.14, 1),
        (944, 483, 1118, 532, 31, 1.0, 1),
        wind=146,
        twist=-13,
        seat=-0.38,
        rag=0.58,
    )
    return pose(
        1799,
        ready,
        1804,
        ready,
        1807.5,
        ready,
        1810,
        prep,
        1812,
        prep,
        1813,
        takeoff,
        1815,
        takeoff,
        lead=0.18,
        delay=(0.07, 0.21),
        drag=0.29,
    )


# 镜头 085 · 斩线横扫。60 fps 第 3598 至 3637 帧。
def stormcut(s):
    t = s.F
    u = sm(1799, 1802.41)
    v = sm(1807, 1811)
    w = sm(1812.72, 1814.47)
    s.lens(2.0, -6 + 24 * u, 1.0 - 0.51 * (1 - u), -1.32 + 2.9 * v, 1.0)
    s.tone = 0.24
    s.vign = 0.16
    s.bloom = 0.17
    s.edge = 0.63
    s.grain = 0.42
    s.blur(-33 * pulse(1813.63, 1.3), 17 * pulse(1813.63, 1.1), 0.07 * s.arrive, 1.2 * s.arrive)
    cardinal(s, 1, 1)
    with plane(s, 1):
        web(s, 4, 1.0, 417, 689, 326, 1.0, 2.87, 0.76)
        if t > 1812:
            for j in (0, 1):
                x = 353 + 316 * j
                v0 = sm(1812, 1816) * sm(1820, 1816)
                glow(x, 713, 416, "ffefc9", 0.22 * v0, 109)
                cloud(x, 731, 243, 0.63 * v0, "b3151b", "f5b3a2", 21 + 3 * j, 46 * sm(1813, 1816))
    with plane(s, 2):
        if 1812 < t < 1815:
            vapour(s)
        if t < 1814.5:
            q = scarwarp(s)
            q = put(
                q,
                x=q.x - 1262 * w**1.89,
                y=q.y + 13 * sin(t * 1.1) + 461 * w**1.64,
                tail=False if w > 0.14 else None,
            )
            nibburst(s, q.x, q.y + 126, 1.0, 0.97, 551, "000000", 416, 372)
            shadow = (
                "#000000"
                if t >= 1812.6
                else ("000000", "000000", "000000", "020000", "0b0102", "830d21")
            )
            keyact(s, q, key=shadow, edge=1.53, rim="9b091b", side=-1, eyes=False)
            with tr(*q.skull(), q.s, q.a):
                for j in range(31):
                    rd = random.Random(j * 21)
                    xx = rd.uniform(-78, 64)
                    yy = -66 + xx * xx * 0.0029
                    slash(
                        (xx, yy - 8),
                        (xx - 4, yy + 19),
                        rd.uniform(-5, 4),
                        rd.uniform(0.71, 2.87),
                        "ed2945",
                        0.61,
                    )
            nibburst(s, q.x - 7, q.y + 64, 0.89, 0.91, 8154, "000000", 130, 316)
        web(s, 4, 1.0, 716, 671, 387, 1.0, 3.0, 0.92)
    with plane(s, 3):
        web(s, 2, 1.0, 313, 761, 336, 1.4, 3.28, 1.13)
        ash(s, 81, 145, 4.0, 1, "040206", 0.79)
    if 1812 < t < 1814.51:
        s.shader = rip(34, 0.23 * pulse(1813.4, 1.39), 1)


def vapour(s):
    # Dry-brush echoes shear along the diagonal of the cut. Each stroke peels
    # from the shoulder, bent leg or trailing fist with a different delay.
    t = s.F
    u = sm(1812.3, 1815)
    amp = sm(1812, 1813) * sm(1815, 1814.21)
    rd = random.Random(919)
    for i, (x0, y0, rx, ry) in enumerate(
        (
            (566, 292, 207, 182),
            (819, 203, 263, 51),
            (623, 455, 175, 94),
            (835, 482, 171, 60),
            (476, 521, 93, 116),
        )
    ):
        travel = sm(1812.75 + i * 0.136, 1815.19, t)
        ax = x0 - travel * (165 + 33 * i)
        ay = y0 + travel * (42 - 19 * i)
        with tr(ax, ay, 1, -23 + 6 * sin(i * 17)):
            for j in range(123):
                dx = rd.gauss(0, 0.41)
                dy = rd.gauss(0, 0.47)
                a = amp * (1.0 - 0.12 * abs(dy))
                if (dx * dx + dy * dy) * 0.42 + u * 0.72 > rd.uniform(0.42, 1.28):
                    continue
                f = rd.uniform(0.29, 1.3)
                w = rd.uniform(3.6, 19.7) * a * (1.0 - 0.46 * u) * f
                x = rx * dx + rd.gauss(0, 36) * u
                y = ry * dy
                l = f * (rx * 0.92 + 171 * travel) * sm(1815.1, 1814.0)
                slash(
                    (x - l * 0.56, y),
                    (x + l * 0.64, y + rd.uniform(-9, 9)),
                    rd.gauss(0, 2.71),
                    max(0.58, w),
                    "000000",
                    0.91,
                )
                if j % 2:
                    slash((x + l * 0.09, y - 6), (x - l * 0.87, y - 9), 3.4, 1.73, "050000", a)
                if j % 3 == 0:
                    oval(x + l * 0.93, y - 3, max(0.5, w * 0.54), max(0.5, w * 0.33), "090001", o=a)
    nibburst(s, 606 - 137 * u, 258 + 67 * u, 1.0 + 0.34 * u, amp, 554, "000000", 169, 376)
