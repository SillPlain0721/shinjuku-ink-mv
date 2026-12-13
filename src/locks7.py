"""人物与动作 ｜ 五条悟银发与宿傩黑发的分束和转面。"""

import paint as p
import random
from dataclasses import dataclass
from math import cos, pi, sin
from noir import K, WH, scratch
from paint import add, cl, clip, draw, grad, ip, mix, off, polar, sm, tr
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
    detail,
    join,
    sl,
    slash,
    taper,
    teeth,
)
from studio import left, quad, rot, times, unit


def curtain():
    f = p.F
    return (
        5 <= f < 54
        or 128 <= f < 487
        or 1029 <= f < 1112
        or 1240 <= f < 1471
        or 1934 <= f < 2073
        or 2466 <= f < 2574
    )


def crest():
    f = p.F
    return 2311 <= f < 2443 or 2162 <= f < 2277 or 1850 <= f < 1886 or 1571 <= f < 1820 or f >= 2574


@dataclass
class Hair:
    go: bool
    wind: float
    h: float
    z: float
    d: int

    def __post_init__(self):
        self.t = p.T * 6.21
        self.w = cl(self.wind, -150, 150) * (0.78 if self.go else 0.34)
        self.long = curtain()
        self.tall = crest()
        self.line = 1.18 if detail(0.67) else 1.86
        self.fin = detail(1.04)
        self.mid = detail(0.5)
        self.back = 0
        self.base = "ededf0" if self.go else "10101b"
        self.ink = "17171e" if self.go else "05050c"
        self.mist = D180 if self.go else D36
        self.nib = D90 if self.go else D64
        self.glint = WH if self.go else D110
        self.screen = sm(1.21, 1.97, p.C.m.z / p.SCALE)

    def wiggle(self, x, y, key=0):
        a = self.t + x * 0.039 + y * 0.041 + key * 0.493
        return 0.9 * sin(a) + 0.51 * sin(1.634 * a + 0.3) + 0.73 * cos(a * 0.43 + key)

    def lock(self, a, b, e, r=9.0, drift=1, wide=0.73, tone=None, index=0, fly=0, light=1, intensity=1):
        sx, sy = e
        if self.go and (index < 20 or 58 <= index <= 70 or 97 <= index <= 102):
            # The tips lie back with the turn. Keep irregular arcs instead of a
            # mechanical fan of triangles, especially where the hair is swept up.
            k = cl((-sy - 35) / 105)
            sx *= 0.94
            sy += k * (6 if self.long else 17)
            if self.long and index < 20 and abs(sx) > 80:
                sx *= 0.96
            bx, by = b
            bx = bx * 0.935 + cos(3.71 * index + 0.71) * 10.5
            by += 4.7 * k + 4.0 * cos(3.81 * index)
            if not self.long:
                sx -= k * self.z * 12
                bx -= k * self.z * 7.0
                sy += k * 3.51
            b = bx, by
            r *= 1.17
        elif not self.go and (index < 20 or 58 <= index <= 74):
            sy += cl((-sy - 34) / 92) * 9
            bx, by = b
            b = bx - 4.0 - 4.0 * self.z, by + 5.74
        sh = self.wiggle(sx, sy, index)
        w = self.w * 0.139 * drift
        bend = drift * sh * (1.8 if self.go else 0.71)
        e = (sx + w + bend * 1.76, sy + bend + w * 0.37)
        b = off(b, w * 0.29 + bend * 0.37, bend * 0.42)
        n = left(unit(a, b))
        v = left(unit(a, e))
        # A clump is broad at its shoulder and splits to a fine point.
        b1 = add(b, times(v, r * wide * 1.16))
        b2 = add(b, times(v, -r * (1.95 - wide)))
        a1 = add(a, times(n, r * 0.88))
        a2 = add(a, times(n, -r * 0.98))
        if fly:
            b1 = off(b1, fly * 3, fly * -1.3)
        ax = unit(a, e)
        t0 = 2.6 + 0.74 * sin(index * 9.31)
        t1 = 1.6 + 0.71 * cos(index * 17)
        split0 = add(ip(a1, a, 0.41), times(ax, -t0 * r * 0.34))
        split1 = add(ip(a2, a, 0.53), times(ax, -t1 * r * 0.5))
        s = join(a1, (*b1, *e), (*b2, *a2), split1, add(a, times(ax, 2.3)), split0).close()
        draw(s, tone or self.base)
        if not self.mid and not self.go:
            return
        if (
            (38 <= index <= 47 and not self.go)
            or (97 <= index <= 102 and self.go)
            or (17 <= index <= 24 and self.go)
        ):
            taper(split0, ip(b1, e, 0.21), 1.39, self.ink if self.go else D36, 0.83, -2.41)
            taper(split1, ip(a2, b2, 0.49), 1.03, self.nib, 0.92, 0.89)
        l = quad(a1, b1, e, 0.08)
        q = quad(a2, b2, e, 0.31)
        # shade follows the sweep. No per-strand gradients.
        if r > 7.4 and self.go:
            darkside = join(
                quad(a2, b2, e, 0.236),
                (*ip(b1, b2, 0.92), *e),
                (*ip(b1, b2, 0.77), *quad(a2, b2, e, 0.49)),
            )
            draw(darkside, self.mist, o=0.81)
        weight = self.line * intensity
        tint1 = self.ink
        tint2 = self.ink if self.go else D36
        sl(join(l, (*ip(b1, e, 0.08), *e)), tint1, weight)
        sl(join(q, (*ip(b2, e, 0.31), *e)), tint1, 0.9 * weight)
        taper(quad(a2, b2, e, 0.51), quad(a2, b2, e, 0.16), weight * 1.31, tint2, 0.9, -0.73)
        if self.mid:
            m = ip(b1, b2, 0.66)
            slash(quad(a2, b2, e, 0.74), add(a, times(n, -r * 0.18)), 1.76, 0.82, tint2, 0.89)
            if light:
                tip = quad(a1, b1, e, 0.92)
                sl(
                    join(quad(a1, b1, e, 0.51), (*ip(b1, e, 0.5), *tip)),
                    self.glint,
                    0.93 * weight,
                    0.88 if self.go else 0.58,
                )
        if self.fin and (not self.go or index % 4 != 1):
            # Each internal stroke has a different entry and exit.
            for j in range(1 + (r > 12 and not self.go)):
                u = 0.07 + 0.13 * j + 0.07 * sin(19 * index + j)
                h0 = quad(a2, b2, e, 0.67 + 0.13 * cos(index * 4.75 + j * 3.45))
                L = ip(h0, quad(a1, b1, e, 0.7), 0.236 + 0.21 * j)
                kk = ip(b2, b1, 0.27 + 0.19 * j)
                A = ip(a, a2, 0.56 - 0.47 * j)
                t = quad(A, kk, e, u)
                sl(
                    join(t, (*ip(kk, e, 0.46 + j * 0.06), *L)),
                    self.nib if self.go else D64,
                    0.49,
                    0.83 if self.go else 0.59,
                )
            if r > 7 and index % 3 == 0:
                q0 = quad(a1, b1, e, 0.29)
                d = add(e, times(v, 1.91))
                sl(
                    join(q0, (*off(ip(b1, e, 0.33), -1.5, 2), *d)),
                    tint1,
                    0.59 if self.go else 0.73,
                    0.75,
                )
        if fly and self.mid:
            tip = off(e, 5.4 * fly, 4.0 * fly)
            sl(
                join(quad(a2, b2, e, 0.48), (*add(ip(b2, e, 0.56), times(v, -3.87)), *tip)),
                self.nib,
                0.69,
                0.78,
            )
        return e


