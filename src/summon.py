"""人物与动作 ｜ 魔虚罗的头冠、羽翼、腿部和躯干。"""

import oni
import paint as p
from arms import axis
from celluloid import dyes
from ensemble import barefoot, godlimb, spirit_chest
from halo8 import axle
from math import sin, sqrt
from noir import K, WH, scratch
from paint import cl, clip, draw, fill, grad, tr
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
    join,
    lightpen,
    quill,
    sl,
    slash,
    teeth,
)


def pinna(x, y, side, group, air=0, sweep=0, ashadow=0):
    # Both angles and chords change at the turn. Inner upright horn and outer wing.
    m = 1 + side * sweep * 0.17
    with tr(
        x, y, side * m, side * (air * (1.17 - group * 0.54) + 3 * ashadow), 1 + side * 0.091 * sweep
    ):
        if group == 0:
            P0 = "M2 0L-2 -18 22 -37 43 -75 46 -98 49 -89 57 -148 68 -77 66 -60 41 -26 28 -11 11 -4Z"
            N = "M5 -12L42 -47 54 -87 58 -124 62 -80 44 -39 30 -19 7 -6 M36 -42L43 -64 32 -47 M9 -12L7 -7 20 -15Z"
            S = "M5 -5L30 -17 49 -37 65 -68 67 -78 56 -34 36 -17 13 -4 M44 -78L46 -72 56 -121 49 -83 48 -66 43 -57 M55 -117L58 -95 61 -83 63 -94 60 -122 55 -149Z"
            slines = "M12 -14L28 -30 44 -61 47 -75 M31 -18L56 -73 57 -94 M51 -52L61 -80 58 -124 M41 -33L55 -53 63 -63 M51 -88L57 -136"
            hd = "M6 -21L23 -39 44 -80 51 -103 57 -147 61 -121"
            a1 = (8, -7)
            b1 = (24, -19)
            th = -74
        else:
            P0 = "M-2 -3L-5 -11 29 -25 50 -53 60 -60 101 -89 85 -70 71 -58 56 -13 35 -5 17 0 4 7Z"
            N = "M6 -6L46 -32 50 -43 54 -39 63 -57 80 -72 69 -59 51 -25 27 -8 10 -3 M31 -19L50 -47 57 -53 46 -37 35 -24Z"
            S = "M2 -10L27 -24 39 -38 30 -20 23 -19 35 -21 69 -60 49 -21 14 -3 56 -19 68 -54 56 -10 22 2 -3 7Z"
            slines = "M3 -4L30 -12 53 -24 62 -41 M15 -6L47 -26 60 -46 M7 -8L31 -25 43 -35 59 -53 M51 -15L70 -56 84 -69 M35 -11L53 -18 58 -28 M63 -52L69 -61 81 -70"
            hd = "M20 -20L30 -25 51 -52 62 -62 98 -87"
            a1 = (8, -5)
            b1 = (34, -12)
            th = -34
        bone0 = draw(P0, grad(0, -77, 26, -9, WH, D220, D180, D140, D90), K, 1.91)
        with clip(bone0):
            draw(N, D90)
            draw(S, D36)
            sl(slines, DARK, 1.1)
            with tr(1.21, -0.53):
                sl(slines, PAPER, 0.54)
            teeth(a1, b1, 13, th, 19, 0.79, K, 0.78, 606 + group)
            if not group:
                teeth((55, -52), (63, -73), 27, -104, 9, 0.56, DARK, 0.86, 411)
                slash((56, -134), (57, -98), 2.11, 1.16, WH)
            else:
                teeth((45, -21), (54, -28), 22, -68, 12, 0.73, D36, 0.77, 734)
            if ashadow:
                fill(DARK, ashadow)
        sl(hd, WH, 1.68)


