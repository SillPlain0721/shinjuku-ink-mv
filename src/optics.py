"""时间与合成 ｜ 纸纹、网点、宽银幕光晕和标题字体。"""

import numpy as np
from PIL import Image as I, ImageChops as Ch, ImageOps
from functools import lru_cache
from math import ceil
from scenery import fit, rgbf
from fonts_local import select_typeface


@lru_cache(4)
def paper(w, h):
    y, x = np.ogrid[:h, :w]
    x = x.astype("f")
    y = y.astype("f")
    u = (x - w * 0.5) / w
    v = (y - h * 0.5) / h
    K = 2560 / w
    vig = fit(255 - np.clip((u * u * 2.17 + v * v * 1.82 - 0.095) * 212, 0, 219) ** 1.01)
    grain = np.random.default_rng(363).normal(127.0, 255 * 0.03, (h, w))
    # Two ink screens in quadrature. Dark pin dots between manga hatching lines.
    j = (0.696 * x + 0.445 * y) * K
    q = (0.696 * y - 0.445 * x) * K
    halftone = fit(128 + (np.sin(j) + np.sin(q)) * 19 + ((np.sin(j) + np.sin(q)) > 1.18) * 79)
    return I.fromarray(vig), I.fromarray(fit(grain)), I.fromarray(halftone)


@lru_cache(6)
def noisebase(w, h):
    return np.random.default_rng(918).normal(127.5, 7.65, (h + 89, w + 89)).clip(0, 255).astype("u1")


@lru_cache(32)
def printgrain(w, h, i):
    q = noisebase(w, h)
    a = i * 47 % 86
    b = i * 79 % 89
    return I.fromarray(q[b : b + h, a : a + w])


def screentone(im, amt=0.68):
    w, h = im.size
    mask = paper(w, h)[2]
    # gray midtones hold the screen, pure white and dense blacks stay crisp
    al = im.convert("L").point(
        lambda i: round(amt * min(255, max(0, (i - 21) * 4.2), max(0, (239 - i) * 3)))
    )
    ink = Ch.multiply(mask.point(lambda z: max(0, min(255, (z - 130) * 1.28))), al)
    return Ch.multiply(im, ImageOps.invert(ink).convert("RGB"))


def illuminate(im, points, w, h):
    # compact optical emitters. Bloom and streaks are recorded as light, never as opaque UI elements.
    k = w / 1280
    for x, y, r, c, q, aspect, streak in points:
        if q < 0.005 or r < 0.01:
            continue
        hue = rgbf(c)
        x *= k
        y *= k
        r = max(1.0, r * k)
        ry = max(0.71, aspect * r)

        def flash(cx, cy, wx, hy, tint, strength, mode):
            if strength <= 0.008:
                return
            x0 = max(0, int(cx - wx))
            y0 = max(0, int(cy - hy))
            x1 = min(w, ceil(cx + wx + 1))
            y1 = min(h, ceil(cy + hy + 1))
            if x1 <= x0 or y1 <= y0:
                return
            dx = (np.arange(x0, x1, dtype="f") - cx)[None, :] / max(wx, 0.05)
            dy = (np.arange(y0, y1, dtype="f") - cy)[:, None] / max(hy, 0.05)
            if mode == 1:
                cov = np.maximum(0, 1.0 - abs(dx)) ** 2 * np.exp(-abs(dy) * 5.8)
            elif mode == 2:
                cov = np.exp(-5.4 * abs(dy) - abs(dx) * 2.7)
            else:
                v = np.maximum(0, 1.0 - np.sqrt(dx * dx + dy * dy))
                cov = v * v * (0.28 + v**3)
            im[y0:y1, x0:x1] += cov[..., None] * (tint * strength)

        flash(x, y, r, ry, hue, q, 0)
        if streak:
            flash(x, y, streak * k, 12 * k, hue, q * 0.63, 1)
            flash(x, y, streak * k * 0.61, 2 * k + 1, (hue + 250) * 0.5, q * 0.94, 2)
            flash(x, y, r * 0.094, r * 0.43, hue, q * 0.28, 1)
            flash(
                x + (w * 0.5 - x) * 1.56,
                y + (h * 0.5 - y) * 1.53,
                r * 0.59,
                r * 0.125,
                hue,
                q * 0.14,
                0,
            )


@lru_cache(64)
def font(file, n):
    return select_typeface(file, max(2, round(n)))