def underlay(F, wind, d):
    g = F.go
    z = F.z
    H = Hair(g, wind, F.h, z, d)
    ex, ey = F.ear
    # Compressed nape sits behind the ear and meets the nuchal plane.
    with tr(-z * 7, -11 * F.h, 1.0 - 0.02 * z, 0, 1):
        draw(
            "M-94 3 Q-117 -50 -88 -103Q-55 -142 1 -141Q64 -137 83 -99Q112 -47 90 2L54 44 -46 40 -46 46 -72 36 -88 31 -83 26Z",
            grad(-98, 23, -7, -110, D110, D180, D200, D220) if g else K,
            K,
            1.73,
        )
        for f in (-1, 1):
            if f > 0 and z > 0.27:
                continue
            with tr(0, 0, f, 0, 1):
                for j, (x, y, w) in enumerate(
                    [
                        (69, 59, 12),
                        (94, 47, 11),
                        (108, 38, 13),
                        (107, 23, 14),
                        (117, 11, 12),
                        (119, -12, 15),
                        (128, -21, 16),
                    ]
                ):
                    r = 0.97 if g else 0.82
                    H.lock(
                        (69 - j * 1.67, -19 - 7 * j),
                        (80 + j * 3.0, 24 - j * 7.7),
                        (x * r, y * (0.92 if g else 0.78)),
                        w,
                        0.54,
                        1,
                        D180 if g else "0a0910",
                        17 + j,
                        0,
                        j % 2,
                    )
    if z > 0.25:
        k = sm(0.25, 0.98, z)
        with tr(-56 - 9 * z, ey - 12, k, 0, 1):
            sh = draw(
                "M-45 -27Q-41 14 -27 35 L-24 41 -14 42 3 51 32 46 49 31 8 -14Z",
                grad(-41, 1, 21, 17, D140, D180, D200) if g else D36,
                K,
                1.4,
            )
            with clip(sh):
                for j in range(24):
                    x = -40 + j * 2.8
                    y = 16 + j * 1.29
                    slash((x, y + 19), (x + 12, y - 28), 0.7, 0.85, DARK if j % 2 else D110, 0.89)
                teeth((-34, 11), (11, 24), 22, 56, 21, 0.97, K, 0.81)


