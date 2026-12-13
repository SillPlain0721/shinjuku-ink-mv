"""第 4 幕 ｜ 无量空处·交指、伏魔御厨子·合掌。"""

import paint as p
from arms import axis
from blocking import gojo_pose, sukuna_pose, shiftarm
from celluloid import dust, dyes, gradekey, iris, player
from ensemble import incantpose
from gestures import pelt
from lens import cel, plane
from math import cos, sin
from noir import K, WH
from paint import angle, clip, draw, fill, glow, grad, off, pivot, pulse, sm, tr
from pencil import (
    D110,
    D140,
    D180,
    D200,
    D220,
    D36,
    D64,
    D90,
    DARK,
    PAPER,
    cuts,
    lightpen,
    quill,
    sl,
    slash,
    teeth,
)
from performers import focuspt
from studio import applyxy, track
from weather import iceflare

reikiblue = ("000103", "030509", "0c1824", "273d4d", "6b93ac", "c0def1")
reikired = ("000001", "080407", "251019", "492431", "925963", "e6adac")


def velvet(s, gojo, k=1, v=1, slips=0):
    s.grain = 0.51
    s.vign = 0.41
    s.edge = 0.41
    s.bloom = 0.29
    s.tone = 0.19
    with plane(s, 0):
        fill("000102" if gojo else "020001")
        x = 1352 if gojo else 1263
        y = 234 if gojo else 596
        glow(x, y, 638, "063456" if gojo else "590917", k * 0.19, 466)
    with plane(s, 1):
        hue = "1a83e9" if gojo else "ed0737"
        x = 1271 + 62 * sin(s.F * 0.21)
        y = (178 if gojo else 602) + 14 * cos(s.F * 0.51)
        glow(x, y, 178, hue, 0.36 * k)
        iceflare(s, x, y, 241, (0.69 if gojo else 0.44) * k, hue, 615, -1, 0.28)
        dust(s, 126, 57, 0.79, 0.88, 0.38 * v, "def0ff" if gojo else "fc9cab", 1.84, 12)


def silkey(s, q, gojo, lit, **params):
    hue = "3896ff" if gojo else "fb678c"
    d = 1 if not gojo else -1
    key = gradekey("sil", reikiblue if gojo else reikired, lit)
    args = dict(
        gaze=-0.43 if gojo else 0.54,
        op=0.91,
        smile=0.26,
        fury=0.9,
        say=0.07,
        pitch=0.12,
        power=0.83 if gojo else 0.56,
        mark=0 if gojo else 0.72,
    )
    args.update(params)
    kwargs = dict(
        key=key,
        side=d,
        shade=0.057,
        rim="b8ebff" if gojo else "ffe1df",
        edge=4.76,
        shine=0.87 * lit,
        eyes=False,
        blue=0.0,
        highkey=True,
    )
    with cel(1.0, 0):
        player(s, q, **kwargs, **args)
        if lit < 0.23:
            fill("000000", 0.86 * sm(0.21, 0, lit))
    p.fringe = args.get("fringe", 0)
    if q.s * q.headscale > 2.4:
        p.macroeye = True
    iris(s, q, args["gaze"], args["op"], args["fury"], args["pitch"], args["power"], 31, 0.81, False)
    p.fringe = 0
    p.macroeye = False


