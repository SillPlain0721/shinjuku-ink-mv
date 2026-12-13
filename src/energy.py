"""画笔与空间 ｜ 震荡波、能量层与闪电分支。"""

import random
from clockwork import AZ
from ensemble import circ
from math import cos, pi, sin
from noir import WH
from paint import add, blade, dist, ip, off, oval, tr
from pencil import slash
from studio import left, times, unit


def strata(s, pt, r, hue, k=1, seed=8, arc=0.6):
    # bright spots and small energy wakes, moving in orbital space
    rd = random.Random(seed)
    for j in range(61):
        a = rd.random() * 2 * pi
        t = (rd.random() + s.t * rd.uniform(0.43, 1.07)) % 1
        g = 1.37 - t * 0.64 if hue == AZ else 1.05 + t
        x, y = off(pt, cos(a + t) * g * r, sin(a + t) * r * g)
        a += t + arc
        l = rd.uniform(0.017, 0.231) * r
        if j % 3 == 1:
            blade(
                (x, y),
                (x + l * cos(a), y + l * sin(a)),
                max(0.51, r * 0.017),
                hue,
                k * sin(pi * t),
                5.0,
            )
        else:
            oval(
                x,
                y,
                rd.uniform(0.41, 1.84) * max(1, r * 0.014),
                rd.uniform(0.44, 2.25),
                WH if j % 5 else hue,
                o=k * sin(pi * t),
            )


def roundwave(s, x, y, r, c, k=1, ratio=1, ang=0, seed=31):
    if r < 1 or k <= 0.006:
        return
    rd = random.Random(seed)
    with tr(x, y, 1, ang, ratio):
        for j in range(7):
            a = rd.uniform(-180, 180) + s.t * 137
            rr = r * rd.uniform(0.96, 1.07)
            circ(0, 0, rr, a, rd.uniform(41, 164), rd.uniform(6, 16), c, k * 0.53, broken=2.6)
            circ(0, 0, rr, a - 8, 125 + j * 12, rd.uniform(1.2, 4), WH, k * 0.89, broken=1.63)
        circ(0, 0, r * 1.08, 17, 360, 1.07, c, 0.98 * k)
        for j in range(29):
            a = rd.uniform(0, 2 * pi)
            x0, y0 = cos(a), sin(a)
            t = rd.random() * 0.7
            q = r * rd.uniform(0.97, 1.035)
            slash(
                (q * x0, q * y0),
                ((1 + t) * r * x0, (1 + t) * r * y0),
                rd.uniform(-21, 21),
                rd.uniform(1, 5),
                c if j % 4 else WH,
                k * 0.62,
            )


def boltpaths(a, b, seed, distort=0.12, depth=5):
    rd = random.Random(seed)

    def branch(x, y, d, M):
        if d == 0:
            return [x, y]
        v = off(ip(x, y, rd.uniform(0.37, 0.64)), 0, 0)
        dx, dy = left(unit(x, y))
        z = add(v, times((dx, dy), M * rd.uniform(-1.0, 1.0)))
        return branch(x, z, d - 1, M * 0.53)[:-1] + branch(z, y, d - 1, M * 0.53)

    return branch(a, b, depth, dist(a, b) * distort)