# The spikes along the silhouette. For a three-quarter angle the locks
# on the far side compress and the part slides toward the visible orbit.
crownshape = [
    (-72, -20, -86, -1, -109, -2, 11),
    (-68, -37, -97, -15, -125, -19, 16),
    (-68, -50, -107, -39, -132, -51, 14),
    (-62, -63, -119, -68, -132, -92, 17),
    (-59, -82, -109, -79, -142, -72, 15),
    (-47, -91, -109, -113, -118, -136, 18),
    (-41, -94, -72, -134, -111, -147, 15),
    (-38, -100, -91, -123, -81, -161, 18),
    (-19, -103, -72, -145, -64, -178, 14),
    (-9, -111, -41, -139, -49, -167, 15),
    (0, -103, -57, -157, -17, -185, 21),
    (11, -112, 6, -169, 19, -185, 14),
    (17, -101, 3, -153, 49, -176, 21),
    (28, -104, 48, -133, 72, -179, 17),
    (34, -82, 69, -131, 94, -156, 16),
    (58, -79, 86, -110, 113, -128, 19),
    (64, -71, 115, -94, 134, -108, 14),
    (61, -69, 104, -61, 121, -78, 16),
    (73, -43, 121, -53, 125, -36, 13),
    (70, -40, 96, -31, 111, -12, 11),
]


def crown(H, back=False):
    z = H.z
    h = H.h
    g = H.go
    for j, (ax, ay, bx, by, tx, ty, rad0) in enumerate(crownshape):
        f = cl((tx - 18) * 0.014)
        hw = H.w * 0.06
        skew = -1 if j <= 11 else 1
        dx = (-26.0 - 14 * cos(1.4 * j)) * z
        dy = 0
        if H.long and g:
            dy = 20.0 + (5.1 * cos(j * 2.7) if j > 4 and j < 15 else 1.0)
            if abs(tx) > 90:
                dy += 9.41
        elif H.tall and g:
            dy = -14.5 * (1.0 - abs(tx) * 0.006)
            dx -= 15 * z
        if not g:
            dy = -6 if 4 < j < 14 else -15
            tx *= 0.9
            bx *= 0.9
        # Do not let the far, anterior silhouette slide inside the forehead.
        dx *= 1 - 0.93 * f
        if g and not H.long and z > 0.16:
            dy -= 21 * z * sm(1, 8, j) + 13 * z * f
        if 5 <= p.F < 54 and g:
            tx *= 1.08
        if p.F >= 3157 and g:
            dy -= 6 * sm(6, 14, j)
            dx -= 17 * z * (1 - f)
        if not g and j in (0, 1, 18, 19):
            continue
        k = sm(0, 0.85, z) * sm(11, 17, j)
        if k > 0.41 and j >= 18:
            continue
        if g and (j < 2 and z < 0.24 or not H.long and j in (5, 11) and z < 0.72):
            continue
        X = tx + dx + hw + 7 * sin(4.216 * j)
        if g and j in (1, 5, 11, 15):
            X += 13.2
        if g and j in (2, 6, 16):
            X -= 9.3
        if z > 0.48 and j in (0, 1, 2):
            X += 13.0 * z
        Y = ty + dy + 5 * sin(j * 57.83) - 9 * h
        if g:
            # Pinch and kink the tips above the occiput. Shorter and more
            # asymmetric in the opening, windswept in the combat sequence.
            if j in (3, 6, 8, 12, 15):
                Y += 12
            if j in (3, 5, 10, 11, 16):
                Y -= 9
            if j == 10 and H.long:
                X += 11.0
                bx += 8
            if j == 8 and H.long:
                bx -= 10
                by += 6
            if j == 15:
                bx -= 13
            if j == 13:
                bx += 9
            if H.long and j > 3 and j < 12:
                X -= 6.0 - j
            if H.long and j in (8, 9):
                Y -= 7.0
            bx = mix(bx, 0.55 * ax + 0.45 * X, 0.19)
            by = mix(by, 0.55 * ay + 0.45 * Y, 0.23)
            if 3 < j < 18 and H.long:
                Y -= 6.0
        sx = -1 if X < 0 else 1
        if not g:
            # Stiff, high and razor sharp at the ends, as in the black-haired silhouette.
            bx = mix(bx, (ax + X) * 0.5, 0.61)
            by = mix(by, (ay + Y) * 0.5, 0.62)
        H.lock(
            (ax, ay - 4.0 * h),
            (bx + 0.52 * dx, by + 0.29 * dy - 8 * h),
            (X, Y),
            rad0 * (0.826 if not g else 0.78),
            0.93,
            0.64,
            H.base,
            j,
            (-1 if j % 3 else 1) if j in (3, 7, 10, 14, 16) else 0,
            j % 3,
            1.03,
        )


