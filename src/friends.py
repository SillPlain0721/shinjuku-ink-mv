"""第 1 幕 ｜ 五条悟回首、嘴角的回应。"""

import paint as p
import random
from celluloid import dust, dyes
from ceremony import robeprofile
from lens import plane
from math import cos, radians, sin
from noir import K, WH, scratch
from paint import cl, clip, draw, fill, glow, grad, ip, off, oval, pivot, polar, pulse, sm, tr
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
    join,
    quill,
    ribboncurve,
    sl,
    slash,
    teeth,
)
from rotation import earlobe as studear
from studio import at, point
from weather import iceflare


def schoolbutton(x, y, r=8, s=0, a=0, cs=None):
    c0, c1, c2, c3 = cs or (DARK, D64, D180, D220)
    with tr(x, y, r / 9, a, 1 if not r else r / 9):
        oval(0, 0, 9, 9, grad(-5, -6, 5, 6, c3, c1, c2), c0, 1.02)
        oval(0, 0, 6.78, 6.78, None, c0, 0.94)
        sl("M5 1Q3 -4 -1 -4Q-6 -1 -3 3Q0 6 2 3 Q5 1 2 -1 Q-1 -3 -1 1 Q1 3 2 0 M-3 5Q2 8 5 4", c0, 1.1)
        slash((-7, 1), (2, -7), -5, 1.6, c3)


def humaneye(x, y, d=1, g=0.0, opening=1, kind="yuji", smile=0, rage=0):
    woman = kind in ("maki", "angel", "ribbon", "singer", "momo")
    o = cl(opening, 0, 1.16)
    taper0 = 1 if kind not in ("yuji", "yuta") else 0.88
    with tr(x, y, d, 3 * d * smile, 1):
        brow = -10.3 - 3.1 * o - 1.7 * smile
        browin = -10.4 - 6.3 * o + 7.3 * rage
        t = (-9 if kind == "yuta" else -8.4 if woman else -6.6) * o + 1.7
        lo = 6.7 * o * (1.31 if woman else 0.96) + 1.38 - 1.84 * smile
        a = (-14, 2.45)
        b = (16, -2.1 - 3.1 * o + 2.87 * smile)
        draw(
            join(
                (-21, browin),
                (-3, brow - 2),
                (15, brow - 6),
                (24, brow - 3),
                (19, t),
                (16, t),
                (-1, t + 6),
                (-11, 4),
            ),
            D140,
            o=0.34,
        )
        if o <= 0.1:
            slash((-15, 3 - 4 * smile), (16, -1.2), 4.0 - 8.97 * smile, 2.16, K)
            slash((-12, 6), (8, 3), 2.0, 0.78)
            slash((3, 2), (18, -2), -1, 1.81)
            slash((-12, -2), (9, -4), 0.51, 0.77)
        else:
            rim = join(
                a,
                (-11, t - 0.38, 2, t - 1.7, 10, t + 0.31),
                (15, t + 1, *b),
                (11, lo + 2, 7, lo + 2, -1, lo + 1),
                (-9, lo, *a),
            ).close()
            draw(rim, PAPER, K, 0.78)
            with clip(rim):
                rad0 = 7.22 if woman else 3.71 if kind == "yuji" else 4.83
                cx = -1.0 + g * (4.7 if not woman else 6.1)
                with tr(cx, -0.44, 0.83 * rad0 / 6, 1, rad0 / 6):
                    oval(0, 0, 6.6, 7.9, grad(-1, -5, 0, 8, K, D36, D140, D200), K, 0.97)
                    if woman:
                        oval(0, 0, 5.3, 6.25, None, D64, 0.65)
                        for j in range(17):
                            slash(polar(5.4, 19 * j), polar(4.0, 17 * j + 4), 0.15, 0.42, K)
                    oval(0, 0.1, 3.1, 4.32, K)
                    oval(1.9, -2.99, 1.53, 1.77, WH)
                    oval(-2.3, 3.63, 0.74, 0.78, WH)
                    slash((-3, 4.6), (4, 5.1), 1.48, 0.77, PAPER)
                fill(grad(1, t - 1, 0, t + 4, (K, 0.85), (D36, 0.0)))
            ribboncurve(
                a, (-9, t - 1.12), (1, t - 0.05), b, 0.37, 1.29, 1.84 if not woman else 2.7, 1.47, K
            )
            if woman:
                draw(
                    join(
                        (0, t - 1),
                        (8, t + 0.23),
                        (24, t - 4),
                        (18, t + 1),
                        (21, t + 1),
                        (16, 1),
                        (13, 3),
                        (13, t + 3),
                    ),
                    K,
                )
                for j in range(5):
                    slash((8 + j, t), (8 + 3 * j, t - 4 - j * 0.8), 0.75, 1.11, K)
                for j in range(3):
                    slash((10 + j, lo - j * 2), (12 + j * 1.9, lo + 1.57 - 1.75 * j), 0.25, 0.7)
            slash((-17, 3), (-8, lo - 0.44), -0.72, 0.82)
            slash((0, lo + 1.3), (14, 2), 1.5, 1.08)
            slash((-9, t - 0.23), (14, t - 3), -3.7, 0.82)
            if kind in ("yuta", "choso", "maki", "masked"):
                draw(
                    join(
                        (-16, 6), (-6, lo + 1), (3, lo + 1), (14, 4), (20, 5), (3, lo + 5), (-9, lo + 4)
                    ),
                    D36,
                    o=0.57,
                )
                teeth((-14, lo + 1), (4, lo + 4), 6, -22, 7, 0.59)
                slash((-13, lo + 2), (6, lo + 4), 1.32, 0.72)
        if kind == "yuji":
            slash((-3, lo + 5), (4, lo + 3), 2.1, 1.76, K)
            slash((-4, lo + 4), (6, lo + 4), 1.3, 0.86)
        ribboncurve(
            (-17, browin),
            (-5, brow + 1),
            (7, brow - 4),
            (21, brow - 1),
            0.68,
            1.7,
            2.19 if woman else 2.91,
            0.28,
            K,
        )
        slash((-17, browin + 1), (20, brow - 2), -3.2, 0.82, K)
        slash((-12, browin + 2), (5, brow + 0.54), -1, 0.63, D36)
        teeth((14, 5), (20, 0), 6, -41, 6, 0.67)