def crown(yaw=0, mouth=0.26, sw=0, smash=0):
    z = cl(yaw, -1, 1)
    d = 1 if z >= 0 else -1
    draw(
        "M-26 -40L-33 -65 -25 -87 -13 -99 -10 -105 1 -109 21 -101 31 -86 39 -59 30 -35Z",
        grad(-36, -98, 32, -77, D64, D140, D220, D140, D36),
        K,
        1.91,
    )
    sl("M-24 -85 Q-7 -108 14 -102 L20 -95 M-22 -81 Q-4 -98 21 -86", PAPER, 1.17)
    for i in range(-3, 4):
        x = i * 6
        y = -91 + 3 * abs(i)
        slash((x, y), (x * 1.61, -59), 1.56 * i, 1.54, DARK)
        slash((x + 2, y), (x * 1.61 + 2, -59), 1.56 * i, 0.67, WH)
    # Nape, forehead, zygoma
    skull = draw(
        "M-36 -17L-31 -51 -17 -77 -4 -85 13 -82 27 -67 34 -45 43 -12 39 -4 36 16 29 39 19 53 4 59 -9 58 -23 47 -35 24 -38 5Z",
        grad(-39, -39, 46, -16, D36, D140, D220, D180, D90, D36),
        K,
        1.66,
    )
    with clip(skull):
        for s in (-1, 1):
            with tr(z * 10, -1, s, 0, 1):
                draw(
                    "M4 -69L10 -47 15 -54 21 -26 18 -45 30 -37 18 -73 37 -44 54 -29 52 59 12 67 18 54 12 41 25 18 16 22 9 30 7 19 13 5 34 -9 9 -4 21 -18 21 -27 6 -37Z",
                    D90,
                    o=0.74,
                )
                draw(
                    "M2 -21L10 -28 17 -51 13 -29 29 -43 25 -28 53 -26 51 -11 36 7 22 13 21 22 12 29 6 24 3 19 1 10 4 6 0 2Z",
                    D36,
                )
                draw("M4 0L22 -14 34 -21 11 -16 3 -7 2 6 13 13 27 3 19 5 22 1 11 5Z", K)
                draw(
                    "M6 9Q12 2 27 -2 L35 4 19 6 7 18 7 11 M3 -8L3 -25 6 -34 7 -45 11 -38 9 -22 M12 21L18 17 26 6 34 9 29 12 15 28Z",
                    D140,
                )
                draw("M16 30L27 19 31 12 33 41 21 58 6 59 13 51Z", D36)
                cuts(
                    (5, -77, 17, -39, 1.23, -4),
                    (11, -78, 24, -52, 1.09, -4),
                    (2, -44, 6, -16, 2.03, 2),
                    (13, -38, 6, -13, 1.67, 1.1),
                    (4, -32, 11, -53, 1.03, 2.1),
                    (1, -72, 1, -47, 0.91, 1.9),
                    (19, -34, 23, -49, 0.66, -1),
                    (30, 2, 23, 15, 1.61, 3),
                    (28, 18, 14, 34, 1.71, 1.71),
                    (32, 18, 25, 45, 1.81, 2.1),
                    (21, 38, 9, 49, 1.11, -2),
                )
                teeth((14, 28), (28, 21), 19, -59, 12, 0.79, K, 0.86, 622)
                teeth((11, -61), (22, -53), 21, -107, 8, 0.76, D36, 0.68, 611)
                lightpen("M8 -31L12 -49 11 -60 M19 -51L10 -74 M20 20L26 11 33 8")
        with tr(13 * z, 0, 1 - 0.19 * abs(z), 3 * z):
            with tr(0.1, 22, 0.294 - 0.041 * abs(z), 0, 0.41):
                oni.jaw(mouth, False, z)
            draw(
                "M-.3 -15L4 -6 3 5 6 13 5 24 8 26 4 29 2 21 1 12 -2 12 -4 30 -7 27 -4 14 -5 10 -3 4 -4 -6Z",
                D36,
                K,
                1.0,
            )
            sl("M-1 -9L2 1 1 8 -1 13 .3 23 M-8 21L-12 21 -15 25 M10 20L14 17 14 25", D200, 0.96)
            quill(
                (-3, 53, 8, 52, 0.67, -1),
                (-14, 46, -9, 52, 0.76, 0),
                (12, 43, 18, 30, 1.35, -1),
                c=DARK,
            )
            if smash > 0.2:
                teeth((-34, 13), (-14, 35), 41, -36, 26, 0.88, K, 0.8, 102)
                scratch(-22, -28, 16, -49, 13, 1, 1.84, -0.66, DARK, 0.81)
    for ss in (-d, d):
        for g in (1, 0):
            k = 1 + ss * z * 0.41
            with tr(10 * z, 0, k, 0, 1.0):
                pinna(5 * ss, 3 - 13 * (1 - g), ss, g, sw + 7 * (1 - k), z, 0.19 * max(0.0, -ss * z))


