"""第 4 幕 ｜ 祭坛巨口。"""

import random
from lens import plane
from math import cos, hypot, pi, sin
from paint import (
    angle,
    blade,
    clip,
    draw,
    fill,
    glow,
    grad,
    ip,
    line,
    oval,
    polar,
    pulse,
    rad,
    seg,
    sm,
    tint,
    tr,
)
from pencil import join, slash, teeth
from studio import track


def incisors(g, alt=0, facing=1, seed=617, key=0):
    # One arcade. The torus of the mouth changes its projection as the hinges open.
    ink0 = "000204"
    gum = "24404a"
    rd = random.Random(seed)
    if key:
        hy = "f5edde"
        hi = "c9c2b6"
        md = "6a625b"
        dark = "261e21"
    else:
        hy = "fcffff"
        hi = "e4f9ff"
        md = "86bec6"
        dark = "123a45"
    for d0 in (1, -1):
        with tr(0, 0, d0, 0, 1):

            def arch(i):
                a = (pi / 2) * (i / 6) ** (0.91 if key else 0.68)
                return (202 if key else 221) * sin(a) * (1 - 0.08 * g), -g * (
                    (183 if key else 177) - 137 * (1 - cos(a))
                ) - 11 * (1 - cos(a)) * (1 - g) - (0.1 + 0.9 * g) * 8 * (1 - cos(a)) - (2 if alt else 0)

            # Layered arcs holding the teeth
            outline = [(0, arch(0)[1] + 2)]
            for i in range(1, 7):
                x, y = arch(i)
                outline.append((x, y - 4))
            for i in range(6, -1, -1):
                x, y = arch(i)
                outline.extend(
                    [
                        (x + 12, y - 39 + (i / 6.0) * 18),
                        (x + 14, y - 94 + 32 * (i / 6.0)),
                        (x + 7, y - 109 + 48 * (i / 6.0)),
                    ]
                )
            draw(
                outline, grad(4, arch(0)[1] - 144, 17, arch(0)[1] + 8, ink0, md, dark, ink0), ink0, 3.46
            )
            for j in range(6):
                x, y = arch(j)
                u, v = arch(j + 1)
                hi0 = 121 - 7 * j
                q = join(
                    (x, y - 8),
                    (x - 12, y - 86, x + 9, y - hi0),
                    (ip((x, y), (u, v), 0.52)[0], y - hi0 + rd.uniform(-9, 3)),
                    (u + 9, v - hi0 + 11, u + 12, v - 84, u, v - 12),
                    (x, y - 8),
                )
                draw(q, grad(x, y - hi0 - 3, x, y - 17, dark, md, tint(md, hi, 0.38), dark), ink0, 2.14)
                teeth((x, y - 63), (u, v - 58), 17, 81, 12, 0.86, ink0, 0.66, 887 + j)
                slash((x + 1, y - 79), (u + 17, v - 77), -27, 1.7, hi, 0.71)
            for i in range(5, -1, -1):
                x, y = arch(i)
                x1, y1 = arch(i + 1)
                w = x1 - x
                l = ((89 if key else 109) + rd.uniform(-10, 7) - i * 7.3 + alt * 6.0) * (1.0 - 0.11 * g)
                x2, y2 = ip((x, y), (x1, y1), 0.48)
                angle0 = (0.9 * angle((x, y), (x1, y1)) if i <= 4 else 48 * g) + rd.uniform(-4.1, 3.1)
                rx = max(8.1, 0.56 * hypot(x1 - x, y1 - y))
                with tr(x2, y2, rx / 39, angle0, l / 84):
                    # Anchored at the cutting edge, enamel striations taper toward the translucent tip.
                    cur = join(
                        (-39, -7),
                        (-41, -18, -41, -53, -28, -71),
                        (-17, -87, -6, -84),
                        (6, -89, 22, -78),
                        (39, -64, 44, -27, 36, -9),
                        (32, -1, 8, 2),
                        (1, 1),
                        (-12, 3, -32, 0, -39, -7),
                    ).close()
                    c = hy if i < 2 else tint(hy, md, (i - 0.44) * 0.135)
                    draw(cur, grad(-41, -48, 38, -34, md, hi, c, c, hi, md), ink0, 2.1)
                    with clip(cur):
                        fill(grad(0, -91, 0, 3, (dark, 0.74), (md, 0.26), (hi, 0.03), (c, 0)))
                        draw(
                            "M-45 -2L-43 -65 -16 -94 -25 -54 -16 -68 -29 -29 -28 -8 -21 -16 -29 1Z",
                            dark,
                            o=0.58,
                        )
                        draw("M46 -9L32 -64 22 -79 30 -66 27 -85 43 -78Z", dark, o=0.73)
                        for j in range(17):
                            a = rd.uniform(-38, 36)
                            b = rd.uniform(-119, -66)
                            z = rd.uniform(4, 37)
                            slash(
                                (a, b),
                                (a + rd.uniform(-11, 11), b + z),
                                -4,
                                rd.uniform(0.41, 2.1),
                                ink0,
                                rd.uniform(0.29, 0.87),
                            )
                        for j in range(7):
                            a = rd.uniform(-32, 33)
                            slash(
                                (a, -1),
                                (a + rd.uniform(-3, 5), -rd.uniform(5, 37)),
                                3,
                                0.84,
                                dark,
                                rd.uniform(0.21, 0.58),
                            )
                        blade((-21, -71), (-29, -18), 3.31, c, 0.79, 4)
                        if i < 3:
                            glow(1, -33, 54, hy, 0.41 if key else 0.66)
                        if key:
                            teeth((-26, -37), (22, -31), 31, -71, 17, 0.84, ink0, 0.67, i + 46)
                            slash((17, -88), (26, -19), 3, 2.0, ink0, 0.86)
                    line(cur, ink0, 1.78)
                    slash((-32, -2), (26, -3), 2, 1.7, hi, 0.84)
                    if i == 4:
                        seg(-27, -6, -19, -13, ink0, 1.0)
            if key:
                for j in range(7):
                    x, y = arch(j * 0.78)
                    u, v = arch(j * 0.78 + 0.57)
                    slash((x + 7, y - 112), (u - 7, v - 41), 11, 2.19, ink0, 0.86)


