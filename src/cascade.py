"""第 6 幕 ｜ 苍·压缩、引力牵引、冲击波离开幕墙。"""

import oni
import random
from afterglow import gojo_half
from blocking import gojo_pose, keyact, section
from boundary import cyanmot
from celluloid import dust, dyes, gradekey, windline
from choreo import pose, put
from counterlight import paleazure, plum
from ensemble import circ, tuft
from hell import nibburst
from kinetics import prismatic, strand
from lens import cel, plane
from math import cos, sin
from noir import K, WH, scratch
from paint import blade, clip, draw, fill, glow, grad, off, oval, pulse, rad, seg, sm, tr
from pencil import D110, D140, D180, D200, D220, D36, D64, D90, DARK, PAPER, cuts, sl, slash, teeth
from performers import focuspt
from reversal import inkspray
from studio import track
from summon import avatar
from weather import cloud, halo, iceflare, sky
from window import bluescreen, curtain

duskglass = ("050612", "111c31", "243042", "2b3641", "515c68", "a8b5c4")
pearl = ("000416", "141b29", "4b586a", "979ea5", "cfd7de", "fffaff")


def hammerit(t):
    # The elbow overtakes the wrist only after the wrist has cleared the shoulder.
    q = pose(
        2529,
        gojo_pose(
            (707, 252, 1.23, -0.39, 751, 511, -7),
            (631, 234, -11, 2, 0.91),
            (561, 166, 534, 271, 1.21, 189, "punch", 2),
            (861, 347, 876, 508, 1.0, 133, "drop", 1),
            (628, 603, 518, 695, 61, 1.0, -1, 1.21),
            (984, 589, 931, 718, -21, 1.13, 1, 1.28, 1),
            back=True,
            twist=18,
            rag=0.911,
            wind=-71,
            tail=False,
        ),
        2532,
        gojo_pose(
            (762, 178, 1.06, -0.34, 819, 325, 13),
            (766, 117, 17, 2, 0.87),
            (607, 111, 544, 204, 1.32, 192, "punch", 2),
            (916, 276, 984, 479, 1.0, 119, "fist", 1),
            (725, 429, 577, 493, 67, 1.0, -1, 1.24),
            (915, 477, 812, 568, -23, 1.13, 1, 1.31, 1),
            back=True,
            twist=27,
            rag=0.911,
            wind=-82,
            tail=False,
        ),
        2533.4,
        gojo_pose(
            (684, 243, 1.04, 0.21, 814, 325, -24),
            (725, 217, -11, 2, 0.84),
            (541, 243, 509, 401, 1.17, 172, "punch", 2),
            (888, 139, 958, 119, 1.0, 121, "fist", 1),
            (767, 444, 706, 603, 69, 0.94, -1, 1.06),
            (957, 428, 878, 556, 9, 1.21, 1, 1.39, 1),
            back=True,
            twist=-32,
            rag=0.911,
            wind=-61,
            tail=False,
        ),
        2535.6,
        gojo_pose(
            (699, 295, 0.964, 0.22, 816, 371, -27),
            (763, 228, -4, 2, 0.9),
            (533, 419, 541, 511, 1.02, 166, "punch", 2),
            (826, 132, 967, 91, 1.0, 101, "fist", 1),
            (796, 444, 729, 557, 51, 0.91, -1, 1.11),
            (1011, 437, 969, 564, 7, 1.13, 1, 1.36, 1),
            back=True,
            twist=-49,
            rag=0.911,
            wind=-51,
            tail=False,
        ),
        2541,
        gojo_pose(
            (699, 276, 0.954, 0.21, 808, 366, -21),
            (752, 199, -7, 2, 0.96),
            (522, 404, 538, 492, 1.0, 163, "punch", 2),
            (874, 111, 973, 71, 1.0, 92, "fist", 1),
            (769, 447, 717, 553, 56, 0.96, -1, 1.12),
            (985, 416, 977, 552, 6, 1.16, 1, 1.39, 1),
            back=True,
            twist=-41,
            rag=0.911,
            wind=-71,
            tail=False,
        ),
        f=t,
        flow=0.73,
        drag=0.52,
        legs=0.48,
        delay=(0.13, 0.23),
        lead=0.19,
    )
    return q


