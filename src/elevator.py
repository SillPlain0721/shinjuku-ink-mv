"""第 3 幕 ｜ 坠入电梯井、宿傩踏门、五条悟反身等分镜。"""

import paint as p
import random
from PIL import Image as I
from blocking import gojo_pose, sukuna_pose, dragink, forcecurl, keyact
from celluloid import dust, dyes
from choreo import pose, put
from district import hail, highrise
from functools import lru_cache
from gestures import gesture
from kinetics import glintplate, strand, streakfield
from lens import cel, plane
from math import cos, pi, sin
from metropolis import face4, perspective
from noir import K, WH
from paint import (
    Canvas,
    angle,
    draw,
    fill,
    flare,
    glow,
    grad,
    line,
    mat,
    off,
    oval,
    polar,
    pulse,
    seg,
    sm,
    tint,
    tr,
)
from pavement import centeractor
from pencil import sl, slash, teeth
from performers import focuspt
from scenery import savebrush
from shear import toppleshell
from studio import track
from viaduct import deepair
from violet import ash
from weather import iceflare, sky, texturize


def rails(s, pt=(682, 247), r=21, move=0, power=1, xmag=1, seed=927):
    # Looking into the shaft. Rails and brackets converge towards the off-axis light.
    fill("06090d")
    rng = random.Random(seed)
    u = move % 1.0
    with tr(*pt, xmag, r, 1.0):
        for i in range(4):
            with tr(0, 0, 1, i * 90):
                v = rng.random()
                left0 = "090d0e" if i % 2 else "0b161a"
                draw(
                    [(-2180, -2180), (2180, -2180), (0, 0)],
                    grad(-361, -33, 138, -913, "263333", left0, "061015", "020305"),
                )
                for j in range(19):
                    z = (j - 9) / 9
                    k = rng.random()
                    draw(
                        [(0, 0), (z * 1762, -1762), ((z + 0.077) * 1762, -1762)],
                        rng.choice(["1b2c32", "05070a", "030406"]),
                        o=0.08 + k * 0.48,
                    )
                for z in (-1.0, -0.97, -0.64, -0.38, 0.26, 0.39, 0.87, 1.0):
                    draw([(0, 0), (z * 1980, -1980), ((z + 0.041) * 1980, -1980)], "010305")
                    draw(
                        [(0, 0), ((z + 0.035) * 1980, -1980), ((z + 0.049) * 1980, -1980)],
                        "35535b",
                        o=0.53,
                    )
                for j in range(13):
                    y = 43 * 1.39 ** (j + u)
                    th = y * 0.049
                    if y > 1910:
                        continue
                    draw([(-y, -y), (y, -y), (y - th, th - y), (th - y, th - y)], "000204")
                    seg(-y, -y, y, -y, "3b5b66", max(1, y * 0.004), 0.53)
                    if i % 2 == 1:
                        for k in range(5):
                            yy = y * (1 - 0.061 * k)
                            seg(-yy, -yy, yy, -yy, "080c11", max(1, yy * 0.024), 0.72)
                            seg(
                                -yy, -0.993 * yy, yy, -0.993 * yy, "5c7378", max(0.4, yy * 0.0067), 0.24
                            )
                    if j % 3 == 1:
                        for k in (0.75, -0.4):
                            seg(k * y, -y, k * y * 0.8, -0.81 * y, "030406", y * 0.052)
                            seg(k * y, -y, k * y * 0.8, -0.81 * y, "213338", y * 0.018)
                            if i % 3 == 1:
                                gl = 0.42 * power
                                seg(0.62 * y, -y, 0.81 * y, -y, "efffff", th * 0.33, gl)
                                glow(0.71 * y, -y, th * 4, "b9f3ff", gl, th * 0.55)
            if i % 2 == 0:
                with tr(0, 0, 1, i * 90):
                    draw(
                        [(0, 0), (2011, -2011), (1989, -1589)],
                        grad(137, -218, 941, -819, ("ffffff", 0.33), ("46777f", 0)),
                        o=0.39,
                    )
    texturize(s, 0.21, 7)
    fill(grad(0, 47, 0, 749, ("061014", 0.19), ("010207", 0.21)), 0.78)