def spikyhair(sw, short=False, part=0, shade=0):
    hi, mid, lo = (("fffbf5", D220, D140), ("c3b6b1", D140, D64), (D110, D36, K))[shade]
    # silhouette and inner dark panel, one broken hatch line down each lock
    rd = random.Random(143 + part)
    pts = [(-47, -6), (-55, -26)]
    rays = []
    for i in range(16):
        a = 187 + 11.59 * i
        t = a + rd.uniform(-5, 3)
        root = (51 * cos(radians(a)), -28 + 36 * sin(radians(a)))
        v = rd.uniform(11, 26) * (1.07 if not short else 0.54)
        tip = point(root, v, t + 12)
        tip = off(tip, sw * 0.4 + 5 * sin(radians(2 * a)), -3)
        notch = at(root, tip, 0.37, (-0.5 if i % 3 else 1) * 1.91)
        pts.extend([notch, tip, at(point(root, 4, t + 49), tip, 0.35, 2.1), point(root, 4, t + 49)])
        rays.append((tip, root))
    pts.extend([(50, -19), (47, 8), (42, -10), (31, -22), (22, -26), (-33, -24)])
    q = draw(pts, grad(-8, -86, 13, -14, hi, mid, lo), K, 1.32)
    with clip(q):
        for i, (a, b) in enumerate(rays):
            c = ip((0, -20), b, 0.32)
            ribboncurve(a, b, off(b, 5, 7), c, 0.1, 4.1, 3.3, 0.4, mid if i % 2 else lo, 0.57)
            slash(a, at(a, b, 1.45, 3), rd.uniform(-3, 4), 0.89, K, 0.79)
            slash(off(a, -1, 1), off(b, -2, 4), 2, 1.14, hi, 0.86)
        teeth((-45, -27), (37, -23), 18, -91, 27, 0.73, DARK)
    for i in (-1, 1):
        with tr(0, 0, i, 0, 1):
            draw("M39 -28L54 -25 55 -17 51 11 46 4 42 -4Z", D36, K, 1.04)
            teeth((45, -23), (50, 3), 8, -48, 15, 0.68, K)
    for j in range(12):
        x = -43 + j * 7.78
        h = 10 + rd.uniform(-5, 11)
        wx = rd.uniform(-5, 7) + sw * 0.32
        a = (x - 6, -43 + 3 * cos(j * 4.1))
        b = (x + wx, -32 + h)
        draw(
            join(a, (x - 2, -31, *b), (x + 4, -34, x + 13, -38)),
            grad(*a, *b, mid, hi) if j % 4 else mid,
        )
        slash(a, b, -2, 1.04, K)
        slash(b, (x + 4, -32), -3, 0.74, D36)
        slash(off(a, 2, 3), off(b, 0.9, -1), -1.3, 1.46, hi)