def nape(H, F):
    # Lines of the shaved part radiate from above the ear under the longer locks.
    ex, ey = F.ear
    z = H.z
    h = H.h
    x = ex + 14 + 9 * z
    y = ey - 5 + 21 * z * h
    dark = D90 if H.go else K
    a = (-99 - 5 * z, -36 - 15 * h)
    b = (x + 10, y - 39 + 10 * h)
    sh = draw(
        join(
            (x, y + 14),
            (ex + 4, ey - 14, ex - 8, ey - 14),
            (-108 - 3 * z, ey - 7),
            a,
            (-83, -97),
            b,
            (x + 5, y - 6),
        ).close(),
        D180 if H.go else D36,
        H.ink,
        1.01,
    )
    if H.mid:
        with clip(sh):
            teeth((-109, -4), (x + 13, y - 5), 41, -37, 18, 1.15, dark, 0.84, 333)
            teeth((x + 4, y + 4), (x + 13, y - 29), 39, 217, 11, 1.13, H.ink, 0.81, 131)
            teeth((ex + 2, ey - 6), (ex - 41, ey - 4), 17, -112, 20, 0.79, dark, 0.92, 124)
            scratch(x - 14, y - 12, 19.0, 17, 9, 0.73, -1.6, 2.14, H.nib, 0.8, 91)
    return x, y


def hairline(H, F):
    z = H.z
    h = H.h
    tx = F.brow * 0.965
    g = H.go
    ex, ey = F.ear
    x, y = nape(H, F)
    u, v = tx, F.eyez - (57 if g else 68) - 7 * z - 4 * h
    l = F.M(78, 84, 91, 91, 87)
    m = (l - u) / 77
    c = (x + 8 + z * 13, v + 13)
    q = (x + 18 + (11 * z), v - 9)
    # Irregular temples. The white space preceding a tuft shows the direction
    # of growth. When facing in profile the receding side ends at the hairline.
    top = join(
        (x, y + 7.0),
        (x + 3, y - 18),
        (x + 6 + z * 8, y - 4),
        c,
        (c[0] - 3, c[1] + 4),
        q,
        (u - 36, v - 14, u - 14, v - 7),
        (u - 21, v - 12),
        (u - 8, v - 6),
        (u - 12, v - 10),
        (u, v),
        (u + 11 * m, v - 10),
        (u + 9 * m, v - 7),
        (u + 37 * m, v - 14, u + 51 * m, v - 8),
        (l - 7 * m, v + 12),
        (l - 9 * m, v + 6),
        (l - 1, v + 43 * (1 - z)),
        (l + 3, v + 34 * (1 - z)),
        (l + 5, (-6 + 16 * h) * (1 - z) + (v + 4) * z),
    )
    b = F.M(97, 100, 102, 101, 96)
    # Fill between the curved hairline and crown, without flattening the head.
    path = join(
        (x, y + 7.0),
        (x + 3, y - 18),
        (x + 6 + z * 8, y - 4),
        c,
        (c[0] - 3, c[1] + 4),
        q,
        (u - 36, v - 14, u - 14, v - 7),
        (u - 21, v - 12),
        (u - 8, v - 6),
        (u - 12, v - 10),
        (u, v),
        (u + 11 * m, v - 10),
        (u + 9 * m, v - 7),
        (u + 37 * m, v - 14, u + 51 * m, v - 8),
        (l - 7 * m, v + 12),
        (l - 9 * m, v + 6),
        (l - 1, v + 43 * (1 - z)),
        (l + 3, v + 34 * (1 - z)),
        (l + 5, (-6 + 16 * h) * (1 - z) + (v + 4) * z),
        (b, (-43 + 16 * h) * (1 - z) + (v - 13) * z),
        (103 - 5 * z, -106 + 5 * h, 67, -129),
        (5, -164, -59, -133),
        (-109, -109, -105 - 6 * z, -31 - 12 * h),
        (x - 13, ey - 18),
        (x, y + 7.0),
    ).close()
    draw(path, H.base)
    sl(top, H.ink, 1.54)
    if H.mid:
        for j in range(13):
            t = j / 13
            xx = mix(q[0] + 3, u - 5, t)
            yy = v - 9.0 - 4 * sin(pi * t) + t * 3
            taper(
                (xx, yy),
                (xx - 13 - 26 * z - 4.0 * cos(j), yy - 12 - 13 * sin(j * 7.84)),
                1.32 if j % 3 else 2.41,
                H.ink if g else H.mist,
                0.86,
                1.71,
            )
        scratch(x + 6, y - 25, 10.0, -127, 7, 0.98, -1.36, 1.71, H.ink if g else D64, 0.83, 178)
        if m > 0.38:
            teeth((u + 3, v - 3), (l - 13 * m, v - 6), 14, -71, 14, 0.8, H.nib, 0.89)
    return x, y, u, v


