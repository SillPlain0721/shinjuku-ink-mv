"""人物与动作 ｜ 脸部结构、鼻梁、口型、伤痕和宿傩纹路。"""

import paint as p
import random
from dataclasses import dataclass
from math import sin
from noir import K, WH, scratch
from paint import blade, cl, clip, draw, fill, glow, grad, layer, line, mix, off, oval, sm, tr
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
    detail,
    etch,
    join,
    quill,
    sl,
    slash,
    taper,
    tear,
    teeth,
    torn,
)
from sightline import ink_eye, mark_at, sockets, turn


@dataclass
class Planes:
    go: bool = True
    z: float = 0.0
    h: float = 0.0
    say: float = 0
    fury: float = 0.7

    def __post_init__(self):
        z, h = self.z, self.h
        go = self.go
        self.lean = 1 if go else 0.962
        self.profile = prof = sm(0.617, 0.965, z)
        self.topview = top = sm(0.12, 0.94, h)
        self.far = M = self.M
        self.na = nx = M(0, 29, 57, 83, 101)
        self.brow = bx = M(0, 25, 51, 77, 86)
        self.stop = (M(0, 27, 55, 79, 85), 6 + 30 * h - 1 * z)
        self.ny = ny = (46 if go else 42) + 22 * h - 9 * z
        self.nostrils = M(0, 23, 47, 68, 77), ny + 2.36
        self.lipx = mx = M(0, 24, 47, 68, 84) - 1.9 * z * h
        self.lipy = my = (71 if go else 69) + 17 * h + 5 * min(0, h) - 10 * z + 2.1 * self.say
        self.chin = (
            M(0, 21, 44, 62, 77) - 4.89 * z * h,
            (114.6 if go else 111) + 6.7 * h - 7.5 * z + 8.4 * self.say - 8 * h * h,
        )
        self.farjaw = M(70, 75, 82, 87, 86)
        self.njaw = (M(-71, -65, -56, -40, -18), 54.1 + 10.34 * h - 8.6 * z)
        self.ear = (M(-88, -82, -71, -52, -31), -7.78 - 24 * h + 9.6 * z)
        self.mouthw = M(1.0, 0.985, 0.908, 0.75, 0.55)
        self.eyez = 31 * h - 6.0

    def M(self, *ls):
        return mark_at(self.z, *ls)

    def skinpath(self):
        z, h, g = self.z, self.h, self.go
        M = self.M
        ex, ey = self.ear
        nx, ny = self.na, self.ny
        cx, cy = self.chin
        u, v = self.njaw
        # Broad planes at the temples taper into a squared, narrow chin.
        x = self.farjaw
        y = 57 + 10 * h - 7 * z
        low = self.lipy
        hair = M(79, 80, 87, 91, 92)
        edge = M(87, 88, 88, 88, 86)
        prof = self.profile
        top = M(92, 94, 98, 97, 94)
        jaw = M(75, 79, 83, 87, 88)
        under = M(50, 62, 74, 80, 84)
        mid = M(79, 83, 85, 88, 89)
        sign = 1 if g else 1.5
        return join(
            (ex - 2, ey - 15),
            (-86, -103, -56, -131, -16, -134),
            (31, -146, hair, -102, top, -60 + 18 * h),
            (top - 1, -32 + 21 * h),
            (edge + 2, -16 + 25 * h),
            (edge, 3 + 30 * h),
            (mid * (1 - prof) + edge * prof + 0.6, 16 + 27 * h),
            (mix(81, nx - 1, prof), ny - 7.01),
            (mix(78, nx, prof), ny - 3.3),
            (mix(76, nx - 2.3, prof), ny - 0.89),
            (x, ny + 4.11),
            (x - 0.98, y),
            (x + prof * 2.51, low - 1.1),
            (x - 0.23, low + 4.1),
            (x - 1.8, low + 5.16),
            (x + prof * 0.9, low + 11.4),
            (x - 2.87, low + 17.13),
            (under + 1.2, cy - 18 + z * 9.23),
            (cx + 15 - 5 * z, cy - 3.05),
            (cx + 10 - 3 * z, cy - 0.5),
            (cx - 10, cy + 1),
            (cx - 18, cy - 1.67),
            (u + 3, v + 16),
            (u, v + 10),
            (ex + 11.3 - 5 * z, ey + 22),
            (ex + 3, ey + 16),
            (ex - 1, ey - 4),
        ).close()

    def projection(self):
        # Full contour; far jaw is redrawn by hand through a frontal,
        # oblique and profile break to retain a clean edge under the lips.
        z, h, g = self.z, self.h, self.go
        M = self.M
        ex, ey = self.ear
        nx, ny = self.na, self.ny
        cx, cy = self.chin
        u, v = self.njaw
        low = self.lipy
        prof = self.profile
        edge = M(90, 92, 94, 95, 94)
        stop = M(88, 89, 90, 91, 86)
        jaw = M(67, 75, 83, 88, 87)
        lip = M(62, 72, 80, 85, 87)
        j2 = M(42, 58, 71, 79, 84)
        r = join(
            (ex - 1.6, ey - 14),
            (-91, -84, -82, -111, -37, -130),
            (19, -153, 81, -113, edge, -57 + 19 * h),
            (edge - 0.4, -32 + 26 * h),
            (edge - 2, -19 + 26 * h),
            (stop, 3 + 29 * h),
            (M(85, 88, 91, 92, 95), 21.0 + 24 * h),
            (M(75, 85, 90, 93, 99), ny - 6.0),
            (M(75, 84, 90, 94, 101), ny - 2.5),
            (M(74, 83, 89, 93, 99), ny - 0.69),
            (M(72, 80, 88, 91, 91), ny + 4.11),
            (jaw, low - 9.3),
            (lip + 2.1 * prof, low - 1.12),
            (mix(lip, j2, 0.27) + 1.1 * prof, low + 3.7),
            (mix(lip, j2, 0.48) - 2.1 * prof, low + 6.83),
            (mix(lip, j2, 0.72) + 2.3 * prof, low + 11.56),
            (j2, low + 16.13),
            (M(18, 39, 59, 76, 84), cy - 6.4),
            (cx + 11 - 4 * z, cy - 0.78),
            (cx + 5, cy + 0.27),
            (cx - 9, cy + 0.44),
            (cx - 15, cy - 1.11),
            (u + 9, v + 16),
            (u + 4, v + 9),
            (u + 2, v + 4),
            (ex + 8 + z * 3, ey + 23),
            (ex + 1, ey + 16),
            (ex - 1, ey - 4),
        )
        return r.close()


