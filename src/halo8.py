"""第 5 幕 ｜ 掠过法轮、八辐法轮。"""

from anvil import anvilflash
from blocking import gojo_pose, sukuna_pose, keyact
from celluloid import dust
from lens import cel, plane
from math import atan2, cos, degrees, pi, radians, sin, sqrt
from paint import cl, draw, fill, glow, grad, line, norm, oval, pulse, rad, seg, sm, tint, tr
from pencil import sl
from performers import focuspt
from studio import track
from vertigo import dissolve
from weather import halo, iceflare


def axle(s, x, y, r=217, a=0, ratio=1, spin=0, grade=0, echo=0, shine=0):
    # The round masses move on a projected ellipse. Their size, cast side and
    # occlusion are independent of the drawing of the ring.
    if r < 0.11:
        return
    table = (
        ("21252c", "505f64", "9eacaa", "cbd1ca", "edf1e4", "fffffc"),
        ("00040a", "0d171b", "303b3e", "58686a", "b3c3c4", "faf8e9"),
        ("090404", "372116", "725126", "cf9843", "ffe197", "ffffe1"),
        ("0e0c0d", "2c2629", "504041", "986860", "e5aca0", "fff1d9"),
        ("0c1216", "223234", "56646a", "9ba8a6", "e1e7e6", "fffffd"),
    )
    c0, c1, c2, c3, c4, c5 = table[grade]
    ratio = max(0.012, ratio)

    def pearl(x0, y0, d, n=0):
        # Rim and shadow under low lateral light
        with tr(x0, y0, d / 18, -a):
            l = cl((177 - (x0 * sin(radians(a)) + y0 * cos(radians(a)))) / 276.0)
            cs = (
                tuple(tint(c0, h, 0.23 + 0.77 * sqrt(l)) for h in (c0, c1, c2, c3, c4, c5))
                if grade == 1
                else (c0, c1, c2, c3, c4, c5)
            )
            a0, a1, a2, a3, a4, a5 = cs
            oval(
                0,
                0,
                18.29,
                18.29,
                rad(
                    -4.1,
                    -12.4,
                    31.0,
                    a5,
                    a4,
                    a3,
                    a2,
                    a1,
                    a0,
                    a2,
                    stops=(0, 0.23, 0.49, 0.64, 0.78, 0.92, 1),
                ),
                a0,
                0.54,
            )
            sl("M-17 4Q-13 17 2 17 Q10 17 14 10", a3, 0.56, 0.51)
            sl("M-16 -5Q-12 -18 1 -17Q9 -17 14 -11", a5, 0.73, 0.68)
            if grade == 2 or shine > 0.31:
                oval(-6, -13, 3.2, 1.39, a5, o=0.6)
                if n and n % 3 == 0:
                    focuspt(s, -7, -13, 23, a4, 0.34 * shine)
            if n == 0:
                sl("M-13 1Q-1 18 12 0M-10 0L-5 7 0 9 4 8 9 0", a1, 0.41, 0.66)
                oval(0, -1, 6.3, 6.3, None, a4, 0.53, 0.61)

    with tr(x, y, r / 127.0, a):
        beads = []
        f = sqrt(max(0, 1.0 - ratio * ratio))
        for j in range(8):
            phi = radians(j * 45 + spin)
            cx = 106 * cos(phi)
            cy = 106 * sin(phi)
            beads.append((cy, cx, cy * ratio, 18.63 + 1.28 * f * cy / 106, j + 1))
        for dep, xx, yy, d, n in sorted(beads):
            if dep < 0:
                pearl(xx, yy, d, n)
        # A line can still be seen edge-on. Cap near-zero apparent radii.
        w1 = cl(ratio, 0.048, 1.0)
        for dep, xx, yy, d, n in sorted(beads):
            seg(0, 2.47, xx, yy + 2.47, c0, 7.23)
            seg(0, -1, xx, yy - 1, c2, 6.92)
            seg(0, -2.21, xx, yy - 2.21, c4, 2.82)
            if abs(xx) > 0.03:
                seg(0, -2.36, xx, yy - 2.36, c5, 0.71)
        for j in [4, 3, 2, 1, 0]:
            with tr(0, j * f):
                oval(
                    0,
                    0,
                    73,
                    73 * w1,
                    None,
                    c1 if j else grad(-69, -57, 46, 78, c5, c4, c3, c2, c1, c2, c3),
                    8.41,
                )
        oval(0, 0, 70, 70 * w1, None, c0, 0.73, 0.91)
        oval(0, -2.0, 74.7, 74.7 * w1, None, c5, 0.94, 0.52)
        if w1 > 0.46:
            for j in range(8):
                phi = radians(j * 45 + spin)
                with tr(
                    cos(phi) * 73,
                    sin(phi) * 73 * ratio,
                    1.0,
                    degrees(atan2(sin(phi) * ratio, cos(phi))),
                ):
                    draw(
                        "M-7 -3L-4 -5 4 -5 7 -3 7 3 4 4 -3 4 -7 3Z",
                        grad(0, -5, 0, 4, c1, c4, c2, c1),
                        c1,
                        0.53,
                    )
                    oval(0, 0, 1.51, 1.62, c0, c4, 0.37)
        pearl(0, 0, 18.7)
        for dep, xx, yy, d, n in sorted(beads):
            if dep >= 0:
                pearl(xx, yy, d, n)
        if echo > 0.009:
            for j in range(8):
                a1 = 45 * j + spin
                for k in range(13):
                    pts = []
                    h0 = 92 + k * 2.3
                    for i in range(12):
                        ang = radians(a1 - 3.4 * i)
                        pts.append((cos(ang) * h0, sin(ang) * h0 * ratio))
                    line(pts, c3 if k not in (0, 12) else c4, 1.3, echo * (0.29 + 0.16 * sin(k * 77)))