def falling(H, F, x, y, u, v):
    t = F.eyez
    z = F.z
    # Longer in the centre between the eyes. At the temple the lowest
    # strands are swept clear of the nearer iris by the brow bone.
    left0 = (u - x) / 76
    right0 = mix(1.0, 0.46, z)

    def loc(k, b):
        r = left0 if k < 0 else right0
        return (u + k * r + z * sm(-66, -19, b) * 5.13, t + b)

    far = sm(0.15, 0.88, z)
    locks = [
        (-49, -91, -91, -46, -91, -3, 13),
        (-35, -92, -76, -52, -84, 6, 9),
        (-33, -71, -75, -25, -73, 15, 10),
        (-26, -71, -61, -20, -57, -7, 8),
        (-15, -81, -68, -32, -90, -31, 10),
        (-31, -79, -52, -30, -78, -23, 9),
        (-25, -67, -47, -26, -49, -15, 8),
        (30, -91, 71, -58, 92, 4, 15),
        (38, -83, 75, -46, 82, -16, 9),
        (27, -75, 71, -29, 70, 15, 11),
        (28, -66, 49, -29, 57, -14, 8),
        (26, -86, 57, -23, 53, -7, 9),
        (16, -66, 48, -30, 39, -16, 10),
        (-12, -100, -57, -37, -68, -29, 12),
        (-4, -90, -40, -39, -52, -31, 9),
        (2, -86, -33, -37, -36, -16, 12),
        (4, -68, -21, -24, -29, -11, 7),
        (0, -84, 17, -43, 14, -7, 11),
        (12, -79, 35, -32, 28, -12, 11),
        (-4, -78, -21, -24, -11, 6, 9),
        (3, -72, 10, -23, 1, 13, 8),
        (-6, -90, -2, -21, -13, -2, 8),
    ]
    if 5 <= p.F <= 54:
        locks[-4] = (13, -89, 29, -51, 26, -19, 9)
    if z > 0.48:
        locks[7] = (17, -97, 44, -68, 61, -14, 17)
        locks[-5] = (7, -87, 29, -55, 37, -12, 11)
        locks[3] = (-46, -90, -43, -32, -66, -17, 9)
    for j, (ax, ay, bx, by, cx, cy, r) in enumerate(locks):
        if z > 0.68 and j in (9, 10, 11, 12):
            continue
        a, b, c = loc(ax, ay), loc(bx, by), loc(cx, cy)
        if j in (0, 1, 2, 3, 4, 5):
            b = off(b, 0, (y - t) * 0.51)
            c = off(c, 0, (y - t) * 0.79)
        if j in (9, 11, 12):
            c = off(c, 6 * far, -15 * far)
        if j in (18, 19, 20, 21):
            b = off(b, -4.0 * z, -1.0)
        if j in (19, 20, 21) and z > 0.54:
            c = off(c, 5.0 * z, -9 * z)
        if j == 9:
            c = off(c, 2.6, -7.6 * z)
        # Part at the temple, rake the tips over the brow.
        if j in (0, 1, 4, 5, 6, 7):
            a = off(a, 13.0, 1.0)
            b = off(b, -2, -11)
        if j in (10, 11):
            b = off(b, 9.0, 2.0)
        if j in (16, 19, 21):
            a = off(a, 4.0, -6.0)
            b = off(b, -4.0, 2.0)
        if j == 20:
            b = off(b, 8.0, 7.0)
            c = off(c, 6.0, -2.0)
        if j in (2, 3, 10, 15, 16, 17):
            c = off(c, 3 + 4.0 * sin(j), -6.0)
        if j in (13, 15, 17):
            b = off(b, -9, -5)
        if j in (3, 5, 6, 14):
            a = off(a, 8.0, 4.0)
            c = off(c, 4.0, 1.21)
        drift = 0.47 if j > 11 else 0.72
        H.lock(
            a,
            b,
            c,
            r * (right0 if cx > 0 else 1) * (0.78 + 0.1 * sin(j * 0.86)),
            drift,
            0.83,
            H.base,
            j + 25,
            (-1) ** j if j % 5 == 2 else 0,
            0.9,
            0.89 if j > 11 else 1,
        )
    if H.fin:
        t1 = loc(-47, -80)
        t2 = loc(-69, -6)
        sl(join(t1, (*loc(-79, -19), *t2)), H.ink, 0.77)
        slash(loc(-32, -82), loc(-41, -61), -4, 0.76, D90)
        sl(join(loc(19, -74), (*loc(30, -29), *loc(18, -7))), H.ink, 0.64, 0.81)
        for k in [-74, -55, 13, -15, 40]:
            a = loc(k * 0.53, -82)
            b = loc(k, -24)
            slash(a, b, 4.3 if k > 0 else -4.2, 0.71, D64, 0.88)