def helix(x, y, z, h, far=False):
    with tr(x, y, 0.91 + 0.26 * z, -8 - 10 * z - 0.8 * h, 0.94 + 0.112 * z):
        P0 = draw(
            "M7 -11Q1 -18 -7 -19 L-12 -17 -16 -10 -13 2 -9 12 -7 23 -3 29Q2 37 8 32L11 29 11 21 14 15 10 3Z",
            grad(-1, -16, -2, 32, PAPER, D200, D180, D140),
            K,
            1.31,
        )
        with clip(P0):
            draw(
                "M10 -5 L6 -11 1 -11 -5 -13 -9 -10 -12 -8 -8 7 -4 9 -3 14 -2 21 4 24 5 19 3 14 8 11 8 8 2 6 1 2 5 4 9 4Z",
                D110,
            )
            draw("M6 -8 L-2 -10 -5 -5 -4 0 4 7 0 8 -2 15 2 22 6 22 2 17 4 11 8 8 2 6 -2 -1Z", D36)
            sl(
                "M8 -4L5 -11 -4 -14 -10 -11 -10 -5 -8 4 M-5 -9 L-6 -2 -3 4 1 6 -2 12 -2 17 M7 9L3 10 1 15 4 20 5 18 M-6 15L-4 18 -3 25 4 31",
                DARK,
                0.93,
            )
            cuts(
                (-14, -11, -7, 9, 0.92, -1),
                (-6, 14, -2, 25, 1.26, 1),
                (-7, -9, 1, -11, 1.26, -1),
                (-8, -4, -3, 6, 1.03, 2),
                (9, -3, 11, 13, 1.63, -2),
            )
            teeth((-4, -8), (2, -9), 6, 66, 5, 0.75, D36, 0.83)
            teeth((5, 13), (10, 18), 7, 125, 5, 0.7, DARK, 0.77)
            quill(
                (-14, -11, -9, 4, 1.04, -1),
                (-11, -10, 1, -17, 0.93, -3),
                (-4, 22, 3, 31, 1.14, 2),
                c=WH,
            )
        if not far:
            draw("M7 -13L14 -9 13 20 7 27 9 22 8 15 11 15 10 5Z", D180)
            sl("M4 0L7 2 M10 6L11 9 9 14 M9 23L8 27 5 29", DARK, 0.98)


