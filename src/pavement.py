"""第 3 幕 ｜ 甩向街面、贴地着陆、蹬地追击。"""

import numpy as np
import random
from blocking import sukuna_pose, airspeed, blastgust, bridgewall, dragink, keyact, shreds
from boundary import cement, cyanmot
from celluloid import dust, dyes, gradekey, windline
from choreo import pose, put
from district import hail
from energy import boltpaths, roundwave
from lens import cel, plane
from math import cos, sin
from metropolis import face4
from noir import WH
from overture import align
from paint import add, angle, cl, draw, fill, glow, grad, ip, line, off, oval, polar, pulse, seg, sm, tr
from pencil import D140, D180, D220, D90, DARK, sl, slash, teeth
from stride import tabi
from studio import track
from violet import ash
from weather import cloud, halo, iceflare, texturize


def centeractor(q, x, y, alpha0=1, r=0):
    return align(
        put(q, a=q.a + r, s=q.s * alpha0),
        put(q, a=q.a + r, s=q.s * alpha0).where(ip((0, 0), q.hip, 0.51)),
        (x, y),
    )


def plumetrail(
    s, x, y, r, n=12, seed=8, k=1, ang=0, d=1, phase=0, cs=("16232e", "aab5b4"), spread=1, slant=1
):
    rd = random.Random(seed)
    with tr(x, y, 1, ang):
        for i in range(n):
            phi = i * 137
            u = rd.random()
            vv = rd.uniform(0.24, 1.01)
            w = rd.uniform(0.36, 1.06) * (1 + 0.33 * phase)
            px, py = polar(u * r * spread, phi + 11 * phase)
            cloud(
                px + (phase - 0.5) * r * 0.36 * d,
                py * slant - phase * r * 0.41,
                r * w,
                k * vv,
                *cs,
                seed + (i % 6),
                rd.uniform(-29, 47) + phase * 27.0,
                rd.uniform(0.69, 1.3),
            )