def brushed(H, F, x, y, u, v):
    # A wedge of locks runs diagonally away from the forehead.
    z = H.z
    g = H.go
    for j in range(13 if g else 17):
        t = j / (12.0 if g else 16.0)
        X = sin((t - 0.5) * 2.49)
        a = ip((x + 7, v - 9.0), (89 - z * 8, v - 3), t)
        if a[0] < u:
            a = (min(a[0], u - 7.0), v - 16 - 9 * sin(pi * t))
        else:
            a = (a[0], v - 17)
        if abs(a[0] - u) < 14.0:
            a = off(a, 1, 8)
        dx = (X * 78 - z * 44) * (1.0 - abs(X) * 0.28)
        b = (a[0] + dx * 0.43 - 12 * z, -107 - 9 * sin(j * 3.63) - abs(X) * 4)
        tip0 = -152 - 16 * sin(j * 22.75) - 12 * H.tall + (0.0 if g else -13)
        e = (a[0] + dx + 14 * cos(j * 13.07), tip0 + abs(X) ** 1.9 * 93 - 23 * sm(0.53, 1.0, z) * X)
        if g and j in (5, 7, 10):
            e = off(e, -11, -9)
        if g:
            b = off(b, 13 * sin(4.67 * j), 7 * cos(2.71 * j))
            e = off(e, 9 * cos(j * 3.94), 9 * sin(j * 1.33))
        if g and j in (1, 5, 10):
            continue
        H.lock(
            a,
            b,
            e,
            8 + 3.1 * sin(t * pi),
            0.88,
            0.73,
            H.base,
            j + 58,
            1 if j in (7, 10) else 0,
            j % 2,
            0.91,
        )
    if g:
        for j in range(6):
            t = j / 5
            A = (mix(u - 18, x + 3, t) - 6 * sin(1.23 * j), mix(v - 12, y - 29, t) + 4 * cos(1.72 * j))
            B = (A[0] - 42 - 34 * z, A[1] - 22 - j)
            E = (A[0] - 77 - 27 * z, A[1] - 45 + 8 * j + 14 * sin(2.39 * j) - 11 * z)
            H.lock(
                A, B, E, 8.73 - j * 0.417, 0.74, 0.79, H.base, j + 97, -1 if j == 3 else 0, 0.98, 0.85
            )
        for j, (a, b, c, r) in enumerate(
            [
                ((-23, -20), (6, -59), (14, -87), 9),
                ((-11, -16), (-21, -68), (-2, -99), 10),
                ((6, -15), (26, -48), (63, -54), 12),
                ((0, -21), (57, -28), (69, 5), 8),
                ((-6, -12), (17, -6), (34, 19), 6),
            ]
        ):
            if j >= 3 and not (H.tall or z > 0.38 or 932 <= p.F < 1000):
                continue
            r0 = 0.9 - 0.2 * z
            pts = [(u + x * r0, v + y) for x, y in [a, b, c]]
            H.lock(*pts, r, 0.92, 1.0, H.base, j + 99, 1 if j == 4 else 0, True, 0.91)
        if 972 <= p.F < 1000 or 1819 <= p.F < 1934 or 2688 <= p.F < 2817:
            H.lock(
                (u - 8, v - 17),
                (u - 17, v + 21),
                (u - 13, v + 49),
                7.0,
                0.63,
                0.89,
                H.base,
                77,
                1,
                1,
                0.89,
            )
        H.lock((x + 6, y - 48), (x - 19, y - 42), (x - 35, y - 58), 9.0, 0.92, 0.92, H.base, 42)
        H.lock((x + 1, y - 37), (x + 4, y - 19), (x + 6, y + 14), 5.0, 0.3, 0.68, H.base, 25)
    else:
        # Dense, angular sideburns, short hard edge of the undercut.
        draw(
            join(
                (x + 1, y + 11),
                (x - 5, y - 20),
                (x - 26, y - 31),
                (x + 8, v - 9),
                (x + 12, y - 39),
                (x + 5, y - 18),
            ).close(),
            H.base,
        )
        for j in range(11):
            r = j / 10
            A = ip((x + 11, y - 27), (u - 8, v - 8), r)
            D = rot((-61 - 22 * r - 28 * z, -11), 27 * r)
            A = off(A, -2.8 * cos(2.73 * j), -15.0 + 3.11 * sin(1.72 * j))
            B = off(A, D[0] * 0.63, D[1] * 0.73)
            E = add(A, D)
            if j in (1, 4, 8):
                E = off(E, -11, -9)
            H.lock(A, B, E, 7.17, 0.43, 0.9, H.base, 33 + j, 0, j % 3 == 0, 0.89)
        if H.mid:
            teeth((x + 3, y - 15), (x + 18, v - 6), 25, 209, 14, 1.13, K, 0.87)
            for j in range(10):
                u0 = mix(x + 3, u - 6, j / 9)
                v0 = mix(y - 28, v - 19, (j / 9) ** 0.51)
                taper(
                    (u0, v0),
                    (u0 - 27.0 + 0.3 * j, v0 - 26 - j),
                    1.78 if j % 2 else 0.93,
                    D64,
                    0.73,
                    3.61,
                )