# 镜头 140 · 苍·压缩。60 fps 第 5058 至 5081 帧。
def implosion(s):
    t = s.F
    u = sm(2529, 2532.5)
    k = sm(2532, 2536)
    v = sm(2536, 2541)
    j = pulse(2532.9, 1.07)
    neg = t < 2532
    s.lens(
        32 - 67 * u + 44 * k,
        41 - 19 * k,
        1.16 - 0.18 * u + 0.017 * v,
        -8.8 + 9 * u - 3.3 * k,
        0.77,
        13.1,
    )
    s.blur(2, -46 * j, -0.045 * j, -2.15 * j, 572, 392)
    s.tone = 0.18
    s.edge = 0.81
    s.vign = 0.38
    s.grain = 0.43
    s.bloom = 0.29
    skykey = ("0d294f", "46779e", "edf7fc", "e7eef2", "b1dbff")
    with plane(s, 0):
        sky(s, skykey, y=-131, x=97, k=1.17, sun=(1276, 95, 511, 0.81), mist=0.28)
    curtain(s, 807, -593, 28 - 4 * u, 1.23, 1.1, 0.004 * t, 0, 0.14, True, duskglass)
    if neg:
        with plane(s, 1):
            fill("fffefe" if t < 2530 or t >= 2531 else "fdfdff", 0.86)
    a = gojo_pose(
        (503, 341 + 19 * k, 2.32, 0.21, 412, 877, 11),
        (424, 305 - 68 * k, 11, 0.18, 0.74),
        (41, 423, -147, 879, 0.86, -162, "fist", 1),
        (1098, 127, 1189, -273, 1.0, 12, "fist", 1),
        (219, 989, 169, 1318, 13),
        (931, 713, 1264, 1107, 41),
        twist=-17 + 4 * k,
        rag=0.8,
        wind=-71,
    )
    q = hammerit(t)
    hit = q.hand(0, 0, -41)
    with plane(s, 2):
        with cel(0.996, 1.7 * j):
            color = gradekey(plum, "silver", 0.56)
            avatar(
                s,
                a,
                key=color,
                side=1,
                rim="ffd6b8",
                edge=4.76,
                shade=0.13,
                bark=0.47 + k * 0.32,
                tiger=True,
                head=False,
            )
            with dyes(color, "ffd6b8", 1, 3.76, 0.09):
                recoiljaw(a, sm(2531.49, 2534.5) - 0.087 * v)
        if t > 2532:
            inkspray(
                s,
                off(hit, -27, -41),
                (t - 2532) * 0.036,
                -128,
                0.97,
                0.81,
                "881026",
                "3a0a14",
                731,
                156,
                0.97 - 0.31 * v,
            )
            inkspray(
                s,
                off(hit, -19, 21),
                0.11 + (t - 2532) * 0.026,
                -77,
                0.63,
                0.63,
                "710e24",
                "380c19",
                172,
                94,
                0.96 - 0.21 * v,
            )
            for i in range(66):
                pt = off(hit, 199 * sin(i * 4.1) * (1.0 - v), 101 * cos(i * 21))
                slash(pt, off(pt, -37, -97 - 57 * sin(i * 81.29)), 5, 1.61, "07060d", 0.61 * j)
        gojo_half(s, q, 1, key=pearl, edge=4.16, rim="d6fcff", side=-1, shade=0.14, eyes=False)
        paleazure(s, *hit, 87 + 9 * u + 17 * k + 5 * sin(t), 1, 0.47 + 0.51 * k, 13)
        if k > 0.0:
            halo(s, *hit, 341, "29bfff", 0.37 * k, 0.94, 0.33)
            glow(*hit, 117, "faffff", 0.77 * k, 137)
        glow(624, 526, 281, "86d2ff", 0.18 + 0.17 * k)
        if 2533 < t < 2539:
            kk = sm(2533, 2539)
            with tr(*hit, 1, -17):
                oval(0, 0, 89 + 811 * kk, 41 + 266 * kk, None, "fffaff", 7.1, 0.49 * (1.0 - kk))
                oval(0, 0, 104 + 789 * kk, 49 + 273 * kk, None, "eff9ff", 2.1, 0.76 * (1.0 - kk))
                glow(-281, 44, 386, "d5eaff", 0.39 * (1.0 - kk), 87)
    with plane(s, 3):
        if not neg:
            glow(449, 357, 466, "fff1ee", 0.32, 554)
        cloud(107 + 44 * k, 672, 361, 0.54, "0a0f1c", "8995aa", 617, t * 0.76, 0.43)
        cloud(1149 + 91 * u, 468 - 54 * k, 361, 0.54, "0f1327", "9bbddd", 147, t * 0.33, 0.34)
        dust(s, 216, 357, 0.87, 0.71, 0.64, "f7ffff", 2.1, -91)
        cyanmot(s, 64, 417, 1.21, 1.0, 0.91 * k, "67b8ff", -57)
        iceflare(s, 1143, 289, 374, 0.47, "e5f0fa", 637, -1, 0.83)
    if neg:
        # Three separately composed cuts. Centre cut exposes through the crush point.
        burst = t < 2530 or t >= 2531
        prismatic(
            s,
            hit,
            inverse=not burst,
            strength=0.395 if burst else 0.46,
            sep=157 if burst else 205,
            seed=int(t) * 71,
            star=not burst,
        )
        s.blur(-7, 12, 0.137 if burst else 0.19, 1.6, *hit)
        if not burst:
            with plane(s, 3):
                oval(*hit, 81, 79, "0b080a")
                nibburst(s, *hit, 0.9, 1, 521, "040404", 116, 267, "f9fffc")


