"""第 7 幕 ｜ 断臂再生。"""

import numpy as np
import paint as p
from PIL import Image as I, ImageChops as Ch, ImageFilter as Fi
from boundary import cyanmot
from celluloid import dust, windline
from contextlib import contextmanager
from lens import cel, gauss, plane
from paint import Canvas, cl, dist, fill, glow, grad, pulse, sm
from portent import disintegrate
from scenery import fit
from studio import unit
from weather import iceflare
from window import curtain


@contextmanager
def knit(s, start, end, u, heat, seed):
    # Draw actual skin and hatching first. Walk a burning edge along that segment
    # in camera coordinates. Only the newly revealed part is lit from within.
    old = p.C
    buf = I.new("RGBA", old.im.size)
    p.C = Canvas(buf, old.m, old.org)
    from studio import screen as xy

    a, b = xy(*start), xy(*end)
    try:
        yield
    finally:
        p.C = old
    bounds = buf.getbbox()
    if not bounds or u <= -0.5:
        return
    x, y, r, h = bounds
    w = r - x
    v = h - y
    skin = buf.crop(bounds)
    if u < 1.62 or heat > 0.005:
        n = unit(a, b)
        z = max(0.01, p.SCALE)
        length = dist(a, b) / z
        yy = (np.arange(y, h, dtype="f") - a[1])[:, None] / z
        xx = (np.arange(x, r, dtype="f") - a[0])[None, :] / z
        d = xx * n[0] + yy * n[1]
        j = xx * n[1] - yy * n[0]
        phase = seed + 0.64 * s.F
        rag = (
            8 * np.sin(0.17 * j + phase)
            + 14 * np.sin(j * 0.042 - 0.91 * phase)
            + 4 * np.sin(0.29 * j + 0.17 * phase)
            + 11 * np.cos(0.15 * d - 0.24 * j)
            + 5 * np.cos(0.142 * d + 0.11 * j)
        )
        h1 = length * u - d - rag - 0.002 * j * j
        c = np.asarray(skin).copy()
        a0 = c[:, :, 3].astype("f") / 255
        level = np.clip(0.17 * (h1 + 1), 0, 1)
        h0 = np.clip((h1 + 57) / 90, 0, 1)
        sparkle = np.clip(1.0 - np.abs(h1 - 9.0) * 0.067, 0, 1)
        b0 = np.clip((71.0 - h1) / 51, 0, 1) * heat
        m0 = np.clip((196.0 - h1) / 189, 0, 1) * heat
        c[:, :, 3] = fit(255 * a0 * level)
        for k, col0 in enumerate((18, 227, 227)):
            v0 = c[:, :, k].astype("f")
            v0 = v0 * (1.0 - 0.81 * m0) + col0 * 0.81 * m0 + 43 * b0
            v0 += ((263.0 - v0) * sparkle * 0.99 + heat * 19 * h0) * level
            c[:, :, k] = fit(v0)
        skin = I.fromarray(c)
        if heat > 0.001:
            gleam = I.fromarray(fit((level * m0 * 0.74 + sparkle * 0.91 * heat) * a0 * 255))
            rim = Ch.subtract(gleam.filter(Fi.MaxFilter(5)), gleam)
            rim = rim.point(lambda n: round(cl(n * 4.1, 0, 255)))
            trim = I.new("RGBA", skin.size, (232, 255, 251, 255))
            trim.putalpha(rim)
            skin.alpha_composite(trim)
            fr = I.new("RGBA", skin.size, (50, 255, 248, 190))
            fr.putalpha(gleam.filter(gauss(12.1 * z)).point(lambda v: round(0.43 * v)))
            old.im.alpha_composite(fr, (x, y))
    old.im.alpha_composite(skin, (x, y))


thaw = ("020616", "111421", "47404b", "ac8c78", "e5c4ab", "fff4dc")


# 镜头 143 · 断臂再生。60 fps 第 5148 至 5229 帧。专用原画见 raisechin.py。
def regrowth(s):
    t = s.F
    u = sm(2574, 2584)
    v = sm(2583, 2606)
    w = sm(2609, 2615)
    j = pulse(2612, 1.74)
    s.lens(
        -8 + 9 * u - 31 * w,
        -11 + 16 * u - 6 * v - 18 * w,
        1.018 - 0.016 * u - 0.007 * v,
        2.2 - 1.8 * u - 0.5 * v + 3 * w,
        0.3,
    )
    s.blur(-41 * j, 33 * j, -0.043 * j, -1.2 * j, 641, 226)
    s.vign = 0.19
    s.bloom = 0.23
    s.tone = 0.14
    s.edge = 0.74
    with plane(s, 0):
        fill(
            grad(
                256,
                -41,
                86,
                486 - 71 * (1.0 - u),
                "081d4d",
                "124b83",
                "2f6ea5",
                "b9bac4",
                "fffbe9",
                "fffbf6",
            )
        )
        glow(1267, 194, 704, "f9e7ff", 0.84)
        glow(1119, 293, 313, "fffef1", 0.51)
        dust(s, 174, 911, 0.74, 0.61, 0.47, "ffffff", 1.41, -63)
    curtain(
        s,
        344 - 114 * u,
        163 + 114 * u + 61 * v,
        1 - 4 * u + 3 * v,
        1.27,
        0.91,
        t * 0.011,
        0,
        0.049,
        True,
    )
    with plane(s, 1):
        glow(1144, 334, 661, "e3ceff", 0.29, 391)
    import raisechin

    with plane(s, 2):
        with cel(1.0 - 0.63 * w, 4.46 * j, effect=disintegrate(671, w**0.76, -1)):
            raisechin.heal(s)
        if t > 2610:
            windline(s, 46, 0.81, 147, 0.64 * j, 464, "fffff7", (82, 216), 1.73)
            windline(s, 21, 1.04, -23, 0.23 * j, 164, "131019", (66, 274), 1.71)
    with plane(s, 3):
        dust(s, 231, 712, 1.07, 0.91, 0.66, "feffff", 2.47, -41)
        iceflare(s, 1261, 463, 437, 0.68, "fff0ed", 703, -1, 0.36)
        glow(1271, 118 + 71 * v, 543, "e7caff", 0.6, 443)
        glow(683, 131, 421, "adc9ff", 0.035 * u, 571)
        cyanmot(s, 66, 1114, 0.81, 0.89, 0.64 * (1.0 - v), "91faff", -23)
