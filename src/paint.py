"""画笔与空间 ｜ 基础画布、路径解析、渐变、描边和局部坐标变换。"""

import numpy as np
import random
import re
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from contextlib import contextmanager
from functools import lru_cache
from math import atan2, ceil, copysign, cos, degrees, exp, floor, hypot, pi, radians, sin, sqrt

INK = "0c0d1b"
F = 0
T = 0
C = None
SCALE = 1


def cl(a, b=0, c=1):
    return min(c, max(b, a))


def mix(a, b, p):
    return a + (b - a) * p


def smooth(x):
    x = cl(x)
    return x * x * (3 - 2 * x)


def norm(a, b, f=None):
    return cl(((F if f is None else f) - a) / (b - a))


def sm(a, b, f=None):
    return smooth(norm(a, b, f))


def out(a, b, f=None):
    return 1 - (1 - norm(a, b, f)) ** 3


def pulse(mid, d, f=None):
    return exp(-((((F if f is None else f) - mid) / d) ** 2))


def ip(a, b, p):
    return tuple(mix(x, y, p) for x, y in zip(a, b))


def polar(r, a):
    return r * cos(radians(a)), r * sin(radians(a))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def angle(a, b):
    return degrees(atan2(b[1] - a[1], b[0] - a[0]))


def dist(a, b):
    return hypot(b[1] - a[1], b[0] - a[0])


def off(a, dx=0, dy=0):
    return a[0] + dx, a[1] + dy


def rgb(u):
    if isinstance(u, str):
        u = int(u, 16)
    return ((u >> 16) & 255, (u >> 8) & 255, u & 255)


def col(u, o=1):
    if type(u) == tuple:
        u, v = u
        o *= v
    if type(u) == str:
        u = int(u, 16)
    return int(u) & 0xFFFFFF | round(255 * cl(o)) << 24


def tint(c, d, f):
    a, b, e = ip(rgb(c), rgb(d), cl(f))
    return (round(a) << 16) | (round(b) << 8) | round(e)


PLUS = 1
INMASK = 5


def R(x, y, w, h):
    return (x, y, w, h)