def recoiljaw(q, k):
    # On impact the visible area of the face is shortened over the lower jaw.
    # Reveal the underside of the mandible and mane as the skull tips back.
    with q.canvas():
        x, y, a, h = q.head
        with tr(x - 17 * k, y - 27 * k, h, a - 22 * k):
            for d in (-1, 1):
                with tr(0, 0, d, 0, 1):
                    for j in range(4):
                        tuft(66 - j * 4, -49 + 29 * j, 1.47, 27 + 31 * j + 7 * k, d=1, shade=j % 2)
            with tr(0, 57 * k, 1, 0, 0.24 + 1.03 * k):
                hull = draw(
                    "M-66 -51L-58 -61 -32 -72 43 -73 66 -61 70 -48 63 -27 56 -23 55 7 60 53 83 102 47 81 32 97 12 93 1 119 -18 96 -42 99 -37 87 -69 88 -53 73 -76 79 -53 41 -49 9 -60 -20Z",
                    grad(-63, -19, 65, -7, D64, D140, D90, D220, D140, D220, D64),
                    K,
                    1.67,
                )
                with clip(hull):
                    for d in (-1, 1):
                        with tr(0, 0, d, 0, 1):
                            draw(
                                "M-2 -66L28 -74 54 -50 46 -13 44 -23 18 49 18 33 6 56 21 -14 7 19Z M19 87L56 -5 54 41 68 73 43 32 39 49 40 28Z",
                                D90,
                            )
                            draw(
                                "M13 -45L38 -52 27 -43 31 -41 20 -12 22 -31 0 9Z M13 63L26 19 22 24 40 -4 36 18 22 52 24 43Z",
                                D220,
                            )
                            for j in range(5):
                                slash(
                                    (4 + 7 * j, -11 - 6 * j),
                                    (12 + 9 * j, 42 + 2 * j),
                                    -16,
                                    1.16 + j * 0.14,
                                    D36,
                                )
                                slash((29 + 6 * j, 46 - 5 * j), (43 + 7 * j, 111), -7, 1.66, DARK)
                            scratch(37, -6, 27, 119, 17, 1.04, 2.5, 0.51, DARK, 0.61, 178)
                            teeth((12, 77), (58, 89), 26, -110, 19, 1.22, D36)
                            teeth((27, 24), (45, -11), 31, -163, 18, 1.33, D36)
                            draw("M23 -19L29 -5 25 14 43 -29 41 -19 62 -54 18 -36Z", DARK, o=0.71)
                            sl("M42 32L33 11 M44 -11L43 26 51 44 M9 6L1 -25 M21 -2L31 -37", PAPER, 1.94)
            with tr(0, -44 * k, 0.98, 2 * k, max(0.097, 0.97 - 0.904 * k)):
                oni.face(q, True, 0.38 + 0.37 * k)
            with tr(0, 47.0 - 91 * k, 0.59 + 0.41 * k, 0, 0.04 + 1.11 * k):
                draw(
                    "M-55 -16L-41 -23 -25 -15 -3 -10 19 -16 43 -24 54 -17 48 -1 31 27 19 43 18 29 7 64 -2 55 -18 69 -20 42 -29 48 -32 26 -48 13 -49 -3Z",
                    grad(0, -16, 1, 66, D220, D90, D140, D64, D36),
                    K,
                    2.17,
                )
                draw(
                    "M-51 -2L-44 -11 -28 -8 -11 1 13 4 44 -12 53 -17 36 2 27 9 33 -1 19 10 -14 11 -29 2 -20 12Z",
                    D36,
                )
                for d in (-1, 1):
                    with tr(0, 0, d, 0, 1):
                        teeth((2, 16), (37, 4), 23, 104, 19, 1.17, DARK)
                        slash((12, 42), (41, -3), -8, 2.31, K)
                        slash((6, 50), (22, 17), -3, 0.93, D36)
                        slash((4, 9), (36, -1), 3, 1.17, WH)
                    tuft(52 * d, 4, 0.61, 127 * d, d, 0)