def crossing(s, u, dy=0):
    # A stretch of the street is parameterised by inverse distance, paint marks
    # cross the lens exactly once, emerging from the horizon and falling below frame.
    t = s.F
    xx = 984 - 228 * sm(1163, 1178, t)
    with plane(s, 0):
        fill("13191f")
        cement(s, ("0b0f14", "1d272e", "344147"), -197, -136, 1.0, -2.41, 272, -18)
        fill(grad(-53, 16, 1132, 293, ("fff7dc", 0.48), ("a1a899", 0.06), ("050b16", 0.09)))
        draw([(1904, -54), (xx + 364 + 126 * u, 21), (2021, 967)], "9d9987")
    with plane(s, 1):
        s.midblur = 1.76 if t < 1174 else 0.87
        vel = sm(1162, 1185, t)
        with tr(-119 * u, dy, 1, -3.1):
            bridgewall(s, -181, -24 + 256 * u, 1.13, 0, 0, "day")
            draw(
                [(-81, 374 * u), (2111, 224 * u + 37), (1926, 172 * u), (-192, 230 * u)],
                grad(-22, 219 * u, -12, 352 * u, "756e63", "dfdac7", "f2ebd2", "6e726d", "29343a"),
            )
            draw(
                [
                    (12, 212 * u),
                    (435, 243 * u),
                    (125 + 265 * u, 293 * u),
                    (-151, 413 * u),
                    (-254, 264 * u),
                ],
                grad(0, 217 * u, 73, 333 * u, "a09b8d", "eeeacc", "908e81"),
            )
            for j in range(16):
                x = j * 119 - 112
                seg(x, 230 * u, x + 177 * u - 13, 320 * u, "545865", 1.1, 0.51)
            for j in range(2):
                x0 = xx + (172 if j else 18)
                x1 = (741 if j else -840) - 1441 * vel
                y0 = 341 * u - 7
                draw(
                    [(x0, y0), (x0 + 7, y0), (x1 + 43, 1001), (x1, 1001)],
                    grad(14, 279, 14, 1031, "67501b", "b58532", "56411b"),
                    o=0.57 * sm(1178, 1172),
                )
            # A short section of curb radiating to the vanishing point
            if t < 1174:
                with tr(-197 * vel, 0, 1):
                    draw(
                        [
                            (xx + 372, 119 + 181 * u),
                            (1622, 337 * u),
                            (1604, 944),
                            (949 + 721 * vel, 884),
                        ],
                        "6a6d66",
                    )
                    draw(
                        [
                            (xx + 449, 122 + 209 * u),
                            (1651, 309 * u),
                            (1613, 916),
                            (998 + 728 * vel, 881),
                        ],
                        "dddbc8",
                    )
            if t > 1161:
                z = track(
                    1161, 0.04, 1165, 0.22, 1170, 0.43, 1174, 0.73, 1176, 1.14, 1178, 1.93, 1186, 3.68
                )
                cy = 91 + 231 * u + z * z * 266
                a = cy - 82 * z**1.13
                b = cy
                for i in range(15):
                    x0 = (i - 6.21) * 143 * z
                    x1 = x0 + 72 * z
                    tilt = -331 * z + 127 * vel
                    q = [
                        (xx + tilt + x0 * 0.89, a),
                        (xx + tilt + x1 * 0.89, a),
                        (xx + x1 + tilt - 84 * z, b),
                        (xx + x0 + tilt - 84 * z, b),
                    ]
                    draw(q, grad(0, a, 0, b, "bebba7", "f1edd9", "afac9b"), "aaa992", 1.3)
            seg(1, 349 * u, 1412, 270 * u, "1e1b18", 2.3)
            for i in range(109):
                rx = i * 16 - 116
                ry = 337 * u - 0.048 * rx
                seg(rx, ry, rx - 11.1, ry + 7, "141817", 3.4)
        draw("M116 243L413 667 429 683 125 242Z", "9ba7b1", o=0.31)
        texturize(s, 0.33, 42)
        glow(3, 74, 612, "ffffec", 0.74 * sm(1174, 1164))
        s.mark(24, 81, 411, "ffffed", 0.42 * sm(1175, 1163), 0.73)