def comb(H, x, y, u, v):
    # Soft flyaways crossing clusters, with fine raked roots at the hairline.
    g = H.go
    z = H.z
    if H.mid and (not g or not H.long):
        rd = random.Random(101 if g else 654)
        inc = H.ink if g else K
        for j in range(24):
            t = (j + 0.4) / 24
            t1 = 1.0 - (1.0 - t) ** 1.79
            sx = mix(x + 4, u - 9.0, t) + rd.uniform(-1.21, 1.83)
            sy = mix(y - 23, v - 9, t1) + rd.uniform(-1.68, 2.64)
            delta = -rd.uniform(9.7, 26.0)
            a = (sx + 1.79, sy + rd.uniform(-0.26, 6.41))
            b = (sx + delta, sy + delta * (0.32 + t * 0.91))
            if j % 3 == 1:
                taper(b, a, 3.8 + 1.42 * sin(j * 1.6), H.base, 1, -2.15)
            taper(a, b, 1.25 if g else 2.33, inc, 0.94, 0.64 + 1.86 * cos(j * 0.61), 0.21)
            if g and j % 2:
                slash(off(a, 0.47, -2.79), off(b, 1.9, -3.51), 2.13, 0.58, D36, 0.86)
        for j in range(11):
            t = (j + 0.67) / 11
            a = (u - 13 + 16 * t, v - 7 + 8 * t - 7 * t * t)
            b = off(a, -14.0 - 11 * z + 2.8 * j, -19 + 9 * sin(2.7 * j))
            taper(a, b, 1.47 if g else 2.23, inc, 0.83, 0.71, 0.33)
    if not H.mid:
        return
    xs = 31 + z * 17 if g else 34 + 21 * z
    ys = (-103 if not H.long or not g else -88) - 9 * H.h
    for i, (ax, ay, bx, by, ex, ey) in enumerate(
        [
            (-4, 12, -43, -49, -85, -52),
            (0, 5, -30, -41, -67, -38),
            (-26, 6, -88, -36, -129, -28),
            (-46, 12, -107, 18, -157, -8),
            (-85, 36, -148, 9, -164, 37),
            (-52, 20, -106, 9, -118, 14),
            (-66, 26, -135, 44, -151, 78),
            (-3, 4, -34, -41, -15, -67),
            (-5, 3, -9, -38, 7, -75),
            (2, 9, 26, -46, 58, -62),
            (10, 11, 41, -11, 74, -12),
            (22, 4, 76, 4, 85, 26),
        ]
    ):
        if not g and i % 2:
            continue
        if z > 0.61 and i in (10, 11):
            continue
        if g and H.long:
            ax -= 9.0
            bx -= 11
        a = (xs + ax, ys + ay)
        b = (xs + bx - z * 17, ys + by + 4.6 * sin(1.27 * i))
        e = (xs + ex - z * 27 + 0.031 * H.w, ys + ey + 3.13 * H.wiggle(ex, ey, i))
        if i % 3:
            sl(join(a, (*b, *e)), H.nib if g else D90, 0.76, 0.84 if g else 0.71)
        else:
            sl(join(quad(a, b, e, 0.36), (*ip(b, e, 0.36), *e)), H.ink if g else D90, 0.63, 0.81)
            sl(join(off(a, 2, 1), (*off(b, 1, 3), *off(e, 8, 4))), H.ink if g else D90, 0.75, 0.74)
    if H.fin:
        for j in range(8):
            x0 = xs - 15 - j * 3.41 + 6 * sin(j * 4.71)
            y0 = ys + 8 + 4.0 * j
            q0 = (x0 - 11.0, y0 + 2.0)
            slash(q0, (x0 - 29 - 6.7 * cos(j * 3.2), y0 - 9.0), 2.36, 0.57, H.nib, 0.93)


