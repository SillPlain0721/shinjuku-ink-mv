"""时间与合成 ｜ 四层画布、景深、速度模糊、泛光、暗角和最终合成。"""

import importlib
import numpy as np
import paint as p
import random
from PIL import Image as I, ImageChops as Ch, ImageFilter as Fi, ImageOps
from contextlib import contextmanager
from edl import Take
from functools import lru_cache
from math import ceil, exp, sqrt
from optics import illuminate, printgrain, screentone
from paint import Canvas, cl, mat, mix, rgb
from scenery import BI, alpha, dye, fit, savebrush, warp
from time import perf_counter
import controls

gauss = Fi.GaussianBlur


# 打开一层画纸，退出上下文时应用景深并合入对应图层。L0 远景 / L1 中景 / L2 主体 / L3 前景。
@contextmanager
def plane(s, level, scale=None, local=False, corner=0):
    # Artist's page is always 1280 x 720 units. Rasterize directly at final or
    # supersampled size with the virtual dolly already applied to the pen matrix.
    if scale is None:
        scale = s.quality if level == 2 else 0.66 if level == 3 and s.foreblur > 1.25 else 1.0
    width = max(128, round(s.w * scale / 16) * 16)
    with savebrush():
        p.begin(s.F, width)
        m = s.cam.matrix(level) if not local else mat()
        p.C.m = mat(s=p.SCALE) @ m
        if level == 0:
            if s.base is not None:
                p.C.im.paste(rgb(s.base) + (255,), (0, 0, p.C.w, p.C.h))
            p.C.opaque = True
        yield
        cel = p.C.im
        bl = (s.bgblur, s.midblur, s.actblur, s.foreblur)[level]
        if bl * p.SCALE > 0.45:
            r = bl * p.SCALE
            if level == 0:
                cel = cel.filter(gauss(r))
            else:
                cel = cel.convert("RGBa").filter(gauss(r)).convert("RGBA")
        if cel.size != s.size:
            cel = cel.resize(s.size, I.Resampling.LANCZOS if width > s.w else BI)
        if s.planes[level] is not None:
            s.planes[level].alpha_composite(cel)
        else:
            s.planes[level] = cel


@contextmanager
def cel(alpha0=1, blur=0, tone=None, offset=(0, 0), effect=None):
    # Bounded sub-passes: casting a shadow, turning a hand, or a separately focused face.
    old = p.C
    buf = I.new("RGBA", old.im.size)
    p.C = Canvas(buf, old.m, old.org)
    try:
        yield
    finally:
        p.C = old
    rect = buf.getbbox()
    if rect and alpha0 > 0.002:
        x, y, r, b = rect
        pad = ceil(2.8 * blur * p.SCALE)
        x = max(x - pad, 0)
        y = max(y - pad, 0)
        if x or y or r + pad < buf.width or b + pad < buf.height:
            buf = buf.crop((x, y, min(buf.width, r + pad), min(buf.height, b + pad)))
        if tone:
            a = buf.getchannel(3)
            buf = dye(buf, tone) if isinstance(tone, tuple) else I.new("RGB", buf.size, rgb(tone))
            buf.putalpha(a)
        if blur * p.SCALE > 0.49:
            buf = buf.convert("RGBa").filter(gauss(blur * p.SCALE)).convert("RGBA")
        if effect:
            buf = effect(buf)
        old.im.alpha_composite(
            alpha(buf, alpha0), (x + round(offset[0] * p.SCALE), y + round(offset[1] * p.SCALE))
        )


# 依照速度和旋转量选 5、7 或 9 次曝光。
def motion(im, s):
    vx, vy, z, a = s.motion
    strength = sqrt((vx / 86) ** 2 + (vy / 86) ** 2 + (z * 6.8) ** 2 + (a * 0.17) ** 2)
    if strength * s.scale < 0.038:
        return im
    samples = 5 if strength < 0.37 else 7 if strength < 0.99 else 9
    # Integrate biased shutter on a virtual camera trajectory. Resolve one sharp
    # central exposure and trail predominantly behind the motion.
    w = round(s.w * (0.66 if strength < 0.63 else 0.5))
    h = round(w * 9 / 16)
    sk = w / 1280
    base = im.resize((w, h), BI)
    border = ceil(max(w, h) * 0.14)
    if s.motionbg is None:
        base = I.fromarray(
            np.pad(np.asarray(base), ((border, border), (border, border), (0, 0)), mode="edge")
        )
    else:
        border = 0
    x, y = [j * sk for j in s.axis]
    accum = np.zeros((h, w, 3), "f")
    area = 0
    for i in range(samples):
        k = i / (samples - 1)
        q = k - 0.16
        m = mat(x - sk * vx * q, y - sk * vy * q, exp(-q * z), -q * a) @ mat(-x - border, -y - border)
        weight = 0.26 + 0.91 * exp(-(((q + 0.025) / 0.57) ** 2))
        tap = warp(base, (w, h), m, s.motionbg)
        accum += np.asarray(tap) * np.float32(weight)
        area += weight
    return I.blend(
        im, I.fromarray(fit(accum / area)).resize(im.size, BI), min(0.915, strength**0.65 * 0.85)
    )