def corners(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def safe(d):
    return d if abs(d) > 0.0001 else copysign(0.0001, d)


class Matrix:
    __slots__ = ("m", "z")

    def __init__(self, *m):
        self.m = m or (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0)
        a, b, _, d, e, _, g, h, j = self.m
        self.z = max(hypot(a, d), hypot(b, e)) / max(abs(j), 0.0001)

    def getMaxScale(self):
        return self.z

    def mapXY(self, x, y):
        a, b, c, d, e, f, g, h, j = self.m
        q = 1 / safe(g * x + h * y + j)
        return (a * x + b * y + c) * q, (d * x + e * y + f) * q

    def points(self, pts, dx=0, dy=0):
        a, b, c, d, e, f, g, h, j = self.m
        if not g and not h and j == 1:
            c -= dx
            f -= dy
            return [(a * x + b * y + c, d * x + e * y + f) for x, y in pts]
        return [
            ((a * x + b * y + c) / q - dx, (d * x + e * y + f) / q - dy)
            for x, y in pts
            if (q := g * x + h * y + j) > 0.025
        ]

    def __matmul__(self, other):
        a, b, c, d, e, f, g, h, i = self.m
        u, v, w, x, y, z, l, m, n = other.m
        return Matrix(
            a * u + b * x + c * l,
            a * v + b * y + c * m,
            a * w + b * z + c * n,
            d * u + e * x + f * l,
            d * v + e * y + f * m,
            d * w + e * z + f * n,
            g * u + h * x + i * l,
            g * v + h * y + i * m,
            g * w + h * z + i * n,
        )


def mat(x=0, y=0, s=1, a=0, sy=None):
    u = cos(radians(a))
    v = sin(radians(a))
    sy = s if sy is None else sy
    return Matrix(s * u, -v * sy, x, s * v, u * sy, y, 0, 0, 1)


@lru_cache(80)
def quadsteps(n):
    return [((1 - t / n) ** 2, 2 * t / n * (1 - t / n), (t / n) ** 2) for t in range(1, n + 1)]


@lru_cache(80)
def cubesteps(n):
    return [
        ((1 - t / n) ** 3, 3 * (1 - t / n) ** 2 * t / n, 3 * (1 - t / n) * (t / n) ** 2, (t / n) ** 3)
        for t in range(1, n + 1)
    ]


class P:
    __slots__ = ("data",)

    def __init__(self):
        self.data = []

    def moveTo(self, x, y):
        self.data.append([(x, y)])
        return self

    def lineTo(self, x, y):
        self.data[-1].append((x, y))
        return self

    def quadTo(self, u, v, x, y):
        ls = self.data[-1]
        a, b = ls[-1]
        n = min(30, max(2, 1 + int(sqrt(abs(a + x - 2 * u) + abs(b + y - 2 * v)) * 0.97)))
        ls.extend([(r * a + s * u + t * x, r * b + s * v + t * y) for r, s, t in quadsteps(n)])
        return self

    def cubicTo(self, u, v, w, z, x, y):
        ls = self.data[-1]
        a, b = ls[-1]
        n = min(
            38,
            4
            + int(
                sqrt(abs(a - 2 * u + w) + abs(b - 2 * v + z) + abs(u - 2 * w + x) + abs(v - 2 * z + y))
                * 1.3
            ),
        )
        ls.extend(
            [
                (r * a + s * u + t * w + l * x, r * b + s * v + t * z + l * y)
                for r, s, t, l in cubesteps(n)
            ]
        )
        return self

    def close(self):
        if self.data and self.data[-1]:
            self.data[-1].append(self.data[-1][0])
        return self

    def addPoly(self, poly, closed=True):
        self.data.append(list(poly))
        return self.close() if closed else self

    def addCircle(self, x, y, r):
        return self.addPoly([(x + u * r, y + v * r) for u, v in circle(100)])


@lru_cache(72)
def circle(n):
    return [(cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n)]


@lru_cache(4500)
def svg(q):
    chunks = re.findall(r"[A-Za-z]|[-+]?(?:[0-9]+\.?[0-9]*|\.[0-9]+)(?:e[-+]?\d+)?", q)
    p = P()
    i = 0
    op = "M"
    while i < len(chunks):
        if chunks[i].isalpha():
            op = chunks[i]
            i += 1
        if op == "Z":
            p.close()
            op = "M"
            continue
        n = {"M": 2, "L": 2, "Q": 4, "C": 6}[op]
        args = list(map(float, chunks[i : i + n]))
        {"M": p.moveTo, "L": p.lineTo, "Q": p.quadTo, "C": p.cubicTo}[op](*args)
        if op == "M":
            op = "L"
        i += n
    return p


def path(q):
    if isinstance(q, str):
        return svg(q)
    if isinstance(q, P):
        return q
    return P().addPoly(q, True)


class Ramp:
    __slots__ = ("u", "v", "colors", "stops", "radial")

    def __init__(self, u, v, colors, stops, r=False):
        self.u = u
        self.v = v
        self.colors = colors
        self.stops = stops
        self.radial = r


def grad(x, y, a, b, *cs, stops=None):
    return Ramp((x, y), (a, b), cs, stops)


def rad(x, y, r, *cs, stops=None):
    return Ramp((x, y), (x + max(0.01, r), y), cs, stops, True)


@lru_cache(3072)
def rtable(cs, stops):
    z = np.linspace(0, 1, 256, dtype="f")
    at = stops or np.linspace(0, 1, len(cs))
    return np.array(
        [np.interp(z, at, [(v >> n) & 255 for v in cs]) for n in (16, 8, 0, 24)], dtype=np.uint8
    ).T.copy()


def intersection(pts, w, h, pad=1):
    if not pts:
        return None
    xl, yl = zip(*pts)
    x = max(0, floor(min(xl) - pad))
    y = max(0, floor(min(yl) - pad))
    r = min(w, ceil(max(xl) + pad + 1))
    b = min(h, ceil(max(yl) + pad + 1))
    if r <= x or b <= y:
        return None
    return x, y, r, b


# 一张可绘制的透明画布，m 保存从局部坐标到像素坐标的变换。
class Canvas:
    def __init__(self, im, m=None, origin=(0, 0), opacity=1):
        self.im = im
        self.pen = ImageDraw.Draw(im)
        self.m = m or Matrix()
        self.org = origin
        self.alpha = opacity
        self.w, self.h = im.size

    def getTotalMatrix(self):
        return self.m

    def concat(self, m):
        self.m = self.m @ m

    def translate(self, x, y):
        self.concat(mat(x, y))

    def scale(self, s, sy):
        self.concat(mat(s=s, sy=sy))

    def rotate(self, a):
        self.concat(mat(a=a))

    def quickReject(self, r):
        return (
            not self.w
            or not self.h
            or intersection(self.m.points(corners(*r), *self.org), self.w, self.h) == None
        )

    def shaded(self, c, w, h, x, y, o):
        u, v = self.m.mapXY(*c.u)
        a, b = self.m.mapXY(*c.v)
        dx = a - u
        dy = b - v
        den = max(0.001, dx * dx + dy * dy)
        x = x + self.org[0] - u
        y = y + self.org[1] - v
        W1 = min(w, 84)
        H1 = min(h, 84)
        xx = np.linspace(x, x + w - 1, W1, dtype="f")[None, :]
        yy = np.linspace(y, y + h - 1, H1, dtype="f")[:, None]
        if c.radial:
            q, r = self.m.mapXY(c.u[0], c.u[1] + c.v[0] - c.u[0])
            k = q - u
            l = r - v
            det = safe(dx * l - dy * k)
            val = np.sqrt(((xx * l - yy * k) / det) ** 2 + ((dx * yy - dy * xx) / det) ** 2)
        else:
            val = (xx * dx + yy * dy) / den
        lut = rtable(
            tuple(col(k, o) for k in c.colors), tuple(c.stops) if c.stops is not None else None
        )
        ar = lut[(np.clip(val, 0.0, 1.0) * 255).astype("u1")]
        im = Image.fromarray(ar)
        if (w, h) != (W1, H1):
            im = im.resize((w, h), Image.Resampling.BILINEAR)
        return im

    def put(self, paths, c, edge, w, o, blend, blur):
        if not self.w or not self.h or o * self.alpha < 0.005:
            return
        m = self.m
        sc = m.z
        ps = [m.points(ls, *self.org) for ls in paths if len(ls) > 1]
        ps = [a for a in ps if len(a) > 1]
        if not ps:
            return
        p0 = ps[0] if len(ps) == 1 else sum(ps, [])
        bbox = intersection(
            p0, self.w, self.h, max(1.3, w * sc * 0.61 if edge is not None else 0, 2.5 * blur * sc)
        )
        if not bbox:
            return
        x, y, r, b = bbox
        size = (r - x, b - y)
        for shade, stroke in ((c, False), (edge, True)):
            if shade is None:
                continue
            a = cl(self.alpha * o)
            if isinstance(shade, tuple):
                shade, al = shade
                a *= al
            sw = max(1, min(130, int(w * sc + 0.45))) if stroke else 0
            linear = isinstance(shade, Ramp)
            if a < 0.018:
                continue
            if not linear and a >= 0.975 and blur <= 0 and blend not in (INMASK,):
                cc = rgb(shade) + (255,)
                if stroke:
                    for line_ in ps:
                        self.pen.line(line_, cc, sw, joint="curve" if sw >= 5 else None)
                else:
                    for points in ps:
                        if len(points) > 2:
                            self.pen.polygon(points, cc)
                continue
            mask = Image.new("L", size)
            pen = ImageDraw.Draw(mask)
            level = round(255 * a)
            for points in ps:
                q = [(u - x, v - y) for u, v in points]
                if stroke:
                    pen.line(q, level, sw, joint="curve" if sw >= 5 else None)
                elif len(q) > 2:
                    pen.polygon(q, level)
            if blur > 0.01:
                mask = mask.filter(ImageFilter.GaussianBlur(max(0.25, blur * sc)))
            if linear:
                tile = self.shaded(shade, *size, x, y, 1)
                mask = ImageChops.multiply(mask, tile.getchannel("A"))
                if blend == INMASK:
                    tmp = self.im.crop(bbox)
                    tmp.putalpha(ImageChops.multiply(tmp.getchannel("A"), mask))
                    self.im.paste(tmp, (x, y))
                    continue
                tile.putalpha(255)
            else:
                tile = rgb(shade) + (255,)
            # Keep straight RGB on transparent cels. Mixing straight RGBA by the mask
            # twice darkens the translucent wind lines and creates black motion fringes.
            if self.im.mode == "RGBA" and not getattr(self, "opaque", False):
                if not linear:
                    tile = Image.new("RGBA", size, tile)
                tile.putalpha(mask)
                self.im.alpha_composite(tile, (x, y))
            else:
                self.im.paste(tile, bbox, mask)


# 点列或路径字符串进入同一绘图接口，颜色可用六位十六进制值或渐变。
def draw(q, c=None, edge=None, w=1.4, o=1, blend=None, blur=0):
    q = path(q)
    C.put(q.data, c, edge, w, o, blend, blur)
    return q


def line(q, c=INK, w=1.4, o=1, blend=None, blur=0):
    if not isinstance(q, (str, P)):
        q = P().addPoly(q, False)
    C.put(path(q).data, None, c, w, o, blend, blur)


def seg(x, y, a, b, c=INK, w=1.4, o=1, blend=None, blur=0):
    C.put([[(x, y), (a, b)]], None, c, w, o, blend, blur)


def box(x, y, w, h, c, o=1, blend=None):
    if w > 0 and h > 0:
        C.put([corners(x, y, w, h)], c, None, 1, o, blend, 0)


def oval(x, y, rx, ry=None, c=INK, edge=None, w=1, o=1, blend=None, blur=0):
    if ry is None:
        ry = rx
    if min(rx, ry) <= 0.0001 or max(rx, ry) * C.m.z < 0.45:
        return
    n = min(172, max(12, int(9 * sqrt(max(rx, ry) * C.m.z))))
    q = P().addPoly([(x + cos0 * rx, y + sin0 * ry) for cos0, sin0 in circle(n)])
    draw(q, c, edge, w, o, blend, blur)


def fill(c, o=1, blend=None):
    if not C.w:
        return
    if isinstance(c, Ramp):
        tile = C.shaded(c, C.w, C.h, 0, 0, o * C.alpha)
    else:
        tile = Image.new("RGBA", C.im.size, rgb(c) + (round(255 * cl(o * C.alpha)),))
    C.im.alpha_composite(tile)


def glow(x, y, r, c, o=1, ry=None, blend=PLUS):
    if o < 0.01:
        return
    with tr(x, y, 1, 0, (ry or r) / max(0.01, r)):
        oval(0, 0, r, r, rad(0, 0, r, c, (c, 0.37), (c, 0.09), (c, 0)), o=o)


def flare(x, y, r, c, o=1, h=1):
    glow(x, y, r, c, 0.57 * o, h * 5)
    glow(x, y, r * 0.41, "ffffff", 0.68 * o, h * 1.1)


# 在局部坐标中作画，退出时恢复上一层变换。
@contextmanager
def tr(x=0, y=0, s=1, a=0, sy=None):
    m = C.m
    C.m = m @ mat(x, y, s, a, sy)
    try:
        yield
    finally:
        C.m = m


@contextmanager
def pivot(x, y, s=1, a=0, dx=0, dy=0):
    with tr(x + dx, y + dy, s, a):
        C.translate(-x, -y)
        yield


@contextmanager
def layer(o=1, blend=None, light=None, blur=0, box=None):
    global C
    if box:
        old = C
        q = intersection(C.m.points(corners(*box), *C.org), C.w, C.h)
        if q:
            x, y, r, b = q
            C = Canvas(
                Image.new("RGBA", (r - x, b - y)),
                old.m,
                (old.org[0] + x, old.org[1] + y),
                old.alpha * o,
            )
            try:
                yield
            finally:
                new = C
                C = old
                C.im.alpha_composite(new.im, (x, y))
            return
    k = C.alpha
    C.alpha *= o
    try:
        yield
    finally:
        C.alpha = k


@contextmanager
def clip(q, invert=False):
    global C
    old = C
    a = [old.m.points(j, *old.org) for j in ([corners(*q)] if isinstance(q, tuple) else path(q).data)]
    rect = (0, 0, old.w, old.h) if invert else intersection(sum(a, []), old.w, old.h)
    if not rect or not old.w:
        C = Canvas(Image.new("RGBA", (0, 0)), old.m, old.org, 0)
        try:
            yield
        finally:
            C = old
        return
    x, y, r, b = rect
    tmp = old.im.crop(rect)
    C = Canvas(tmp, old.m, (old.org[0] + x, old.org[1] + y), old.alpha)
    try:
        yield
    finally:
        C = old
        mask = Image.new("L", tmp.size, 255 if invert else 0)
        d = ImageDraw.Draw(mask)
        for v in a:
            if len(v) > 2:
                d.polygon([(i - x, j - y) for i, j in v], fill=0 if invert else 255)
        old.im.paste(tmp, (x, y), mask)


def blade(a, b, r, c, o=1, bend=0, blend=None):
    with tr(*a, 1, angle(a, b)):
        l = dist(a, b)
        draw(
            P().moveTo(0, 0).quadTo(l * 0.5, bend - r, l, 0).quadTo(l * 0.5, bend + r, 0, 0).close(),
            c,
            o=o,
            blend=blend,
        )


def hatch(x, y, dx, dy, n, lx, ly, c=INK, w=0.8, o=0.5, seed=40):
    rd = random.Random(seed)
    q = P()
    for i in range(n):
        t = rd.random() * 0.46 + 0.55
        j = rd.uniform(-0.6, 0.6)
        xx = x + i * dx + j
        yy = y + i * dy - j
        q.moveTo(xx, yy).lineTo(xx + lx * t, yy + ly * t)
    line(q, c, w, o)


def begin(f, width=1280, height=None):
    global F, T, C, SCALE, playhead
    F = f
    T = f / 30
    playhead = f
    SCALE = width / 1280
    C = Canvas(Image.new("RGBA", (width, height or round(720 * SCALE))), mat(s=SCALE))


def result():
    return C.im