def throat(seed=11, drawtime=0, burrow=0.81, k=1, temple0=False):
    # Vary radius and eccentricity; the innermost hollow stays absolutely black.
    rd = random.Random(seed)
    for j in range(58 if not temple0 else 124):
        v = rd.random()
        theta = (v + drawtime * 0.17) % 1.0
        r = (46 + theta * 157) * burrow
        angle0 = rd.uniform(0, 360) - drawtime * 174
        da = rd.uniform(41, 129)
        l = rd.uniform(1.34, 8.21)
        hue = (
            rd.choice(("2c3638", "161c23", "202632", "3b4147"))
            if not temple0
            else rd.choice(("3f3d41", "726763", "887d77", "9d9693", "fffbea"))
        )
        amp = (theta**1.2) * k * rd.uniform(0.27, 0.93)
        with tr(0, 0, 1, angle0, 1.0):
            pts = []
            for h in range(14):
                t = h / 13
                r0 = r * (1 - 0.21 * t)
                rr = r0 + rd.uniform(-4.61, 4.61)
                pts.append(polar(rr, da * t))
            for i in range(13):
                seg(*pts[i], *pts[i + 1], hue, max(0.41, l * sin(i * 0.231)), amp)
            if j % 3 == 0:
                blade(pts[0], pts[4], rd.uniform(0.39, 2.41), hue, amp, -4.0)
    if temple0:
        oval(0, 0, 111, 121, rad(0, 0, 113, "000002", "010001", ("010002", 0)))


# 镜头 070 · 祭坛巨口。60 fps 第 3092 至 3131 帧。
def gape(s):
    t = s.F
    g = sm(1553.08, 1554.32)
    y, z, v, op = track(
        1546,
        (384, 1.37, 1.76, 1.0),
        1547,
        (376, 1.16, 1.29, 1.0),
        1549,
        (370, 0.97, 1.07, 1.0),
        1551,
        (369, 0.92, 0.97, 1.0),
        1553,
        (368, 0.94, 0.98, 1.0),
        1554,
        (373, 1.08, 0.95, 0.39),
        1555,
        (366, 1.12, 1.0, 0.51),
        1556,
        (366, 1.07, 1.0, 0.98),
        1557,
        (367, 1.02, 0.96, 1.0),
        1561.4,
        (363, 1.0, 0.98, 1.0),
        1563,
        (369, 0.89, 0.92, 0.89),
        1564.5,
        (365, 0.62, 0.66, 0.87),
        1565.5,
        (365, 0.31, 0.36, 0.23),
    )
    s.lens(0, 0, 1.0, 0, 0.63)
    s.tone = 0.19
    s.vign = 0.11
    s.grain = 0.41
    s.bloom = 0.43
    s.edge = 1.33
    s.blur(0, 16 * s.arrive, -0.12 * max(s.arrive, pulse(1565, 2.1)) - 0.11 * pulse(1554, 0.61))
    s.fade = 1 - op
    with plane(s, 0):
        fill("000000")
    with plane(s, 1):
        if g:
            with tr(641, y, z, 0, v):
                throat(33, t * 0.18, 1.01, g * 0.93)
    with plane(s, 2):
        for j, d in [(1, 1), (0, -1)]:
            with tr(641, y + (-1.3 if j else 3.8), z * (1 + 0.11 * (1 - g)), 0, v * d):
                incisors(g, j, d, 738 + j)
                fill(grad(-259, 0, -52, 0, ("000002", 0.97), ("000002", 0.46), ("000003", 0)), 0.48)
                fill(grad(258, 0, 58, 0, ("000002", 0.96), ("000002", 0.54), ("000003", 0)), 0.47)
    with plane(s, 3):
        glow(641, y - v * g * 217, 196, "c9fbff", 0.24, 83)
        glow(641, y + v * g * 215, 187, "dbffff", 0.34, 72)
        if t >= 1553:
            fill(grad(0, 28, 0, 469, ("000000", 1), ("000000", 0)), 0.13 + 0.31 * pulse(1559, 4.0))
        if t >= 1564:
            glow(642, y + 102, 73, "bdf6ff", 0.31)
