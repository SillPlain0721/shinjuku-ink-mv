"""第 6 幕 ｜ 魔虚罗现形、神将正面。"""

import numpy as np
import paint as p
from arms import A
from blocking import gojo_pose, keyact
from celluloid import dust, dyes, gradekey
from choreo import pose
from concrete import rip
from figure import gojo_rig
from halo8 import axle
from lens import cel, plane
from math import sin
from metropolis import face4
from noir import K
from paint import angle, blade, dist, draw, fill, glow, grad, off, oval, pulse, seg, sm, tr
from performers import focuspt
from pin import emberfan, redbounce
from studio import track
from summon import avatar, crown
from weather import halo, iceflare, texturize


def duskav(s, v):
    s.bgblur = 1.63
    s.midblur = 1.13
    with plane(s, 0):
        fill("190e18")
        with tr(633 + v * 179, -41 + 72 * v, 1, -21.0):
            face4([(-1326, -725), (14, -657), (9, 811), (-1361, 821)], "street", 661, 36, 37, 5, 0.38)
            face4([(14, -591), (971, -863), (1093, 734), (17, 805)], "grey", 161, 22, 31, 1, 0.47)
            for j in range(-21, 31):
                x = 11 + j * 48
                seg(x, -721, x, 812, "101720", 5.3)
                seg(x - 4, -721, x - 7, 811, "7c6761", 1.89)
            fill(grad(-421, 171, 377, 321, ("31060b", 0.29), ("36141d", 0.53), ("0a020a", 0.47)))
            glow(-284, 341, 761, "ee5641", 0.36)
    with plane(s, 1):
        with tr(416, 594, 1.0, -21.2):
            face4([(-1241, -123), (-371, -126), (-361, 11), (-1247, 44)], "iron", 226, 13, 3, 4, 0.52)
            face4([(54, -181), (1389, -164), (1378, -47), (67, -7)], "grey", 451, 29, 3, 0, 0.72)
            seg(-1141, -27, 1431, -96, "775158", 7.31)
            draw(
                "M-1312 -53L1386 -105 1941 703 -1534 698Z",
                grad(89, -64, 127, 367, "543b39", "23191d", "101018", "060609"),
            )
            draw("M-1262 -43L1799 -101 1877 -87 -1282 2Z", "794b47", K, 1.96)
            seg(-1227, 11, 1508, -68, "1e1317", 8.41)
            for j in range(15):
                x = -721 + 138 * j
                seg(x, 113, x + 64, 111, "886844", 11.4, 0.63)
            texturize(s, 0.33, 413)
        fill("100414", 0.22)
        dust(s, 231, 811, 1.13, 0.68, 0.74, "ed4933", 1.71, -66)


def descending(t):
    return pose(
        2277,
        gojo_pose(
            (662, -499, 1.17, -0.33, 851, -355, -33),
            (563, -416, 71, -0.73, 0.89),
            (457, -319, 536, -188, 1.0, 136, "fist", 2),
            (912, -583, 1099, -552, 0.94, 83, "grip", 0),
            (644, -173, 593, -24, 43, 1.0, -1),
            (1023, -226, 1034, -39, -31, 1.13, 1),
            wide=1.15,
            wind=53,
            twist=-19,
        ),
        2280,
        gojo_pose(
            (711, 7, 1.3, -0.26, 860, 159, -25),
            (592, 24, 66, -0.73, 0.89),
            (515, 186, 481, 304, 0.94, 202, "fist", 2),
            (1006, -68, 1108, 77, 0.97, 131, "guard", 0),
            (616, 354, 798, 456, 51, 1.0, -1, 1.22),
            (1071, 309, 1119, 487, 7, 1.17, 1),
            wide=1.17,
            wind=61,
            twist=-26,
        ),
        2281.68,
        gojo_pose(
            (674, 62, 1.31, -0.32, 839, 237, -13),
            (565, 153, 66, -0.62, 0.91),
            (515, 241, 524, 346, 1.08, 188, "fist", 2),
            (1033, -117, 1151, 14, 0.97, 137, "fist", 0),
            (606, 482, 814, 607, 56, 1.0, -1, 1.31),
            (1057, 364, 1161, 576, 7, 1.11, 1, 1.12),
            wide=1.19,
            wind=84,
            twist=-37,
        ),
        2284,
        gojo_pose(
            (681, 77, 1.29, -0.33, 828, 285, -16),
            (554, 177, 53, -0.62, 0.91),
            (551, 288, 525, 444, 1.0, 202, "fist", 2),
            (1023, -74, 1162, 59, 1.0, 139, "grip", 0),
            (641, 569, 838, 677, 47, 1.0, -1, 1.29),
            (1069, 359, 1192, 588, 11, 1.07, 1, 1.11),
            wide=1.17,
            wind=47,
            twist=-43,
        ),
        2290,
        gojo_pose(
            (659, 108, 1.27, -0.29, 831, 313, -26),
            (534, 216, 55, -0.77, 0.94),
            (582, 309, 548, 433, 0.99, 201, "fist", 2),
            (1017, -41, 1153, 99, 1.0, 146, "fist", 0),
            (658, 574, 808, 661, 46, 1.0, -1, 1.21),
            (1065, 363, 1196, 563, 16, 1.08, 1, 1.18),
            wide=1.14,
            wind=23,
            twist=-39,
        ),
        2299,
        gojo_pose(
            (644, 127, 1.28, -0.38, 821, 316, -27),
            (512, 222, 62, -0.82, 0.96),
            (583, 302, 554, 422, 0.99, 201, "fist", 2),
            (1003, -33, 1169, 90, 1.0, 134, "fist", 0),
            (652, 571, 808, 661, 49, 1.04, -1, 1.19),
            (1062, 358, 1194, 562, 11, 1.09, 1, 1.16),
            wide=1.12,
            wind=6,
            twist=-36,
        ),
        f=t,
        flow=1.0,
        lead=0.13,
        drag=0.28,
    )