def spiritleg(q, i):
    # Ridged balloon trouser drawn in two perspectives. Bare shin and silver cuff.
    leg = q.legs[i]
    root = q.legroot(i)
    kn = leg.knee
    end = leg.foot
    d = 2 * i - 1
    with axis(kn, end, 221, 1.46 * leg.kneeR, 1.24 * leg.r, d):
        with tr(0, 222):
            barefoot(1.6 * sin(0.12 * p.F))
        draw(
            "M-12 -5L-27 19 -29 54 -17 96 -8 148 -16 129 -18 80 -13 59 -18 46 -19 16 5 14 18 29 22 68 12 88 31 51 28 37 20 1Z",
            D64,
            DARK,
            1.36,
        )
        for j in range(3):
            with tr(0, 151 + j * 6, 1, 6):
                draw(
                    "M-27 -6Q-8 -1 26 -8L27 2Q2 9 -27 4Z",
                    grad(-24, -4, 26, 6, D90, D220, D180, D90, D36),
                    K,
                    1.34,
                )
                sl("M-24 -4 Q0 2 21 -5", PAPER, 1.61)
    with axis(root, kn, 215, 1.0, leg.kneeR, d):
        P0 = "M-79 -11L-53 -18 -21 -27 24 -18 43 -17 59 -3 66 5 85 39 80 43 88 61 82 119 88 129 72 179 64 213 37 247 23 241 9 249 -17 225 -12 209 -29 191 -37 194 -34 183 -49 157 -58 139 -76 98 -79 88 -95 74 -89 59 -102 45Z"
        trouser = draw(P0, grad(-56, -3, 51, 203, D36, DARK, D36, K), K, 2.13)
        with clip(trouser):
            draw(
                "M-87 1L-63 68 -59 49 -34 131 -44 99 -26 114 -31 71 36 164 7 149 33 197 27 175 58 216 31 226 -83 136 -123 73 M30 6L83 29 68 126 61 107 43 174 37 140 46 96 31 121 41 58 1 111Z",
                DARK,
            )
            # Fold crests turn toward the light under the weight of the knee.
            draw(
                "M-81 4L-64 54 -33 72 -49 53 -18 72 -48 41 -5 55 -49 33 M-78 87L-49 119 -55 109 -21 141 -14 157 -24 148 -7 193 -27 171 -45 136 -58 129 M13 228L26 207 28 192 47 155 37 187 74 147 31 211 49 202 37 231 13 236 M32 -1L16 52 69 19 36 49 56 43 28 63 3 95 17 63 -9 73 11 53Z",
                grad(-73, 12, 59, 182, D90, D36, D64, D36, D90),
                o=0.9,
            )
            draw(
                "M-94 61L-55 89 -23 149 -58 124 -41 134 -77 107 M69 21L44 59 68 45 56 77 36 103 39 89 3 146 54 71 26 93Z",
                DARK,
                o=0.86,
            )
            cuts(
                (-74, 23, -26, 75, 1.97, 6),
                (-96, 57, -29, 122, 2.46, -13),
                (-72, 104, 2, 182, 1.49, 21),
                (-29, 141, -7, 211, 2.29, -6),
                (44, 24, 19, 46, 1.69, 7),
                (52, 144, 11, 215, 1.4, 6),
                (40, 217, 59, 190, 1.56, -5),
                c=D110,
                o=0.83,
            )
            teeth((54, 181), (78, 119), 59, -86, 21, 0.96, D140, 0.72, 701)
            teeth((-66, 117), (-39, 142), 26, -116, 16, 0.88, D140, 0.83, 507)
            teeth((36, 56), (61, 39), 41, 123, 19, 0.83, D90, 0.73, 817)
            teeth((-14, 193), (17, 223), 29, -127, 17, 0.94, D110, 0.78, 187)
            teeth((-89, 19), (-87, 46), 48, 44, 11, 0.91, D110, 0.81, 557)
            quill(
                (-74, 31, -22, 101, 2.1, 1),
                (-77, 17, -46, 56, 1.46, 4),
                (64, 168, 69, 51, 2.11, -11),
                (32, 14, 26, 66, 1.1, 6),
                (-23, 164, -29, 96, 1.23, -3),
                (32, 193, 63, 139, 1.11, -3),
                c=D90,
            )
        lightpen("M55 -1 L77 34 83 68 M81 132L73 156 M-76 98L-90 63 -89 51", 1.0)


