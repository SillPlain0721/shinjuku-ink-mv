"""第 3 幕 ｜ 双掌抵挡。"""

import numpy as np
from arms import A, axis
from celluloid import dyes, iris
from choreo import put
from figure import sukuna_rig
from gestures import digit
from lens import plane
from math import sin
from memoryink import quills
from metropolis import skyline
from noir import K
from paint import dist, draw, fill, glow, grad, ip, pulse, sm, tr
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
    sl,
    slash,
    teeth,
)
from studio import applyxy
from violet import ash, redsky


def palmface(t, ti, shorten, turn):
    # Plane of wrist recedes behind the hand. Visible sides of the palm narrow
    # as the four tendons fan sideways into the final stop.
    base = "M-61 -2Q-65 24 -54 46L-42 71 -36 77Q-17 96 0 95L38 83 57 71Q69 54 64 25L64 -11 49 -20 28 -20 19 -29 -8 -25 -33 -21Z"
    handwash = grad(7, -52, 12, 103, D140, D180, D220, PAPER)
    draw(base, handwash, DARK, 2.07)
    fingers = (
        (-47, 10, -48, 83, 13.1, -1.82),
        (-18, -2, -22, 104, 15.7, 1.35),
        (16, -6, 9, 114, 16.1, 1.23),
        (49, 2, 41, 108, 16.4, 1.77),
    )
    for i, (x, y, a, size, r, d) in enumerate(fingers):
        a += (-3, 2, 1, -7)[i] * ti
        length = size * (0.81 + 0.29 * ti - 0.052 * shorten)
        # draw through the metacarpal joint, palm removes the root of each line
        with tr(x, y, r / 8.74, a, length / 65.0):
            digit(0, 0, 1, 0, 0.08 + 0.08 * shorten, d * ti, 0, False, i)
    q = draw(
        "M-57 6L-40 3 -34 -6 -18 -3 4 -12 9 -5 35 -5 56 2 64 17 65 42 44 66 16 84 -16 75 -49 60 -52 33Z",
        handwash,
    )
    draw(
        "M-62 17L-49 26 -30 16 -26 23 -12 15 -25 32 -40 39 -19 72 -9 75 -21 76 -42 63 -54 44Z M-41 9L-26 -4 -20 7 -7 4 -12 14 -24 17 -30 16Z M-5 -7L4 3 26 4 14 9 28 14 3 7Z M23 19L35 10 48 12 33 20 26 26 32 29 20 28 2 56 8 29Z",
        D110,
        o=0.59,
    )
    draw("M-24 50L-6 30 16 18 -7 41 -11 44 -6 48 -16 70 -30 49Z M2 14L-17 7 1 11 12 7Z", D220)
    quills(
        "M-64 10Q-68 24 -45 65L-19 86 M-58 7L-40 10 -33 8 M-30 -7L-25 -10 -11 -12 M-26 -6L-19 1 -9 0 M-1 -19Q9 -13 22 -15 M36 -12L46 -6 56 -7 M54 -2L59 -6 61 -1 M-44 14Q-36 18 -18 14L-13 18 -3 14 14 16Q22 15 34 9 M-24 43Q-13 32 -4 30 M-26 39L-16 31 -15 26 M-21 56L-17 41 M-42 59L-46 41 -42 32 M-3 70L-9 61Q-8 54 -5 50 M-5 27L2 25 9 18 M-21 80L3 86 18 84 M43 11L51 17 54 27",
        1.48,
        DARK,
    )
    quills(
        "M-40 -10L-33 -2 -18 8 M-55 28L-47 28 M-37 42L-31 49 M-31 55L-27 65 M-44 25L-40 21 -31 19 M-12 10L0 9 M-4 31L18 14 M-6 26L-6 29 M6 33L13 22 M18 21L24 18 32 15 M20 3L16 5 M5 0L15 2 M-19 34L-26 40",
        0.97,
        K,
        0.98,
    )
    teeth((-52, 36), (-39, 59), 17, 46, 9, 1.05, D36, 0.72)
    teeth((1, 23), (20, 21), 12, -123, 8, 0.78, D36, 0.67)
    lightpen("M-34 68L-18 80 M-41 35L-38 48 M-26 68L-15 76 M6 30L1 47 M-20 20L-30 21", 1.81)
    # Rotating heel, flexor pad and interphalangeal fold
    draw(
        "M-3 30Q11 13 32 18Q47 19 62 14Q73 44 63 71Q60 86 42 96L16 91Q-6 70 -3 30Z",
        grad(57, 24, 15, 85, D140, D180, D220),
    )
    quills(
        "M66 18Q72 32 65 66L62 73 M51 88Q32 96 13 86 M-2 28Q1 17 23 18L33 22 M28 23Q36 20 46 31 M7 26Q-4 37 0 55L-1 60 4 71 M4 61L11 77 17 79 M5 32L15 25 29 26 M19 28Q36 31 39 39 M32 24L43 22 M45 28L56 41 61 55 M7 36L3 43",
        1.6,
        DARK,
    )
    teeth((0, 37), (3, 57), 11, 111, 10, 0.92, D64, 0.84)
    with tr(32 + 9 * turn, 58, 0.854, turn * 8 - 9.5, 1.09 - 0.39 * shorten):
        q = draw(
            "M-28 -14Q-24 -22 -10 -25Q18 -28 27 -9L33 4 31 23 27 34 24 60 21 73Q16 85 -5 84L-15 80Q-19 76 -20 56L-21 29 -26 9Z",
            grad(-24, 53, 34, 37, PAPER, D220, D200, D140),
        )
        draw(
            "M12 -19L28 0 29 22 19 30 14 61 17 70 -4 79 14 79 22 69 25 37 29 22 29 1Z M-25 21L-17 22 -10 18 2 20 13 13 9 20 19 25 6 28 -11 24 -17 30Z",
            D140,
        )
        quills(
            "M-28 -14Q-21 -26 3 -24Q30 -22 32 3 M23 -12Q31 -5 31 21L28 30 26 47 M28 34L22 70Q20 86 -7 84L-16 79Q-20 75 -20 54L-22 28Q-29 12 -28 -12 M-18 22L-8 19 -1 20Q11 20 17 15 M-17 28Q-12 24 -3 25 M10 23Q19 24 25 20 M-22 40L-16 33 M-13 58L-9 71 M4 80L17 76",
            1.96,
            DARK,
        )
        teeth((24, 13), (29, -1), 12, -137, 8, 1.18)
        lightpen("M-25 10L-18 36 -17 57 -13 71 -5 78 M-15 35L-14 42 M-16 -18L-7 -21", 1.63)