def helmet(kind, sw):
    # five different haircuts, with clean matte groups
    bh = kind in ("ribbon", "maki", "singer", "angel", "momo")
    bright = kind in ("masked", "angel", "momo")
    if kind == "boss":
        draw(
            "M-49 -38Q-61 -45 -47 -58L-48 -64Q-21 -84 18 -74Q59 -70 54 -24L48 10 36 23 20 17 29 10 33 -1 26 -13 29 -22 14 -43 -15 -42 -30 -45Z",
            grad(-29, -63, 32, 0, D36, DARK, K),
            K,
            1.45,
        )
        draw("M-48 -41L-35 -52 -28 -50 8 -49 14 -46 -43 -37Z", DARK)
        teeth((-49, -39), (20, -42), 13, -59, 31, 1.17, K)
        cuts(
            (-41, -67, 17, -70, 0.81, -3),
            (17, -67, 46, -45, 0.99, -3),
            (28, -47, 44, -1, 1.11, -7),
            c=D90,
        )
        return
    if kind in ("yuji", "suit"):
        spikyhair(
            sw, kind == "boss", int(kind != "yuji") + int(kind == "suit"), 1 if kind == "yuji" else 2
        )
        return
    hi, med, lo = (PAPER, D200, D110) if bright else (D90, D36, K)
    if kind in ("masked", "ribbon", "angel", "momo"):
        draw(
            "M-55 18L-59 -24Q-62 -83 0 -85 Q64 -85 59 -19L54 18 49 16 46 -8 28 -16 22 -12 17 -25 14 -10 -12 -13 -15 -19 -20 -11 -44 -14 -46 13Z",
            grad(-18, -84, 26, -19, hi, med, lo),
            K,
            1.53,
        )
        for j in range(12):
            x = -50 + j * 8.78
            b = x + sin(j * 7.12) * 4.72 + sw * 0.17
            by = -11 + 3.42 * sin(j * 4.29) + (4 if kind == "masked" else -4)
            draw(
                join(
                    (x * 0.71, -62),
                    (x - 2, -34, b - 4, by),
                    (b - 1, by - 4),
                    (b + 2, by),
                    (b + 5, by - 13),
                    (x + 5, -34, x + 2, -61),
                ),
                grad(x, -51, x, by, med, lo),
            )
            slash((x * 0.68, -68), (b - 4, by), -5 + sin(j * 2.1) * 9, 0.92, K)
            slash((x - 4.1, -34), (b - 2, by + 1), 2, 1.0, hi, 0.71)
            if j % 3:
                slash((x * 0.8, -61), (b + 2, by - 1), 6, 1.41, lo)
        for i in (-1, 1):
            with tr(0, 0, i, 0, 1):
                draw("M37 -57Q62 -45 56 13L50 24 46 9 42 32 38 16 41 -8Z", lo)
                slash((24, -71), (48, -3), -16, 1.01, hi)
                slash((43, -21), (37, 35), -4, 0.92, lo)
        slash((-56, -43), (-21, -79), -6, 1.23, WH)
    else:
        # Open forehead / long stray locks
        scalp = draw(
            "M-56 9Q-65 -45 -49 -61Q-27 -94 13 -85 Q61 -79 62 -23L54 19 43 -2 44 -21 37 -37 27 -50 18 -46 8 -52 -1 -46 6 -51 -25 -42 -39 -21 -53 21Z",
            grad(-15, -89, 35, -18, DARK, med, lo),
            K,
            1.52,
        )
        rd = random.Random(19 if kind == "maki" else 81)
        with clip(scalp):
            for i in range(26):
                x = -57 + 4.5 * i
                slash(
                    (x * 0.5 + 19, -85),
                    (x, -17 + 0.21 * x),
                    28 - 0.53 * x,
                    rd.uniform(0.54, 1.36),
                    rd.choice([D90, D36, K]),
                    0.78,
                )
            teeth((-47, -39), (51, -41), 32, -95, 32, 0.93)
        if kind == "choso":
            for j in range(-4, 6):
                x = j * 9
                slash((x * 0.6, -72), (x * 0.94, -18 + 11 * sin(j * 6.97)), x * 0.39, 2.31, K)
                slash(
                    (x * 0.6 - 1, -71), (x * 0.94 - 2, -19 + 11 * sin(j * 6.97)), x * 0.35, 0.67, D110
                )
        else:
            for i in (-1, 1):
                with tr(0, -1, i, 0, 1):
                    for j in range(7 if kind == "maki" else 4):
                        c = rd.uniform(12, 54)
                        y = rd.uniform(-37, 31)
                        if kind == "maki":
                            c = rd.uniform(1, 51)
                            y += 7
                        if kind == "yuta" and i == -1:
                            y -= 16
                        a = (rd.uniform(2, 25), -68)
                        e = (c + sw * 0.19 * i, y)
                        b = (c + 9, -71)
                        k = (c + rd.uniform(-16, 21), -31)
                        ribboncurve(a, b, k, e, 8, 10, 4, 0.23, lo)
                        sl(join(a, (*b, *k, *e)), K, 1.35)
                        slash(a, e, -31 + j * 4.7, 1.03, D64, 0.81)
                if kind == "maki":
                    slash((28, -29), (16, 20), -9, 1.5)
                    slash((-11, -44), (-19, 21), -8, 1.23)
        slash((-52, -47), (-26, -76), -9, 1.24, D140)