def wheelpose(t):
    a = pose(
        1157,
        sukuna_pose(
            (436, 322, 1.06, -0.17, 623, 401, -36),
            (349, 221, -46, -0.54, 0.99),
            (316, 452, 306, 587, 1.0, -163, "drop", 2),
            (698, 162, 811, 111, 0.91, 63, "open", 1),
            (704, 556, 568, 738, -22, 0.96, -1),
            (854, 383, 883, 533, 32, 0.89, 1),
            wind=96,
            twist=-28,
            seat=-0.31,
        ),
        1159.5,
        sukuna_pose(
            (523, 214, 0.94, -0.21, 667, 364, -41),
            (452, 131, -29, -0.63, 1.02),
            (368, 373, 346, 528, 1.0, -159, "drop", 2),
            (782, 118, 912, 165, 0.91, 121, "open", 1),
            (697, 564, 559, 716, -37, 0.97, -1),
            (821, 411, 909, 573, 27, 0.82, 1),
            wind=74,
            twist=-25,
            seat=-0.39,
        ),
        1163,
        sukuna_pose(
            (401, 253, 0.91, -0.44, 514, 419, -26),
            (369, 184, -19, -0.78, 1.0),
            (296, 373, 303, 511, 0.97, -174, "guard", 2),
            (511, 100, 677, 143, 0.91, 101, "open", 1),
            (358, 505, 397, 656, -41, 0.97, -1),
            (695, 448, 631, 659, 29, 0.94, 1),
            wind=78,
            twist=-29,
            seat=-0.39,
        ),
        1168,
        sukuna_pose(
            (413, 283, 0.93, -0.41, 501, 402, -21),
            (372, 227, -26, -0.44, 1.03),
            (289, 319, 324, 422, 1.17, 151, "drive", 3),
            (469, 127, 594, 134, 0.9, 77, "fist", 1),
            (308, 388, 481, 556, -56, 0.84, -1),
            (509, 245, 691, 335, 31, 1.0, 1),
            wind=-61,
            twist=-14,
            seat=-0.51,
        ),
        1172,
        sukuna_pose(
            (521, 245, 0.97, -0.61, 642, 346, -19),
            (483, 219, -23, -0.48, 1.06),
            (403, 384, 449, 487, 1.21, 147, "open", 3),
            (739, 231, 782, 393, 0.9, 141, "fist", 0),
            (442, 342, 511, 533, -11, 0.91, -1),
            (756, 362, 681, 531, 13, 0.96, 1),
            wind=57,
            twist=-33,
            seat=-0.28,
        ),
        1175,
        sukuna_pose(
            (631, 249, 1.04, -0.34, 687, 368, -8),
            (614, 197, -4, -0.43, 0.99),
            (584, 405, 622, 522, 1.06, 165, "back", 3, 1, 0.89),
            (818, 195, 852, 346, 0.94, 176, "drop", 1),
            (504, 353, 469, 521, 1, 1, -1),
            (758, 349, 826, 502, 11, 1.0, 1),
            wind=39,
            twist=-31,
            seat=-0.18,
            depth=0.83,
        ),
        1179.5,
        sukuna_pose(
            (655, 259, 1.012, -0.39, 721, 366, -19),
            (629, 224, -3, -0.29, 1.03),
            (606, 408, 643, 515, 1.12, 169, "back", 3, 1, 0.91),
            (832, 166, 866, 233, 0.86, 111, "open", 1),
            (536, 367, 507, 522, 0, 1.0, -1),
            (824, 406, 859, 496, 14, 0.91, 1),
            wind=32,
            twist=-26,
            seat=-0.26,
            depth=0.78,
        ),
        1187,
        sukuna_pose(
            (683, 238, 0.99, -0.36, 751, 367, -15),
            (649, 185, -11, -0.53, 1.04),
            (631, 402, 674, 511, 1.06, 160, "back", 3, 1, 0.99),
            (883, 168, 940, 189, 0.92, 111, "open", 1),
            (531, 382, 548, 507, 1, 1, -1),
            (862, 367, 892, 501, 17, 0.91, 1),
            wind=16,
            twist=-22,
            seat=-0.31,
            depth=0.82,
        ),
        f=t,
        flow=0.87,
        drag=0.36,
        lead=0.09,
    )
    if t < 1162:
        x, y, z, r = track(
            1157,
            (479, 341, 0.97, -16),
            1158,
            (555, 336, 1.0, 4),
            1159.49,
            (596, 338, 0.97, 0.6),
            1161,
            (492, 331, 0.93, -31),
            f=t,
        )
        return centeractor(a, x, y, z, r)
    if t < 1175:
        x, y, z, r = track(
            1162,
            (-623, 417, 1.37, -213),
            1164,
            (-84, 356, 1.28, -141),
            1166,
            (157, 266, 1.16, -96),
            1168,
            (372, 246, 0.93, -49),
            1169,
            (468, 269, 0.93, 21),
            1170.5,
            (544, 312, 0.86, 142),
            1172,
            (607, 350, 0.83, 262),
            1173.5,
            (639, 344, 0.83, 335),
            1175,
            (665, 310, 1.0, 360),
            f=t,
        )
        return centeractor(a, x, y, z, r)
    return a


