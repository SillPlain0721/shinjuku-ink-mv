"""第 4 幕 ｜ 领域外壳、球体闭合。"""

import random
from district import hail
from energy import boltpaths
from functools import lru_cache
from hell import nibburst
from kinetics import glintplate
from lens import plane
from math import radians, sin
from noir import WH
from paint import (
    add,
    angle,
    blade,
    cl,
    draw,
    fill,
    glow,
    grad,
    line,
    off,
    oval,
    polar,
    rad,
    seg,
    sm,
    tr,
)
from pencil import slash, teeth
from performers import focuspt
from scenery import savebrush, setup
from studio import left, times, track, unit
from violet import ash
from weather import grit, mount


@lru_cache(1)
def shellplate():
    with savebrush():
        buf = setup(2592, 1512, 1.5)
        fill(grad(711, 27, 935, 825, "3b4247", "849092", "bcc6c2", "7a8683", "16191c"))
        fill(rad(377, 363, 1116, ("f5f9ee", 1), ("eeece8", 0.53), ("c0c8c4", 0.11), ("142824", 0.23)))
        rng = random.Random(968)

        def stipple(a, d):
            k = (d / 910) ** 1.32
            x, y = polar(d, a)
            return (862 + x * 1.21, 611 + y * (0.27 + max(0.0, -sin(radians(a))) * k * 0.5) + d * 0.001)

        for n in range(232):
            theta = rng.uniform(-182, 181)
            pt0 = stipple(theta, 51)
            pt1 = stipple(theta + rng.uniform(-9, 9), 1101)
            slash(
                pt0,
                pt1,
                rng.uniform(-59, 61),
                rng.uniform(1.0, 23.0),
                rng.choice(("f7ffff", "272e2c")),
                0.046,
            )
        for n in range(1774):
            a = (n * 137.51) % 360
            d = 18 + rng.random() ** 0.69 * 1181
            x, y = stipple(a, d)
            if y > 988 or y < 3 or x < -91 or x > 1841:
                continue
            l = 49.0 + d * 0.114
            b = rng.uniform(-4.1, 4.1)
            z = stipple(a + b, d + l)
            width = rng.uniform(1.3, 11.3) * min(1.0, (d + 137) / 620)
            shade = rng.uniform(0.28, 0.94)
            pts = boltpaths((x, y), z, 32 * n, 0.072, 3)
            if rng.random() < 0.67:
                line([off(pt0, -1, 3.06) for pt0 in pts], "e3f1e8", 1.96, shade * 0.75)
                line(pts, "0a0c13", 0.89, shade * 0.87)
            pts0 = []
            nrm = left(unit((x, y), z))
            for i in (6, 5, 4, 3, 2, 1):
                r = -width * rng.uniform(0.3, 1.1) * sin(i * 0.21 + 0.13)
                pts0.append(add(pts[i], times(nrm, r)))
            draw(pts + pts0, "1a2024", o=shade * 0.71)
            if rng.random() < 0.68:
                j = rng.randint(2, 5)
                vec = add(pts[j], times(nrm, rng.uniform(4, 27)))
                blade(pts[j - 1], vec, rng.uniform(0.94, 2.71), "131a21", 0.83 * shade, 2.13)
                if j == 3:
                    teeth(
                        pts[2],
                        pts[5],
                        rng.uniform(7, 17),
                        angle(pts[1], pts[-1]) - 22,
                        rng.randint(3, 9),
                        0.76,
                        "0d1116",
                        0.67,
                        n,
                    )
        for j in range(69):
            x, y = stipple(j * 137, 72 + rng.random() * 730)
            blade((x, y), (x + rng.uniform(-75, 75), y + 3.71), rng.uniform(0.91, 2.61), "0b141a", 0.84)
        fill(grad(687, 627, 699, 883, ("0e110c", 0), ("090808", 0.36), ("030407", 1)))
        border = [
            (i * 26, 124 + 55 * ((i * 26 - 866) / 819) ** 2 + rng.uniform(-1.86, 0.91))
            for i in range(69)
        ]
        draw([(-1, -1), (1759, -1), *border[::-1]], "f8f8f7", "171e21", 2.66)
        line([off(pt, 0, -7.0) for pt in border], "e0e0dc", 5)
        return grit(None, buf.convert("RGB"), 0.63, 211, 58, 0.71, "overlay").convert("RGBA")