def bridge(F):
    z, h, g = F.z, F.h, F.go
    M = F.M
    nx, ny = F.na, F.ny
    sx, sy = F.stop
    xx, yy = F.nostrils
    sharp = sm(0.36, 0.85, z)
    dir = -1 if g else 1
    if z > 0.02:
        q = join(
            (sx - 2, sy - 13),
            (sx + 2, sy - 6),
            (sx + 1.16, sy + 4),
            (nx + 1, ny - 2),
            (xx + 4, yy + 2),
            (xx - 4, yy - 2),
            (nx - 3.4, ny - 6),
            (sx - 2, sy + 7),
        ).close()
        draw(q, grad(sx, sy, nx, ny, D110, D90, D64), o=0.51 * sm(0.02, 0.56, z))
        draw(
            join((sx + 1, sy + 6), (nx - 1.2, ny - 3.4), (nx - 4.6, ny - 5.3), (sx - 0.46, sy + 11)),
            D220,
            o=0.61,
        )
        if z > 0.22:
            taper(
                (nx - 0.26, ny - 3.14),
                (sx - 0.31, sy + 1.81),
                1.26,
                K,
                0.28 + 0.69 * sm(0.16, 0.68, z),
                -1.34,
            )
            taper((nx - 0.51, ny - 1.69), (xx + 2.0, yy), 1.1, D36, 0.78)
            if z > 0.69:
                quill(
                    (sx + 0.43, sy + 2.1, nx - 0.59, ny - 4, 1.39, -1.4),
                    (nx - 0.9, ny - 4.7, nx - 0.74, ny - 2.8, 1.29),
                    c=WH,
                )
    if z < 0.87:
        with tr(nx - 3 * z, ny, 1.0 - z * 0.75, z * 12):
            a = 1.0 - sm(0.67, 0.87, z)
            with layer(a):
                draw("M-3.5 1L-.6 -5 1 -.33 .32 3Z", D140, o=0.61)
                cuts((-1, 2, 1, -4, 0.84, 1), (1, -3, 8, -6, 0.87, -0.44))
                slash((4, -3.91), (12, -4.12), -2, 0.83)
                if z < 0.47:
                    slash((-1.09, 1.42), (-9, -5.5), 1.48, 0.81, D36)
    if z > 0.11:
        taper((xx - 9.1, yy - 2.6), (xx - 2.68, yy - 3.66), 1.23, DARK, 0.96, -1.46)
        slash((xx - 8, yy - 0.29), (xx - 4.0, yy - 1.34), -0.23, 0.55, D64)
    if not g:
        # horizontal nasal seal and its short central barb
        bx = mix(sx, nx, 0.57)
        by = mix(sy, ny, 0.57)
        with tr(bx, by, 1 - 0.39 * z, 1.2 + 6 * z * h):
            draw(
                join(
                    (-28, -0.6),
                    (-11, -2.38),
                    (-2, -3.06),
                    (2, -2.64),
                    (26 - 21 * z, -1.84 + z),
                    (12 - 9 * z, 0.84),
                    (0.71, 5.16),
                    (-9, 1.43),
                ).close(),
                K,
            )
            teeth((-11, -2.35), (-3, -2.7), 4, 78, 6, 0.36, D110, 0.73)


