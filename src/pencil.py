"""画笔与空间 ｜ 漫画线条、排线、尖笔、皱褶与笔锋。"""

import paint as p
import random
from contextlib import contextmanager
from noir import K, scratch
from paint import P, R, add, angle, dist, draw, hatch, ip, line, off, polar, tr
from studio import at, left, minus, times, unit

DARK = "080810"
D36 = "22232d"
D64 = "383c49"
D90 = "555969"
D110 = "676974"
D140 = "8c8b95"
D180 = "b1b2bc"
D200 = "cacbd0"
D220 = "dbdce1"
PAPER = "f1f1f6"


def taper(a, b, w=1, c=DARK, o=1, d=0, w1=0):
    # tapered stroke weight at start, curved edge
    u = left(unit(a, b))
    s = times(u, w * 0.5)
    e = times(u, w1 * 0.5)
    m = ip(a, b, 0.5)
    draw(
        P()
        .moveTo(*minus(a, s))
        .quadTo(*add(m, times(u, d - w * 0.38)), *minus(b, e))
        .lineTo(*add(b, e))
        .quadTo(*add(m, times(u, d + w * 0.38)), *add(a, s))
        .close(),
        c,
        o=o,
    )


def teeth(a, b, r, d, n, w=1, c=DARK, o=0.76, seed=17, curve=0):
    # fan of irregular inked cuts from common line edge
    rd = random.Random(seed)
    q = P()
    u = unit(a, b)
    for j in range(n):
        t = (j + rd.uniform(0.06, 0.9)) / n
        base = at(a, b, t, rd.uniform(-0.85, 0.85))
        r0 = r * rd.uniform(0.33, 1.15)
        sn, cs = polar(1, d + rd.uniform(-7, 7) + curve * (t - 0.5))
        tip = off(base, sn * r0, cs * r0)
        dp = (cs * w, -sn * w)
        m = off(ip(base, tip, 0.3), cs * rd.uniform(-0.4, 0.4), -sn * rd.uniform(-0.4, 0.4))
        k = rd.uniform(0.43, 1.33)
        f = times(dp, k * 0.46)
        z = times(dp, k * 0.5)
        q.moveTo(*minus(base, f)).quadTo(*minus(m, z), *tip).quadTo(*add(m, z), *add(base, f))
    draw(q, c, o=o)


def etch(x, y, u, v, dx, dy, n, w=0.8, c=DARK, o=0.8, seed=11):
    # crosshatched shadow patch
    hatch(x, y, u / n, v / n, n, dx, dy, c, w, o, seed)
    hatch(
        x + u * 0.23 + dx * 0.28,
        y + v * 0.23 + dy * 0.28,
        u * 0.88 / n,
        v * 0.88 / n,
        n,
        dx * 0.63 - dy * 0.45,
        dy * 0.63 + dx * 0.45,
        c,
        w * 0.82,
        o * 0.76,
        seed + 23,
    )


def quill(*rows, c=DARK, o=1):
    for row in rows:
        x, y, ex, ey, r, *w = row
        taper((x, y), (ex, ey), r, c, o, *w)


def slash(a, b, bend=0, w=2, c=K, o=0.86, m=0.48):
    n = left(unit(a, b))
    z = add(ip(a, b, m), times(n, bend))
    draw(P().moveTo(*a).quadTo(*add(z, times(n, -w)), *b).quadTo(*add(z, times(n, w)), *a), c, o=o)


def cuts(*rows, c=DARK, o=1):
    for row in rows:
        x, y, a, b, w, *k = row
        slash((x, y), (a, b), k[0] if k else 0, w, c, o)


def sl(q, c=DARK, w=0.86, o=0.93):
    line(q, c, w, o)


def inkfold(q, m=None, c=DARK, v=0.95, nn=0):
    draw(q, c, o=v)
    if m:
        sl(m, c, 0.73, 0.92)


def lightpen(q, w=1.0, o=0.88):
    sl(q, PAPER, w, o)


@contextmanager
def bone(a, b, ln, r=1, inv=1):
    # local y axis from a to b, x axis to the right
    with tr(*a, r * inv, angle(a, b) - 90, max(0.01, dist(a, b) / ln)):
        yield


def when(n):
    m = p.C.getTotalMatrix()
    return m.getMaxScale() / p.SCALE >= n


def detail(n=0.62):
    return when(n)


def framevisible(x, y, r):
    return not p.C.quickReject(R(x - r, y - r, 2 * r, 2 * r))


def join(*parts):
    q = P().moveTo(*parts[0])
    for part in parts[1:]:
        if len(part) == 4:
            q.quadTo(*part)
        elif len(part) == 6:
            q.cubicTo(*part)
        else:
            q.lineTo(*part)
    return q


def ribboncurve(a, b, c, d, r1, r2, r3, r4, col=DARK, o=1, edge=None, w=1):
    u, v, z = left(unit(a, b)), left(unit(b, c)), left(unit(c, d))
    m = unit((0, 0), add(u, v))
    n = unit((0, 0), add(v, z))
    x = s = times(u, r1)
    y = times(m, r2)
    j = times(n, r3)
    t = times(z, r4)
    q = (
        P()
        .moveTo(*add(a, x))
        .cubicTo(*add(b, y), *add(c, j), *add(d, t))
        .lineTo(*minus(d, t))
        .cubicTo(*minus(c, j), *minus(b, y), *minus(a, x))
        .close()
    )
    return draw(q, col, edge, w, o)


def tear(x, y, s=1, a=0, col=DARK, o=1):
    with tr(x, y, s, a):
        draw("M0 0L1 15 -2 12 -3 28 -1 21 -3 54 1 63 5 53 3 28 7 31 3 18 9 22 7 9 4 3Z", col, o=o)
        line("M5 33L8 44 7 53 M-2 57L1 67 M-5 22L-6 40", col, 1.1, o)
        teeth((-7, 1), (7, 3), 16, 96, 14, 1.2, col, o)


def torn(x, y, s=1, a=0, col=DARK, o=1):
    with tr(x, y, s, a):
        draw(
            "M-22 -12 L-16 0 -17 -14 -13 -3 -7 -8 -4 -21 -1 -4 6 -16 5 -6 16 -24 12 -10 32 -17 11 -2 21 -3 11 3 -5 3 -22 11 -18 4 -31 6 -25 2Z",
            col,
            o=o,
        )
        scratch(-20, -7, 13, 110, 9, 0.92, 3, -0.7, col, o)
        scratch(-13, 2, 21, -51, 14, 0.98, 2.3, -0.45, col, o)
        sl("M9 -3L31 -13 M16 -3L39 -16 M-34 9L-11 2 M-10 -6L-10 -13 M1 -8L6 -21", col, 0.82, o)