# 提取亮度超过 70% 的区域，按三种尺度柔化并以滤色方式合成。
def bloom(im, s):
    if s.bloom <= 0.002 and not s.light:
        return im
    w, h = im.size
    v = (w // 4, h // 4)
    a = np.asarray(im.resize(v, I.Resampling.BOX), dtype="f")
    lum = a[:, :, 0] * 0.2126 + a[:, :, 1] * 0.7152 + a[:, :, 2] * 0.0722
    tap = I.fromarray(fit(a * np.clip((lum - 255 * 0.7) * (0.021), 0, 1)[:, :, None]))
    plates = np.zeros_like(a)
    for scale, r, wgt in ((1, 1.16, 0.33), (2, 3.27, 0.33), (6, 5.3, 0.58)):
        n = tap if scale == 1 else tap.resize((v[0] // scale, v[1] // scale), BI)
        ad = n.filter(gauss(max(0.51, r * s.scale)))
        plates += np.asarray(ad if scale == 1 else ad.resize(v, BI)) * np.float32(wgt * s.bloom)
    illuminate(plates, s.light, *v)
    sm = I.fromarray(fit(plates)).resize(im.size, BI)
    return Ch.screen(im, sm)


@lru_cache(32)
def falloff(w, h, a):
    x = (np.arange(w, dtype="f") + 0.5 - w / 2) / w
    y = (np.arange(h, dtype="f") + 0.5 - h / 2) / h
    r = 2.2 * x[None, :] ** 2 + 1.86 * y[:, None] ** 2
    return I.fromarray(fit(255.0 - np.clip((r - 0.098) * 237.0, 0, 229) * a)).convert("RGB")


def flaregrade(im, s):
    if s.soft * s.scale > 0.49:
        im = im.filter(gauss(s.soft * s.scale))
    if s.edge * s.scale > 0.39:
        r, g, b = im.split()
        k = round(s.edge * s.scale)
        r = Ch.offset(r, k, 0)
        b = Ch.offset(b, -k, round(0.17 * k))
        im = I.merge("RGB", (r, g, b))
        if k > 0:
            im = im.crop((k, k, s.w - k, s.h - k)).resize(im.size, BI)
    if s.glitch > 0.01:
        r = random.Random(889 + s.f)
        for j in range(ceil(s.glitch * 6)):
            x = int(r.uniform(0.04, 0.88) * s.w)
            y = int(r.uniform(0.08, 0.92) * s.h)
            w = round(r.uniform(0.034, 0.312) * s.w)
            h = round(r.uniform(0.8, 5.2) * s.scale + 1)
            rect = x, y, min(s.w, x + w), min(s.h, y + h)
            im.paste(im.crop(rect), (x + round(r.uniform(-27, 27) * s.scale * s.glitch), y))
    if s.vign > 0.005:
        im = Ch.multiply(im, falloff(s.w, s.h, round(s.vign, 2)))
    if s.adapt != 1:
        im = im.point([round(cl(i * s.adapt, 0, 255)) for i in range(256)] * 3)
    if s.white > 0.004 or s.fade > 0.004:
        im = im.point([round(mix(i, 255, cl(s.white)) * (1 - cl(s.fade))) for i in range(256)] * 3)
    return im


def grain(im, s):
    # 3% RMS film stock, soft shoulder on the whites and a gentle lift in the shadows.
    if s.grain > 0.01:
        m = im.convert("L").point(lambda v: round(cl(s.grain) * min(255, v * 5, (255 - v) * 4)))
        g = I.composite(printgrain(*im.size, s.f % 11), I.new("L", im.size, 127), m)
        im = Ch.add(im, g.convert("RGB"), 1.0, -127)
    return im


def negative(im, key=0, split=117, power=3.5, invert=0):
    a = im.convert("L")
    if invert:
        a = ImageOps.invert(a)
    u = a.point(lambda v: round(cl(127 + (v - split) * power, 0, 255)))
    if not key:
        return u.convert("RGB")
    return dye(u, key)


# 取出四层画面后叠加。光晕、震动、颗粒、黑边和定标文字属于合成阶段。
def finish_frame(s, adjust=None, capture=None):
    # Empty planes here are the clear stock of blank/matte shots.
    if s.planes[0] is None:
        s.planes[0] = I.new("RGBA", s.size, rgb(s.base or "000000") + (255,))
    controls.prepare(s, adjust, capture)
    comp = s.planes[0]
    for k in (1, 2, 3):
        layer0 = s.planes[k]
        if layer0 is not None:
            comp.alpha_composite(layer0)
        s.planes[k] = None
    im = comp.convert("RGB")
    s.planes = None
    del comp, layer0
    if s.shader:
        im = s.shader(im, s)
    if s.negative:
        im = negative(im, *s.negative)
    if s.tone > 0.003:
        im = screentone(im, s.tone)
    im = motion(im, s)
    im = bloom(im, s)
    im = flaregrade(im, s)
    if s.after:
        im = s.after(im, s)
    im = grain(im, s)
    if s.letter > 0:
        h = round(s.letter * s.h)
        im.paste((0, 0, 0), (0, 0, s.w, h))
        im.paste((0, 0, 0), (0, s.h - h, s.w, s.h))
    if s.final:
        im = s.final(im, s)
    return controls.compose(im, adjust)


# 单帧入口。先准备时间与画纸，再分派到 act1 至 act8，最后做合成和调色。
def render(f, fps=60, w=1920, metrics=False, *, adjust=None, capture=None):
    t = perf_counter()
    s = Take(f, fps, w)
    p.F = p.playhead = s.F
    p.T = s.t
    p.C = None
    p.SCALE = s.scale
    p.macroeye = False
    p.highkey = False
    p.fringe = 0
    s.planes = [None] * 4
    s.motionbg = None
    if s.name in ("tailblack", "leader", "hush", "pause"):
        if capture is not None:
            controls.blank(s.size, capture)
        return I.new("RGB", s.size)
    artist = importlib.import_module("act" + str(s.act))
    artist.sequence(s)
    ta = perf_counter()
    im = finish_frame(s, adjust, capture)
    if metrics:
        print(
            s.f,
            s.name,
            "draw/lab/total",
            *map(lambda x: round(x, 3), (ta - t, perf_counter() - ta, perf_counter() - t)),
            flush=True,
        )
    return im