def skylamp(s, pt, L, k):
    x, y = pt
    for j, f in enumerate((0, 0.4, -0.51, -1.24, 0.12)):
        w = 141 * (1.32 if j == 0 else 0.61)
        with tr(x, y, L, (53 * j + 13 * sin(0.5 * s.F)) % 180):
            glow(0, 0, w, "e8ffff", k * 0.71, 22)
            flare(0, 0, w + 83, "cdf5ff", 0.45 * k, 2.43)
    glow(x, y, 271 * L, "b3e8ed", 0.23 * k)
    oval(x, y, 31 * L, 31 * L, "ffffff", o=k)
    glow(x, y, 117 * L, WH, k)
    iceflare(s, x, y, 223 * L, k, "e6fffe", 457 * L, 1, 0.23)


# 镜头 062 · 坠入电梯井。60 fps 第 2782 至 2855 帧。专用原画见 downshaft.py。
def shaft(s):
    t = s.F
    u = sm(1393, 1427)
    a = sm(1391.5, 1397)
    b = sm(1425, 1428)
    v = sm(1394, 1415)
    roll = track(1391, -56, 1396, -16, 1407, 45, 1424, 153, 1427.5, 185)
    lx, ly = track(
        1391,
        (1117, 1149),
        1397,
        (1188, 701),
        1402,
        (938, 376),
        1405,
        (875, 237),
        1412,
        (740, 109),
        1417,
        (654, 107),
        1422,
        (518, 126),
        1425,
        (402, 148),
        1427.5,
        (121, 272),
    )
    s.lens(-16 + 27 * v, -41 + 63 * u, 1.02 + 0.06 * (1 - a) + 0.22 * b, 2.71 - 4.21 * u, 0.57)
    s.edge = 1.28
    s.tone = 0.23
    s.grain = 0.64
    s.vign = 0.39
    s.bloom = 0.38
    s.blur(-55 * (1 - a) - 13 * b, -34 * (1 - a) + 49 * b, 0.077 * b, -6 * (1 - a) + 1.09 * v, 621, 337)
    s.bgblur = 1.34 + 0.82 * (1 - a)
    s.midblur = 0.57
    s.soft = (1 - a) * 3.61 + 0.33 + 0.86 * pulse(1427.5, 0.87)
    s.fade = 0.22 * (1 - sm(1391, 1394.61))
    with plane(s, 0):
        rails(s, (lx, ly), roll, 0.76 * u, 0.96, 1.24)
        if t < 1394:
            glow(417, 493, 714, "ae430b", sm(1394, 1391), 161)
            glow(818, 573, 611, "db3806", 0.53 * sm(1392.87, 1391), 184)
        if t > 1412:
            with tr(lx, ly, 1.0, 151 - 4.7 * (t - 1412)):
                for j in range(3):
                    x = 483 + j * 176
                    flare(x, 0, 344, "d2ffff", 0.44, 9)
                    draw(
                        [(5, -2), (x, 19 + j * 42), (x, 36 + j * 42)],
                        grad(5, -2, x, 19, ("d0ffff", 0), ("e4faff", 0.73)),
                        o=0.53,
                    )
            iceflare(s, 1161, 557 - 236 * sm(1413, 1425), 151, 0.48, "92d8ff", 297, -1, 0.04)
        texturize(s, 0.19, 1)
        fill(grad(94, 4, 413, 851, ("0d3c3f", 0.19), ("729294", 0.14), ("05121b", 0.04)))
        if t > 1411:
            # Reflections moving down the rails as the vanishing point turns.
            for d in (-1, 1):
                for j in range(5):
                    u1 = (0.174 * j + 0.127 * (t - 1411)) % 1
                    l0 = 135 + 1135 * u1 * u1
                    with tr(lx, ly, 1, (24 if d == 1 else 154) + 0.61 * (t - 1411) + 6 * (j % 2)):
                        a0 = sin(pi * u1) ** 0.61
                        draw(
                            [
                                (l0, -3 * u1),
                                (l0 + 177 * u1, 8 * u1),
                                (l0 + 188 * u1, 13 * u1),
                                (l0 + 41 * u1, 7 * u1),
                            ],
                            "ddffff",
                            o=0.68 * a0,
                        )
                        slash((l0, -6), (l0 + 217 * u1, -6), 0, 4.16, "53deff", 0.84 * a0)
    with plane(s, 1):
        # Fighter enters in backlight and kicks off against the opposite wall.
        if t > 1401.4:
            import downshaft

            downshaft.leaper(s)
        if t < 1401:
            iceflare(s, 31, 566, 267, 0.6 * sm(1402, 1397), "76dbed", 193, 1, 0.04)
        dust(s, 419, 561, 0.87, 1.88, 0.65, "ddffff", 2.59, 21)
        skylamp(s, (lx, ly), 1.36 + 0.21 * sin(0.35 * t), 0.86 * sm(1397, 1401) + 0.36 * b)
    with plane(s, 2):
        # Rear pose, the viewpoint lowers as the camera swings across the rim.
        if t >= 1392.25:
            import downshaft

            downshaft.looming(s, (lx, ly))
        fill(grad(519, 77, 387, 818, ("050b10", 0), ("01030c", 0.44)))
    with plane(s, 3, 1.0, True):
        glow(lx, ly, 138, "c7f8ff", sm(1399, 1404) * 0.22)
        dust(s, 231, 44, 0.93, 2.3, 0.44, "e9fffe", 1.51, 43)
        ash(s, 27, 861, 2.61, -1, "01050a", 1.11)