def frontlocks(F, wind, d):
    H = Hair(F.go, wind, F.h, F.z, d)
    x, y, u, v = hairline(H, F)
    crown(H)
    if H.long and H.go:
        falling(H, F, x, y, u, v)
    else:
        brushed(H, F, x, y, u, v)
    comb(H, x, y, u, v)


def rear(go, wind=0, h=0, z=0, d=1):
    from inkhead import helix

    z = cl(abs(z)) * 0.48
    H = Hair(go, wind, h, z, d)
    with tr(0, 0, d, 0, 1):
        for f in (-1, 1):
            with tr(91 * f, 11 - 8 * h, f * -1, 3 * f, 1):
                helix(0, 0, 0, h, True)
        sh = draw(
            "M-94 -8Q-100 -122 -29 -136Q75 -170 97 -62L89 13 78 34 75 44 63 47 57 68 48 58 32 72 31 66 14 81 -2 69 -15 76 -21 72 -51 59 -53 65 -62 48 -74 49 -86 29Z",
            grad(0, -54, 6, 76, H.base, H.base, D180 if go else D36),
            K,
            1.78,
        )
        with clip(sh):
            for i in range(3):
                teeth((-78, 57 - i * 11), (72, 65 - i * 11), 39, -113 + i * 9, 55, 1.15, H.nib, 0.72)
            scratch(-3, 63, 18, 37, 22, 0.83, 2.31, -1.07, H.ink, 0.89, 191)
        crown(H, True)
        for j in range(19):
            a = j * 360.0 / 19 + 11 * sin(7.83 * j)
            z0 = polar(1.0, a)
            r = z0[0]
            b = z0[1]
            x0 = -12 + 21 * z
            y0 = -67 - h * 16
            k = 1.0 + 0.124 * sin(j * 7.82)
            rx = 118 - 29 * max(0, b)
            x1 = r * rx * k - 9 * z
            y1 = -54 + b * (118 + 4 * sin(j * 17)) * k
            H.lock(
                (x0 + 29 * r, y0 + 28 * b),
                (x0 + r * 77 - b * 24, -64 + 73 * b + r * 21),
                (x1, y1),
                13.79,
                0.62,
                0.78,
                H.base,
                j,
                j % 7 == 1,
                j % 2,
                0.96,
            )
        for j in range(14):
            r, b = polar(1.0, j * 25.7 + 9.86 * cos(j * 1.2))
            H.lock(
                (x0 + 6 * r, y0 + 3 * b),
                (x0 + 29 * r - 25 * b, y0 + 33 * b + 18 * r),
                (x0 + 73 * r - 18 * b + 10 * cos(j * 4.6), y0 + 54 * b + 11 * sin(j * 6.5)),
                10,
                0.43,
                0.74,
                H.base,
                39 + j,
                0,
                j % 2,
                0.89,
            )
        if H.mid:
            for j in range(8):
                r, b = polar(1.0, j * 45.0)
                sl(
                    join(
                        (x0 + 4 * r, y0 + 3 * b),
                        (x0 + 10 * r - 9 * b, y0 + 17 * b + 8 * r, x0 + 29 * r, y0 + 23 * b),
                    ),
                    H.nib,
                    0.79,
                    0.84,
                )