# 镜头 068 · 无量空处·交指。60 fps 第 3004 至 3049 帧。
def infinity(s):
    t = s.F
    u = sm(1504, 1515.1)
    v = sm(1513, 1518.5)
    # Center-to-center distance is determined by the turning head, not two independent lights.
    s.lens(6 + 4 * sin(0.23 * t), 16 - 9 * u, 1.038 - 0.036 * v, -3.81 + 2.7 * u, 0.42)
    s.blur(0, 7 * s.arrive, -0.026 * pulse(1507, 3), -0.39 * pulse(1514.9, 1.4))
    lit = sm(1505, 1515.1)
    velvet(s, True, lit)
    s.fade = 1 - sm(1503.2, 1505.46)
    x, y, z, r, h = track(
        1502,
        (487, 369, 3.93, -34, -0.36),
        1506,
        (556, 337, 3.41, -29, -0.32),
        1510,
        (672, 244, 2.46, -21, -0.37),
        1514,
        (808, 197, 2.21, -16, -0.56),
        1518,
        (825, 187, 2.09, -15, -0.59),
        1524.5,
        (837, 189, 2.11, -14, -0.58),
    )
    tipx, tipy, roll, mag, gap = track(
        1502,
        (1287, 1793, 92, 0.96, 0.9),
        1512,
        (743, 1270, 78, 1.1, 1.3),
        1514,
        (591, 756, 60, 1.03, 0.97),
        1515,
        (559, 655, 54, 1.02, 0.89),
        1516,
        (557, 655, 54, 1.021, 0.87),
        1517,
        (549, 654, 47, 1.023, 0.67),
        1518,
        (552, 677, 41, 0.997, 0.13),
        1519,
        (558, 684, 39, 0.991, -0.062),
        1524.5,
        (562, 691, 38, 0.996, -0.081),
    )
    m = z / 0.633
    body0 = (x + 21, y + 295 + 0.48 * (z - 2) * 100)
    q = gojo_pose(
        (*body0, m, -0.33, x + 105, y + 1016, 8),
        (x, y, r, h, 1.0),
        (
            232 - 76 * (1 - v),
            474 + 380 * (1 - sm(1511, 1515, t)),
            tipx,
            tipy,
            mag,
            roll,
            "none",
            3,
            1,
            gap,
        ),
        (1371, 904, 1535, 1277, 1.0, 178, "drop", 0),
        wind=-56,
        twist=8,
        seat=-0.31,
    )
    with plane(s, 2):
        silkey(
            s,
            q,
            True,
            lit,
            body=False,
            gaze=-0.36,
            op=1.08,
            smile=0.59,
            say=0.12,
            pitch=0.19,
            power=0.94 + 0.18 * (1 - u),
            extra=crossarm if t > 1509 else None,
        )
        if t > 1512.5:
            k = sm(1513.1, 1514.33, t) * (0.88 + 0.05 * cos(1.4 * t) + 0.16 * pulse(1518.4, 1.6))
            with tr(tipx, tipy, 0.866 * m * mag, roll - 37):
                glow(71, -41, 107, "78ccff", 0.22 * k)
                sealrims(s, t, k)
                focuspt(s, 72, -45, 96, "61adff", 0.21 * k, 0.74, 47)
                if t < 1518:
                    focuspt(s, 41, -43, 12, "4cbeff", 0.53 * k, 0.4, 59)
    with plane(s, 3):
        if lit > 0.03:
            iceflare(s, 1301 - u * 64, 242 - 31 * u, 199, 0.62 * lit, "119cfa", 519, -1, 0.1)
            glow(1244, 21, 363, "2084bf", lit * 0.28)
            dust(s, 64, 375, 1.07, 0.81, 0.4 * lit, "7292fa", 1.6)
            fill(grad(73, 536, 653, 453, ("000003", 0.76), ("000003", 0.33), ("000003", 0)))


def charmbody(t, gojo=False):
    x, y, z, ang, h = track(
        1524,
        (21, 447, 3.43, 17, 0.31),
        1527,
        (149, 348, 2.98, 14, 0.63),
        1531,
        (249, 273, 2.64, 5, 0.85),
        1535,
        (228, 243, 2.64, -2, 0.889),
        1539,
        (228, 251, 2.75, -4, 0.909),
        1546,
        (229, 256, 2.74, -5, 0.912),
        f=t,
    )
    tipx, tipy, r, a, g = track(
        1524,
        (1391, 1191, 2.16, 65, 13),
        1531,
        (1279, 912, 2.01, 56, 12),
        1533,
        (1144, 579, 2.26, 53, 8),
        1535,
        (992, 224, 2.34, 21, 3),
        1536,
        (909, 169, 2.36, 12, 0.84),
        1538,
        (818, 157, 2.38, -2, 0),
        1540,
        (796, 148, 2.53, -11, 0),
        1546,
        (798, 147, 2.54, -12, 0),
        f=t,
    )
    C = sukuna_pose(
        (x - 63, y + 277, z / 0.769, 0.62, x - 82, y + 962, 5),
        (x, y, ang, h, 1.0),
        wind=-68,
        twist=6,
        seat=0.72,
    )
    C = incantpose(C, (tipx, tipy), r, a, g)
    # separate trajectories for the far elbow and the near hand
    w0, w1 = (C.hand(j, 0, 0) for j in (0, 1))
    C = shiftarm(C, 1, e=(441 + sm(1530, 1539, t) * 132, 342 + 503 * sm(1538, 1530, t)), lvl=0)
    C = shiftarm(C, 0, e=off(w0, -134, 420), lvl=3)
    return C, (tipx, tipy, r, a, g)