def expression(F, smile, say):
    z, h, g = F.z, F.h, F.go
    # For a full profile only the near commissure is visible.
    shape = sm(0.48, 0.94, z)
    smile = cl(smile, -1.0, 1.08)
    talk = cl(say, 0.0, 1.21)
    breath = sm(0.02, 0.2, talk)
    wide = cl(0.77 + abs(smile) * 0.26 + talk * 0.11, 0.69, 1.09)
    stretch = F.mouthw
    length = (36 if g else 41) * wide
    x, y = F.lipx, F.lipy - 1.0
    L = -length * stretch * (1 + 0.59 * shape)
    R = length * stretch * (1 - 0.86 * shape) * (0.99 - 0.14 * z)
    last = F.M(60, 66, 76, 85, 87.3)
    R = min(R, max(2.8, last - x - 0.3))
    if 242 <= p.F < 264:
        L *= 1.23
        R += 0.9
        talk *= 1.11
    if 2073 <= p.F < 2084:
        L *= 1.06
        R += 2.0
    # Upper and lower lips have independent arcs and a bite asymmetry.
    t = 3.85 * smile + 1.82 * abs(smile)
    curve = 4.97 * smile
    ly = -curve - 2.1 * smile * smile + (0.21 if g else -0.82)
    ry = -curve + 0.93 * smile - 1.0 + smile * 0.66
    jaw = cl(27.0 * talk + 1.27 * breath + 0.94 * max(0, smile), 0.03, 26)
    if 5 <= p.F < 54:
        jaw = 5.0 + talk * 6
        ly = -4.45
        ry = -5.94
    if 1953 < p.F < 2002:
        jaw = 3.1 + 0.87 * breath
    if 2940 < p.F < 3004:
        jaw = 5.5
    with tr(x, y, 1, z * (4.6 - 16 * h), 1):
        c = mix(L, R, 0.539 + z * 0.16)
        u = (L, ly)
        v = (R, ry)
        top = (c, 1.83 * smile - 0.8)
        mid = (c, 1.11 + 2 * smile)
        under = join(
            (L + 3.9, ly + 0.31),
            (c, mid[1] + jaw + 1.6),
            (R - 0.47, ry + 0.61),
            (c + 2.0, jaw + 5.14),
            (L + 3.76, ly + 1.41),
        )
        if z < 0.83:
            draw(under, D140, o=0.44)
        if jaw > 1.51:
            lips = draw(
                join(
                    u,
                    (L * 0.64, ly * 0.36, c, top[1]),
                    (R * 0.74, top[1] * 0.45 + ry * 0.36, *v),
                    (R * 0.82 + c * 0.18, ry * 0.61 + jaw * 0.43),
                    (mix(c, R, 0.44), jaw + 0.66 * ry),
                    (c - 0.31, jaw + 1.12),
                    (mix(L, c, 0.62), jaw - 0.43 + 0.61 * ly),
                    (L * 0.77 + c * 0.23, 0.61 * ly + jaw * 0.45),
                ).close(),
                K,
                K,
                0.72,
            )
            with clip(lips):
                a = cl(jaw * 0.621, 1.76, 10.61)
                w = 0.29 * jaw
                left0 = off(u, 2.2, 0.71)
                right0 = off(v, -2.14, 0.61)
                tooth = join(
                    left0,
                    (c - 5, 2.0 * smile + 0.01, *right0),
                    (mix(R, c, 0.23), ry * 0.64 + a * 0.82),
                    (mix(c, R, 0.45), a + ry * 0.62 + 1.41),
                    (c + 3.8, a + 0.16),
                    (c + 0.8, a + 1.3),
                    (c - 3.0, a + 0.23),
                    (mix(L, c, 0.54), a + 0.41 * ly),
                    (mix(L, c, 0.24), ly * 0.74 + a * 0.69),
                ).close()
                draw(tooth, grad(0, -4, 0, a, D140, PAPER, WH), K, 0.61)
                if jaw > 5:
                    draw(
                        join(
                            (L + 2, jaw + 1 + ly),
                            (c, jaw * 0.54 + 1.98, R - 3, jaw + 0.71 + ry),
                            (c, jaw + 3.85),
                        ),
                        D180,
                        o=0.94,
                    )
                    for j, x0 in enumerate([0.21, 0.32, 0.48, 0.68, 0.77]):
                        x1 = mix(L, R, x0)
                        y1 = mix(ly, ry, x0) * 0.66 + 1.3
                        taper(
                            (x1, y1),
                            (x1 + z * 0.55, y1 + w * (0.58 + 0.29 * sin(j * 9))),
                            0.71,
                            D36,
                            0.82,
                        )
                    slash((L + 5, ly + 0.31), (R - 2.73, ry + 0.65), 6.6 * smile, 0.73, D64)
                if 358 <= p.F < 487 or 2073 <= p.F < 2084 or 2490 <= p.F < 2574:
                    draw(
                        join(
                            (L + 3, ly + 1),
                            (mix(L, R, 0.47), 0.21 + 3.0 * smile, R - 2.0, ry + 0.76),
                            (R - 6, ry + jaw),
                            (c, jaw + 0.97),
                            (L + 4, ly + jaw),
                        ),
                        D220,
                        o=0.48,
                    )
                    slash((c - 12, jaw * 0.61), (c + 12, jaw * 0.54), 0.79, 0.74, D90)
            slash((L + 0.11, ly - 0.16), (R - 0.51, ry - 0.69), 8.0 * smile, 1.51, K)
            slash(
                (L * 0.57, ly * 0.47 + 5.52 + jaw * 0.67),
                (R * 0.73, ry * 0.46 + jaw * 0.67 + 4.7),
                3.64,
                0.89,
                K,
            )
        else:
            taper(u, (c + 4, smile * 2.23), 2.07, K, 1, 1.3, 1.08)
            taper(v, (c - 3, smile * 2.2), 1.52, K, 1, -0.76, 1.27)
            slash((c - 14, 5.1), (c + 4, 5.76), 0.89, 0.74, D64)
        if smile > 0.19:
            taper(off(u, 0.35, 1.14), off(u, -1.49, -2.9), 2.64, K, 0.96)
            if z < 0.82:
                taper(off(v, -0.7, 1.4), off(v, 2.07, -2.12), 2.31, K, 0.89)
            slash(off(u, 2.4, 3.1), off(u, -3.72, -1.76), 0.63, 0.9, D64, 0.82)
        slash((c - 8.1, jaw + 6.24), (c + 9.5, jaw + 6.4), 1.41, 0.88, D64, 0.92)
        if detail(1.0):
            teeth((c - 8.1, jaw + 5.24), (c + 5.81, jaw + 5.4), 3.0, 69, 7, 0.48, D90, 0.58)
            slash((c + 1, jaw + 7.42), (c + 11, jaw + 7.94), 1.41, 0.64, D90, 0.6)