def wristseal(a, b, rad0, v, flip):
    # Bare forearm, double tattoo, moving elbow.
    z = dist(a, b)
    if z < 2:
        return
    with axis(a, b, 135, rad0 * 0.95, 1.18, flip):
        draw(
            "M-42 -8Q-44 7 -36 29L-32 66 -31 138 32 145 34 64 38 46 43 8 44 -11Z",
            grad(26, -26, -17, 134, D64, D140, D180, D220),
            K,
            1.98,
        )
        draw("M-40 3L-30 11 -19 49 -8 41 -21 86 -20 144 -37 149Z", D110)
        for r in (63, 88):
            with tr(0, r):
                draw("M-36 -9Q-2 -3 35 -11L33 5Q8 15 -35 8Z", K)
                teeth((-26, -5), (-31, 5), 16, 6, 5, 1.63, D90)
        quills(
            "M-37 19L-31 42 -29 75 M-23 41L-15 58 -10 67 M20 14L19 26 26 54 M-15 96L-13 117 -15 130 M17 136L21 118 24 124",
            1.76,
            K,
        )
        draw(
            "M-42 -1Q-38 -27 -18 -31L16 -26Q39 -19 43 -1L41 17 31 37 11 47 -17 31 -39 21Z",
            grad(-40, -13, 43, -7, D110, D180, D200, D180, D110),
        )
        sl("M-39 17Q-48 -6 -27 -26 M22 -26Q47 -8 39 23", K, 1.9)
        draw(
            "M-36 -14L-31 10 -11 31 -25 27 -9 41 -17 41 -24 33 -32 35 -22 46 -36 44 -42 23 -39 -6Z M29 -17L40 -4 40 15 33 32 24 48 19 38 31 27 33 15 24 22Z",
            D90,
        )
        cuts(
            (-36, 3, -11, 48, 2.11, 4),
            (34, 1, 23, 42, 2.23, 3),
            (-18, 12, 17, -2, 1.51, 6),
            (-25, -5, 9, 4, 1.26, -3),
            (21, 19, -3, 57, 1.31, 6),
            (4, 6, -12, 51, 1.67, 4),
            (-6, 6, 21, -4, 1.45, 1.6),
        )
        teeth((32, -4), (27, 26), 22, 124, 13, 1.91, D36, 0.82)
        teeth((-37, 6), (-17, 34), 15, 26, 11, 1.16, DARK, 0.93)
        slash((-22, 3), (2, 26), 2.23, 1.87, D36)
        lightpen("M-39 4L-36 13 -30 22 M37 -1L39 12 30 34 M-27 48L-22 64 M23 47L18 59", 2.57)