@lru_cache(1)
def doorplate():
    with savebrush():
        p.begin(p.F, 1424)
        p.C.im = I.new("RGBA", (1424, 702))
        p.C = Canvas(p.C.im, mat())
        fill(grad(43, 541, 1352, 316, "10151a", "342c28", "594738", "6d5340", "514133"))
        r = random.Random(395)
        for j in range(516):
            x = r.uniform(11, 1412)
            y = r.uniform(4, 688)
            a = r.uniform(-14, 14)
            w = r.uniform(0.6, 2.6)
            b = off((x, y), *polar(r.uniform(4, 91), a - 76))
            slash((x, y), b, r.uniform(-2, 2), w, "12171a", r.uniform(0.2, 0.77))
            if j % 5 == 0:
                seg(x + 1.3, y, *off(b, 1.3, 0), "fff8e6", 1.03, 0.43)
        ink0 = "090909"
        metal = "978472"
        for x in (15, 1397):
            seg(x, 3, x, 695, ink0, 11)
            seg(x + 6, 6, x + 6, 688, metal, 2.13)
        for y in (15, 92, 601, 619, 639, 663, 683):
            seg(17, y, 1400, y, ink0, 6.0)
            seg(9, y + 4, 1409, y + 4, metal, 2.11)
            if y > 600:
                seg(16, y + 12, 1405, y + 12, ink0, 1.6)
        for i in range(17):
            x = 65 + 79 * i
            for y in (52, 642):
                if i % 2 == 0:
                    continue
                oval(x, y, 6, 6, "131416")
                oval(x - 2, y - 2, 4, 4, "7a796d")
                seg(x - 3, y + 1, x + 3, y - 2, ink0, 2)
        for k in range(5):
            y = 118 + k * 106
            for j in range(4):
                x = 78 + j * 434
                seg(x, y, x + 14, y + 27, "1a1617", 3.5, 0.4)
        draw(
            [(634, 562), (691, 562), (702, 679), (631, 679)],
            grad(638, 562, 684, 571, "0a0c0c", "514134", "17181b"),
            ink0,
            6,
        )
        draw(
            "M550 592L549 633 768 631 768 596 724 593 717 607 594 606 587 592Z",
            grad(554, 593, 555, 632, "766a5c", "342a24", "131313"),
            ink0,
            5.1,
        )
        seg(591, 611, 719, 611, metal, 3.0)
        texturize(None, 0.46, 75)
        return p.C.im


def suspended(s, ph, gojo):
    left0 = ph
    x, y, w, h, r, lean = track(
        0,
        (579, 438, 371, 556, -14, 0.36),
        0.17,
        (640, 381, 714, 555, -19, 0.21),
        0.53,
        (592, 383, 1029, 523, -16, 0.046),
        0.72,
        (622, 354, 1083, 542, -18, 0.0),
        0.86,
        (662, 355, 1067, 553, -19, -0.092),
        1,
        (744, 383, 821, 545, -26, -0.19),
        f=ph,
    )
    if gojo:
        x, r, lean = 1280 - x, -r, -lean
    with tr(x, y, 1, r):
        u = [
            (-w * 0.5, -h * (0.5 + lean * 0.62)),
            (w * 0.5, -h * (0.5 - lean * 0.74)),
            (w * 0.5, h * (0.5 - lean * 0.33)),
            (-w * 0.5, h * (0.5 + lean * 0.59)),
        ]
        draw([off(v, -14, 3) for v in u], "080709", "171518", 3.2)
        perspective(doorplate(), u)
        line(u + [u[0]], "110f11", 2.11)
        seg(*u[0], *u[1], "fafff9", 2.8)
        seg(*u[2], *u[3], "a58a6b", 2.27)
        if not gojo:
            seg(*u[1], *u[2], "fff1d3", 2.1)
        glow(125, -227, 557, "fff1d1", 0.11, 252)