def curse(F):
    z = F.z
    h = F.h
    ex, ey = F.ear
    tx = F.brow
    ty = F.eyez
    with tr(tx, ty - 29 - 3 * z, 1.0 - 0.48 * z, -10 * z * h, 1 + abs(h) * 0.061):
        draw(
            "M-.6 -31L2.6 -18 1 -13 0 -7 -1 -12 -2.2 -18Z M-10 -32L-11 -19 -10 -15 -4 -11 -4 -3 -8 -1 -6 -7 -14 -14 -15 -20Z M10 -32L15 -21 14 -15 7 -8 9 -1 4 -5 4 -11 10 -17Z",
            K,
        )
        sl("M-10 -20L-11 -16 -7 -11 M12 -20L13 -16 8 -10", D64, 0.47)
    with tr(F.lipx, F.lipy - 6, 1 - 0.61 * z, -7 * z * h, 0.92):
        draw("M-13 -14L-10 -13 0 -4 9 -13 13 -13 9 -2 7 3 -8 2Z", K)
        teeth((-9, -8), (-3, -2), 9, 67, 5, 0.64, D110, 0.7)
    for side in (-1, 1):
        if side > 0 and z > 0.61:
            continue
        sidez = side * z
        with tr(
            tx + side * (56 - 19 * sidez - 13 * abs(z)),
            ty - 2 + (12 * h * sidez),
            side * (1.0 - 0.65 * sidez),
            side * 4 * h,
            1.0,
        ):
            draw(
                "M9 -44L13 -36 13 -30 8 -34Z M10 -46L11 -42 8 -44Z M12 31L15 25 18 25 31 16 23 24 33 26 24 27 31 37 19 29Z",
                K,
            )
        a = (ex + 13, ey + 31) if side < 0 else (F.M(80, 81, 83, 88, 91), ey + 29)
        b = (
            (F.M(-52, -42, -18, 12, 18), 59 + 7 * h)
            if side < 0
            else (F.M(55, 68, 77, 83, 85), 63 + 7 * h)
        )
        c = off(F.chin, side * (28 + 4 * sidez), -23.0)
        ends = off(c, side * 6.4, -3.0)
        path1 = draw(
            join(
                off(a, -0.15 * side, -6.0),
                off(b, 2.0 * side, -4.32),
                off(c, side, 1.5),
                off(c, -3.0 * side, -3.21),
                off(c, -7 * side, 2.81),
                off(c, -2 * side, -4.11),
                off(b, -0.9 * side, -4.61),
                off(a, -1.6 * side, -4.66),
            ).close(),
            K,
        )
        taper(off(b, 0.85, -5.1), off(c, -1.22, -3.2), 1.74, K, 0.96, -0.16, 0.83)
        with tr(*off(F.chin, side * 14, -18.5), side * 0.86, -2, 1):
            draw("M-1 -5L8 -6 4 5Z", K)
        with tr(*off(b, -5 * side, -9.2), side, 0, 1):
            draw("M-5 0L-1 -4 4 -4 2 -1Z", K)