def friendface(kind="yuji", v=0, g=0, op=1, lip=0, smile=0, sw=0, rage=0):
    # v=-1 left profile, +1 right. Draw in normalized left-facing space.
    d = -1 if v > 0 else 1
    z = abs(v)
    bh = kind in ("ribbon", "maki", "singer", "angel", "momo")
    with tr(0, 0, d, 0, 1):
        if kind == "choso":
            for m in (-1, 1):
                with tr(m * 49, -69, 1, -23 + m * 29):
                    rr = random.Random(117)
                    for j in range(11):
                        r = rr.uniform(20.0, 69.0)
                        tx, ty = polar(r, -161 + 16 * j)
                        draw(join((-12, 6), (-8, -18, tx, ty), (9, -19, 13, 8)), DARK, K, 1.0)
                        slash((4, 7), (tx * 0.81, ty * 0.81), 2.4, 0.76, D64)
                    draw("M-15 -4L11 -15 15 -1 -18 17Z", D36, K, 1.7)
                    slash((-11, 4), (11, -9), 1.0, 1.81, D140)
        if kind in ("ribbon", "angel", "momo"):
            draw("M21 -38Q74 -35 67 12L82 42 62 33 78 64 51 52 64 78 11 65 -10 23Z", DARK)
        if kind == "ribbon":
            for j in range(5):
                ribboncurve(
                    (31, 26),
                    (75, 75),
                    (62 + 18 * j, 54),
                    (102 + 9 * sin(p.T * 2) + j, 46 + j * 14),
                    3,
                    6,
                    2,
                    0.2,
                    K,
                )
        for i in (-1, 1):
            if i == -1 and z > 0.32:
                continue
            with tr(i * (47 - i * 16 * z), 0, i * 0.78, 0, 0.81):
                studear(0, -4, 0.71, 0.36)
        cx = -37 * z
        h = 61 + lip * 5 - 3 * z + 7 * (kind == "boss")
        angular = 1 if kind in ("suit", "boss") else 0
        f = draw(
            join(
                (-50, -45),
                (-51, -17, -52 + z * 1.5, 6),
                (-49 - z * 4, 16),
                (-46 - z * 15, 21),
                (-46 - z * 8, 25),
                (-44 - z * 8, 32),
                (-42 - z * 8, 38),
                (-37 - z * 10, 45 + angular * 9),
                (cx - 7, h - 2),
                (cx - 3, h + 1, cx + 3, h, cx + 8 + angular * 4, h - 2),
                (35 - 11 * z, 44 - 13 * z + 5 * angular),
                (42 - 15 * z, 32 - 12 * z),
                (49 - 14 * z, 6),
                (47, -42),
                (30, -64),
                (-13, -68),
            ),
            grad(-47, 33, 32, 5, D220, PAPER, D220, D180),
            K,
            1.32,
        )
        with clip(f):
            shadow = 0.39 + z * 0.18
            draw(
                "M-68 -24L-43 7 -41 1 -34 22 -33 9 -17 52 -9 56 0 61 -6 50 -24 51 -61 18 M10 69L29 40 21 47 38 13 34 18 39 -11 33 -13 39 -32 -60 -29 -38 -15 -38 -20 -19 -12 -7 -7 -9 -15 -3 -12 9 -18 18 -13 25 -18 28 -9 38 -12 73 -21 74 57Z",
                D90,
                o=shadow,
            )
            # eye lines, nose, smile
            for i in (-1, 1):
                orb = 1 - i * 0 if i == 1 else sm(0.68, 0.22, z)
                if orb < 0.03:
                    continue
                x = 22 * i - 45 * z + (10 * z if i < 0 else 0)
                with tr(x, i * z * 2, orb, 2 * i * z, 1):
                    humaneye(0, 0, i, g * i * d, op, kind, smile, rage)
            nx = -49 * z
            y = 20 + 1 * z
            with tr(nx, y, 1 - 0.35 * z):
                draw("M-1 -23L-1 -12 -4 -1 -6 -3 -5 0 0 3 6 1 2 0 -1 -1Z", D140)
                slash((-1, -11), (-4, -0.8), -0.9, 0.81)
                slash((-6, 1), (-2, 1.2), -0.83, 1.02)
                slash((2, 1.2), (6, 0.7), -1, 1.17)
                if kind in ("choso",):
                    draw("M-31 -11L-8 -8 -3 -12 4 -8 22 -9 28 -4 9 -3 3 3 -1 7 -4 -1 -23 -3Z", DARK)
            if kind == "boss":
                draw(
                    "M-44 -3L-36 -5 -9 -26 -16 -18 -6 -22 -19 -13 -26 -6Z M-43 24L-34 20 -31 25 -27 21 -24 29 -32 24 -35 25Z",
                    DARK,
                )
                draw("M-21 -56L-31 -43 -9 -31 2 13 16 20 39 2 51 -55Z", D90, o=0.36)
                teeth((-31, 57), (-12, 52), 9, -53, 12, 0.66, K)
                sl("M-20 10L-17 14 -4 8 M15 -5L13 9 23 3 14 26 M12 28L-3 44 M-41 -8L-33 -12", K, 1)
            if kind == "suit":
                draw("M-38 -11L-26 -14 -13 -11 -14 -8 -10 -5 -25 -10Z", K)
                draw(
                    "M-8 12L-7 27 1 20 -6 35 4 31 0 44 14 33 20 13 21 14 20 -21 18 0 5 -13 13 9 2 2Z",
                    D64,
                    o=0.51,
                )
                sl(
                    "M-28 7L-17 11 -14 6M-4 -14L-3 1 -6 -4 M-14 -32L-8 -19 -10 -20 -3 -9 12 -19 13 -24 17 -21 M-22 41L-7 30 M2 17L1 24 -2 23 2 27 5 19 1 14Z",
                    K,
                    0.84,
                )
                teeth((-37, 48), (-12, 55), 16, -65, 13, 0.66, K)
            if kind == "maki":
                q = draw(
                    "M-51 -39L-39 -14 -22 -4 -34 -7 -21 7 -9 3 -3 11 6 7 9 18 21 15 8 29 18 32 13 48 31 52 29 60 53 56 53 -36Z",
                    D110,
                    o=0.42,
                )
                for j in range(6):
                    scratch(18 - j * 6, 32 - j * 1.57, 23, 155, 6, 0.97, 0.6, 1.5, K, 0.96)
                cuts(
                    (32, -9, 18, 18, 1.77, 1),
                    (-28, -21, -23, 6, 1.14),
                    (23, 10, 17, 17, 1.42),
                    (29, 25, 31, 48, 1.38),
                    c=K,
                )
            with tr(-40 * z, 33 + 2 * lip, 1 - 0.28 * z, -4 * z, 1):
                m = 12 + 8 * smile
                rise = 3.83 * smile
                if lip > 0.039:
                    a0 = (-m, -rise)
                    b0 = (m, -rise)
                    y1 = 3 + 14 * lip
                    f0 = draw(
                        join(
                            a0, (-8, -2 - 6 * lip, 10, -3 - 4 * lip, *b0), (m - 2, y1, -10, y1 + 5, *a0)
                        ).close(),
                        K,
                        DARK,
                        1.08,
                    )
                    with clip(f0):
                        draw(join((-26, -15), (26, -14), (m, 2 - rise), (3, 4.3, -6, 2, *a0)), WH)
                        draw(
                            join((-11, y1 - 1), (0, y1 - 10, 9, y1 - 4), (12, y1 + 5), (-12, y1 + 6)),
                            D140,
                        )
                        slash((-12, -1), (10, -1), 1, 0.57, D140)
                    slash((-7, y1 + 3), (3, y1 + 3), 1.23, 0.87)
                else:
                    slash((-m, -rise), (m, -rise - 0.6), 1 + 7 * smile, 1.6)
                    slash((-3, 6), (7, 5), -1, 0.91, D64)
                for i in (-1, 1):
                    with tr(0, 0, i, 0, 1):
                        slash((m - 1, -rise), (m + 2, -rise - 3), 0.13, 0.67)
                        if smile > 0.66:
                            teeth((m, -rise), (m + 4, -rise - 3), 5, 41, 4, 0.86)
            if kind == "yuji":
                draw("M20 25L26 19 32 29 26 34Z", D140, K, 0.76)
                teeth((23, 24), (28, 29), 5, 136, 6, 0.75)
            else:
                scratch(25 - 14 * z, 24, 6, -43, 7, 0.61, 0.34, 0.81, K, 0.68)
            if kind == "ribbon":
                oval(24 - 23 * z, 23, 1.74, 1.74, K)
                draw("M4 16 Q10 24 4 26Q-1 24 4 16Z", D220, D36, 0.46)
            for i in (-1, 1):
                with tr(0, 0, i, 0, 1):
                    teeth((41, 21), (35, 32), 9, -39, 11, 0.63, K)
            teeth((17 - z * 21, 52), (34 - z * 18, 37), 9, -53, 16, 0.77, K)
            slash((-41, 36), (-14, h - 3), 1, 1.13, DARK)
        with tr(-8 * z, -1, 1, 0, 1):
            helmet(kind, sw * d)