# 镜头 069 · 伏魔御厨子·合掌。60 fps 第 3050 至 3091 帧。
def malevolent(s):
    t = s.F
    u = sm(1525, 1535)
    v = sm(1531, 1537)
    lit = sm(1525.34, 1535.4)
    s.lens(12 * sm(1529, 1525), 13 * sm(1531, 1528), 1.02, -1.67 + 0.89 * lit, 0.41)
    s.blur(7 * pulse(1527.5, 2.3), -18 * pulse(1533.71, 1.56), -0.032 * s.arrive)
    velvet(s, False, lit)
    s.fade = 0.16 * sm(1528, 1525)
    q, B = charmbody(t)
    with plane(s, 2):
        if t > 1531.0:
            with dyes(
                gradekey("nightred", ("010004", "11090e", "3b2230", "663c44", "9c5b6a", "e5ada1"), lit),
                "f8c7c0",
                1,
                3.14,
                0.134,
                1,
                0,
                shine=0.62,
            ):
                sealpre(s, B)
        silkey(
            s,
            q,
            False,
            lit,
            omit=(0, 1),
            body=False,
            gaze=0.36,
            op=0.74,
            smile=0.57 - 0.16 * v,
            say=0.23 - 0.12 * u,
            pitch=-0.28,
            power=0.76,
            mark=0.68,
            fringe=0.0,
        )
        if t > 1531.1:
            sealed(s, B, lit)
            x, y, r, a, g = B
            glow(x + 51, y + 179, 266, "f5395e", 0.13 * v)
            focuspt(s, x - 61, y + 71, 91, "ed1737", 0.22 * v, 0.48, 158 * v)
    with plane(s, 3):
        if t > 1527:
            glow(1269, 677, 347, "e33452", 0.23 * lit)
            iceflare(s, 1270, 626, 142, 0.37 * lit, "de0a44", 344, -1, 0.19)
            dust(s, 41, 91, 1.12, 1.19, 0.48 * lit, "ff87a7", 1.36)
            fill(grad(-41, 319, 366, 252, ("020000", 0.83), ("010000", 0.36), ("010000", 0)))


# Back of the joined hands, as seen from the vessel's right.
def sealpre(s, B):
    x, y, r, a, g = B
    t = s.F
    f = sm(1531.8, 1538)
    # Elbow behind the face, sleeve foreshortening toward the far hand.
    e = track(
        1530,
        (337, 1623),
        1532,
        (316, 1206),
        1533,
        (287, 919),
        1534,
        (328, 664),
        1535,
        (302, 515),
        1536,
        (274, 447),
        1537,
        (266, 298),
        1538,
        (233, 161),
        1539,
        (234, 119),
        1546,
        (235, 114),
    )
    w = applyxy((-58 - g * 0.93, 97), x, y, r, a)
    with axis(e, w, 188, r * 1.14, r * 0.98):
        draw(
            "M-37 -4Q-49 91 -39 131L-37 153 -36 175 -24 194 21 196 28 171 31 157 40 142 42 127 44 122 41 83 43 48 38 -27Z",
            grad(-38, 115, 41, 115, D36, D64, D90, D140, D180),
            K,
            1.8,
        )
        draw(
            "M-27 55L-21 104 -14 118 -11 108 -1 128 15 142 9 108 16 119 13 93 11 67 14 76 22 114 22 94 31 113 36 136 39 131 41 122 39 91 39 26 22 38 8 63Z",
            D64,
            o=0.67,
        )
        sl(
            "M-27 11Q-24 90 -12 123 M28 13L27 60 32 73 M33 25L34 48 M39 63L34 108 M-21 67L-22 91 M-28 100L-30 124",
            D36,
            1.1,
        )
        teeth((-28, 91), (-21, 137), 24, -69, 15, 1.03, D36, 0.91, 14)
        # Tattoo follows both sides of the forearm, including the receding wrist.
        draw(
            "M-40 112Q-4 127 44 114L42 128Q4 142 -39 126Z M-37 140Q2 154 40 140L37 153Q3 169 -37 152Z",
            K,
        )
        cuts(
            (-31, 112, -11, 119, 1.03, 1),
            (-25, 144, -5, 148, 1.14, 1),
            (14, 146, 33, 141, 1.24, 1),
            c=D64,
        )
        teeth((18, 113), (32, 111), 23, -113, 16, 1.16, D36, 0.67, 2011)
        slash((-28, 49), (-17, 108), 7.0, 1.49, D220)
        cuts((32, 61, 24, 112, 2.13, -5), (18, 100, 12, 124, 1.16, 2), (-11, 135, -17, 161, 1.39, -1))
        lightpen("M39 48L39 72 M39 90L39 113 M36 148L39 154 35 161", 1.4)
        slash((28, 100), (31, 135), -1.6, 0.9, D200)
        teeth((32, 107), (38, 127), 11, 118, 9, 0.83, DARK)