def rupture(s, x, y, r, u):
    rng = random.Random(311)
    with tr(x, y, r / 100, -1.4):
        oval(0, 0, 102, 102, "111114", "c3cdcb", 1.4)
        if u < 0.005:
            return
        for j in range(21):
            phi = 360 * j / 21
            end = polar(101 + 17 * sm(0.66, 1.0, u) * rng.random(), phi)
            pt = boltpaths(polar(7, phi), end, 45 + j, 0.163, 4)
            d = rng.uniform(0.69, 1.69)
            for i in range(1, len(pt), 2):
                uv = cl((u * 1.71 - rng.uniform(0.0, 0.19)) * (1 + 0.31 * sin(j * 39)))
                if uv < 0.02:
                    continue
                width = d * (0.43 + 1.5 * uv)
                draw(
                    [pt[i - 1], pt[i], pt[i + 1], off(pt[i], width * 2.0, -5 * width)],
                    "fcffff",
                    o=uv * 0.54,
                )
                seg(*pt[i], *pt[i + 1], "fefefe", width, uv * 0.76)
                if i % 4 == 1:
                    blade(pt[i], add(pt[i], polar(rng.uniform(8, 31), phi + 39)), width, "ebf6f9", uv)
            if u > 0.29:
                draw([pt[-2], add(pt[-2], polar(5 + 13 * u, phi + 23)), pt[-4]], "f4ffff", o=u)
                blade(
                    polar(61, phi),
                    polar(103 + 178 * u * rng.random(), phi),
                    rng.uniform(1.0, 9.0) * u,
                    WH,
                    u**2,
                )
        for j in range(196):
            a = rng.uniform(0, 360)
            r0 = rng.uniform(1, 86) * (1 + 0.78 * u**2)
            z = rng.uniform(0.72, 8.3)
            b = polar(r0, a)
            draw([b, add(b, polar(z * 2, a + 32)), add(b, polar(z * 0.86, a + 109))], WH, o=cl(u * 1.7))
        glow(0, 2, 91, "eafffc", 0.57 * u)
        if u > 0.13:
            for j in range(8):
                w = rng.uniform(1.0, 16.0)
                a = j * 45 - 9
                draw(
                    [(-3, -9), polar(w, a - 90), polar(174 * u, a), polar(w, a + 90)],
                    "ffffff",
                    o=min(1, u * 1.14),
                )
            glow(0, 3, 49, "ffffff", 0.84 * u)


# 镜头 096 · 领域外壳。60 fps 第 3868 至 3899 帧。
def horizon(s):
    t = s.F
    v = sm(1939, 1948.7)
    u = sm(1934, 1944)
    x, y, r = track(
        1934, (637, 226, 145), 1938, (630, 269, 114), 1944, (627, 285, 96), 1950, (629, 289, 87)
    )
    s.lens(0, 1, 1.0 + 0.012 * (1 - u), -0.54 + 0.64 * u, 0.48, 0)
    s.blur(-4 * s.arrive, 19 * s.arrive, -0.073 * s.arrive, 0.32 * s.arrive, 626, 283)
    s.vign = 0.17
    s.bloom = 0.12 + 0.18 * v
    s.grain = 0.51
    s.tone = 0.33
    s.edge = 0.33
    with plane(s, 0):
        fill("06070a")
        with tr(636, 502, 1.17 - 0.27 * u):
            mount(shellplate(), -862, -611, 1 / 1.5)
    with plane(s, 1):
        glow(372, 158, 619, "f1ffff", 0.16, 218)
        oval(x, y, 1.14 * r, 1.14 * r, "48504a", o=0.22)
    with plane(s, 2):
        rupture(s, x, y, r, v)
        if v > 0.12:
            focuspt(s, x, y, 137, "f3fbff", v * 0.79, 0.71)
            hail(s, (x, y), 88, 0.21 * v, 0.92, 756, "glass", 72, 1.13, (-145, 159), 16)
    with plane(s, 3):
        ash(s, 25, 84, 1.0, 1, "020205", 0.44)


# 镜头 097 · 球体闭合。60 fps 第 3900 至 3905 帧。
def close(s):
    # The single dark/light/reversed hold that breaks the curtain
    t = s.F
    u = t - 1950
    s.lens(shake=0.0)
    s.bloom = 0.13
    s.tone = 0.05
    s.vign = 0.13
    s.edge = 0
    s.grain = 0.37
    with plane(s, 0):
        fill("000000")
    x, y = 633, 279 + 39 * u
    if 1.0 <= u < 2.0:
        with plane(s, 1):
            draw("M-61 513Q507 914 1336 534L1352 848 -61 819Z", WH)
    if u >= 2.0:
        with plane(s, 1):
            draw("M-61 91Q511 -63 1382 66L1344 -151 -121 -161Z", WH)
    with plane(s, 2):
        if u < 1:
            rupture(s, 628, 289, 76, 0.84)
        else:
            with tr(x, y, 1.0 + 0.49 * (u - 1)):
                nibburst(s, 0, 0, 1.0, 1.0, 739, "fffefd", 486, 248)
                nibburst(s, 0, 0, 1.0, 1.0, 819, "fffefd", 137, 592)
                nibburst(s, 0, 0, 1.0, 1.0, 119, "000000", 106, 94)
            glintplate(s, (x, y), 0.78 if u < 2 else 1.25, 623, False, False)
            if u >= 2:
                draw(
                    "M-42 371L553 346 621 325 637 -87 665 311 761 345 1251 361 687 363 658 401 641 833 622 426 589 361Z",
                    WH,
                )
                glow(x, y, 95, WH, 0.92)
    s.negative = (0, 117, 5.5, 0)
    s.blur(0, 0, 0.082 + 0.094 * u, -1.31, x, y)