def whitebeat(s):
    t = s.F
    u = sm(2243, 2264)
    v = sm(2248, 2261)
    k = sm(2243, 2248)
    s.lens(-12 * u, -3 + 13 * u, 1.03 - 0.033 * u, 0.26 - 0.38 * u, 0.51)
    s.edge = 1.16
    s.grain = 0.46
    s.tone = 0.17
    s.vign = 0.068
    s.bloom = 0.106
    s.midblur = 1.81 + 5.7 * v
    s.actblur = 7.61 * sm(2259, 2243)
    with plane(s, 0):
        fill("fffefd")
        glow(624, 425, 657, "f4ffff", 0.47)
    q = gojo_pose(
        (89, 211, 1.86, 0.55, -29, 642, 21),
        (134, 91, 16, 0.93, 1.04),
        (-53, 518, 213, 532, 1.17, 92, "punch", 1),
        (392 - 13 * u, 311 + 12 * u, 534 - 29 * u, 474 + 19 * u, 1.03, 169, "fist", 2, 1),
        (212, 913, 121, 1343, 29, 1.0, -1),
        (354, 976, 397, 1318, 27, 1.0, 1),
        twist=12,
        wind=-41 + 16 * u,
        back=True,
        seat=0.32,
        rag=0.81,
        tail=False,
    )
    b = sukuna_pose(
        (1094, 221, 1.73, -0.54, 1222, 547, -13),
        (954, 134, -36 - 9 * u, -0.89, 1.06),
        (997, 528, 990, 714, 1.07, 186, "drop", 0),
        (1407, 288, 1513, 472, 1.04, 152, "open", 2),
        (905, 811, 942, 1185, 19, 1.0, -1),
        (1440, 869, 1519, 1197, 13, 1.0, 1),
        twist=-25,
        seat=-0.35,
        wind=-69 + 116 * u,
        rag=1.0,
    )
    with plane(s, 1, 1.26):
        with cel(0.99, 1.42 + 3.61 * sm(2244, 2251)):
            keyact(
                s, q, key="steel", rim="edffff", side=1, edge=7.14, shade=0.16, power=0.17, gaze=0.69
            )
        keyact(
            s,
            b,
            key="silver",
            rim="ffffed",
            side=-1,
            edge=5.62,
            shade=0.29,
            power=0.34,
            gaze=-0.79,
            op=0.49 - 0.33 * u,
            say=0.1,
            smile=-0.41,
            pitch=0.53,
            mark=1.0,
            blue=0.21,
        )
        fill("d0dfde", 0.079)
        glow(635, 338, 495, "ffffff", 0.34, 281)
        glow(618, 376, 379, "ffffff", 0.98)
        focuspt(s, 517, 361, 142, "ffffff", 0.34, 0.78, 67)
        iceflare(s, 939, 323, 377, 0.43, "eefaff", 818, 1, 0.24)
    with plane(s, 2):
        h = sm(2243, 2252)
        axle(
            s,
            622 + 17 * h - 3 * u,
            827 - 421 * (1 - (1.0 - norm(2244, 2264, t)) ** 2.79),
            226 - 15 * u,
            -57 + 4.51 * u,
            0.019 + 0.29 * k * 0.53 + 0.19 * v,
            26 * u - 4,
            4,
            0,
            0.43,
        )
    with plane(s, 3):
        dust(s, 134, 711, 0.43, 0.73, 0.53, "fefbf1", 3.41, 176)