def sealstraight(x, y, d, k, roll, near, shade=1.0):
    with tr(x, y, d * k, roll, k):
        q = draw(
            "M-12 87L-10 63 -11 56 -8.8 38 -9 17 -8 8Q-7 -1 1 0Q9 1 9.3 9L9.1 22 11 34 10 46 12 62 9 87 7 103 -7 96Z",
            grad(-11, 36, 12, 35, D90, D140, D200 if near else D140, D220 if near else D180),
            DARK,
            1.37,
        )
        with clip(q):
            draw(
                "M-12 10L-2 27 2 27 -4 31 -5 53 3 62 -3 61 1 66 -5 68 3 82 6 83 4 101 -14 109Z",
                D90,
                o=0.83,
            )
            draw("M9 4L4 24 9 17 5 36 10 29 6 54 8 78 5 74 8 92 13 96 14 20Z", PAPER, o=0.57)
            if near:
                draw(
                    "M-5 7Q0 4 6 7L6 20Q0 23 -5 21Z", grad(-1, 6, -1, 21, PAPER, D220, D180), D36, 1.06
                )
                slash((-3, 9), (4, 7), -0.7, 0.93, WH)
                sl("M-4 23L1 24 5 23 M-6 7L-5 13 M-8 26L-3 29 4 29 M-5 32L0 31", D36, 0.72)
            else:
                slash((-7, 14), (-2, 5), -2.0, 1.02, D180)
                slash((-9, 26), (11, 25), 1.31, 1.1, K)
            sl(
                "M-10 31L-7 38 M-8 48L-7 54 -5 57 2 56 9 52 M-5 60L0 59 4 58 M7 43L7 54 M-5 64L-3 71 -2 84 M5 66L4 76",
                D36,
                0.92,
            )
            slash((-6, 40), (-4, 49), 0.38, 0.81, D110)
            slash((7, 57), (4, 64), -0.43, 0.61, DARK)
            teeth((-8, 55), (1, 56), 7, -45, 7, 0.51, D64, 0.91)
            teeth((-7, 29), (-4, 28), 6, 77, 4, 0.57, D64, 0.89)
            slash((3, 48), (7, 37), 0.81, 1.43, D220)
        lightpen("M-4 2L0 1 4 3 8 7 M9 10L9 20 M10 36L10 50 M11 71L9 83", 1.57)
        slash((-7, 12), (-7, 23), -0.77, 0.96, D36)


