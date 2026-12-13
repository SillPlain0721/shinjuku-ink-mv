"""环境与气氛 ｜ 云层、光晕、漂浮颗粒与烟尘。"""

import numpy as np
import paint as p
import random
from PIL import Image as I, ImageChops as Ch
from functools import lru_cache
from math import sin
from paint import add, blade, cl, draw, flare, glow, mat, off, polar, rad, rgb, tint, tr
from pencil import join, slash
from performers import focuspt
from scenery import BC, BI, dye, fit, place, rgbf, warp

skies = {
    "cerulean": ("9be4ff", "3d9be4", "0064b9", "cde8ff", "ffffff"),
    "roof": ("001320", "3486a1", "fffef9", "fffefd", "ffffff"),
    "rime": ("030e23", "256c90", "eef7fa", "e7ebff", "ffffff"),
    "tower": ("000d29", "165aa3", "fbfcf9", "f4faff", "fffeee"),
    "arctic": ("01081b", "003267", "a3cedc", "d8f5ff", "ffffff"),
    "snowfall": ("01060e", "1a3c59", "e6e4d7", "ebedee", "fffcea"),
    "thunder": ("061d36", "0963aa", "071423", "c8eeff", "ffffff"),
    "clear": ("060c16", "336090", "e3eef1", "fffae5", "ffffff"),
    "shell": ("040004", "341928", "fff8fb", "edabbd", "ffddae"),
    "sulfur": ("010102", "520809", "c5090c", "a11c15", "fb2e18"),
    "smoke": ("010208", "102331", "4a3932", "c2beb0", "fff4cf"),
    "flame": ("3b1722", "b14b2f", "efc29a", "ffce70", "fffbd3"),
    "smalt": ("010510", "0a2040", "e7e3dd", "d9dae9", "fffffe"),
    "ash": ("080811", "473237", "ebe3cf", "8b7c72", "fffad8"),
    "glass": ("10151c", "797b76", "ebeee4", "c3d7d8", "ffffff"),
}


@lru_cache(10)
def noise2(w, h, seed, scale=6, ratio=1.0, expnt=0.57):
    rnd = np.random.default_rng(seed)
    out = np.zeros((h, w), "f")
    for j in range(11):
        cols = round(scale * 2**j)
        rows = round(scale * ratio * 2**j)
        if rows > 2 * h or cols > 2 * w:
            break
        patch = rnd.standard_normal((max(2, rows), max(2, cols)), dtype="f")
        im = I.fromarray(patch).resize((w, h), BC)
        out += np.asarray(im) * np.float32(expnt**j)
    return (out - out.mean()) / max(0.001, out.std())


@lru_cache(7)
def heaven(name, seed, gobo, cloud, side, aperture, straight):
    # Overscan in page units -240 to 1520 and -150 to 870. Projection is affine.
    nx, ny = 1760, 1020
    y = (np.arange(ny, dtype="f")[:, None] - 150) / 720
    x = (np.arange(nx, dtype="f")[None, :] - 240) / 1280
    top, mid, bt, hi, sun = skies[name] if isinstance(name, str) else name
    a = noise2(nx, ny, seed, 6, 1.61, 0.61)
    b = noise2(nx, ny, seed + 31, 5, 4.31, 0.66)
    c = noise2(nx, ny, seed + 921, 21, 1.32, 0.72)
    t = np.clip(y + side * (x - 0.5) + (0.018 * a + 0.017 * b) * cloud, 0, 1.16)
    h = np.clip(t * 1.92, 0, 1)[..., None]
    bg = rgbf(top) + (rgbf(mid) - rgbf(top)) * h
    k = np.clip((0.98 * t - 0.39) * 1.94, 0, 1)[..., None]
    bg += k * (rgbf(bt) - bg)
    if cloud > 0.01:
        trough = np.clip(0.73 + 0.34 * (x - 0.6) - 0.85 * (y - 0.3) ** 2, 0.12, 1)
        # Fragment the softly scattered wisps with sharp through-lit edges nearer the horizon.
        wick = 0.43 * a + 0.24 * c + 0.8 * b + 0.08
        h = np.clip(wick * 0.39 - 0.09, 0, 0.88) * trough
        v = np.clip(wick * 0.76 - 0.76, 0, 0.81) * trough
        bg += (rgbf(hi) - bg) * (cloud * (h * 0.53 + v * 0.46))[..., None]
        bg += cloud * (c * 4.31 + 3.41 * b)[..., None]
    if gobo is not None:
        xx, yy, r, k = gobo
        r = max(1.0, r)
        dx = (1280 * x - xx) / r
        dy = (720 * y - yy) / r
        dist = np.sqrt(dx * dx + dy * dy)
        bright = k * np.exp(-(dist**1.34) * 0.88)
        if not straight:
            sway = np.arctan2(dx, dy) + 0.01 * a
            bright = bright + np.clip(
                (np.sin(sway * 51) * np.cos(sway * 17.2) + 0.4) * 0.022, 0, 1
            ) * np.exp(-0.7 * dist)
        bg = bg * (1 - 0.59 * np.clip(bright[..., None], 0, 1)) + bright[..., None] * rgbf(sun)
    if aperture:
        bg *= np.clip(1 - aperture * ((x - 0.45) ** 2 + 0.91 * (y - 0.5) ** 2), 0.21, 1)[..., None]
    return I.fromarray(fit(bg)).convert("RGBA")