def sashink(q, wind):
    with tr(*q.hip[:2], 1, q.hip[2]):
        draw("M-104 -3L-95 -31 -27 -39 37 -38 97 -26 106 13 58 23 -12 54 -48 31 -92 21Z", DARK, K, 1.9)
        for j in range(3):
            with tr(0, -28 + 12 * j, 1, 3 * sqrt(j + 1)):
                draw(
                    "M-96 -8Q-33 8 94 -13L102 3 Q21 19 -22 21L-91 7Z",
                    grad(-93, -3, 88, -9, D90, D180, D220, D140, D180),
                    K,
                    1.47,
                )
                cuts((-83, -1, -21, 11, 1.41, 3), (-39, 10, 76, 4, 1.73, 6))
            teeth((-41, 7), (-2, 10), 19, -156, 13, 0.68, D36, 0.9, 769)
            quill((-71, -3, -32, 3, 1.6, 3), (71, -9, 37, -2, 1.2, -1), c=PAPER)
        with tr(q.yaw * 51, 6, 0.87, 0.29 * wind):
            for v in (1, -1):
                w = wind * 0.53
                with tr(0, 0, 1, 7 * v):
                    draw(
                        join(
                            (-19, -7),
                            (-11, 18),
                            (-21, 61, -14, 89),
                            (-24 + w, 143),
                            (-13 + w, 134),
                            (-3 + w, 153),
                            (11 + w, 149),
                            (20 + w, 155),
                            (19, 74, 12, 39),
                            (14, 7),
                            (9, -8),
                        ),
                        grad(-11, 3, w + 19, 156, D90, D220, D180, D200, D110),
                        K,
                        1.6,
                    )
                    cuts(
                        (-7, 6, -13 + w, 143, 1.31, -9),
                        (5, 17, 9 + w, 121, 1.61, -6),
                        (-4, 81, -3 + w, 126, 0.8, -1),
                    )
            draw("M-28 -14L-17 -32 4 -31 19 -21 24 -5 8 16 -7 17 -19 9Z", D180, K, 2)
            teeth((-13, 8), (6, 13), 19, -47, 16, 0.78, DARK)


def avatar(
    s,
    q,
    key="steel",
    side=-1,
    edge=3.51,
    rim="fff7ea",
    angle0=None,
    shade=0.14,
    bark=0.24,
    lower=1,
    mask=0,
    breath=0,
    tiger=False,
    head=1,
    of=0.99,
    attack=0,
):
    v = q.view if q.view != None else q.yaw
    x, y, a, h = q.head
    with dyes(key, rim, side, edge, shade, of, shine=1):
        with q.canvas():
            if lower:
                for i in (1 - q.nearleg, q.nearleg):
                    spiritleg(q, i)
            if not tiger:
                with tr(x, y, h * 0.79, a - 8 * q.yaw):
                    draw(
                        "M-33 -33Q-39 -123 6 -130 C73 -141 24 47 164 119 Q121 139 67 90 L42 28 15 -10Z",
                        grad(-36, -83, 96, 69, D36, D180, D90, D36, DARK),
                        K,
                        2.4,
                    )
                    for j in range(8):
                        with tr(36 + j * j * 1.48, -72 + j * 20, 1, -14.0 - j * 3):
                            slash((-8, -12), (17, -27), -4, 2.31, D36)
            for i in range(2):
                if q.arms[i].z < 2:
                    godlimb(q, i, tiger)
            spirit_chest(q, tiger)
            if lower:
                sashink(q, q.wind)
            for i in range(2):
                if q.arms[i].z == 2:
                    godlimb(q, i, tiger)
            if head:
                with tr(x, y, h, a):
                    if tiger:
                        oni.face(q, True, bark)
                    else:
                        crown(v, bark, breath, attack)
            for i in range(2):
                if q.arms[i].z > 2:
                    godlimb(q, i, tiger)
    if not mask and not tiger and angle0 != None:
        ax, ay = angle0[:2]
        rr, ph, rati, spin, style = angle0[2:]
        axle(s, ax, ay, rr, ph, rati, spin, style, shine=0.73)