def sealedhands(s, B):
    x, y, r, a, g = B
    t = s.F
    fold = sm(1531.4, 1537.2)
    with tr(x, y, r, a):
        p0 = sm(1533.4, 1538)
        dg = sm(1538, 1542)
        # Far arm has turned inward; only the outside of the last two phalanges
        # protrude behind the locking fingers. Fingertips squeeze in sequence.
        with tr(-g * 0.93, 0):
            draw(
                "M-70 111L-69 80Q-60 73 -50 70L-52 58 -36 45 -30 29 -21 30 -17 37 -20 53 -34 68 -25 83 -25 72 -12 67 -4 64 16 72 21 87 17 108 3 119 -27 115 -37 125 -61 128 -72 117Z",
                grad(-23, 53, -58, 119, D220, D180, D140, D64),
                K,
                1.73,
            )
            draw(
                "M-59 90L-44 75 -53 88 -51 107 -39 101 -47 109 -42 114 -33 107 -38 116 -50 122 -60 121 -57 103Z",
                D64,
            )
            draw(
                "M-53 86Q-66 71 -49 60L-26 51 -9 46 -5 56 -36 76Z",
                grad(-34, 48, -22, 73, PAPER, D180, D90),
                K,
                1.71,
            )
            sl(
                "M-66 83L-62 90 -49 91 M-56 84L-51 81 M-46 60L-33 56 -29 57 M-42 69L-36 62 -34 65",
                K,
                0.91,
            )
            teeth((-53, 69), (-50, 82), 16, -28, 8, 0.81, D36)
            sealstraight(-11 + g * 0.21, 8, -1, 0.94, -0.77 - 1.9 * fold, False)
            sealstraight(-24 + 7.6 * p0, 14 + 2 * p0, -1, 0.94, 3.41, False)
        # Near hand: four visible knuckles, long tendons disappearing under the cuff.
        with tr(g * 0.57, 1.2 * (1 - p0)):
            # Palmar convergence at the heel.
            draw(
                "M-9 129L-17 123 -34 116 -46 95 -41 80 -32 70 -27 73 -12 68 -13 77 6 62 22 74 35 92 39 103 35 118 38 136 50 164 50 176 0 183Z",
                grad(-40, 110, 37, 112, D110, D140, D180, D200, D140),
                DARK,
                1.61,
            )
            sealstraight(1, 3 + 0.51 * cos(t * 0.3), 1, 1.04, 1.1 + 1.0 * dg - 0.19 * g, True)
            sealstraight(19.3, 8.3, 1, 0.99, 1.16 - 1.12 * dg - 0.34 * g, True)
            draw(
                "M-22 101L-14 84 -5 75 -5 67 6 83 10 70 16 78 24 66 28 72 31 85 38 100 41 138 47 160 0 180 -10 157 -24 143 -42 121 -53 103 -55 93 -46 79 -31 78Z",
                grad(-39, 93, 27, 109, D110, D140, D200, D180, D220),
            )
            draw(
                "M-51 96L-42 104 -34 118 -34 110 -22 124 -21 110 -11 119 3 145 26 156 29 168 2 178 -14 149 -34 126 -38 111 M8 78L15 89 27 131 21 120 15 104 11 97Z",
                D110,
                o=0.76,
            )
            sl(
                "M-12 161L-19 142 -38 125 -55 101 M17 74L21 86 28 111 32 125 M28 71Q43 90 39 111L41 140 48 158 M25 94L28 126 M8 69L15 88 18 111 M7 85L11 104 M27 83L30 92 M30 110L35 122",
                K,
                1.36,
            )
            draw(
                "M4 140L-12 109 -17 97 -23 91 -35 86 -34 76 -32 65 -23 58Q-14 54 -8 63L-4 82 2 99 8 122 15 139",
                grad(-31, 64, 2, 96, D180, D220, D180, D140),
                DARK,
                1.52,
            )
            draw(
                "M-35 85L-34 71 -29 65 -28 72 -31 76 -29 83 -22 82 -18 89 -15 85 -15 96 -7 102 -8 111 1 121 -3 119 0 132 -12 110 -23 91Z",
                D110,
            )
            quill(
                (-33, 70, -19, 59, 1.37, -4),
                (-21, 83, -12, 90, 1.1, -3),
                (-26, 72, -18, 65, 1.1, -1),
                (-5, 94, 8, 126, 1.31, 1),
                (3, 96, 8, 115, 0.72, -1),
            )
            teeth((-27, 84), (-19, 85), 13, 66, 7, 0.66, DARK)
            # Little finger folds in front; thumb presses over far index below.
            with pivot(-24, 109, 1.0, -6 * (1 - fold)):
                draw(
                    "M-19 133L-33 126 -42 112 -54 96Q-60 86 -52 81L-46 78Q-39 77 -35 84L-30 99 -20 110 -12 126",
                    grad(-52, 85, -14, 119, D220, D180, D110, D180),
                    K,
                    1.41,
                )
                draw(
                    "M-52 86L-44 82  -40 86 -36 95 -45 100 -51 93Z",
                    grad(-52, 89, -36, 95, D200, D220, D180),
                    DARK,
                    0.98,
                )
                sl(
                    "M-44 103L-41 101 -35 102 M-42 106L-36 104 M-32 113L-28 114 -26 119 M-35 123L-32 126",
                    DARK,
                    0.92,
                )
                slash((-45, 84), (-41, 85), -0.42, 1.16, PAPER)
                teeth((-41, 108), (-31, 119), 10, -44, 9, 0.67, D36)
                lightpen("M-57 92L-55 85 -49 80 -44 79 M-39 82L-33 91", 1.33)
            draw("M-13 144L3 155 -9 146 17 157 17 154 36 151 34 160 15 174 0 176Z", D140, o=0.61)
            quill(
                (-21, 123, -5, 141, 1.37, 0.71),
                (-7, 123, -2, 133, 0.83, -0.52),
                (-4, 113, 4, 136, 0.8, -1),
                (17, 105, 22, 130, 1.12, -1),
                (35, 118, 39, 147, 1.21, 0.4),
                (10, 147, 37, 146, 0.91, -3),
            )
            teeth((-22, 135), (-4, 155), 15, 43, 9, 0.63, D36)
            lightpen(
                "M-31 68L-26 62 -20 60 -16 60 M3 75L8 89 M23 73L30 90 M32 85L38 101 39 128 M41 139L47 158",
                1.46,
            )
            # The forearm widens below two inked bands.
            with tr(22, 164, 1.0, -8):
                draw(
                    "M-25 1Q0 -9 27 -5L39 51Q48 94 63 128L63 163 -47 164 -39 105 -29 53Z",
                    grad(-35, 18, 39, 13, D90, D140, D200, D180, D110),
                    K,
                    1.81,
                )
                draw(
                    "M-26 8Q-2 -1 29 0L31 10Q-4 9 -26 19Z M-26 28Q8 19 33 22L35 32Q5 28 -28 39Z",
                    K,
                    K,
                    1.3,
                )
                draw(
                    "M-26 43L-16 50 -11 89 4 127 -1 130 9 158 -41 166 -34 112Z M26 43L41 74 29 116 33 99 29 118 23 87Z",
                    D90,
                )
                sl("M-18 3Q1 -3 22 -4 M-13 43L-4 55 13 93 M12 51L21 72 26 120 M-1 4L19 3", D64, 1.16)
                cuts(
                    (-29, 51, -2, 111, 1.48, -4),
                    (-23, 63, -7, 113, 1.72, 3),
                    (31, 42, 22, 131, 1.69, -7),
                    (16, 39, 22, 67, 1.63, 2),
                )
                lightpen("M21 -8L29 -5 33 27 41 52 M-25 28L-26 19", 2.37)
                teeth((11, 44), (26, 36), 33, 64, 13, 0.96, D36)