def modelling(F):
    z, h = F.z, F.h
    cx, cy = F.chin
    ex, ey = F.ear
    tx = F.brow
    ty = F.eyez
    nx, ny = F.na, F.ny
    go = F.go
    v = cl((z - 0.14) * 1.53)
    # The screen tones are applied later. Use a few uninterrupted cut shapes
    # here, leaving paper showing in the cheek and nasal planes.
    if go and 5 <= p.F < 54:
        m = ty - 1
        draw(
            join(
                (-109, -110),
                (110, -140),
                (111, 143),
                (tx, 143),
                (tx - 1, ty + 14),
                (-38 + tx, m + 23),
                (-103, m + 7),
            ),
            grad(-71, ty, 66, ty, D140, D110, D90),
            o=0.93,
        )
        draw(
            join((-110, m + 4), (-43, m + 23), (tx - 1, ty + 14), (tx - 1, 126), (-108, 141)),
            WH,
            o=0.74,
        )
        with tr(tx, ty):
            draw(
                "M-91 -12L-61 -23 -64 -24 -47 -14 -53 -19 -18 -11 -6 13 -27 3 -14 13 -42 0 -69 1Z M94 -44L46 -26 55 -29 20 -16 27 -16 11 1 10 11 32 -5 80 -7Z",
                D64,
                o=0.47,
            )
            etch(-19, 6, 9, 3, 9, -11, 6, 0.46, D36, 0.68)
            teeth((9, 5), (19, 7), 8, -53, 9, 0.61, D36, 0.7)
        slash((-69, 50), (-13, 110), 4.0, 0.79, WH)
    else:
        far = F.M(81, 80, 83, 91, 94)
        draw(
            join(
                (ex - 4, ey - 22),
                (ex + 16, ey - 23),
                (ex + 10, ey + 2),
                (ex + 18, ey + 6),
                (ex + 18, ey + 18),
                (ex + 26, ey + 37),
                (ex + 19, ey + 32),
                (cx - 38, cy - 26),
                (cx + 5, cy + 6),
                (cx - 31, cy + 2),
                (ex - 12, ey + 49),
            ),
            grad(ex - 10, ey, cx, cy, D64, D140, D180),
            o=0.67,
        )
        draw(
            join(
                (far + 12, -113),
                (far + 14, 139),
                (cx + 3, cy + 7),
                (far - 17, F.lipy + 18),
                (far - 9, ny),
                (far - 23, ty + 8),
                (far - 5, ty - 14),
                (tx + 31, ty - 35),
            ),
            grad(far + 1, ty, far - 36, ny, D90, D180),
            o=0.33 * (1 - 0.8 * z),
        )
        draw(
            join(
                (-120, -77),
                (90, -121),
                (103, ty - 21),
                (tx + 31, ty - 17),
                (tx + 8, ty - 6),
                (tx - 19, ty - 21),
                (tx - 52, ty - 13),
                (ex + 3, ey + 2),
            ),
            grad(tx, ty - 68, tx, ty - 15, (D90, 0.46), (D140, 0.34)),
        )
        if not go:
            draw(
                join(
                    (ex + 6, ey + 3),
                    (tx - 35, ty - 19),
                    (tx + 4, ty - 12),
                    (tx + 46, ty - 21),
                    (103, -53),
                    (113, -142),
                    (-126, -131),
                ),
                D90,
                o=0.42,
            )
            draw(
                join(
                    (tx - 18, ty + 1),
                    (tx - 2, ty - 13),
                    (nx + 11, ny - 6),
                    (nx, ny + 1),
                    (nx - 13, ny - 7),
                ),
                D110,
                o=0.56,
            )
            if 503 <= p.F < 575 or 1006 <= p.F < 1017:
                fill(
                    grad(
                        0,
                        ty - 99,
                        0,
                        ty + 42,
                        (K, 0.92),
                        (D36, 0.72),
                        (D64, 0.32),
                        (D220, 0),
                        stops=(0, 0.47, 0.71, 1),
                    )
                )
        else:
            if getattr(p, "highkey", False) and not 1068 <= p.F < 1094:
                draw(
                    join(
                        (-120, -107),
                        (103, -99),
                        (94, ty + 5),
                        (tx, ty - 7),
                        (tx, ty + 9),
                        (tx - 33, ty + 1),
                        (-86, ty - 11),
                    ),
                    D90,
                    o=0.27,
                )
            if 2017 <= p.F < 2025:
                fill(grad(0, ty - 64, 0, ty + 53, (K, 0.99), (K, 0.83), (D36, 0.72), (D140, 0.03)))
            if 2938 <= p.F < 3004:
                draw(
                    join(
                        (-98, ty - 56),
                        (92, ty - 36),
                        (91, ty - 5),
                        (42, ty - 16),
                        (1, ty - 10),
                        (-48, ty - 14),
                        (-110, ty + 0.8),
                    ),
                    D90,
                    o=0.49,
                )
                glow(7, 58, 69, WH, 0.21)
        if z > 0.25:
            draw(
                join(
                    (tx - 6, ty - 6),
                    (nx - 7, ny - 5),
                    (F.nostrils[0] + 1.0, ny + 4),
                    (nx, ny + 0.61),
                    (tx + 7, ty + 2),
                ),
                grad(tx, ty, nx, ny, (D180, 0.06), (D110, 0.42)),
            )
            slash((tx + 3.0, ty + 6.1), (nx, ny - 2), -0.35, 1.06, WH, 0.81 * v)
        if detail(0.61):
            teeth((ex + 7, ey + 13), (ex + 18, ey + 32), 16, 43, 13, 0.71, D36, 0.81)
            cuts(
                (ex + 9, ey + 13, ex + 16, ey + 29, 1.1, -2),
                (ex + 11, ey + 17, ex + 25, ey + 39, 0.71, -0.64),
            )
            quill(
                (cx - 52, cy - 39, cx - 18, cy - 7, 1.37, 2.91),
                (cx - 18, cy - 4.71, cx + 4, cy - 2, 1.09, 1.92),
                c=PAPER,
                o=0.9,
            )