def uniform(kind="yuji", openleft=False):
    # All jacket shoulders are under the lapel. Construct a different cut for each witness.
    broad = kind in ("yuji", "choso", "boss")
    dark = kind not in ("angel", "ribbon", "choso", "suit", "yuta")
    hi, mid, low, b = (D110, D36, DARK, K) if dark else (PAPER, D220, D180, D90)
    with tr(0, 0, 1.11 if broad else 1, 0, 1):
        draw(
            "M-47 66L-93 85 -121 101 -131 122 -162 212 -155 338 153 350 145 192 133 128 116 100 71 83 42 68 19 50 -31 42Z",
            grad(-112, 103, 68, 211, hi, mid, low, b, low),
            K,
            1.69,
        )
        for d in (-1, 1):
            if d < 0 and openleft:
                continue
            with tr(0, 0, d, 0, 1):
                draw(
                    "M79 91L113 101 129 122 146 186 164 242 147 237 171 302 93 329 88 243 76 223 92 163Z",
                    grad(84, 143, 148, 137, b, low, mid),
                    K,
                    1.77,
                )
                draw(
                    "M69 159L82 145 83 164 104 131 91 162 117 134 96 172 122 149 88 201 98 199 96 218 116 208 82 237 75 218 72 175Z",
                    b,
                )
                cuts(
                    (103, 113, 74, 165, 2.0, 8),
                    (92, 143, 123, 116, 1.2, 2),
                    (92, 166, 132, 149, 1.21, -0.4),
                    (114, 175, 139, 225, 1.47, -8),
                    (106, 143, 83, 201, 1.51, 7),
                    (117, 242, 147, 237, 1.54, -1),
                    (74, 194, 57, 226, 1.9),
                    (71, 237, 38, 284, 1.9, -5),
                    c=K,
                )
                cuts(
                    (113, 107, 127, 156, 1.64, -3),
                    (78, 115, 91, 119, 1),
                    (140, 186, 145, 221, 1.97),
                    c=hi,
                )
                teeth((99, 146), (84, 188), 26, -54, 16, 0.84, K)
                scratch(93, 178, 35, -69, 10, 0.85, 2.0, 1.06, hi)
        if kind in ("choso", "suit", "yuta", "maki"):
            draw("M-45 112L-27 102 84 139 53 132 18 136 -4 127 -25 131 -38 123Z", b, o=0.53)
            sl(
                "M-79 88L-49 116 -71 109 -26 136 -54 129 -25 160 M-53 166L-15 197 -42 169 -27 174 -22 168 M40 122L15 142 55 135 M74 154L50 187 82 158 M-52 143L-73 129 -82 116 M-59 189L-44 231",
                K,
                1.34,
            )
        else:
            draw(
                "M-101 96L-71 106 -69 117 -18 152 30 142 75 114 48 127 -12 132 -37 118 -23 131 -56 116Z M-77 169L-19 191 20 183 -1 196 -53 184 M54 143L75 120 53 156 31 173Z",
                mid,
            )
            cuts(
                (-81, 112, -14, 156, 2.39, 11),
                (-76, 106, -21, 147, 1.19, 3),
                (-67, 189, 44, 177, 1.84, 9),
                (-81, 162, 9, 173, 1.43, 9),
                (45, 149, 79, 107, 1.77, -4),
                c=mid,
            )
            teeth((-91, 146), (-55, 164), 15, 41, 13, 0.77, hi, 0.51)
            slash((5, 143), (13, 299), 4, 1.31, mid)
            schoolbutton(10, 176, 5.3)
            schoolbutton(10, 217, 5.0)
        draw(
            "M-31 23L-32 54 -45 74 -26 95 4 131 47 83 34 52 34 18Z",
            grad(-39, 81, 34, 44, D180, D220, D140, D64),
            K,
            1.29,
        )
        draw("M-33 26L-26 62 -7 91 -6 85 2 106 11 84 7 88 27 38Z", D36)
        teeth((-24, 59), (-5, 72), 27, 73, 12, 1.03)
        cuts((-37, 61, -9, 104, 1.06, -5), (32, 49, 12, 99, 1.39, 2), (-18, 71, -5, 79, 0.93, 1))
        if kind in ("yuta", "masked", "maki"):
            draw(
                "M-57 90L-48 62 -18 71 18 68 53 52 61 94 72 103 28 123 -12 139 -44 118Z",
                grad(-31, 85, 63, 91, mid, low, hi),
                K,
                1.51,
            )
            draw("M-56 68L-15 74 52 57 29 66 -4 84Z", b)
            sl(
                "M-36 92L-12 97 11 93M-10 104L34 99 M-29 113L-5 123 M-50 65L-44 80 M-34 62L-11 64 31 56",
                K,
                1.19,
            )
            schoolbutton(29, 81, 8)
            schoolbutton(56, 116, 7.4)
            if kind == "yuta":
                # Cotton-wrapped case strap over the left shoulder
                draw("M-105 47L-114 -54 -70 -67 -55 69 -78 91Z", DARK, K, 1.6)
                draw("M-100 64L-61 57 -30 221 -53 241Z", D36, K, 1.43)
                draw("M-97 117L-68 109 -61 137 -89 145Z", D140, K, 1.42)
                draw("M-92 121L-71 115 -68 128 -88 136Z", DARK, K)
                slash((-94, 120), (-72, 115), 0.5, 0.91, WH)
        if kind == "masked":
            draw(
                "M-62 19L-39 21 10 26 47 16 56 22 68 92 30 105 -6 123 -45 113Z",
                grad(-53, 19, 43, 83, D36, DARK, K, D36),
                K,
                1.44,
            )
            sl("M-41 32L1 33 34 29 M-44 49L2 74 29 72 M-20 82L19 92 M-18 58L-3 65", D64, 1.19)
            draw("M50 12L60 17 64 52 55 67 47 24Z", DARK)
            schoolbutton(44, 34, 5.3)
        if kind == "ribbon":
            draw(
                "M-47 63L26 55 38 71 -38 82Z M14 63L-57 127 -49 130 33 61Z M25 61L33 123 39 123 35 64Z",
                K,
            )
            draw(
                "M-112 128L-105 120Q-73 111 -20 120 L74 118 110 109 125 126 114 135 0 147 -109 146Z",
                D200,
                K,
                1.71,
            )
            for j in range(10):
                x = -100 + j * 23.5
                draw(
                    join((x - 6, 122), (x - 8, 130), (x - 3, 153), (x + 10, 147), (x + 6, 124)),
                    D180,
                    D36,
                    0.98,
                )
                slash((x, 145), (x - 8, 254), -8, 1.51, K)
                slash((x + 5, 141), (x, 168), -1, 1.43, D36)
        if kind == "choso":
            draw(
                "M-55 43L-7 77 35 41 75 52 92 81 50 137 34 193 22 242 5 204 -16 171 -37 107 -69 65Z",
                grad(-44, 41, 71, 139, D36, K, D36, DARK),
                K,
                2.0,
            )
            draw("M-26 102L-2 130 22 131 40 114 22 156 -6 144Z", D140)
            draw("M-37 133L-34 116 7 177 26 173 81 106 61 149 42 211 23 228 4 197Z", DARK)
            cuts(
                (-44, 75, 27, 101, 1.7, 6),
                (-47, 70, 39, 88, 1.32, 12),
                (-46, 83, 22, 127, 1.64, 13),
                (27, 112, 56, 64, 1.43, 6),
                (-24, 106, 5, 177, 1.22, 6),
                (62, 101, 83, 83, 0.95, 1),
                c=D90,
            )
            for j in range(2):
                with tr(1, 0, 1 - 2 * j, 0, 1):
                    draw(
                        "M-36 101L-104 153 -115 200 -92 229 -51 252 23 254 -23 202 -32 171Z",
                        grad(-55, 101, -64, 246, D140, D36, K),
                        K,
                        1.8,
                    )
                    sl(
                        "M-81 203L-61 222 -45 227 M-86 192L-51 208 -76 180 M-96 155L-40 116 -51 177",
                        D90,
                        1.5,
                    )
        if kind == "suit":
            draw("M-71 79L-33 59 2 110 43 55 70 89 24 231 3 176 -21 147Z", PAPER, K, 1.11)
            draw("M-8 119L9 105 20 110 11 126 24 209 17 234 -5 185 3 126Z", DARK, K, 1.43)
            draw(
                "M45 66L109 96 134 148 142 232 196 348 39 341 12 208 45 91 31 110 38 70Z M-32 65L-58 76 -116 99 -147 179 -159 283 -92 324 12 242 -44 93Z",
                D36,
                K,
                1.38,
            )
            draw(
                "M38 65L56 107 75 96 39 160 64 145 17 217Z M-52 74L-61 112 -46 140 -54 139 -1 173Z", D64
            )
            cuts((-39, 84, -4, 174, 1.91), (-47, 119, -17, 168, 1.73), (61, 105, 20, 193, 1.32))
        if kind == "boss":
            draw(
                "M-67 73L-66 43 -12 64 43 52 58 75 54 84 -16 105 -36 98Z M-10 101L-7 288 -164 319 -137 108 -98 78Z M32 138L66 120 98 176 78 239 32 250 -2 180Z",
                D200,
                K,
                1.41,
            )
            sl("M-74 90L-32 103 -2 105 M32 163L53 148 69 166 M56 191L76 177 68 239", K, 2.21)
            schoolbutton(-39, 84, 6.5)