# 镜头 045 · 甩向街面。60 fps 第 2314 至 2351 帧。
def catapult(s):
    t = s.F
    u = sm(1162, 1180)
    b = wheelpose(t)
    if t < 1162:
        s.lens(-46 * u, -13, 1.04, -2.8, 2.33)
        s.blur(-103 * sm(1160, 1157), -19, 0.131 * sm(1160, 1157), 0.74, 526, 337)
        s.bgblur = 2.91
        s.midblur = 2.37
        s.grain = 0.53
        s.bloom = 0.31
        s.edge = 0.64
        s.tone = 0.13
        with plane(s, 0):
            fill("d9d6c8")
            face4([(-213, -1518), (887, -1501), (871, 1499), (-194, 1511)], "street", 23, 8, 14, 2, 0)
            fill(grad(7, 8, 760, 880, ("fafaff", 0.96), ("f7fbea", 0.66), ("daecf1", 0.33)))
        with plane(s, 1):
            with tr(1548 - 147 * (t - 1157), 0, 1):
                draw(
                    "M-300 -410L-263 -330 -213 904 562 975 501 -321Z",
                    grad(-227, 296, 76, 274, "34465b", "e5dfd4", "a38c79", "474037"),
                )
            iceflare(s, 61, 161, 374, 0.85, "f4f6ff", 271)
        with plane(s, 2):
            dragink(s, b, -57, 22, -22, 2, 0.47 * sm(1159.5, 1156), "glass", 3.37)
            keyact(s, b, op=0.67, fury=1.11, shade=0.36, gaze=-0.79, power=0.31)
            k = sm(1159.03, 1157)
            if k > 0:
                pt = b.where((0, 86))
                blastgust(s, pt, "03aaff", 1.6, k, 879)
                roundwave(s, *pt, 273 + 99 * u, "0acaff", k, 0.86, 31, 27)
                halo(s, *pt, 331, "13aeff", 0.57 * k, 0.86, k)
            cyanmot(s, 91, 181, 1.76, 1.67, 0.63, "26bbff", -16)
        with plane(s, 3):
            z = sm(1158.18, 1160.55)
            if z > 0.015:
                plumetrail(s, 561, 349, 118 + 443 * z, 17, 4, 0.917, 26, -1, z)
                if t > 1159:
                    plumetrail(s, 403, 505, 380 * z, 9, 5, 0.97, 41, -1, z)
                plumetrail(
                    s, 964 - 363 * z, 418, 78 + 377 * z, 9, 3, 0.81, -22, -1, z, ("152233", "899597")
                )
            airspeed(s, 191, -1, 0.49, -11.3, 0.89, "fffcee")
            glow(14, 71, 518, WH, 0.73)
        return
    q = sm(1171, 1176)
    s.lens(
        3 * sin(t * 0.24),
        43 - 68 * q,
        1 + 0.11 * sm(1177, 1186),
        -4.1 + 5.21 * sm(1167, 1176),
        1.1 + 3.0 * pulse(1175.4, 0.74),
    )
    s.blur(
        -71 * sm(1175, 1167),
        11 * sm(1175, 1169),
        -0.051 * sm(1177, 1170),
        3 * pulse(1170.2, 1.42),
        b.x,
        b.y,
    )
    s.tone = 0.17
    s.vign = 0.18
    s.edge = 0.46
    s.grain = 0.54
    crossing(s, u, 4.0)

    def fastlight(im, state):
        t0 = state.F
        v = np.arange(256.0)
        amt = 0.27 - 0.103 * sm(1166, 1178, t0)
        z = 255 - (255 - v) * (1 - v / 255) ** amt
        return im.point(
            (np.clip(z * (1 + 0.067 * sm(1167, 1161, t0)), 0, 255).astype("uint8").tolist()) * 3
        )

    s.after = fastlight
    k = sm(1172, 1175.5)
    with plane(s, 2):
        contact0 = ip(b.where(b.hip), b.wrist(0), 0.41)
        with cel(0.69, 14 - 9 * k):
            oval(contact0[0] + 55, 526 + 19 * k, 187, 32, "010306")
        if t >= 1174:
            x0, y0 = b.hand(0, 0, -92)
            pull = sm(1174, 1178)
            for m in range(2):
                pt = (x0 - 194 * m + 53, y0 - 97 * m)
                yy = y0 + 61 - 91 * m
                a = off(pt, -493, 229)
                b0 = off(pt, -336, 263)
                draw(
                    [pt, off(pt, -36, -12), off(pt, -115, 45), a, b0, off(pt, -63, 47)],
                    grad(*pt, *a, ("050911", 0.8), ("aaa890", 0.24), ("ffffd4", 0)),
                    o=pull,
                )
                slash(a, pt, 24, 6.3, "fff3dc", 0.61 * pull)
                slash(off(a, 29, 7), off(pt, 7, 11), 11.3, 1.31, "f3f4df", 0.53 * pull)
                for j in range(10):
                    r = (j / 10 + (t - 1177) * 0.151) % 1
                    px, py = ip(pt, b0, r)
                    cloud(
                        px,
                        py - 64 * r,
                        48 + r * 86,
                        0.67 * (1 - r) * pull,
                        "606b6f",
                        "fff8ee",
                        j % 4 + 7,
                        1.5 + 33 * r,
                        0.57,
                    )
            shreds(s, x0, y0, 156, 22, 0.57 * pulse(1175.34, 1.31), 107, 209, "ffffd4")
            hail(s, (x0, y0), 22, (t - 1175) * 0.027, 0.6, 671, "asphalt", 761, 1.0, (131, 191), 13)
        if t <= 1175:
            v = sm(1175.2, 1171.31)
            if v > 0.09:
                c = wheelpose(t - 0.37)
                dragink(s, c, -27, 7, -11, 2, 0.51 * v, "iron", 4.2)
        with cel(1, 1.96 * sm(1175, 1171)):
            keyact(
                s,
                b,
                op=0.91,
                smile=0.01,
                say=0.17 * sm(1179, 1175),
                shade=0.1,
                gaze=-0.53,
                pitch=0.16,
                power=0.27,
                mark=0.86,
            )
    with plane(s, 3):
        k = sm(1165, 1162)
        if k > 0.02:
            plumetrail(s, 33 + 415 * k, 454, 611 * k + 83, 11, 5, 0.96, -7, -1, k)
            plumetrail(s, -167 + 341 * k, 291, 366 * k + 261, 11, 8, 0.91, -12, -1, k)
        airspeed(s, 53, -1, 0.39 * sm(1178, 1169), 0, 0.63)
        if t > 1174:
            p0 = b.hand(0, 0, -93)
            glow(*p0, 47, "fff3d0", 0.23)
            if 1174.5 < t < 1181:
                shreds(s, *p0, 148, 15, 0.61 * sm(1181.47, 1175), 361, 164, "fff1ce")
            glow(1142, 67, 577, "fffbe9", 0.35, 196)
            dust(s, 81, 81, 0.67, 1.56, 0.63, "fdf6d4", 2.41, 81)
        s.mark(26, 136, 426, "edfcff", 0.71 * sm(1178, 1169), 0.86, 451)