def turnaround(t, gojo):
    if gojo:
        q1 = gojo_pose(
            (891, 226, 1.02, 0.78, 921, 480, -13),
            (839, 133, -11, -0.52, 1.04),
            (747, 407, 882, 461, 1.0, 83, "guard", 0),
            (1088, 261, 1091, 418, 1.05, 201, "punch", 2, 1),
            (1135, 574, 1053, 738, 16, 1.0, 1, 1.2, 1),
            (812, 631, 724, 832, -26, 1.0, -1),
            seat=0.31,
            twist=-18,
            wind=89,
        )
        q2 = gojo_pose(
            (701, 261, 1.32, 0.54, 624, 553, 21),
            (762, 165, 26, 0.91, 1.06),
            (452, 447, 661, 531, 1.01, 109, "grip", 2, 1, 0.47),
            (956, 411, 822, 549, 1.19, 211, "punch", 2, 1),
            (548, 764, 689, 951, 26, 1.0, 1, 1.2, 1),
            (874, 652, 717, 891, 5, 1.0, 1),
            twist=12,
            wind=-71,
            seat=0.49,
        )
        q3 = gojo_pose(
            (679, 274, 1.35, 0.69, 584, 568, 16),
            (784, 195, 29, 0.94, 1.08),
            (421, 439, 605, 523, 1.06, 96, "grip", 2, -1, 0.46),
            (907, 443, 748, 533, 1.11, -105, "punch", 2, 1),
            (461, 827, 521, 982, 17, 1.13, 1, 1.1, 1),
            (798, 671, 814, 879, 11, 0.9, 1),
            twist=13,
            wind=-84,
            seat=0.77,
        )
        q = pose(1450, q1, 1456, q2, 1462, q3, 1466, q3, 1471, q2, f=t, lead=0.22, drag=0.17)
        return put(q, x=q.x + 147 * sm(1454, 1450) - 1032 * sm(1466, 1471), y=q.y + 53 * sm(1453, 1450))
    else:
        q1 = sukuna_pose(
            (951, 303, 0.83, 0.3, 914, 493, 21),
            (977, 221, 27, 0.36, 1.06),
            (812, 412, 856, 513, 0.96, 141, "punch", 2, 1),
            (1101, 303, 1168, 275, 0.86, 71, "open", 0),
            (887, 617, 1011, 728, 16, 1.0, 1),
            (1043, 544, 967, 668, 6, 1.0, 1),
            wind=-83,
            twist=14,
            seat=0.51,
            lift=0.23,
        )
        q2 = sukuna_pose(
            (552, 244, 1.14, 0.69, 619, 491, -21),
            (607, 153, 17, 0.96, 1.03),
            (362, 361, 456, 495, 1.47, 146, "punch", 2, 1),
            (787, 241, 878, 233, 0.83, 81, "open", 0),
            (562, 692, 688, 896, 36, 1.1, 1, 1.11, 1),
            (886, 553, 927, 777, -12, 0.9, 1),
            wind=-86,
            twist=-19,
            seat=0.77,
            lift=0.24,
        )
        q3 = sukuna_pose(
            (445, 247, 1.26, 0.59, 536, 491, -8),
            (514, 136, 18, 0.93, 1.06),
            (167, 413, 346, 451, 1.48, 107, "punch", 2, 1),
            (682, 213, 775, 211, 0.81, 84, "open", 0),
            (421, 686, 531, 908, 27, 1.0, 1, 1.11, 1),
            (726, 558, 743, 757, 17, 0.9, 1),
            wind=-72,
            twist=-6,
            seat=0.76,
            lift=0.22,
        )
        q = pose(
            1428,
            q1,
            1432,
            q1,
            1438.5,
            q2,
            1442.33,
            q3,
            1445,
            q3,
            1449,
            q2,
            f=t,
            delay=(0.18, 0.09),
            drag=0.39,
            lead=0.19,
        )
        return put(
            q, x=q.x + 427 * sm(1432.24, 1428) - 817 * sm(1444, 1450), y=q.y + 39 * sm(1433, 1428)
        )


