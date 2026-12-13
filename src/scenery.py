"""画笔与空间 ｜ 画面投影、灰阶映射、着色及遮罩。"""

import numpy as np
import paint as p
from PIL import Image as I
from contextlib import contextmanager
from functools import lru_cache
from paint import Canvas, cl, corners, intersection, mat, rgb, safe

BI = I.Resampling.BILINEAR
BC = I.Resampling.BICUBIC


def fit(a):
    return np.clip(a, 0, 255).astype("u1")


def rgbf(c):
    return np.asarray(rgb(c), dtype=np.float32)


def mixc(a, b, k):
    return tuple(round(x + (y - x) * cl(k)) for x, y in zip(a, b))


def alpha(im, op):
    if op >= 0.999:
        return im
    b = im.copy()
    b.putalpha(im.getchannel(3).point(lambda v: round(cl(op) * v)))
    return b


def warp(im, size, m, bg=None, res=BI):
    # m goes from native pixels to the target. Pillow needs the inverse mapping.
    a, b, x, d, e, y, g, h, i = m.m
    k = 1 / safe(a * e - b * d)
    inv = (e * k, -b * k, (b * y - x * e) * k, -d * k, a * k, (x * d - y * a) * k)
    return im.transform(size, I.Transform.AFFINE, inv, res, fillcolor=bg)


def warpbox(im, size, m, opacity=1, res=BI):
    x, y, r, b = rect = intersection(m.points(corners(0, 0, *im.size)), *size, 2) or (0, 0, 0, 0)
    if r <= x or b <= y:
        return None, (0, 0)
    out = warp(im, (r - x, b - y), mat(-x, -y) @ m, res=res)
    return alpha(out, opacity), (x, y)


def place(dest, im, m, opacity=1, over=True):
    out, (x, y) = warpbox(im, dest.size, m, opacity)
    if out is not None:
        if over:
            dest.alpha_composite(out, (x, y))
        else:
            dest.paste(out, (x, y))


def setup(w, h, s, offset=(0, 0)):
    p.C = Canvas(I.new("RGBA", (w, h)), mat(*offset, s))
    p.SCALE = s
    return p.C.im


@contextmanager
def savebrush():
    old = (p.C, p.SCALE, p.F, p.T)
    try:
        yield
    finally:
        p.C, p.SCALE, p.F, p.T = old


@lru_cache(300)
def lut(colors, knots=(0, 39, 89, 154, 214, 255)):
    a = np.arange(256)
    return tuple(
        int(v) for k in range(3) for v in np.interp(a, knots, [rgb(c)[k] for c in colors]).round()
    )


def dye(im, colors, knots=(0, 39, 89, 154, 214, 255)):
    im = im.convert("L") if im.mode != "L" else im
    return im.convert("RGB").point(lut(colors, knots))


def tt(d, ps, c, w=1):
    if len(ps) > 1:
        d.line(ps, fill=c, width=max(1, round(w)))


def shape(d, ps, c, outline=None):
    if len(ps) > 2:
        d.polygon(ps, fill=c, outline=outline)


def shift_ch(image, dx, dy):
    res = I.new(image.mode, image.size)
    res.paste(image, (round(dx), round(dy)))
    return res