def retract_spread(j, k):
    # Proximal segment behind the knuckle, distal facing viewer. Staggered unfurl.
    with tr(0, 0, 1, 5 * k, 1 - 0.08 * k):
        path = draw(
            "M-43 68C-54 37 -56 8 -51 -20 Q-46 -50 -32 -55 Q-9 -65 14 -61 L27 -55 39 -46 48 -23 50 -1 47 46 39 79 Q18 110 -22 98 L-36 95Z",
            grad(-48, -27, 47, 59, D140, D200, D220, D180, D90),
            K,
            2.46,
        )
        with clip(path):
            draw(
                "M-51 32L-35 42 -41 27 -29 38 -26 23 -12 31 -16 14 3 26 6 17 16 24 20 7 29 21 38 2 39 -21 56 6 49 128 -42 139Z",
                D140,
            )
            draw("M-61 -32Q-16 -66 46 -28L56 -58 1 -85 -39 -65Z", PAPER)
            draw("M-36 -14L-21 -37 -11 -34 -4 -41 -18 -20 -8 -24 -24 -6 -28 -17 -35 -5Z", WH, o=0.34)
            teeth((32, -35), (41, 7), 18, 129, 14, 1.31, D36, 0.81)
            teeth((-34, 35), (17, 17), 22, -83, 17, 0.93, D36, 0.56)
            scratch(-26, 9, 36, -39, 17, 1.56, 2.51, 0.74, D90, 0.66, j * 811 + 17)
            sl("M-39 46Q-12 29 17 35 M-38 51L-9 40 M26 38L40 23", D36, 2.06)
        with tr(
            -2, 39 + 3 * sin(j) - 7 * k, 0.98, 4.0 + 6 * sin(j * 7.91), 1.0 + 0.083 * sin(j) - 0.04 * k
        ):
            tip = draw(
                "M-45 36L-43 17 -31 7 -17 2 9 -3 26 0 38 5 44 14 44 36 Q43 68 34 80 Q28 90 8 92 L-15 94 Q-37 94 -41 71Z",
                grad(-34, -11, 24, 97, D90, D180, D180, D140, D90, D64),
                K,
                2.53,
            )
            with clip(tip):
                draw("M-49 14L-27 27 -23 13 -12 17 -13 9 4 17 4 9 33 18 37 9 35 3 21 -6 -26 -11Z", D110)
                draw("M-54 49L-36 64 -24 86 15 77 35 67 47 39 43 88 -49 113Z", D36)
                draw(
                    "M-31 76L-32 52Q-28 33 -8 34L1 32 17 34 Q27 36 27 48L24 71 19 76 -8 82 -24 81Z",
                    grad(-31, 35, 27, 69, D140, D200, D110),
                    D36,
                    1.97,
                )
                sl("M-27 65L-27 50Q-22 35 21 39 M-27 73L-9 74 19 68 M-43 34L-40 60", D220, 2.1)
                sl("M-46 22L-27 9 -11 10 M-6 8L19 5 29 8 M31 28L35 49", D36, 1.69)
                teeth((19, 69), (27, 52), 12, -27, 10, 1.12, DARK)
                teeth((-27, 67), (-21, 34), 13, 163, 12, 1.01, DARK, 0.67)
                scratch(-3, 17, 24, -21, 13, 1.2, 2.09, 0.51, D36, 0.46, 57 + j)
                draw("M-21 49L-12 43 -3 45 -11 50 -2 47 -21 57Z", PAPER, o=0.71)
            cuts(
                (-45, 8, -26, -1, 1.47, -5),
                (28, -3, 47, 4, 1.53, -3),
                (40, 47, 31, 83, 2.41, -1),
                (-38, 78, -26, 89, 1.76, 7),
            )
        sl("M-46 -28L-41 -45Q-23 -60 8 -56", WH, 3.2)