def chargefist(s, q, i, sz, gojo, p0=1):
    hue = "00d4ff" if gojo else "ff0311"
    core = "00121c" if gojo else "150109"
    at0 = q.hand(i, 0, -59)
    x, y = at0
    # A loose ribbon attached to the wrist; curls migrate towards the knuckles.
    phase = s.F * 0.719
    phi = -0.71 if gojo else -2.22
    a = 19 if gojo else 141
    px = 0.72 * sz
    path = []
    for j in range(18):
        v = (17 - j) / 17
        side0 = (
            sz
            * (0.34 + 0.12 * cos(v * 32 + phase))
            * sin(v * 16 - 1.1 * phase + v * v * 4.8)
            * (sm(0, 0.22, v))
        )
        x0 = sz * v * (-1.36 if gojo else -3.7) + x + side0
        y0 = y - v * (3.44 if gojo else 2.9) * sz + (-0.5 if gojo else -0.8) * side0
        path.append((x0, y0))
    strand(s, path, (14.3 if gojo else 19.9) * sz / 109, hue, 901, 0.98, 0.76, core, 1.34, 1.18)
    for n0 in (2, 11, 13):
        side = 1 if n0 % 2 else -1
        a = path[n0]
        b = path[n0 + 1]
        c = path[n0 + 3]
        f = path[n0 - 1]
        chain = [off(f, 8 * side, -9), off(a, 16 * side, -7), off(b, 7 * side, 11), off(c, 4, -4)]
        strand(s, chain, 5.41 * sz / 103, hue, 901 + n0, 0.91, 0.64, core, 0.83, 1.94)
        slash(off(f, 41 * side, 0), off(a, 26 * side, 5), 8, 2.31, hue, 0.77)
    forcecurl(s, q, i, hue, sz, 1, 0.94, 899, None, 0, core)
    with tr(x, y, sz * 0.011, angle(q.limb(i), at0)):
        for j in range(5):
            n = j * 71 + phase * 17
            slash(polar(94, n), polar(107, n + 21), -4.5, 2.31, hue, 0.67)
        focuspt(s, 7, 7, 146, hue, 0.21, 0.84)


def door(s, gojo):
    t = s.F
    u = s.u
    speed = sm(0.29, 0.0, u) + sm(0.73, 1.0, u)
    vel = sm(0.51, 0.0, u)
    s.lens(14 + 7 * cos(t * 0.45), 8 + 9 * sin(t * 0.37), 1.016, -0.71 + u, 0.71)
    s.blur(-71 * speed - 11 * vel, 11 * speed, 0.02 * speed, -1.7 * speed)
    s.soft = sm(0.92, 1.0, u) * 1.0 + 0.27
    s.bgblur = 2.71
    s.midblur = 0.69
    s.tone = 0.23
    s.grain = 0.63
    s.edge = 0.91
    s.vign = 0.43
    s.bloom = 0.26
    with plane(s, 0):
        rails(s, (418 + 321 * u, -114), -19 + 23 * u, 0.2, 0.61, 1.13, 312)
    with plane(s, 1):
        far = turnaround(1441 if gojo else 1461, not gojo)
        bx = track(0, 384, 0.31, 467, 0.75, 817, 1, 780, f=u)
        b = centeractor(far, bx, 485 + 48 * cos(u * 4.0), 0.63, -4.1)
        with cel(0.91, 0.91):
            keyact(s, b, key="rooftop", rim="bcf2ff", side=1 if gojo else -1, edge=3.68, shade=0.31)
        suspended(s, s.u, gojo)
        glow(618, 0, 351, "e1fbff", 0.25)
        dust(s, 221, 1183, 0.95, 1.91, 0.63, "b7c4bb", 2.1, 75)
        ash(s, 73, 822, 2.0)
    with plane(s, 2):
        q = turnaround(t, gojo)
        if speed > 0.39:
            dragink(s, q, 72, 17, 2, 1, 0.26 * speed, "asphalt", 3.1)
        with cel(1.0, 2 * speed):
            keyact(
                s,
                q,
                key="dayrim" if gojo else "silver",
                blue=0.21,
                shade=0.18,
                side=-1,
                edge=5.0,
                smile=0.08,
                op=0.79,
                fury=1.0,
                power=0.24,
                gaze=0.671,
                pitch=0.18,
            )
        k = sm(0.03, 0.42, u)
        chargefist(s, q, 1 if gojo else 0, (53 + 56 * k) if gojo else (53 + 78 * k), gojo)
        at = q.hand(1 if gojo else 0, 0, -59)
        hue = "008eff" if gojo else "ff0806"
        glow(*at, 161, hue, 0.29 * k, 157)
        focuspt(s, *at, 119, hue, 0.45 * k, 0.91, 166)
    with plane(s, 3, 1.0, True):
        dust(s, 89, 781, 1.36, 1.04, 0.63, WH, 2.61, 113)
        ash(s, 33, 32, 2.7, 1, "010205", 1.68)
        iceflare(s, 681, -36, 191, 0.49, "dffbff", 146, 1, 0.36)
        glow(692, 0, 353, WH, 0.16)
        for j in range(9):
            with tr(665, -42, 1, 56 + 6 * j):
                draw(
                    [(0, 0), (319, -5), (294, 12)],
                    grad(41, 0, 319, 0, ("ecffff", 0.16), ("c5d1d4", 0)),
                    o=0.43,
                )