def sealed(s, B, lit):
    x, y, r, a, g = B
    key = ("010003", "0c070e", "431b25", "794250", "ad6e70", "d89695")
    with dyes(gradekey("nightred", key, lit), "fff4ed", 1, 5.4, 0.04, 1, 0, shine=0.99):
        sealedhands(s, B)
    with tr(x, y, r, a):
        focuspt(s, -48, 80, 69, "fe264a", 0.65 * lit, 0.33, 73)
        glow(33, 71, 41, "e9365d", 0.24 * lit, 112)
        for j in range(2):
            focuspt(s, 1 + 19 * j, 7 + 5 * j, 12, "ffacb7", 0.63 * lit, 0.79, 21)
        glow(15, 0, 47, "ff4467", 0.21 * lit, 38)
        glow(39, 131, 47, "ff5865", 0.21 * lit, 81)
        glow(-36, 105, 57, "ad3a32", 0.19 * lit, 83)
        glow(28, 38, 27, "ff9b9c", 0.11 * lit, 107)
        focuspt(s, 39, 102, 26, "f8597e", 0.37 * lit, 1.9, 30)


def crossink(t):
    # Camera sees the foreshortened palm with thumb extended. The two seal
    # digits pass on opposite sides of the line, even at the foreshortened angle.
    from memoryink import quills

    press = sm(1515.9, 1518.37, t)
    loose = 1.0 - press

    def rim(points, k=1.0):
        sl(points, "0342a2", 4.81, k * 0.54)
        sl(points, "2c8eda", 3.43, k * 0.81)
        sl(points, "94e6ff", 2.16, k * 0.98)
        sl(points, WH, 0.94, k * 0.94)

    with tr(23, -13, 1, -1.7 + 3.3 * loose):
        # thumb extends away from the two fingers in the seal
        with tr(42, 4, 1, 4 - 13.1 * loose):
            draw(
                "M-13 6Q10 -19 20 -17L35 -24 48 -31 66 -36Q75 -39 80 -32L82 -26Q81 -17 69 -13L58 -10 41 2 27 12 14 17 -6 19 -17 15Z",
                grad(38, -27, 47, 3, PAPER, D220, D180, D110),
                DARK,
                1.6,
            )
            draw(
                "M-8 5L15 0 24 -9 31 -8 49 -25 50 -17 69 -24 74 -15 48 -5 37 5 25 12 14 16 -8 18Z", D110
            )
            draw(
                "M53 -28L65 -35Q77 -39 79 -29L77 -23 62 -20 56 -21Z",
                grad(57, -24, 69, -33, D140, D200, D220),
                DARK,
                1.26,
            )
            quills(
                "M26 -18L27 -11 33 -3 M32 -15L32 -9 M50 -31L51 -23 M53 -17L57 -10 M61 -32L69 -34 75 -33 M10 11L19 10 42 -4",
                1.18,
                DARK,
            )
            quills("M59 -30L67 -33Q75 -35 76 -28 M37 -21L47 -26", 1.11, PAPER)
            teeth((12, 14), (42, -4), 10, -106, 14, 0.73, D36)
            rim("M71 -36Q79 -37 81 -29Q83 -20 74 -16L68 -14")
        # The heel of the palm follows the wrist throughout the lift
        f0 = draw(
            "M-51 -7L-33 -23 -17 -38 -6 -48 15 -59 33 -57 57 -42 63 -31 56 -12 57 -9 55 -7 59 -3 48 15 35 19 25 20 18 23 8 18 7 20 -11 20 -24 26 -49 30Z",
            grad(-26, -41, 27, 24, D140, D200, D180, D140, D110),
            DARK,
            1.8,
        )
        with clip(f0):
            draw(
                "M-47 -29L-15 -22 -3 -25 2 -7 19 -18 37 -36 18 -9 9 9 25 5 19 15 35 7 49 -11 42 7 24 25 -28 42 -13 19 -33 22 -15 11 -5 10 -14 8 -7 -9 -16 -5 -23 -15Z",
                D90,
            )
            draw(
                "M-37 9L-18 2 -21 6 -5 2 -14 9 -21 12 M31 -49L58 -38 52 -17 32 -11 40 -22 24 -17 12 -21Z",
                D64,
            )
            teeth((-27, 17), (-6, 16), 16, -66, 19, 0.91, D36)
            quills(
                "M-28 -8L-17 5 -15 -3 M-24 5L-11 -8 M-6 13L7 5 14 9 M37 -4L46 -8 60 -24 M12 19L25 15 50 1",
                1.44,
            )
            pelt(-22, 13, 1.33, -48)
        # Carry the extensor shadow into the palm, without a cut-across at the wrist.
        draw(
            "M-51 -8Q-44 -11 -33 -20L-23 -17 -32 -14 -30 -12 -14 -8 -18 9 -28 7 -35 12 -24 19 -36 16 -43 23 -51 27 -57 20 -65 14 -81 10 -88 -2 -72 2 -80 -7 -65 -3 -79 -16 -62 -12 -64 -16Z",
            grad(-39, -14, -53, 27, D180, D140, D110, D90, D64),
        )
        draw(
            "M-85 -18L-58 -11 -43 -13 -55 -7 -36 -2 -48 -2 -21 4 -42 1 -37 7 -57 3 -41 14 -55 9 -35 24 -58 14 -79 3 -72 2 -85 -6 -72 -3Z",
            D64,
            o=0.51,
        )
        cuts(
            (-52, -5, -45, 13, 1.16, 4),
            (-33, -11, -27, 4, 1.34, 5),
            (-26, -21, -37, -12, 1.27),
            (-36, 6, -45, 14, 1.12, -3),
            (-32, 3, -36, 9, 1.19, -1),
            (-78, -13, -43, -1, 0.93, -2),
            (-86, 2, -56, 9, 1.13, -3),
        )
        teeth((-69, 8), (-48, 16), 12, 19, 12, 0.72, D36, 0.68)
        # Middle finger crosses the index and continues up and right into the light
        with tr(32, -43, 0.99, -8 + 12.2 * loose):
            draw(
                "M-15 -10L4 -24 24 -43 38 -49 47 -54 63 -56Q73 -57 81 -65L87 -67Q91 -65 90 -58L85 -48Q82 -44 65 -38L54 -32 48 -29 42 -22 12 14 -3 10 -19 3Z",
                grad(36, -51, 57, -24, PAPER, D220, D180, D110, D90),
                DARK,
                1.64,
            )
            draw(
                "M8 -15L30 -35 33 -29 49 -48 48 -40 68 -49 83 -61 78 -51 84 -52 79 -46 63 -39 45 -26 27 -3 16 9 4 6 18 -11Z",
                D110,
            )
            quills(
                "M11 -3L24 -21 M25 -39L39 -33 45 -34 M28 -36L31 -31 M51 -50L55 -43 M71 -52L75 -57 84 -62 M6 -25L16 -31",
                1.1,
                D36,
            )
            teeth((6, -4), (28, -26), 13, -108, 14, 1.0)
            rim("M87 -66Q92 -65 89 -56L85 -49 81 -46 70 -41", 0.9)
        # Companion digit crosses in front. Side-lit nail and knuckle.
        with tr(43, -34, 1, 4 + 10.4 * loose, 1.0):
            draw(
                "M-16 -6L-9 -20 6 -37 15 -56 21 -65Q31 -69 38 -64L40 -60 36 -40 33 -34 27 -14 21 7 10 21 -4 27 -12 20Z",
                grad(7, -39, 39, -21, D180, D220, D180, D140),
                DARK,
                1.48,
            )
            draw(
                "M-10 18L-8 -11 7 -21 9 -33 14 -31 21 -55 19 -33 26 -36 16 -11 14 -1 14 -11 0 4 11 4 -5 21Z",
                D110,
            )
            draw(
                "M21 -51L24 -61Q33 -67 37 -61L34 -46 28 -43 23 -45Z",
                grad(24, -61, 33, -51, D220, PAPER, D180),
                DARK,
                1.26,
            )
            quills("M23 -57L27 -61 35 -61 M11 -35L17 -37 M16 -17L23 -25", 1.48, D220)
            quills(
                "M6 -35Q11 -28 29 -31 M12 -27L19 -26 M27 -38L33 -36 M6 -15L17 -11 M-5 -7L6 -13 M-6 17L6 9 M25 -42L32 -42 M23 -58L25 -61 34 -62",
                1.23,
                DARK,
            )
            teeth((-6, 1), (8, -21), 10, 27, 10, 0.8, D36)
            rim("M37 -53L36 -41 31 -31 25 -10 22 3", 0.97)
        # ring and little finger curled back to the heel, with a shared knuckle plane
        draw(
            "M-33 -20L-18 -43 -8 -52 4 -53 12 -60Q20 -64 27 -56L49 -47 56 -39 56 -34 46 -24 34 -15 23 -10 -1 -11 -18 -12Z",
            grad(11, -55, 11, -18, PAPER, D220, D180, D110),
            DARK,
            1.7,
        )
        draw(
            "M-27 -26L-18 -36 -17 -31 -2 -27 2 -32 11 -38 3 -47 15 -42 29 -35 48 -28 34 -15 -1 -9 -5 -19 -21 -19Z",
            D110,
        )
        quills(
            "M-31 -23L-16 -36 M-10 -44L-1 -21 M-14 -27L-5 -18 12 -17 M11 -48L23 -36 28 -35 M16 -61L25 -58 31 -54 M37 -49L43 -48 50 -42 40 -41",
            1.44,
        )
        for j in (0, 1):
            with tr(12 + 24 * j, -28 - 9 * j, 0.91 + 0.09 * j, 19 - j * 3):
                draw(
                    "M-14 3L-11 -7 -3 -14 5 -14 13 -10 15 1 11 22 7 29 7 45Q6 54 -2 54L-10 50 -11 44 -10 28 -13 23Z",
                    grad(-8, 5, 17, 23, D180, D220, D180, D110, D64),
                    K,
                    1.64,
                )
                draw("M-10 42L-4 30 -2 19 2 22 7 20 5 -2 11 -6 14 0 10 22 6 26 6 44 2 49 -7 51Z", D110)
                draw("M-8 44Q-4 39 5 43L5 49 0 53 -7 51Z", D180, K, 1.2)
                quills(
                    "M-11 -4Q2 -8 12 -3 M-9 22L-2 25 3 24 M1 27L6 24 M-8 42L-5 36 M-1 35L4 29 M-6 44L0 43",
                    1.05,
                )
                teeth((10, 2), (9, 18), 9, 206, 9, 0.89, D36)
                quills("M-6 43L-3 42 1 43 M-7 1L-5 13 M-8 -8L-3 -12 4 -12", 1.17, D220)
        rim("M8 -58L15 -61Q20 -63 30 -54", 0.88)
        quills(
            "M-28 -16L-14 -20 M-21 3L-13 -1 M-5 -28L-2 -17 7 -15 M20 -41L26 -34 M29 -53L36 -51", 1.46
        )