def mount(pic, x=0, y=0, k=1, a=0, sy=None, opacity=1, fillfield=False):
    m = mat(-p.C.org[0], -p.C.org[1]) @ p.C.m @ mat(x, y, k, a, sy)
    if fillfield:
        p.C.im.paste(warp(pic, p.C.im.size, m, rgb("020611") + (255,)))
    elif opacity > 0.002:
        place(p.C.im, pic, m, opacity)


def sky(s, name="tower", x=-240, y=-150, k=1, a=0, sy=None, sun=None, mist=0.46, side=0, seed=9, vig=0):
    pic = heaven(name, seed, sun, mist, side, vig, 0)
    mount(pic, x, y, k, a, sy, fillfield=True)


@lru_cache(24)
def clothtex(w, h, seed, coarse, ratio):
    a = noise2(w, h, seed, coarse, ratio, 0.72)
    b = np.random.default_rng(seed + 73).standard_normal((h, w), dtype="f")
    return I.fromarray(fit(128 + 35 * a + 14 * b))


def grit(s, im, amount=0.33, seed=7, coarse=24, ratio=1, model="overlay"):
    # Design-space grain, attached to buildings and fabric, not the output screen.
    a = clothtex(*im.size, seed, coarse, ratio)
    if amount != 1:
        a = a.point(lambda i: round(128 + (i - 128) * amount))
    a = a.convert("RGB")
    if model == "overlay":
        return Ch.overlay(im, a)
    return Ch.add(im, a, 1.0, -128)


def texturize(s, k=0.22, seed=7):
    # A moving panel can become completely clipped on an inbetween.
    im = p.C.im
    if not im.width or not im.height or abs(k) < 1e-7:
        return
    aa = im.getchannel("A")
    # Limit the procedural texture scale independently from the film's resolution.
    src = im.convert("RGB")
    a = clothtex(1280, 720, seed, 26, 1.5).point(lambda i: round(128 + (i - 128) * k))
    src = Ch.overlay(src, a.resize(im.size, BI).convert("RGB"))
    src.putalpha(aa)
    p.C.im.paste(src)


def halo(s, x, y, r, c="ffffff", o=0.56, ratio=1, power=0.45):
    glow(x, y, r, c, o, r * ratio)
    if power:
        focuspt(s, x, y, r, c, power, ratio)


def iceflare(s, x, y, r=460, k=1, c="e9fdff", streak=580, rev=1, ghosts=0.4):
    if k < 0.004:
        return
    focuspt(s, x, y, r * 0.78, c, 0.77 * k, 0.41, streak)
    focuspt(s, x, y, r * 0.72, c, 0.63 * k, 1.26)
    with tr(x, y, rev, 0, 1):
        flare(0, 0, r * 1.13, c, 0.84 * k, r * 0.0088)
        slash((-r * 0.41, 0), (r * 0.62, 0.28), 0, 1.62, c, k)
        rd = random.Random(919)
        for j in range(9):
            xo = r * rd.uniform(0.11, 1.9)
            yy = rd.uniform(-0.16, 0.16) * r
            l = rd.uniform(0.08, 0.38) * r
            if not j % 3:
                slash((xo, yy), (xo + l, yy), 0.1, rd.uniform(0.6, 1.3), c, k * 0.4)
            if k * ghosts > 0.1 and j % 3 == 2:
                glow(xo, yy, 0.048 * r, c, k * ghosts * 0.34, r * 0.019)
        if ghosts:
            for t, r1 in [(0.26, 0.047), (0.62, 0.16), (0.97, 0.064), (1.37, 0.032), (1.57, 0.093)]:
                u = (640 - x) * t * rev
                v = (360 - y) * t
                rr = r1 * r
                shape0 = [add((u, v), polar(rr, j * 60 + 30)) for j in range(6)]
                draw(shape0, rad(u, v, rr, (c, 0.089), ("95dafe", 0.17), (c, 0.36)), o=ghosts * k)