def sweepink(s, q, tip, hue="ffe4da", i=0, width=1, k=1.0):
    h = q.hand(i, 0, -49)
    x, y = h
    with tr(x, y, width, angle(h, tip), width):
        D = dist(h, tip) / max(width, 0.1)
        draw(
            [(0, -23), (0.31 * D, -28), (0.69 * D, -21), (D, 0), (0.54 * D, 21), (0.05 * D, 14)],
            grad(0.14 * D, -26, 0.14 * D, 18, "fffcf4", hue, hue, "8d4e43"),
            "321312",
            2.13,
            k,
        )
        blade((-5, -16), (D + 11, 1), 4.7, "fffdf5", k * 0.83)
        blade((39, 12), (D, 0), 1.2, "5c2b36", k * 0.83)
        focuspt(s, D * 0.43, -23, min(184, D), "ff9680", k * 0.29, 0.69, 17)


# 镜头 125 · 魔虚罗现形。60 fps 第 4554 至 4597 帧。
def emergence(s):
    t = s.F
    u = sm(2277, 2284)
    v = sm(2284, 2293)
    k = sm(2278, 2281)
    q = descending(t)
    x, y, z, a = track(
        2277,
        (68, 109, 1.22, -0.91),
        2281,
        (52, -12, 1.06, -1.68),
        2282,
        (22, 73, 1.11, 2.14),
        2283,
        (-26, -25, 1.09, -2),
        2284,
        (9, 33, 0.99, 0.48),
        2285,
        (-23, 34, 1.07, -0.91),
        2286,
        (0, 27, 1.01, 0),
        2299,
        (3, 22, 1.032, -0.23),
    )
    roll = pulse(2282.49, 0.81) + pulse(2285, 0.69) * 0.43
    s.lens(x, y, z, a, 0.56, 5.0)
    s.blur(66 * roll, -91 * pulse(2279.37, 0.93) + 79 * roll, -0.076 * roll, 4 * roll)
    s.soft = 7 * roll + 8.4 * pulse(2288.4, 1.61)
    s.edge = 0.71
    s.vign = 0.41
    s.tone = 0.21
    s.bloom = 0.28
    duskav(s, u)
    with plane(s, 1):
        with cel(0.65, 11.52):
            oval(819, 634, 314, 71, "050104")
    with plane(s, 2):
        sweepink(s, q, off(q.wrist(0), -142, 313), "ffe2df", width=0.83)
        avatar(
            s,
            q,
            key=gradekey("cypress", "scarlet", 0.27),
            side=-1,
            edge=5.21,
            rim="ffcdc3",
            shade=0.23,
            bark=0.24 + 0.14 * v,
            breath=4 * sin(p.T * 6),
            attack=0.5,
        )
        xp, yp = q.skull()
        axle(s, xp - 117, yp - 118 - 4 * v, 109.0, -53 - 0.9 * v, 0.38, 6 + 14 * v, 3, shine=0.91)
        if t > 2278.01:
            z0 = 0.89 + 0.01 * u
            q0 = gojo_pose(
                (129 + 11 * v, 493 - 44 * u, z0, 0.67, 74, 691 - 17 * u, -1),
                (146 + 21 * v, 428 - 58 * u, 6 - 19 * v, 0.84, 1.03),
                (38, 598, -51, 659, 1.0, 231, "fist", 1),
                (229, 516, 298 + 24 * v, 557 - 71 * v, 0.98, 114 - 41 * v, "grip", 2),
                (344, 765, 463, 1011, -14, 1.13, -1),
                (251, 756, 248, 977, 22, 0.91, 1),
                wind=-31,
                back=True,
                seat=0.43,
                twist=7 - 21 * v,
                rag=0.72,
                tail=False,
            )
            keyact(
                s,
                q0,
                key="under",
                side=1,
                rim="ffbcac",
                shade=0.41 - 0.18 * v,
                gaze=0.71,
                pitch=-0.36,
                power=0.16,
                edge=4.2,
            )
        redbounce(s, 0.63 * v + 0.24 * k, 0.71)
        if k > 0.08:
            iceflare(s, 418, 337, 151, 0.42 * k, "fe625a", 715, 1, 0.023)
        if u > 0.031:
            iceflare(s, xp - 51, yp - 43, 128, u * 0.56, "ff8f7e", 108, 1, 0.11)
            glow(*q.hand(0), 114, "ff6566", 0.31 * u)
    with plane(s, 3):
        dust(s, 91, 337, 1.34, 0.81, 0.54, "fb7563", 3.31, -51)
        emberfan(s, 448, 344, 0.47, 0.39 * k, 313, 14, 1, -41, 36, range0=407)
    if t < 2283:
        s.shader = rip(206, 1.54 * sm(2281, 2277) + 0.42 * roll, 316)