def redhood():
    draw(
        "M-35 61L-53 49 -72 54 -88 82 -78 91 -91 101 -63 122 -10 136 -16 132 9 149 26 140 31 145 64 127 81 115 89 86 79 59 52 49 34 59 7 112Z",
        grad(-45, 61, -12, 137, "621e26", "4e1118", "92252b", "3d101c"),
        "08070a",
        1.53,
    )
    draw(
        "M-72 66L-41 77 -15 116 -49 75 -61 72 -32 111 -76 88 -58 106 -20 126 -70 108 -48 119 -73 116 -81 103 -73 95 M4 118L30 85 43 68 65 58 39 73 69 65 53 77 74 75 24 100 68 86 82 83 72 91 44 99 79 91 72 104 25 121 53 114 21 138Z",
        "300c17",
    )
    draw(
        "M-53 46L-77 58 -88 78 -76 70 -60 66 -47 71 -52 63 -37 64 -19 84 -32 60Z M30 84L63 64 76 65 79 91 84 100 84 72 74 54 51 50Z",
        "c53634",
    )
    sl(
        "M-83 88L-57 101 -31 115 -21 117 M-64 77L-43 77 -25 94 M-72 101L-44 115 M5 119L49 76 69 72 M12 121L54 112 75 98 M29 105L63 89 M42 121L79 99 M80 68L80 83",
        K,
        1.49,
    )
    cuts(
        (-72, 61, -28, 76, 1.3, -8),
        (-74, 94, -14, 124, 1.54, 3),
        (42, 100, 77, 89, 1.46, -1),
        (1, 115, 31, 89, 1.32, -4),
        c="de5946",
    )
    teeth((-54, 85), (-15, 114), 12, 44, 11, 0.81, K)
    schoolbutton(-10, 124, 6.9)
    schoolbutton(53, 163, 8.4)