def lenspalm(x, y, z, a, k):
    with tr(x, y, z, a, z):
        # heel of hand and thumb use distinct volumes, under the bent fingers
        palm = draw(
            "M42 -75Q19 -68 2 -86 L-75 -91 -134 -118 -237 -114 -281 -124 -334 -128 -381 -94 -384 -49 -379 -14 -356 25 Q-341 55 -359 76 -397 109 -454 128 -490 132 -515 154 -525 178 -512 209 -482 216 -458 207 -417 195 -391 183 -334 186 -296 155 -266 152 -198 127Q-181 124 -139 113L-109 105 -88 106Q-11 101 22 63Q41 42 49 15L54 -37Z",
            grad(-81, -117, -291, 199, D64, D140, D180, D200, D110, D180),
            K,
            2.57,
        )
        with clip(palm):
            draw(
                "M-8 -113L-348 -143 -392 -112 -361 29 -341 31 -327 64 -311 82 -301 66 -261 58 -247 29 -211 38 -186 19 -165 43 -141 38 -134 50 -86 46 -70 37 -42 51 -21 41 -12 26 -18 26 -12 -3Z",
                grad(-304, -79, -221, 101, DARK, D36, D64, D90),
            )
            draw(
                "M-319 126L-280 78 -271 79 -300 129 -237 77 -254 112 -182 65 -214 116 -153 83 -128 102 -177 135 -298 175Z",
                D110,
            )
            draw(
                "M-353 19L-341 42 -350 86 -331 69 -361 107 -369 108 -373 133 -433 148 -400 129 -409 125 -376 88 -358 78Z",
                PAPER,
            )
            draw(
                "M-356 164L-321 116 -316 94 -291 141 -320 155 -346 179 -381 184 -417 185 -460 216 -487 221 -486 205 -430 179 -419 154 -406 163 -385 144 -388 160Z",
                D90,
            )
            sl(
                "M-352 31L-336 49 -328 61Q-275 89 -321 141 M-342 93Q-299 69 -307 137 M-372 167L-344 127 -341 116 M-455 128L-429 139 -421 153 -424 174 M-428 130L-407 151 M-401 176L-395 179",
                D36,
                2.13,
            )
            draw(
                "M-522 168L-500 147 -470 142 -455 167 -448 188 -466 203 -503 211 -524 185Z",
                D140,
                D36,
                1.9,
            )
            teeth((-312, 86), (-281, 143), 28, -41, 22, 1.43, DARK)
            teeth((-132, 76), (-70, 71), 37, -71, 17, 1.34, D36, 0.67)
            scratch(-345, 114, 43, -34, 17, 1.42, 3.0, 0.36, D36, 0.67)
            scratch(-188, 81, 59, -37, 19, 1.7, 2.7, 0.54, K, 0.61)
            sl(
                "M-474 136L-502 155 -508 166 M-434 133L-398 121 -369 101 M-173 102L-111 97 -85 98 -32 84",
                WH,
                3.71,
            )
            for j in range(7):
                slash((-233 + 19 * j, 78), (-220 + 31 * j, 53), -3, 1.93, K)
            for j, (xj, yj) in enumerate([(-347, -29), (-247, -11), (-140, -2), (-67, 3)]):
                with tr(xj, yj, 1, -8 + j * 4, 1):
                    draw(
                        "M-48 13L-43 31 -39 26 -39 36Q-13 49 13 42L6 46 21 46Q34 40 39 21L14 33 23 29 -13 34 -21 25Z",
                        D140,
                    )
                    sl("M-47 7L-33 31Q-18 43 5 40 M-29 42L-11 46 M16 39L33 28", K, 1.6, 0.84)
                    teeth((-23, 32), (-11, 38), 22, 118, 6, 1.36, K, 0.59)
            sl(
                "M-283 7Q-286 34 -301 54L-308 71 M-283 21Q-268 38 -269 52 M-214 28L-207 40 -213 49 M-65 48L-39 44 -23 24 M-48 67L-22 57 -11 47",
                D36,
                1.91,
            )
            teeth((15, 9), (-21, 64), 22, -174, 26, 1.29, D36, 0.73)
            teeth((-281, 9), (-272, 36), 17, -167, 11, 1.41, DARK, 0.77)
            draw(
                "M11 39L-21 52 -18 43 -42 56 -23 51 -61 83 -89 92 -51 89 -17 73 11 58 23 38 32 15Z",
                D140,
                o=0.71,
            )
        for j, (xj, yj, mj, a0) in enumerate(
            [
                (-367, -137, 1.064, -16),
                (-252, -125, 1.153, -8),
                (-140, -107, 1.03, -4),
                (-49, -87, 0.812, -6),
            ]
        ):
            a1 = sm(0, 0.74, k - 0.071 * j)
            with tr(
                xj - (4 - j) * 6 * a1, yj - 19 * a1 + 11 * sin(j * 6.0), mj, a0 + (j - 3) * 4.5 * a1
            ):
                retract_spread(j, a1)
        sl(
            "M-521 191L-505 212 -473 215 M-419 192L-391 180 -334 183 -310 165 M-257 148L-187 124 -145 107 -76 103 -12 87",
            WH,
            3.71,
        )