# 镜头 063 · 宿傩踏门。60 fps 第 2856 至 2899 帧。
def shutter(s):
    door(s, False)


# 镜头 064 · 五条悟反身。60 fps 第 2900 至 2941 帧。
def reverse(s):
    door(s, True)


# 镜头 065 · 双拳对冲。60 fps 第 2942 至 2955 帧。
def knuckles(s):
    t = s.F
    s.tone = 0.15
    s.edge = 0
    s.vign = 0
    s.grain = 0.15
    s.bloom = 0.21
    if t >= 1477:
        return
    u = sm(1469.44, 1475.038)
    s.lens(0, 0, 1.065, -8.1 + u * 8, 0.21)
    s.blur(-24 * sm(1473, 1475) * sm(1476, 1475), 14 * sm(1473, 1475) * sm(1476, 1475), 0.051 * u)
    with plane(s, 0):
        fill("000003")
    with plane(s, 1):
        if t >= 1475:
            streakfield(s, 651, 367, 231, 3.83, 92, 0.89, WH, 0.94, 1.39, 164, 981)
    with plane(s, 2):
        for j in range(2):
            d = 2 * j - 1
            c = "1bd7ff" if j else "ff1d26"
            x, y = off((650, 370), d * (595 - 586 * u * u * u), -d * (542 - 533 * u * u * u))
            with tr(x, y, 2.92, -139 if not j else 41):
                glow(-49, -2, 112, c, 0.39)
                draw(
                    "M-98 -527L83 -416 64 -292 55 -196 53 -151 37 -106 48 -79 55 -42 52 -17 42 -3 15 3 -33 0 -48 -7 -59 -51 -46 -66 -52 -109 -62 -218Z",
                    grad(10, -261, 8, 11, ("000207", 0.62), c, c),
                    "060207",
                    2.71,
                )
                draw(
                    "M-54 -419L57 -376 56 -194 31 -132 32 -88 1 -69 -37 -74 -49 -116 -67 -211Z",
                    grad(-52, -157, 51, -124, "080a0e", "56686f", "e8ebec", "696877", "f4f6ff"),
                    K,
                    2.04,
                )
                draw(
                    "M-58 -274L-22 -131 -8 -153 -19 -281 -8 -215 6 -134 -18 -117 -41 -126Z M42 -266L19 -129 39 -169 43 -199 48 -215 48 -252Z",
                    K,
                )
                if not j:
                    draw("M-61 -188L49 -196 46 -180 -61 -172Z M-56 -164L41 -171 38 -156 -53 -147Z", K)
                for i in range(9):
                    a0 = -40 + i * 11
                    slash(
                        (a0 * 1.9, -377),
                        (a0 * 0.76, -107),
                        3 * cos(i),
                        1.2 + 0.77 * (i % 3),
                        WH if i % 3 else K,
                        0.86,
                    )
                teeth((-38, -152), (13, -138), 61, -96, 9, 1.33, K)
                glow(2, -105, 68, c, 0.23)
                with dyes("backs", c, 1, 9, 0.04, shine=0.68):
                    gesture(0, -121, 1.36, 182, "punch", 1, bool(j))
                glow(0, -37, 107, c, 0.56)
                sl("M-77 -204L-52 -146 -26 -125M-58 -173L-29 -146M-45 -116L-28 -98", WH, 1.73)
                focuspt(s, 0, -41, 131, c, 0.31, 1.0)
    with plane(s, 3):
        if t >= 1475:
            x, y = 656, 361
            glintplate(s, (x, y), 0.71, 74 + int(t), False, False)
            for xx, yy, r in ((254, 197, 245), (814, 539, 136), (971, 132, 282)):
                slash((xx - r, yy), (xx + r, yy), 0, 0.124 * r, WH)
                slash((xx, yy - r), (xx, yy + r), 0, 0.13 * r, WH)
            glow(x, y, 107, WH, 0.82)
            s.light = []
            s.negative = (0, 134, 8.4, t >= 1476)
            s.bloom = 0.0
            s.blur(0, 0, 0.181, 0, x, y)