def battlewear(F, hurt):
    z, h = F.z, F.h
    go = F.go
    t = p.F
    cx, cy = F.chin
    ex, ey = F.ear
    x = F.M(-58, -37, -12, 19, 38)
    y = F.eyez + 29 + 7 * z
    heavy = 1819 <= t < 1934 or t >= 2300
    if not go:
        heavy = p.F < 110 or p.F > 1860
    if not go and t < 110:
        hurt = 0.61
    if 1985 <= p.F < 2117 and not go:
        heavy = False
    if t > 1637 and go:
        hurt = max(hurt, 0.25)
    if not go and 1006 <= t < 1017:
        hurt = max(0.39, hurt)
    if t < 1638 and not hurt:
        return
    if 2654 <= t <= 2816:
        heavy = False
    if hurt < 0.01 and not heavy:
        return
    with layer(cl(0.91 * hurt + 0.36 * (heavy))):
        with tr(x, y, 1.0 - 0.23 * z, 14 - 16 * h - 5 * z, 1.0):
            if heavy:
                shade = draw(
                    "M-17 -2L10 -3 4 1 12 0 13 5 8 7 17 9 11 14 13 16 3 19 6 22 -8 25 -13 19 -8 17 -19 16 -12 12 -20 10 -9 6 -14 4Z",
                    D140,
                    o=0.83,
                )
                etch(-14, 0.82, 12, 19, 19, -9.1, 17, 0.58, DARK, 0.89)
                scratch(-18, 9, 21, -36, 13, 0.68, 0.49, 0.96, D36, 0.88, 42)
            cuts(
                (-14, -1, 6, -5, 0.92, 1),
                (-16, 2, 3, -4, 0.82),
                (-6, 4, 9, -1, 0.54),
                (-11, 6, 13, 1, 0.92),
                (-14, 15, -1, 9, 1.23, 1),
                (-7, 17, 7, 13, 0.63),
                (-5, 22, 9, 15, 0.88),
                (2, 24, 9, 19, 0.75),
            )
            if t > 1953:
                sl("M9 28L21 25 13 28 18 26 M10 33L18 29 M-4 23L6 19 M6 35L13 33", DARK, 0.72)
                scratch(14, 24, 10, -28, 7, 0.62, 0.61, 0.86)
        if t >= 1770:
            teeth(
                (ex + 9, ey + 31), (cx - 14, cy - 4), 16 if heavy else 8, -37, 23, 0.68, D36, 0.87, 639
            )
            cuts(
                (cx - 28, cy - 17, cx - 13, cy - 20, 0.83, -0.7),
                (cx - 18, cy - 8, cx - 6, cy - 11, 0.72),
                (cx - 14, cy - 6, cx - 4, cy - 9, 0.81),
            )
            with tr(F.na - 32.0 + z * 6, F.ny - 21, 1):
                sl("M1 2L7 0 3 2 M3 9L4 7 8 6 M8 14L12 11 M-7 -5L-3 -6 -7 -4Z", K, 0.74)
        rd = random.Random(900 if go else 500)
        if detail(0.74):
            for j in range(43 if heavy else 18):
                u = rd.uniform(-1, 1)
                v = rd.uniform(0.06, 0.87)
                px = mix(ex + 11, 83, (1 + u) * 0.5)
                py = mix(F.eyez - 34, cy, v)
                if py < y or abs(px - F.na) < 19:
                    continue
                w = rd.uniform(0.27, 1.14)
                blade(
                    (px, py),
                    (px + w * rd.uniform(1, 4), py - w * rd.uniform(1, 3)),
                    w,
                    K,
                    rd.uniform(0.5, 0.99),
                )
    if not go and p.F >= 3004:
        # Break up the burns with interrupted calligraphic edges. Leave the
        # nose band, the eye slits and the clenched teeth high in value.
        with tr(F.brow, F.eyez, 1):
            draw(
                "M-46 -66L-29 -53 -22 -41 -25 -38 -11 -24 -16 -26 -9 -12 -17 -15 -20 -4 -28 -14 -32 -16 -36 -29 -51 -31 -48 -37 -54 -46 -50 -44 -51 -53Z M15 -58L28 -46 25 -35 30 -25 22 -29 18 -34Z",
                D64,
                o=0.78,
            )
            scratch(-49, -37, 24, -21, 17, 1.06, 1.32, 1.71, K, 0.97, 539)
            teeth((-52, -34), (-18, -14), 17, 32, 11, 1.23, DARK, 0.94, 38)
            scratch(-11, -59, 13, 29, 6, 1.11, 0.22, 1.73, K, 0.84, 62)
            sl(
                "M-36 -51L-38 -38 -36 -27 -22 -17 -26 -11 -12 2 M-43 -39L-36 -34 -24 -32 M21 -34L25 -24 18 -16",
                K,
                1.43,
            )
            slash((-47, 9), (2, 19), -7, 2.62, K, 0.83)
        scratch(F.na - 52, 33, 18, -43, 24, 0.81, 1.34, 1.13, K, 0.96)
        with tr(F.lipx, F.lipy, 1):
            draw(
                "M-47 -17L-32 -14 -25 -7 -9 -3 -15 -1 -30 4 -15 14 -19 9 -12 12 -8 17 -2 15 4 22 8 19 14 25 11 37 -14 38 -32 24 -48 13 -30 16 -46 9 -37 7 -55 -2 -48 -2 -54 -10Z",
                D36,
                o=0.82,
            )
            scratch(-36, 1, 21, 22, 14, 1.36, 0.82, 1.31, K, 0.98, 348)
            scratch(-6, 19, 18, -29, 11, 1.12, 0.57, 1.42, K, 0.89, 349)
            teeth((-37, -6), (-21, 12), 13, 41, 13, 1.21, K, 0.97, 188)
            sl(
                "M-33 -7L-19 -1 -29 -1 -18 5 -34 3 -22 9 -29 8 -14 18 -19 16 -7 23 M19 4L36 -7 31 2 41 2 30 11 38 5",
                K,
                1.56,
            )
            quill(
                (-36, 9, -19, 19, 1.61, 1),
                (-29, 15, -21, 17, 0.93, 1),
                (4, 19, 12, 18, 0.86, -2),
                c=D180,
            )
            scratch(36, -3, 12, -41, 12, 0.92, 1.1, 1.6, K, 0.87, 342)