# 镜头 141 · 引力牵引。60 fps 第 5082 至 5105 帧。
def drag(s):
    t = s.F
    u = sm(2541, 2545.6)
    v = sm(2545, 2552)
    w = sm(2550, 2553)
    s.lens(
        121 - 121 * u + 149 * w,
        78 * (1.0 - u) - 47 * w,
        1.19 - 0.17 * u - 0.17 * w,
        -13 + 12 * u - 5.6 * w,
        0.31,
    )
    s.blur(
        41 * pulse(2542, 1.21) + 24 * w, 23 * pulse(2542, 1.14), -0.061 * w, 1.71 * (1.0 - u), 619, 406
    )
    s.vign = 0.194
    s.bloom = 0.33
    s.tone = 0.14
    s.edge = 0.71
    with plane(s, 0):
        fill("0d1b32")
    curtain(s, 659, -558, 24, 1.18, 0.99, 0.014 * t, 0, 0.47, False, duskglass)
    s.midblur = 5.1
    x, y, a = track(
        2541,
        (241, 132, -35),
        2542,
        (414, 379, -29),
        2544,
        (833, 581, -11),
        2546.5,
        (1114, 557, 5),
        2549,
        (1189, 563, 5),
        2551,
        (1291, 584, 23),
        2552.9,
        (1933, 321, 45),
    )
    q = gojo_pose(
        (631 - 116 * (1.0 - u), 349 - 278 * (1.0 - u), 3.09 - 0.14 * w, 0.079, 483, 1051, 16),
        (
            391 - 112 * (1.0 - u) + 49 * v,
            213 - 302 * (1.0 - u) + 58 * v,
            -24 + 4 * u - 7 * v,
            0.27 - 0.23 * v,
            1.11,
        ),
        (73, 837, -19, 1014, 1.0, 173, "drop", 0),
        (1277 - 557 * (1.0 - u) + 398 * w, 271 + 41 * u, x, y, 1.21, 191, "grip", 3),
        rag=0.911,
        wind=84 - 53 * u,
        tail=False,
        twist=-12 + 21 * w,
        seat=-0.26,
    )
    with plane(s, 2):
        keyact(
            s,
            q,
            key=pearl,
            edge=4.1,
            rim="e5f9ff",
            side=1,
            shade=0.11,
            gaze=0.23 + 0.26 * u,
            pitch=0.47,
            op=1.24,
            smile=0.82,
            power=0.87,
            streak=28,
            omit=(0, 1),
            fury=1.03,
        )
        with dyes(pearl, "e4faff", -1, 4.31, 0.104, shine=0.91):
            section(q, 1, 1)
            section(q, 1, 4)
            lenspalm(x, y, 1.06 + 0.111 * u - 0.16 * w, a, 0.23 + 0.26 * u + 0.51 * w)
        xx = x - 276
        yy = y + 219
        focuspt(s, xx, yy, 473, "207bee", 0.61, 0.74, 414)
        glow(xx, yy - 28, 291, "97dcff", 0.89)
        glow(xx, yy, 166, "ebffff", 0.83)
        with tr(xx, yy, 1, 4):
            for j in range(4):
                circ(
                    0,
                    39,
                    152 + 36 * j,
                    196 + 11 * sin(0.36 * t + j),
                    128,
                    14 - j * 3.6,
                    "7aeaff",
                    0.7,
                    j * 61,
                    0.93,
                    1.13,
                    6,
                )
        cyanmot(s, 163, 705, 1.31, 1.21, 0.91, "3eb1ff", -71)
    with plane(s, 3):
        dust(s, 183, 536, 1.13, 0.81, 0.8, "d6ffff", 2.4, -61)
        iceflare(s, xx, yy - 67, 489, 0.67, "e7ffff", 733, -1, 0.49)
        glow(611, 646, 461, "267eff", 0.29 + 0.18 * w)
        glow(226 + 152 * u, 122 + 211 * u, 561, "d5eaff", 0.19 + 0.21 * (1.0 - v), 433)
        glow(1259, 379, 628, "879edb", 0.19, 533)
        glow(xx, yy - 47, 392, "99d6ff", 0.39, 312)


def beamplate(s, x, y, k=1, sp=1, seed=517, c="3370ff", split=21):
    rng = random.Random(seed)
    focuspt(s, x, y, 609, c, 0.81 * k, 0.26, 918)
    focuspt(s, x, y, 259, WH, 0.47 * k, 0.64, 556)
    for j in range(2):
        y0 = y + split * j
        glow(x - 374, y0, 1037, c, 0.66 * k, 18.8)
        glow(x - 313, y0, 1063, "9ac2ff", 0.49 * k, 6.1)
        glow(x - 251, y0, 996, "fdfaff", 0.78 * k, 2.94 + j)
        blade((x + 337, y0), (x - 1787, y0), 3.1 + j, WH, 0.77 * k, 0.0)
    if sp < 0.013:
        return
    glow(x - 421, y, 1169, "0846fe", 0.49 * sp, 178)
    for j in range(39):
        rr = rng.uniform(-194, 189) + 19 * sin(j * 141 + s.t * 21)
        thick = rng.paretovariate(1.52) * 4.31 + 3.0
        xx = x + rng.uniform(-443, 439)
        glow(
            xx - 281,
            y + rr,
            1099,
            ("121af9", "0f4aff", "367afc", "0a09ed")[j % 4],
            rng.uniform(0.19, 0.39) * sp,
            min(thick, 79),
        )
        if not j % 4:
            glow(x, y + rr, 549, "ffdafe", 0.8 * sp, thick * 0.63)
    for j in range(5):
        glow(x + 151 * j - 114, y + 21 * j - 93, 283, "f7e7ff", sp * 0.83, 128)