def crossarm(q):
    t = p.F
    with q.canvas():
        v = q.arms[0]
        with tr(*v.w, v.scale, angle(v.e, v.w) + 90):
            cuts((-18, 9, -13, 34, 1.27, 2), (12, 12, 15, 36, 1.5, -1), (-15, 3, 9, 6, 1.13, 4))
        with tr(*v.w, 0.866 * v.scale, v.ang() - 37):
            crossink(t)


def sealrims(s, t, k):
    loose = 1.0 - sm(1515.9, 1518.37, t)

    def lineblue(q, l=1.0):
        sl(q, "0d58ff", 3.46, 0.38 * l * k)
        sl(q, "38cfff", 1.83, 0.87 * l * k)
        sl(q, "f3ffff", 0.99, 0.9 * l * k)

    with tr(23, -13, 1.0, -1.7 + 3.3 * loose):
        with tr(42, 4, 1, 4 - 13.1 * loose):
            lineblue("M72 -36Q79 -37 81 -29Q83 -20 74 -16L69 -14")
            focuspt(s, 80, -23, 17, "22b2ff", 0.83 * k, 0.95, 13)
            quill((75, -35, 60, -35, 1.1, -1.4), (72, -15, 61, -11, 0.91, -0.7), c="a1edff")
        with tr(32, -43, 0.99, -8 + 12.2 * loose):
            lineblue("M87 -66Q92 -65 89 -56L85 -49 81 -46 71 -41", 0.91)
            quill((72, -41, 58, -35, 0.92, -0.1), (88, -66, 76, -60, 0.69, -0.4), c="b3ffff")
            focuspt(s, 87, -53, 15, "22b2ff", 0.88 * k, 0.96, 6)
        with tr(43, -34, 1.0, 4 + 10.4 * loose):
            lineblue("M37 -53L36 -41 31 -31 25 -10 23 -2", 0.82)
            quill((37, -51, 37, -63, 1.19, 1.0), (23, -4, 13, 15, 1.09, -1.9), c="a5edff")
            focuspt(s, 34, -37, 22, "22b2ff", 0.7 * k, 0.97, 7)
        lineblue("M10 -59L15 -61Q20 -63 29 -55", 0.73)
        lineblue("M11 21L16 23 25 20", 0.53)