def transom(x, y, m=1, tilt=0, k=0):
    with tr(x, y, m, tilt):
        # Cantilever, recessed channels, staircase windows and emergency ladders
        border = "000207"
        body = "071012"
        steel = "233235"
        draw([(4, 3), (418, -417), (754, -318), (679, -16), (303, 353), (197, 321)], "05080a")
        face4([(87, 94), (421, -473), (823, -413), (419, 143)], "dark", 134, 22, 27, 5, 0.13)
        face4([(419, 143), (823, -413), (746, 12), (324, 337)], "iron", 126, 18, 26, 5, 0.52)
        face4([(311, 32), (658, -392), (755, -21), (294, 351)], "dark", 157, 24, 25, 6, 0.37)
        face4([(0, -22), (369, -434), (591, -382), (221, 11)], "iron", 73, 23, 25, 3, 0.18)
        for j in range(17):
            xx = 21 * j
            yy = -23 * j
            seg(xx, yy - 16, xx + 218, yy + 11, steel, 4.1)
            seg(xx + 4, yy - 21, xx + 213, yy + 7, "b0bbb8", 1.31, 0.7)
        draw(
            "M-13 -9L185 5 247 56 264 121 294 339 115 348 93 314 68 297 44 132 13 121Z",
            grad(63, -11, 51, 317, border, "141a1e", "000409"),
            border,
            5.6,
        )
        draw(
            "M10 105L42 95 299 110 281 135 71 129 73 301 318 301 325 353 118 353 92 327 95 314 66 310 56 295 22 133Z",
            body,
            border,
            4.01,
        )
        for j in range(6):
            u = 8 + j * 31
            draw(
                [(u, 8), (u + 19, 11), (u + 36, 93), (u + 16, 92)],
                tint("253135", "fbfffb", k),
                border,
                2.71,
            )
        for j in range(3):
            v = 143 + j * 53
            u = 53 + j * 9
            draw(
                [(u, v), (u + 137, v), (u + 144, v + 31), (u + 7, v + 32)],
                tint(steel, "ffffff", k),
                border,
                1.46,
            )
            for i in range(5):
                seg(u + 11 + i * 25, v, u + 16 + i * 25, v + 31, body, 1.51, 1 - 0.71 * k)
            if k:
                glow(u + 71, v + 11, 176, "eeffee", 0.64 * k, 73)
        for j in range(6):
            u = 125 + j * 28
            seg(u, 314, u + 6, 336, steel, 5.69)
        for j in (0, 1):
            with tr(77 + 189 * j, 302 + 38 * j, 0.86, 28 - 12 * j):
                for i in range(2):
                    seg(19 * i, 0, 19 * i, 122, steel, 3.4)
                for i in range(12):
                    seg(0, 8 * i, 19, 8 * i, border, 2.0)
                for i in range(4):
                    line([(6 * i, -12), (15, 78), (2 + 3 * i, 167 + 28 * sin(i * 2))], border, 1.37)
        oval(-11, 12, 23, 24, "293537", border, 3.14)
        oval(-8, 16, 11, 12, tint("141b21", "fffefa", k), steel, 2.69)
        seg(13, 102, 257, 97, steel, 4.9)
        seg(319, 339, 736, -27, "72898b", 2.3)
        if k:
            draw(
                [(188, 14), (548, -351), (762, -339), (701, -37), (295, 331), (259, 122)],
                grad(379, -92, 368, 321, ("e6faff", 0.56), ("fbfefc", 0.51), ("ffffff", 0.21)),
                o=k,
            )
            for j in range(19):
                x = 186 + j * 19
                v = -j * 21
                seg(x, v, x + 124, v + 292, "fbfef9", 3.34, k * 0.69)