# 镜头 123 · 掠过法轮。60 fps 第 4486 至 4527 帧。
def aftershock(s):
    dissolve(s, anvilflash, whitebeat, sm(2241.2, 2248.2))


# 镜头 124 · 八辐法轮。60 fps 第 4528 至 4553 帧。
def wheel(s):
    t = s.F
    u = sm(2264, 2266.5)
    snap = sm(2267.54, 2269.54)
    a = track(2264, -51, 2266, 0, 2267, 0.0, 2268, 11.0, 2269, 21.51, 2270, 22.5, 2277, 22.5)
    phi = track(2264, 23, 2266, 22.5, 2267.3, 22.5, 2268.22, 47, 2269.5, 67.5, 2277, 67.5)
    skew = 0.389 + 0.611 * u
    err = pulse(2268.49, 0.64)
    s.lens(
        0,
        0,
        0.956 + 0.044 * u - 0.042 * err + 0.012 * pulse(2269.7, 0.69),
        0.28 * sin(pi * u),
        0.31,
        6.2,
    )
    s.bloom = 0.38
    s.edge = 0.64
    s.grain = 0.46
    s.vign = 0.37
    s.tone = 0.16
    with plane(s, 0):
        fill(grad(619, 0, 672, 632, "232c33", "0d1217", "06070b", "000104", "000000"))
        glow(632, 2, 369, "becfda", 0.37 * u)
        glow(633, 63, 445, "d6fafc", (0.093 + 0.11 * snap) * u, 627)
    with plane(s, 1):
        draw(
            "M561 -3L714 -6 937 685 314 687Z",
            grad(
                634,
                0,
                615,
                587,
                ("f6fff8", 0.17 + 0.67 * u),
                ("a7c1c3", 0.21),
                ("667d88", 0.029),
                ("0b0d13", 0),
            ),
        )
        dust(s, 409, 734, 0.5, 0.83, 0.67, "c6e2e3", 1.74, 81)
        if t > 2268.4:
            age = norm(2268.4, 2274.4, t)
            with cel(0.47 * (1.0 - age), 3.6):
                oval(639, 369, 118 + 386 * age, 116 + 386 * age, None, "ffdc8c", 3.29 - 0.51 * age)
    with plane(s, 2):
        with cel(1.0, err * 3.71):
            axle(s, 640, 364, 238, a, skew, phi, 1, err, 0.92)
    with plane(s, 3):
        dust(s, 148, 411, 0.61, 0.43, 0.81, "ffffff", 1.94, 72)
        iceflare(s, 641, -6, 379, 0.71 * u, "dde6e7", 114, -1, 0.37)
        glow(639, 22, 194, "fffef0", (0.65 + 0.27 * snap) * u, 116)
        glow(639, 42, 56, "ffffff", 0.91 * u, 28)
        glow(646, 189, 242, "ffffe8", u * (0.19 + 0.14 * snap), 302)
        halo(s, 641, 18, 212, "fff4dc", (0.29 + 0.32 * snap) * u, 0.79, 0.16)
        dust(s, 257, 339, 0.96, 1.11, 0.72, "ced5df", 2.04, 67)
        if snap:
            glow(643, 285, 179, "ffdc89", snap * 0.13, 152)
        if err > 0.01:
            glow(638, 224, 289, "d8a441", 0.261 * err)
    s.blur(0, 0, 0.01 * err, 9 * err, 640, 363)
