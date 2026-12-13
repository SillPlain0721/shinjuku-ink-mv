"""画笔与空间 ｜ 画面坐标、向量运算和动作轨迹。"""

import paint as p
from math import cos, hypot, radians, sin
from paint import add, ip, mix, polar, smooth


def screen(x, y):
    return tuple(p.C.getTotalMatrix().mapXY(x, y))


def project(x, y):
    a, b = screen(x, y)
    return a / p.SCALE, b / p.SCALE


def applyxy(a, x, y, s=1, ang=0, sy=None):
    co = cos(radians(ang))
    sn = sin(radians(ang))
    dx = a[0] * s
    dy = a[1] * (s if sy == None else sy)
    return x + co * dx - sn * dy, y + sn * dx + co * dy


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def minus(a, b):
    return (a[0] - b[0], a[1] - b[1])


def times(a, k):
    return a[0] * k, a[1] * k


def unit(a, b):
    u = minus(b, a)
    return times(u, 1 / max(0.000001, hypot(*u)))


def left(uv):
    return -uv[1], uv[0]


def at(a, b, t, d=0):
    return add(ip(a, b, t), times(left(unit(a, b)), d))


def rot(a, t):
    return applyxy(a, 0, 0, 1, t)


def point(a, r, t):
    return add(a, polar(r, t))


def bez(a, b, c, d, u):
    return ip(ip(ip(a, b, u), ip(b, c, u), u), ip(ip(b, c, u), ip(c, d, u), u), u)


def quad(a, b, c, u):
    return ip(ip(a, b, u), ip(b, c, u), u)


def track(*v, f=None, flow=0.7):
    # Hermite interpolation for irregular key times
    t = p.F if f is None else f
    nn = len(v)
    if t <= v[0]:
        return v[1]
    if t >= v[-2]:
        return v[-1]
    for i in range(2, nn, 2):
        if t <= v[i]:
            a, b = v[i - 2], v[i]
            pa, pb = v[i - 1], v[i + 1]
            t0 = v[max(0, i - 4)]
            t1 = v[min(i + 2, nn - 2)]
            p0 = v[max(1, i - 3)]
            p1 = v[min(nn - 1, i + 3)]
            u = (t - a) / (b - a)
            e = smooth(u)
            m0 = flow * (b - a) / (b - t0) * u * (1 - u) ** 2 if t0 != a else 0
            m1 = -flow * (b - a) / (t1 - a) * u * u * (1 - u) if t1 != b else 0
            if isinstance(pa, (list, tuple)):
                return tuple(
                    mix(x, y, e) + m0 * (y - z) + m1 * (w - x) for x, y, z, w in zip(pa, pb, p0, p1)
                )
            return mix(pa, pb, e) + m0 * (pb - p0) + m1 * (p1 - pa)