def sparrow(x, y, k, a, flight, c0="03060c", turn=1):
    # Crows seen from the height of the roof line. Wing tips lag the elbow on the upstroke.
    t = flight
    h = sin(t)
    lag = sin(t - 0.83)
    with tr(x, y, k * turn, a, k):
        draw(
            "M-62 15L-43 7 -64 10 -32 1 -21 -7 -5 -10 3 -10 12 -14 22 -13 26 -10 40 -7 25 -4 14 3 2 4 -13 8 -30 8 -51 19Z",
            c0,
        )
        for d in (-1, 1):
            with tr(-8, -4, 0.73 if d == -1 else 1, 7 if d == -1 else 0, (0.58 if d == -1 else 1)):
                root = (9, 4)
                elbow = (18 * d, 34 * h - 6 * d)
                tip = (-19 * d, 77 * lag - 6 * d)
                draw(
                    join(
                        root,
                        (21 * d, 18 * h - 8 * d, *elbow),
                        (-3 * d, 58 * lag - 17 * d, *tip),
                        (-29 * d, 71 * lag - 4 * d),
                        (-39 * d, 62 * lag - 3 * d),
                        (-30 * d, 41 * lag - 8 * d),
                        (-21 * d, 23 * h - 9 * d),
                        (-27 * d, 19 * h - 4 * d),
                        (-18, 3),
                    ),
                    c0,
                )
                for j in range(6):
                    blade(
                        off(elbow, -j * 3 * d, 1),
                        off(tip, (-32 + 8 * j) * d, (-9 + j * 4) * lag),
                        9.6,
                        c0,
                        1,
                        8 * d,
                    )


@lru_cache(66)
def plume(seed, angular=0):
    n = 404
    x = np.linspace(-1, 1, n, dtype="f")[None, :]
    y = np.linspace(-1, 1, n, dtype="f")[:, None]
    a = noise2(n, n, seed, 6, 1.0, 0.65)
    b = noise2(n, n, seed + 37, 16, 0.83, 0.65)
    d = np.sqrt(x * x + y * y)
    val = np.clip(1.6 - 2.17 * d + a * 0.22 + b * 0.084, 0, 1) * np.clip(7.0 - 6.9 * d, 0, 1)
    shade = np.clip(0.54 + 0.16 * a + 0.12 * b + 0.41 * (-x - y) + 0.16 * np.sin(a * 2.1 + b), 0, 1)
    if angular:
        shade = np.round(shade * 5) * 0.2
    return I.fromarray(fit(shade * 255)), I.fromarray(fit(val * 255))


@lru_cache(48)
def billowtile(seed, dark, light, angular=0):
    y, a = plume(seed, angular)
    grey = dye(
        y,
        (dark, dark, tint(dark, light, 0.22), tint(dark, light, 0.61), tint(dark, light, 0.83), light),
    )
    grey.putalpha(a)
    return grey


def cloud(x, y, r, k=0.75, c0="071119", c1="879394", seed=5, a=0, ratio=1, angular=0):
    if k < 0.004 or r < 1 or p.C.quickReject((x - 2 * r, y - 2 * r, 4 * r, 4 * r)):
        return
    tile = billowtile(seed % 29, c0, c1, angular)
    with tr(x, y, 1, a, ratio):
        mount(tile, -r, -r, r / 202, opacity=k)


def haze(s, x, y, r, t, n=11, seed=54, cs=("050608", "655c51"), k=0.69, rise=-1, roll=1):
    rng = random.Random(seed)
    for j in range(n):
        a = rng.uniform(135, 405)
        e = rng.uniform(0.01, 0.23)
        u = cl((t - e) * 1.46)
        if u < 0.001:
            continue
        rr = r * rng.uniform(0.23, 0.81) * u**0.53
        dx, dy = polar(r * u**0.78 * rng.uniform(0.24, 1.03), a)
        cloud(
            x + dx,
            y + rise * abs(dy) * 0.86,
            rr,
            k * cl(5 * u) * rng.uniform(0.59, 1),
            *cs,
            seed + j,
            a + roll * u * (8 + j % 4 * 7),
            rng.uniform(0.71, 1.16),
        )