# 镜头 066 · 电梯断裂。60 fps 第 2956 至 2991 帧。
def split(s):
    t = s.F
    u = sm(1478, 1490)
    k = sm(1488.5, 1490.74)
    z = sm(1490.13, 1492.97)
    s.lens(-5 + 21 * u, -9 + 27 * u, 1.018 + 0.021 * s.u, -0.71 - u, 0.64, 2.0)
    s.tone = 0.19
    s.edge = 0.37
    s.vign = 0.33
    s.grain = 0.56
    s.bloom = 0.254 + 0.31 * k
    s.soft = 3.9 * pulse(1489, 0.77) + 4.73 * pulse(1479, 0.76) + 3.17 * pulse(1493, 0.77)
    s.blur(0, 0, 0.21 * sm(1492, 1494.3), -0.91 * z, 629, 364)
    s.white = sm(1493.88, 1495)
    with plane(s, 0):
        sky(s, deepair, -238, -121, 1, 0, 0.94, (454, 638, 556, 0.6), 0.43, -0.09, 66)
        fill(grad(0, 0, 109, 548, ("00175f", 0.68), ("226ac4", 0.41), ("7ad7ff", 0)))
        if k:
            fill("020610", 0.51 * k)
        glow(637, 713, 581, "edfeff", 0.77 - 0.39 * k)
        dust(s, 367, 256, 1.31, 0.74, 0.6, WH, 1.03, -36)
    with plane(s, 1):
        highrise(
            -114 + 103 * u,
            533 - 331 * u,
            291,
            1126,
            0.07,
            1.2,
            0.13,
            0.23,
            -0.01,
            "dark",
            "glass",
            93,
            0,
            True,
        )
        with tr(664, 0, 0.67, -3, 0.93):
            toppleshell(s, 0.45 + u * 0.4, "dark", 1075)
        face4([(853, -70), (1114, -174), (1417, 784), (813, 804)], "dark", 8, 21, 35, 3, 0.16, 1, 2)
        fill(grad(678, 398, 1271, 319, ("000409", 0), ("000409", 0.67)), 0.84)
        iceflare(s, 727, 644, 151, 0.59, "e8fdff", 186, 1, 0.21)
        glow(901, 541, 379, "b1d6ea", 0.13)
    with plane(s, 2):
        x, y = 353 + 33 * u, 91 + 139 * u
        transom(x, y, 1.16, -2 + u * 6, k)
        dust(s, 344, 117, 1.31, 2.36, 0.48, WH, 1.2, -57)
        hail(s, (536, 423), 121, 0.12 + 0.38 * u, 0.57, 802, "dark", 681, 0.73, (-10, 141), 11, 0.06)
        if k:
            for xx, yy in [(539, 289), (466, 215), (521, 384), (569, 466), (648, 334)]:
                glow(xx, yy, 178, "e7faff", 0.44 * k)
                focuspt(s, xx, yy, 136, WH, 0.59 * k, 0.86, 213)
    with plane(s, 3, 1.0, True):
        if k:
            with cel(0.31 * k, 3.1):
                rd = random.Random(8)
                for j in range(98):
                    phi = rd.uniform(-166, 226)
                    rr = rd.uniform(403, 875)
                    amp = rd.uniform(0.31, 3.1)
                    x0, y0 = polar(rr, phi)
                    with tr(621, 356, 1, phi):
                        draw(
                            [(0, 0), (rr, 17 * amp), (rr, -23 * amp)],
                            grad(6, 0, rr, 0, ("ffffff", 0.94), ("ffffff", 0.21), ("ffffff", 0)),
                            o=0.46,
                        )
            glow(643, 243, 431, WH, 0.34 * k)
            glow(646, 271, 634, WH, z)
            focuspt(s, 643, 223, 317 + 261 * z, WH, k * z * 1.69, 0.86, 651 * z)
            focuspt(s, 697, 289, 294 + 151 * z, WH, k * z * 1.38, 1.17, 677 * z)
            if z > 0.2:
                streakfield(s, 641, 296, 131, 3.6, 34, 1.0, WH, z, 0.8, 41, 956)