def witness(
    s,
    kind,
    x,
    y,
    k,
    a=0,
    v=0,
    g=0,
    op=1,
    lip=0,
    smile=0,
    sw=0,
    rage=0,
    bodyang=0,
    pose=None,
    key="snow",
    shader=None,
    side=-1,
    rim="fffef1",
    shade=0.2,
    eye=True,
    hues=1,
):
    with tr(x, y, k, a):
        with dyes(key, rim, side, 1.76, shade, tonal=shader):
            with pivot(0, 37, 1, bodyang - a):
                uniform(kind, pose != None)
                if pose:
                    pose()
        if kind == "yuji":
            with pivot(0, 37, 1, bodyang - a):
                if hues == 1:
                    redhood()
                else:
                    with dyes(hues):
                        redhood()
        with dyes(key, rim, side, 1.42, shade * 0.53, tonal=shader):
            friendface(kind, v, g, op, lip, smile, sw, rage)
            if kind == "masked":
                muffler()


def panda(x, y, k, a):
    with tr(x, y, k, a):
        for i in (-1, 1):
            with tr(0, 0, i, 0, 1):
                oval(67, -51, 26, 28, DARK, K, 2)
                oval(69, -49, 15, 17, D36, K, 1.1)
                slash((53, -65), (83, -49), -23, 1.67, D140)
        draw(
            "M-81 5Q-84 -59 -51 -66 Q-5 -83 43 -65Q78 -48 79 2 Q88 47 63 63L59 60 53 69 31 74 34 76 9 80 -2 79 -6 83 -22 77 -22 80 -51 67 -50 72 -72 54 -77 37 -81 18Z",
            grad(-68, -41, 30, 55, D220, D180, D140, D64),
            K,
            2.0,
        )
        for i in (-1, 1):
            with tr(0, 0, i, 0, 1):
                draw("M14 -14Q38 -42 61 7Q70 41 37 37L26 28 18 13Z", DARK, K, 1.31)
                oval(32, 3, 6.9, 6.9, D140, K, 0.86)
                oval(31, 4, 5.3, 5.6, K)
                oval(31, 1, 1.38, 1.5, WH)
                slash((5, -22), (57, -14), -21, 1.63)
                teeth((11, -36), (51, -47), 17, 33, 18, 1.09)
                slash((2, 36), (32, 47), 15, 2.17)
        draw("M-19 20Q-9 9 13 17Q27 22 11 33L1 42 -13 32Z", DARK, K, 1.4)
        slash((-14, 17), (11, 19), -2, 2.0, D140)
        draw("M-7 42L0 39 10 48 8 60 -2 62Z", D36, DARK, 1.68)
        slash((1, 45), (3, 56), 0.45, 1.1, PAPER)