# 镜头 046 · 贴地着陆。60 fps 第 2352 至 2373 帧。
def stripes(s):
    catapult(s)


def fractures(s, x, y, r, seed=85, ink="0b1011", high="9b9c90", ratio=0.51, k=1.0, main=13, inside=47):
    # Linked branching cracks with a perimeter of spalled concrete.
    if r < 2 or k < 0.005:
        return
    rng = random.Random(seed)
    paths = []
    for j in range(main):
        ang = 360 * (j + rng.uniform(-0.27, 0.27)) / main
        gate = rng.uniform(0.67, 1.37) * r
        phi = ang + rng.uniform(-6.8, 6.8)
        pts = [polar(inside, ang)]
        for n in range(6):
            d = inside + gate * (n + 1) / 6
            pts.append(polar(d, phi + rng.uniform(-4.1, 4.1)))
        paths.append(pts)
    with tr(x, y, 1, 0, ratio):
        for j in range(main):
            pt = paths[j]
            other = paths[(j + 1) % main]
            for m in range(6):
                if rng.random() > 0.51 and m > 1:
                    continue
                q = boltpaths(pt[m], other[m], seed + 67 * j + m, 0.137, 2 + m % 2)
                line([off(a, 1, 4.1) for a in q], high, 2.66, k * 0.65)
                line(q, ink, max(0.96, 4.61 - 0.84 * m), k)
                if m == 1:
                    draw([*q[0:3], off(q[0], -11, 13)], ink, o=k * 0.68)
            for m in range(6):
                z = boltpaths(pt[m], pt[m + 1], seed + j * 813 + m, 0.084, 2)
                line([off(a, 3, 3) for a in z], high, max(1.1, 7 - m * 0.87), k * 0.46)
                line(z, ink, max(0.86, 8.4 - m * 1.45), k)
                if m <= 3 and (j + m) % 2 == 1:
                    phi0 = angle(z[0], z[-1])
                    ep = add(z[2], polar(r * rng.uniform(0.14, 0.26), phi0 + rng.choice((-41, 31))))
                    line(boltpaths(z[2], ep, seed + 31, 0.17, 3), ink, 1.59, k)
        if inside > 1:
            rim = [a[0] for a in paths]
            draw(rim, grad(-14, -inside, 16, inside, ink, high, ink), ink, 4.1, k)
            for j in range(13):
                an = rng.uniform(0, 360)
                a = polar(inside * 0.8, an)
                b = polar(inside * 0.67, an + 33)
                draw([a, ip(a, b, 0.57), b, off(b, 2, -22)], high, ink, 2, k)