# 镜头 038 · 双掌抵挡。60 fps 第 2104 至 2135 帧。
def catch(s):
    t = s.F
    u = s.u
    v = sm(1051.9, 1063.5, t)
    w = sm(1052.4, 1058.5, t)
    s.lens(0, 0, 1 + 0.017 * u, -1.8 + 1.8 * v, 0.74)
    s.edge = 0.28
    s.bloom = 0.25
    s.grain = 0.38
    s.vign = 0.26
    s.tone = 0.18
    s.soft = 3.9 * pulse(1056, 0.83) + 3.23 * pulse(1064, 1.08)
    s.blur(19 * pulse(1054, 1.15), -5 * pulse(1054, 0.9), -0.053 * pulse(1055, 1.82))
    with plane(s, 0):
        redsky(s, 537, 688, 1.04, 0.21)
    with plane(s, 1):
        skyline(s, "carmine", 22, 790 - 61 * v, 1.21, 864, 0, False, 1.14)
        ash(s, 121, 23, 1.62, size=0.81)
        glow(413, 535, 291, "ff2402", 0.41)
    with plane(s, 2):
        # Work in half-page coords for inkettes of the approaching palms.
        with tr(0, 0, 2):
            h = (ip((105, 147), (93 - 11 * u, 181 + 3 * u), v), ip((449, 194), (560, 212), v))
            angle0 = (1 - 50 * v, 7 + 29 * v)
            hs = (1.0 + 0.093 * u, 1.014 + 0.178 * w)
            e1 = ip((196, 214), (271 + 30 * u, 218), v)
            e2 = ip((515, 211), (558, 232), v)
            x = 378 + 46 * v + 24 * u
            y = 155 + 49 * w + 13 * v
            z = 1.179 - 0.293 * w
            ep = (e1, e2)
            q = sukuna_rig(
                x,
                y,
                z,
                -4 + 6 * v,
                1,
                -0.15 - 0.27 * w,
                hip=(31, 242, -6),
                head=(-21, -101, -10 + 6 * v, 0.96),
                wind=136,
                view=-0.47,
                tilt=-4,
            )
            arms = []
            wake = []
            for i in (0, 1):
                flip = 1 - 2 * i
                b = applyxy((18 * flip, 62), *h[i], hs[i], angle0[i])
                wake.append(b)
                arms.append(A(*q.local(ep[i]), *q.local(b), 1.4, 0, "none", 2, flip, 0.0))
            q = put(q, arms=tuple(arms))
            # Shoulder and sleeve turn into the plane of the hands.
            with dyes("scarlet", "ffecd6", -1, 2.41, 0.046, blue=0.06, shine=0.87):
                with q.canvas():
                    q.low(0)
                    q.trunk()
                    q.low(1)
                    for j in (0, 1):
                        with tr(*q.shoulder(j), 1 - 2 * j, 11 if j else 0, 1):
                            with tr(-31, -16, 1.05, 11 * sin(0.28 * t + 2 * j)):
                                draw(
                                    "M-31 65L-85 83 -121 108 -102 67 -116 75 -130 27 -122 8 -143 -28 -146 -61 -137 -82 -134 -66 -117 -33 -92 -16 -113 -70 -107 -103 -94 -124 -95 -154 -78 -122 -68 -131 -45 -94 -31 -62 -14 -79 -15 -56 12 11 25 35Z",
                                    grad(-66, -121, 8, 58, K, D36, K, D36, DARK),
                                    K,
                                    1.87,
                                )
                                draw(
                                    "M-107 77L-78 48 -98 78 -67 54 -88 31 -124 37 -86 19 -76 26 -96 -21 -90 -7 -122 -26 -145 -60 -123 -78 -127 -61 -116 -41 -75 -18 -101 -74 -87 -114 -73 -136 -68 -101 -89 -58 -81 -59 -70 -78 -52 -102 -42 -96 -53 -52 -26 -73 -45 -27 -34 12 -27 70Z",
                                    K,
                                )
                                quills(
                                    "M-99 24L-67 -1 -99 -47 M-64 -14L-91 -75 -80 -109 -69 -118 M-121 13L-103 -2 M-108 -38L-117 -82 M-63 -61L-32 -112 M-99 19Q-122 7 -137 -21",
                                    2.07,
                                    D90,
                                )
                                teeth((-71, -21), (-49, -34), 45, -133, 9, 1.67, K)
                    for i in (0, 1):
                        q.arm(i, 1)
                        q.shoulderblend(i)
                    q.collar()
                    q.faceart(
                        gaze=-0.59,
                        op=0.78,
                        fury=1.0,
                        pitch=-0.22,
                        smile=0.91,
                        mark=1.0,
                        power=0.66,
                        say=0.19 + 0.28 * v,
                    )
                    q.low(2)
            iris(s, q, -0.59, 0.78, 1.0, -0.22, 0.56, 23, 0.84, False)
            for i in (0, 1):
                flip = 1 - 2 * i
                with dyes(
                    ("030305", "0a0607", "38202a", "68383e", "9f5f56", "ffcfac"),
                    "fff5eb",
                    -1,
                    2.06,
                    0.079,
                    tonal=lambda x, y: np.clip(0.14 - 0.53 * y + 0.13 * x, 0.04, 0.53),
                    shine=0.82,
                ):
                    wristseal(ep[i], wake[i], 1.011 - 0.242 * v, v, flip)
                    with tr(*h[i], hs[i] * flip, angle0[i], hs[i]):
                        palmface(
                            t,
                            w,
                            (1.0 - 0.91 * w) if i == 1 else 0.15 + w * 0.79,
                            1 - v if i == 0 else 0.31,
                        )
    with plane(s, 3):
        ash(s, 34, 44, 3.4, size=1.76)
        fill(grad(10, 527, 4, 839, ("010005", 0), ("020106", 0.31)))