def whiteset(s):
    s.lens(0, 0, 1, 0, 0.09)
    s.vign = 0.008
    s.bloom = 0.28
    s.tone = 0.097
    s.edge = 0.06
    s.grain = 0.44
    s.foreblur = 1.63
    s.midblur = 0.7
    with plane(s, 0):
        fill(grad(0, 10, 32, 728, "ffffff", "fcfcfc", "fdfdfd", "f4f4f5"))


# 镜头 007 · 五条悟回首。60 fps 第 436 至 483 帧。专用原画见 recall.py。
def startled(s):
    t = s.F
    u = s.u
    whiteset(s)
    v = sm(218.45, 231, t)
    w = sm(219, 224.2)
    s.lens(-9 * u, -6 * u, 1 + 0.017 * u, 0.0, 0.14)
    s.tone = 0.16
    s.mark(343, 490 - 51 * v, 489, "fffcfa", 0.78, 0.93, 411)
    with plane(s, 1, 1.75):
        with tr(707 - 18 * w, 288 - 31 * v, -2.57, 15 - 4 * v, 2.65):
            robeprofile(0, 0, 1, 1, key="silver")
    with plane(s, 2):
        import recall

        recall.look(s, u)
        # Cinch the lip of the scarf beneath the cheek and move it with the head.
        with tr(0, 44 - 44 * v, 1280 / 960, 1.78 * (1 - v)):
            h = draw(
                "M205 248L240 225 383 228 402 242 407 275 453 298Q538 345 602 362L653 388 700 432 685 468 711 517 720 609 584 665 357 495 251 455 189 440Q175 321 205 248Z",
                grad(330, 271, 413, 493, "262528", "141417", "16171a", "121215"),
                K,
                1.72,
            )
            with clip(h):
                draw(
                    "M185 256L259 315 247 296 411 380 476 416 429 384 631 459 536 434 360 371 243 320 296 353 191 308Z",
                    "242327",
                )
                cuts(
                    (255, 271, 450, 356, 2.61, 18),
                    (322, 292, 581, 410, 3.11, 15),
                    (246, 360, 470, 470, 3.56, 23),
                    (297, 409, 555, 506, 1.91, 17),
                    (499, 400, 672, 450, 2.2, 21),
                    c="0c0c11",
                )
                teeth((274, 331), (407, 390), 22, 44, 17, 1.21, "050608", 0.8)
            sl("M194 268L210 247 237 233 375 227 M292 271L371 320 474 371", "999c9f", 1.42)
            quill(
                (331, 282, 492, 360, 1.76, 3),
                (261, 286, 378, 350, 1.55, 6),
                (336, 365, 549, 455, 1.55, 13),
                (543, 415, 680, 452, 1.29, 9),
                (624, 450, 681, 448, 1.25, 5),
                c="676665",
            )
    with plane(s, 3):
        iceflare(s, 344, 492 - 55 * v, 415, 0.87, "fffff3", 611, 1, 0.19)
        glow(335, 495 - 51 * v, 351, "fff4eb", 0.21)
        dust(s, 342, 207, 1.0, 0.97, 0.83)


# 镜头 008 · 嘴角的回应。60 fps 第 484 至 527 帧。专用原画见 recall.py。
def answer(s):
    t = s.F
    u = s.u
    v = sm(244.2, 249.6, t)
    whiteset(s)
    s.lens(-9 * u, 0, 1 + 0.03 * u, -2 + 6 * v, 0.087)
    s.blur(7 * pulse(246, 2), -33 * pulse(246, 2), 0.039 * pulse(246, 2))
    with plane(s, 1):
        with tr(520, -90, -6, 0, 6):
            robeprofile(0, 0, 1, 0, key="shade")
    with plane(s, 2):
        import recall

        recall.smile(s, v)
    with plane(s, 3):
        iceflare(s, 101, 459 - 36 * u, 389, 0.73, "fffcec", 470, 1, 0.28)
        dust(s, 98, 207, 1.52, 0.72, 0.43)


def muffler():
    draw(
        "M-63 15L-34 19 9 21 48 17 58 18 62 74 52 88 -4 97 -47 76Z",
        grad(-63, 17, 16, 83, D36, K, "0c0b0e"),
        K,
        1.5,
    )
    draw("M-58 19L-23 23 12 22 -34 27 9 41 -24 38 -52 29Z", D36, o=0.74)
    cuts(
        (-44, 24, 39, 21, 1.02, 8),
        (-32, 38, 14, 49, 1.23, 6),
        (-47, 34, 1, 77, 1.22, -3),
        (-17, 53, 8, 59, 0.73),
        c=D64,
    )
    slash((-54, 16), (37, 18), 7, 1.19, D110)
    schoolbutton(44, 26, 4.6)