# 镜头 047 · 蹬地追击。60 fps 第 2374 至 2417 帧。
def push(s):
    t = s.F
    u = s.u
    x, y, ang, k, slip = track(
        1187,
        (529, 291, -4, 1.52, 25),
        1188,
        (436, 318, -28, 1.66, 24),
        1189,
        (-79, 243, 13, 1.59, 41),
        1189.48,
        (943, -171, 47, 1.61, 11),
        1190,
        (993, 212, 14, 1.59, 12),
        1191,
        (970, 337, -12, 1.74, -5),
        1192,
        (855, 397, -18, 1.91, -3),
        1193,
        (262, 229, 31, 1.93, 12),
        1194,
        (587, 291, 23, 1.66, 8),
        1195,
        (544, 317, 2, 1.51, 14),
        1196,
        (-107, 248, -41, 1.7, 21),
        1197,
        (965, -382, 33, 1.71, 17),
        1198,
        (949, 246, 14, 1.81, 7),
        1199,
        (902, 306, -11, 1.81, 6),
        1202,
        (731, 393, -8, 1.61, 17),
        1204,
        (577, 431, 4, 1.56, 22),
        1206,
        (523, 422, 31, 1.61, 33),
        1207,
        (561, 394, -17, 1.76, 43),
        1208.5,
        (775, -441, -56, 1.53, 52),
    )
    roll = max(
        pulse(1189, 0.82),
        pulse(1190, 0.57),
        pulse(1193, 0.49),
        pulse(1194, 0.7),
        pulse(1196, 0.62),
        pulse(1198, 0.73),
        pulse(1207.41, 0.97),
    )
    s.lens(-16, -11, 1.0, -3 + 2 * sin(0.59 * t), 1.49, 1.61)
    s.blur(-26 * roll, 12 + 42 * roll * sm(1207.32, 1206.32), 0.039 * roll, 0, x, y)
    s.grain = 0.92
    s.vign = 0.27
    s.tone = 0.137
    s.edge = 0.36
    s.bloom = 0.21
    if 1188.1 < t < 1198:
        from concrete import rip

        mag = max(pulse(1189, 0.83), pulse(1193, 0.73), pulse(1195.8, 0.7))
        if mag > 0.02:
            s.shader = rip(33, mag * 1.56)
    with plane(s, 0):
        # Use a different physical portion of the same strip of asphalt at each stride.
        fill("1f2630")
        cement(
            s,
            ("0b151a", "1e2728", "3c403f"),
            -365 + ((t - 1187) * 101) % 287,
            -163 + cos(2.3 * t) * 55,
            1.14,
            -4.11,
            359,
            141,
        )
        fill("313b41", 0.31)
        fill(
            grad(
                218,
                -202,
                665,
                741,
                ("ffffeb", 0.97),
                ("fff7df", 0.48),
                ("44626e", 0.34),
                ("010810", 0.49),
            )
        )
        texturize(s, 0.82, 6)
        for i in range(2):
            yy = (t * 93 + i * 711) % 1552 - 452
            seg(-34, yy + 119, 1338, yy - 183, "050810", 5.17, 0.74)
            seg(-34, yy + 123, 1338, yy - 179, "999790", 1.49, 0.6)
        windline(s, 243, 4.31, -18, 0.16, 757, "cedee2", (6, 57), 1.0)
    with plane(s, 1):
        ash(s, 81, 848, 6.11, size=0.97)
        if t > 1206:
            fractures(s, 531, 504, 875 * sm(1206.03, 1207.28), 87, "000508", "dbd4bb", 0.68, 1, 12, 59)
        with cel(0.74, 18):
            oval(x + 61, 433 + 44 * u + 39 * sm(1198, 1206), 161, 39, "000104")
        if roll > 0.1:
            plumetrail(s, x - 54, 392, 131, 4, 6, 0.43 * roll, 1, 1, roll, ("203944", "bdc8cc"))
    with plane(s, 2):
        lit = cl(sm(1188, 1190) * sm(1194, 1192) + sm(1196, 1198))
        if t < 1196.47 or t > 1197.32:
            with cel(1.0, roll * 2.4):
                with dyes(gradekey("rooftop", "silver", lit), "ffffec", 1, 4.27, 0.02, shine=0.89):
                    with tr(x, y, k, slip):
                        with tr(4, 16, 0.79, ang - slip, 0.97):
                            tabi()
                        draw(
                            "M-27 -88L18 -79 14 -37 20 8 11 23 -16 16 -24 6 -20 -38Z",
                            grad(-23, -39, 20, -44, D90, D140, D220, D180),
                            DARK,
                            1.94,
                        )
                        teeth((-17, -39), (-11, -7), 16, -54, 11, 0.89)
                        sl("M14 -46L12 -27 14 1 M-14 -33L-17 -13 -13 4 M-21 2L-8 13 3 11", DARK, 1.41)
                        with tr(0, -268, 1.46, 1.1 * sin(t * 2.3), 1.12):
                            from stride import bag_lower, cuffboot

                            bag_lower()
                            with tr(0, 199, 0.97):
                                cuffboot()
        if t > 1206.43:
            hail(
                s,
                (521, 511),
                141,
                (t - 1206.64) * 0.31,
                0.83,
                873,
                "asphalt",
                668,
                1.0,
                (-211, 19),
                19,
                0.28,
            )
            cloud(
                544,
                425 - 216 * sm(1206, 1208),
                182,
                0.71 * sm(1206.69, 1207.68),
                "3c4342",
                "e7e8db",
                17,
                -55,
                1.31,
            )
    with plane(s, 3):
        glow(127, 16, 697, WH, 0.56)
        if roll > 0.05:
            if abs(t - 1207.6) < 1.07:
                glow(531, 503, 209, "ffffc8", 0.58 * roll, 94)
            if t < 1198:
                fill(
                    grad(111, -51, 573, 673, ("cadee3", 0.36), ("a7d2df", 0.04), ("040e22", 0.57)),
                    roll * 0.87,
                )
        if t > 1206:
            windline(s, 93, 3.42, 103, 0.57 * roll, 557, "fffbe2", (7, 93), 1.41)
        airspeed(s, 83, -1, 0.34 * roll, -18, 0.56)
        if t > 1207.5:
            fill(grad(0, 29, 11, 591, ("ffffff", 1), ("ffffff", 0.37), ("eef6ff", 0)), sm(1207, 1208.6))