# 镜头 142 · 冲击波离开幕墙。60 fps 第 5106 至 5147 帧。
def horizon2(s):
    t = s.F
    u = sm(2553, 2559)
    v = sm(2558, 2572)
    w = sm(2555, 2561)
    j = pulse(2556.8, 1.57)
    s.lens(-84 + 91 * u, 97 - 63 * u, 1.17 - 0.17 * u + 0.07 * v, 8 - 11 * u + 1.6 * v, 0.59, 2.7)
    s.blur(48 * j, -14 * j, -0.041 * j, -1.8 * j, 917, 281)
    s.tone = 0.19
    s.vign = 0.28
    s.edge = 0.93 + 0.71 * j
    s.bloom = 0.31
    bluescreen(
        s,
        276 + 31 * v,
        -463 + 361 * u + 121 * v,
        -14 + 24 * u,
        1.49 - 0.281 * u,
        4 * u + 0.041 * t,
        0.93,
        True,
    )
    # Vanishing seams behind the receding extraction.
    with plane(s, 1):
        with cel(0.43, 17.2):
            oval(257, 461, 461, 51, "01030a")
        with tr(135, 374, 1.0, 5.0):
            for i in range(16):
                slash(
                    (-181, 56 + i * 5),
                    (348 + 281 * sin(i * 3.9), 42 + i * 9),
                    -8,
                    3 + 0.48 * i,
                    "f4f8ff" if i % 4 else "0b0a14",
                    0.31 * w,
                )
        glow(916, 260, 611, "fbfbfc", 0.73 * w)
        glow(636, 662, 491, "ffffff", 0.36 * w, 481)
    q = pose(
        2553,
        gojo_pose(
            (922, 421, 1.38, 0.31, 875, 699, -7),
            (1013, 340, -11, 2, 1.01),
            (774, 247, 945, 168, 1.11, 87, "grip", 0),
            (1219, 561, 1461, 641, 1.0, 147, "drop", 1),
            back=True,
            rag=0.91,
            wind=81,
            twist=24,
            tail=False,
        ),
        2555,
        gojo_pose(
            (1007, 379, 1.24, -0.24, 1048, 638, -13),
            (1068, 331, -4, 2, 1.04),
            (788, 178, 910, 67, 1.0, 39, "cast", 1),
            (1293, 557, 1383, 671, 1.0, 149, "drop", 1),
            back=True,
            rag=0.91,
            wind=94,
            twist=23,
            tail=False,
        ),
        2558,
        gojo_pose(
            (1044, 431, 1.16, -0.27, 1124, 674, -22),
            (1056, 313, -3, 2, 1.06),
            (812, 319, 742, 198, 1.0, -31, "talon", 2),
            (1301, 606, 1431, 713, 1.0, 146, "drop", 1),
            back=True,
            rag=0.91,
            wind=102,
            twist=22,
            tail=False,
        ),
        2562,
        gojo_pose(
            (1073, 433, 1.16, -0.22, 1131, 671, -11),
            (1064, 317, 7, 2, 1.03),
            (811, 341, 681, 256, 0.97, -51, "open", 2),
            (1353, 595, 1467, 661, 1.0, 121, "drop", 1),
            back=True,
            rag=0.91,
            wind=67,
            twist=15,
            tail=False,
        ),
        2574,
        gojo_pose(
            (1036, 438, 1.11, -0.16, 1096, 678, -12),
            (1031, 321, 6, 2, 1.05),
            (791, 331, 672, 254, 0.94, -61, "open", 2),
            (1351, 630, 1434, 667, 1.0, 133, "drop", 1),
            back=True,
            rag=0.91,
            wind=41,
            twist=13,
            tail=False,
        ),
        f=t,
        flow=0.84,
        lead=0.17,
        drag=0.43,
    )
    b = gojo_pose(
        (168, 94, 1.37, 0.61, 169, 336, 21),
        (227, 59, 29, 0.61, 1.01),
        (33, 228, 187, 189, 1.01, 83, "guard", 2),
        (453, 167, 232, 249, 0.94, -93, "fist", 2),
        (7, 393, 195, 424, 33, 0.99, -1, 1.11),
        (393, 232, 567, 401, 39, 1.11, 1, 1.29, 1),
        twist=26,
        seat=0.31,
        wide=1.19,
        wind=114,
    )
    b = put(
        b,
        x=-334 + 541 * u - 114 * v,
        y=-186 + 259 * u - 14 * v,
        s=1.59 - 0.31 * v,
        a=b.a - 13 + 19 * w - 7 * v,
    )
    xx, yy, r = track(
        2553,
        (723, 619, 99),
        2554,
        (911, 591, 113),
        2555,
        (1199, 361, 143),
        2557,
        (1134, 123, 149),
        2560,
        (848, 91, 139),
        2564,
        (591, 144, 129),
        2570,
        (421, 159, 98),
        2574,
        (374, 159, 88),
    )
    with plane(s, 2):
        if t >= 2555:
            with cel(0.91, 6.0 * (1.0 - w)):
                avatar(
                    s,
                    b,
                    key=gradekey(plum, "silver", 0.87),
                    rim="fff6fe",
                    side=-1,
                    shade=0.17,
                    bark=0.61,
                    tiger=True,
                )
        if t > 2556:
            strand(
                s,
                [(1547, 191), (1146, 117), (873, 117), (xx, yy)],
                26,
                "147efe",
                581,
                0.7 * (1.0 - v),
                0.47,
                WH,
            )
        if t < 2556.7:
            paleazure(s, xx, yy, r, 1, 0.93, 12)
        gojo_half(
            s,
            q,
            1,
            key=gradekey("steel", pearl, 0.61),
            edge=3.6,
            rim="e5faff",
            side=-1,
            shade=0.19,
            eyes=False,
        )
        if t >= 2556.7:
            paleazure(s, xx, yy, r, 1, 0.93, 12)
            oval(
                xx,
                yy,
                r * 0.964,
                r * 0.964,
                rad(xx + 18, yy + 14, r, "ffffff", "faffff", "f3fcff", "a7eaff"),
                o=0.81,
            )
            glow(xx, yy - 9, r * 1.37, "f7ffff", 0.92)
            focuspt(s, xx, yy, r * 2.1, "d4faff", 0.72, 0.97, 84)
        glow(xx - 209, yy + 69, 347, "36aeff", 0.32, 167)
        glow(753, 421, 791, "bfd8ee", 0.38 * w * (1 - v * 0.36))
    with plane(s, 3):
        if u > 0.31:
            windline(s, 37, 0.88, 171, 0.38 * (1.0 - v), 491, "71d5ff", (69, 369), 1.3)
            cloud(111, 392 - 131 * v, 314, 0.36 * w, "101119", "adc0d4", 164, t * 1.31, 0.46)
        cyanmot(s, 57, 33, 1.31, 1.0, 0.64, "6dcaff", -77)
        dust(s, 237, 734, 1.27, 0.87, 0.69, "f8ffff", 2.11, -91)
    with plane(s, 3, scale=1.0, local=True):
        h = 1 - sm(2557.1, 2562.1)
        x0 = 1147 - 113 * u
        glow(416, 19, 612, "0e28ff", 0.28 * h, 257)
        y0 = 220 - 74 * u + 9 * v
        if h > 0.001:
            for i in range(16):
                lo = 221 * sin(291 * i + t * 0.11)
                r = 9.3 + 7.1 * sin(i * 36)
                d = 571 + 177 * sin(i * 82 + t * 0.47)
                draw(
                    [
                        (d - 314, y0 + lo),
                        (1411, y0 + lo - r * 0.3),
                        (1401, y0 + lo + 2.7 * r),
                        (d - 448, y0 + lo + 2 * r),
                    ],
                    grad(
                        31,
                        y0,
                        1196,
                        y0,
                        ("0d23ff", 0.0),
                        ("182bfc", 0.24),
                        ("2132fa", 0.33),
                        ("f5e9ff", 0.83),
                    ),
                    o=0.91 * h,
                )
            glow(x0 - 446, y0, 779, "1b12fb", 0.45 * h, 258)
            focuspt(s, x0 - 251, y0, 684, "1d2afd", 0.62 * h, 0.36, 1411)
            for i in range(4):
                y1 = y0 - 93 + i * 75
                glow(x0 + 122, y1, 471, "ffe7fb", 0.85 * h, 141)
                glow(x0 + 48, y1, 224, "fffaff", 0.99 * h, 96)
            glow(x0, y0, 493, "fff4fd", 0.77 * h, 176)
            focuspt(s, x0 + 51, y0 - 21, 399, "fff3ff", 0.96 * h, 0.68, 661)
        beamplate(s, x0, y0, 0.71 + 0.84 * (1.0 - v), h, 438, c="132bff", split=18)
        if h > 0.001:
            for yy in (y0, y0 + 18):
                seg(-121, yy, 1408, yy, "effdff", 3.6, 0.84 * h)
                glow(732, yy, 1104, "ffffff", 0.99 * h, 7)