def downpour(F):
    # Brush cuts during the sudden change of value in the shrine.
    rd = random.Random(200)
    x, y = F.na, F.eyez
    with tr(x - 13, y + 7, 1, -22):
        for j in range(31):
            ax = rd.uniform(-115, 50)
            ay = rd.uniform(-99, 106)
            dx = rd.uniform(24, 111)
            dy = rd.uniform(-59, -7)
            v = rd.uniform(0.85, 4)
            slash((ax, ay), (ax + dx, ay + dy), rd.uniform(-7.2, 7.2), v, K, 0.98)
            if j % 3:
                teeth((ax, ay), (ax + dx * 0.45, ay + dy * 0.39), 18, -14, 7, 0.83, K, 0.88)
            torn(ax + 16, ay - 11, rd.uniform(0.13, 0.57), 9, K)
        for j in range(99):
            a = rd.uniform(-172, 91)
            b = rd.uniform(-96, 122)
            v = rd.uniform(0.24, 2.21)
            oval(a, b, v, v * 1.2, K)
        tear(-13, 14, 0.88, 12, K)
        tear(36, -51, 1.03, 24, K)


def head(q, gaze, op, fury, say, hurt, pitch, power, smile):
    from locks7 import frontlocks, underlay

    d, z, h = turn(q, pitch)
    go = q.is_gojo
    F = Planes(go, z, h, say, fury)
    wind = q.wind * d
    with tr(0, 0, d, 0, 1):
        ex, ey = F.ear
        cx, cy = F.chin
        underlay(F, wind, d)
        if z < 0.385:
            with tr(F.M(87, 85, 76, 61, 52), -8 - 22 * h, -1.0 + sm(0.07, 0.44, z) * 0.94, 0, 1):
                helix(0, 0, 0, h, True)
        skin = draw(
            F.projection(),
            grad(-23, -109, 13, 110, D200, PAPER, "efeff2", D220)
            if go
            else grad(-51, -82, 41, 92, D180, D200, D220, D180),
            K,
            1.55,
        )
        with clip(skin):
            modelling(F)
            if not go:
                curse(F)
            if go and 1820 <= p.F < 1934:
                downpour(F)
            battlewear(F, hurt)
            for xx, yy, k, a, r, side in sockets(go, z, h)[::-1]:
                if abs(k) < 0.064:
                    continue
                dead = go and 2938 <= p.F < 3004 and side * d < 0
                with tr(xx, yy, k, a, r):
                    ink_eye(
                        go,
                        op if not (2017 <= p.F < 2025) else 0.01,
                        fury,
                        gaze * side * d,
                        power,
                        z,
                        h,
                        side,
                        dead,
                        smile,
                    )
            bridge(F)
            expression(F, smile, say)
            if go and 3157 <= p.F < 3269:
                xx, yy, *_ = sockets(True, z, h)[0]
                scratch(xx - 31, yy - 23, 18, -19, 16, 0.78, 0.66, 2.41, DARK, 0.88, 174)
                scratch(xx - 13, yy + 16, 22, -15, 8, 0.8, 0.93, 1.11, K, 0.97, 7184)
                teeth((ex + 7, ey + 21), (cx - 15, cy - 9), 23, -26, 41, 0.69, DARK, 0.81, 714)
        line(skin, K, 1.27)
        if z > 0.017 and detail(0.67):
            cut = F.njaw
            slash(off(cut, 6, 11), off((cx, cy), -14, -1), 1.81, 0.91, D36, 0.81)
        helix(ex, ey, z, h)
        frontlocks(F, wind, d)