# 镜头 126 · 神将正面。60 fps 第 4598 至 4621 帧。
def colossus(s):
    u = 1 - (1 - s.u) ** 3
    v = sm(2303, 2311)
    t = s.F
    s.lens(6 - 7 * u, 4, 1.04 - 0.053 * u, -0.12, 0.47)
    s.bloom = 0.071
    s.vign = 0.031
    s.grain = 0.48
    s.tone = 0.19
    s.midblur = 12.71 - 8.4 * v
    s.edge = 0.83
    h = 291 + 239 * u
    with plane(s, 0):
        fill("fffdfc")
        for i in range(13):
            a = 35 + i * 10
            with tr(648, h - 302, 1, a):
                draw(
                    "M0 0L971 -114 989 107Z",
                    grad(0, 0, 762, 16, ("1c1d20", 0.23), ("273039", 0.036), ("e7eced", 0)),
                )
    with plane(s, 1):
        axle(s, 642, h - 315, 325.0, 0.1, 0.53 + v * 0.07, 6.0 + 16.0 * u, 1, 0, 0.81)
        draw(
            "M584 617L588 374 603 337 634 287 678 308 708 357 962 771 897 834Z",
            grad(593, 223, 727, 341, "cbd1d1", "667480", "172731", "15282b"),
        )
        glow(644, h - 462, 347, "f3ffff", 0.42)
    q = gojo_rig(
        641,
        h + 198,
        2.49,
        0,
        1,
        0,
        (0, 228, 0),
        (0, -79, 0, 1.47),
        arms=(
            A(-166, 177, -159, 348, 1.11, 16, "drop", 0),
            A(166, 177, 154, 342, 1.11, -16, "drop", 0),
        ),
        wide=1.11,
        view=0.013,
    )
    with plane(s, 2):
        with cel(1.0, 1.27):
            avatar(s, q, key="steel", rim="ecfafe", shade=0.54, lower=0, head=0)
        with dyes(
            gradekey("steel", "silver", 0.59),
            "ffffff",
            -1,
            3.72,
            tonal=lambda x, y: np.clip(-0.04 + 0.32 * y + 0.28 * y * y, 0, 0.75),
        ):
            with tr(642.0, h, 3.08):
                crown(0.0, 0.09 + 0.19 * v, -1.33 - 1.93 * u)
        for d in (-1, 1):
            glow(641 + 389 * d, h - 416, 272, "ffffff", 0.83)
        halo(s, 643, h - 443, 199, "e8feff", 0.37, 0.74, 0.21)
    with plane(s, 3):
        dust(s, 96, 915, 0.51, 0.82, 0.53, "ffffff", 1.91, -79)
