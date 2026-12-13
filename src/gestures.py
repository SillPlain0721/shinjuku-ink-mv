"""人物与动作 ｜ 拳掌、手指分节、交指与弹指的轮廓。"""

import paint as p
from noir import K, WH, scratch
from paint import P, cl, clip, draw, grad, hatch, ip, sm, tr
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
    detail,
    etch,
    framevisible,
    inkfold,
    lightpen,
    quill,
    sl,
    slash,
    taper,
    teeth,
)


# Hand plates. Origin is the wrist joint. 0 degrees points up. Thumb is left on an open palm.
def handcolors(is_gojo=0):
    return (PAPER, D220, D140, D90, D36) if is_gojo else (D220, D200, D140, D90, D36)


def nail(x, y, s, a=0, sw=1, is_gojo=False):
    with tr(x, y, s * sw, a, s):
        draw(
            "M-4.6 -2.7Q-2.9 -5.7 2.74 -5L4.1 -4 4.82 1.8 3.4 4.72 .6 5.6 -3.61 4.1Z",
            grad(-4, 4, 3, -6, D140, D220, PAPER),
            D36,
            0.76,
        )
        sl("M-3 -3L-2 2 1 4 M2 -4L3 -3", WH, 0.79)
        slash((-3.81, 4.51), (2.59, 5.46), 1.7, 0.83, D36)
        taper((4.93, 2.96), (4.32, -5.1), 0.91, D90, 0.91, -0.83)
        if detail(1.31):
            slash((-3.91, 6.35), (0.2, 7.11), 0.58, 0.46, D36)
            slash((1.26, 1.98), (0.41, -3.07), -0.52, 0.36, D180)


def ridge(x, y, s=1, a=0):
    with tr(x, y, s, a):
        draw("M-8 1 Q-2 -1 7 -3 L4 -1 -4 2 -1 1 -7 3Z", DARK)
        sl("M-6 4L-1 3 3 3 M-7 -1L1 -3", D36, 0.71, 0.81)


def pelt(x, y, s, a=0):
    # Small creases above the dorsal wrist
    with tr(x, y, s, a):
        cuts((-14, 5, -10, -7, 1.17, -0.79), (4, 1, 8, -12, 1.13, 0.91), (-1, 3, 1, -5, 0.77))
        teeth((-16, 1), (-11, 4), 6, -64, 5, 0.71, D90, 0.76)


def crease(x, y, s=1, a=0):
    with tr(x, y, s, a):
        sl("M-8 -2Q-4 1 6 -1 M-7 2L-2 4 1 3 M-4 -3L1 -3", DARK, 0.81)
        scratch(2, -2, 4, 54, 5, 0.62, 0.8, -0.4)


def knuckle(x, y, s=1, a=0, is_gojo=False):
    with tr(x, y, s, a):
        draw("M-8 1L-2 -4 4 -3 7 0 4 4 -1 1 -8 4Z", D90, o=0.55)
        sl("M-7 0L-3 -4 3 -4 6 -1 M-7 5L-4 2 M6 1L4 4", DARK, 0.85)
        scratch(-7, 2, 6, 61, 6, 0.65, 1.55, -0.13)
        lightpen("M-5 -1L-2 -3 2 -2 M3 -1L5 0", 0.9)
        if is_gojo:
            teeth((-6, 2), (4, 4), 6, 75, 6, 1, D36, 0.92, 6)


def band(x, y, s=1, a=0, gojo=True):
    # Wrist insert in the close drawings. Arcs crossing the carpal joint
    # carry the hand side into the forearm; the sleeves end at the biceps.
    with tr(x, y, s, a):
        draw(
            "M-18 -3L-9 -6 -7 -3 13 -5 18 -3 18 7 20 13 18 21 5 23 8 15 -7 24 -8 18 -14 22 -19 10Z",
            grad(-17, -3, 20, 8, D110, D180, D220, D180, D90),
        )
        sl("M-19 -2L-17 11 -20 21 M19 -3L18 5 21 22", DARK, 1.42)
        cuts(
            (-18, 1, -1, 8, 1.44, 3),
            (-15, 6, -2, 11, 0.94, 2),
            (3, 5, 18, 1, 1.39, 2),
            (13, 3, 16, 21, 1.12, -2),
            (-7, -4, -9, 21, 1.23, -2),
        )
        teeth((-18, 7), (-14, 15), 9, -139, 6, 0.8, D36, 0.83)
        slash((-12, 9), (-3, 11), 1.93, 1.0, PAPER)


def spiritwrap(x, y, s=1, a=0, gojo=True):
    # wraps cross the wrist
    with tr(x, y, s, a):
        draw(
            "M-24 -3 Q-6 1 20 -8 L24 1 22 10 26 18 22 24 Q-4 34 -24 27 L-22 19 -26 13 -25 7Z",
            grad(-24, 0, 28, 0, DARK, D64, D36, DARK),
            DARK,
            1.47,
        )
        draw(
            "M-25 3L-4 7 14 1 22 -2 23 5 16 8 -5 5 -25 8 M-22 13L-11 13 21 10 22 13 -12 17 -22 20Z",
            D140,
        )
        draw("M-22 22L-18 20 -6 24 13 22 24 17 25 21 16 24 -13 27 -24 24Z", D64)
        sl("M-25 6L-12 9 7 4 18 3 M-23 19L-17 17 19 13 M-20 21L-11 25 14 23", DARK, 1.41)
        lightpen(
            "M-23 1L-11 3 -3 2 M-21 13L-17 13 M-22 16L-15 14 6 13 M24 17L14 21 M-21 23L-15 25", 1.03
        )
        teeth((-16, 2), (4, 1), 8, 108, 14, 0.78, DARK, 0.87)
        scratch(12, 12, 8, 75, 7, 0.87, 1, -0.6, D220, 0.74)


def hook(x, y, s, a, i, is_gojo=0):
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    with tr(x, y, s, a):
        draw(
            "M-7 -11L-5 -18 5 -17 10 -12 11 -3 10 8 7 15 2 18 -9 14 -11 11 -10 2Z",
            grad(4, -13, 1, 17, mid, hi, lo, shade),
            DARK,
            1.48,
        )
        draw(
            "M-10 6L-7 -5 -5 0 -4 -4 -6 -14 2 -17 -8 -10 -11 4 -8 10 -7 4 4 8 7 6 9 1 8 10 3 9 -1 6Z",
            shade,
            o=0.87,
        )
        sl(
            "M-6 -14L-3 -14 0 -16 4 -15 M-6 -8L-7 -2 -3 3 M8 -8L8 -3 M-7 2L-4 4 4 5 7 3 M-7 7L-4 7",
            DARK,
            0.82,
        )
        scratch(-9, -8, 6, 41, 6, 0.72, -0.15, 1.67)
        scratch(-7, 4, 5, 51, 8, 0.58, 1.38, 0.05)
        lightpen("M-4 -15L3 -16 7 -12 M8 -9L9 -2 M-4 2L2 3", 0.95)
        if is_gojo:
            draw("M-8 0L-3 1 2 4 6 2 5 7 -4 5Z", D36)
        nail(0, 12, 0.95, 174 - 6 * i, 1.25, is_gojo)


def fistplate(is_gojo=False, reverse=False, detached=False):
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    # three-quarter grip. first line of metacarpals sits at -55, tuck of last finger at -27
    q = draw(
        "M-21 12L-20 2 -30 -10 -36 -21 -35 -31 -39 -41 -38 -54 -32 -62 -27 -69 -25 -76 -20 -82 -10 -84 -3 -82 4 -86 16 -86 23 -81 30 -79 37 -72 37 -64 41 -61 42 -52 39 -37 36 -24 24 -3 21 5 22 15",
        grad(-31, -68, 21, -3, mid, hi, lo, shade),
    )
    sl(
        "M-21 12L-20 2 -30 -10 -36 -21 -35 -31 -39 -41 -38 -54 -32 -62 -27 -69 -25 -76 -20 -82 -10 -84 -3 -82 4 -86 16 -86 23 -81 30 -79 37 -72 37 -64 41 -61 42 -52 39 -37 36 -24 24 -3 21 5 22 15",
        DARK,
        2.05,
    )
    with clip(q):
        draw(
            "M42 -65L37 -52 36 -58 26 -29 30 -42 22 -38 13 -17 8 -13 11 -1 14 -10 17 -8 25 -23 22 -15 19 16 43 6Z M-40 -49L-18 -30 -16 -20 -20 -27 -8 -17 -3 -18 7 -23 6 -33 -2 -40 4 -47 8 -43 15 -45 18 -39 31 -38 38 -52 35 -42 17 -24 6 -17 -6 -10 -11 -11 -4 -5 -21 -10Z",
            shade,
            o=0.93,
        )
        inkfold("M-16 -52L34 -48 24 -39 16 -42 7 -36 5 -21 -5 -16 -8 -27 -16 -34 -34 -33Z")
        draw("M-17 8L-20 -8 2 -17 -9 -6 9 -12 -10 -1 -6 13Z", mid)
        quill(
            (30, -38, 12, -8, 4.3, -2),
            (26, -29, 19, -10, 1.2, -3),
            (-26, -14, -3, -6, 2, 1),
            (4, -19, 25, -29, 2.1, -2),
            (10, -14, 0, 14, 1.4, 1),
        )
        sl(
            "M-24 -15L-17 -9 -9 -7 M25 -23L21 -14 11 -5 M11 -16L0 -11 M8 -12L-1 -9 M15 -31L19 -34 25 -35",
            bk,
            1.04,
        )
        etch(12, -12, 15, -17, 8, 5, 12, 0.77)
        teeth((-8, -10), (-24, -15), 12, 57, 12, 0.78)
        if is_gojo:
            pelt(0, -2, 0.8, -16)
        lightpen("M-23 -12L-14 -5 -10 -5 M-6 -7L-1 -9 M17 -17L26 -31 M29 -31L34 -40")
    for i, (x, y, s, a) in reversed(
        list(
            enumerate(
                ((-17, -63, 1.13, 4), (4, -66, 1.1, 1), (22, -60, 0.964, 11), (33, -48, 0.83, 24))
            )
        )
    ):
        hook(x, y, s, a, i, is_gojo)
    if detached:
        draw(
            "M-37 -54L-31 -51 -26 -43 -24 -49 -18 -30 -12 -34 -8 -28 4 -24 -11 -11 -21 -12 -34 -22Z",
            grad(-34, -47, -10, -18, hi, lo, shade),
        )
        cuts((-28, -44, -5, -19, 2, -7), (-24, -34, -11, -21, 2.11, -3))
        teeth((-21, -32), (-13, -20), 10, 33, 8, 1.2)
        return
    # thumb over folded fingers
    q = draw(
        "M-30 -9L-37 -23 -39 -41 -34 -55 -19 -61 -9 -61 6 -54 10 -49 10 -44 5 -40 -8 -38 -16 -39 -14 -29 -15 -25 -10 -19",
        grad(-24, -59, -17, -23, hi, mid, lo, shade),
        DARK,
        1.63,
    )
    with clip(q):
        draw(
            "M-40 -29L-29 -45 -23 -44 -20 -47 -2 -42 10 -45 1 -36 -14 -38 -20 -23 -19 -28 -15 -21 -14 -4 -34 -12 -29 -15 -36 -23 -29 -25Z",
            shade,
            o=0.83,
        )
        sl(
            "M-34 -52L-28 -54 -19 -55 M-24 -45L-21 -47 -15 -46 M-32 -38L-27 -41 -23 -38 -20 -34 M-35 -27Q-29 -34 -24 -30 M-21 -39L-19 -29",
            bk,
            0.9,
        )
        crease(-11, -51, 0.76, 82)
        teeth((-18, -37), (-13, -19), 12, -132, 9, 0.87)
        hatch(-31, -40, 0.05, 1.63, 7, 10, 7, DARK, 0.7, 0.76)
        lightpen("M-34 -51L-29 -55 -18 -58 M-32 -45L-24 -49 M-14 -58L1 -54", 1.21)
        nail(1, -49, 1.12, 108, 1.12, is_gojo)
        if is_gojo:
            scratch(-37, -35, 8, -23, 6, 1.23, 0.6, 2.16)
    cuts(
        (-37, -23, -38, -52, 2, -3),
        (-24, -42, -11, -16, 2.34, -3),
        (10, -50, -1, -38, 1.5, -8),
        (-11, -24, 5, -19, 1.41, 3),
        (23, -15, 36, -25, 2, 0),
    )


def punchplate(is_gojo=False):
    # back and knuckles of a turning fist
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    draw(
        "M-33 -11 L-42 -28 -43 -36 -39 -45 -38 -62 -29 -70 -16 -68 -11 -52 10 -42 -10 -19 -22 -6Z",
        grad(-36, -57, -20, -16, mid, lo, shade),
        DARK,
        1.88,
    )
    draw("M-43 -29L-34 -39 -34 -51 -26 -61 -15 -35 -21 -21 -23 -6 -37 -19Z", shade)
    crease(-37, -34, 0.72, -24)
    scratch(-40, -34, 12, 54, 8, 0.94, 0.36, 1.68)
    q = draw(
        "M-22 13L-23 -2 -31 -16 -32 -26 -37 -53 -35 -63 -31 -73 -19 -82 -7 -80 0 -85 10 -85 18 -79 26 -77 34 -69 34 -60 39 -56 41 -47 37 -38 36 -30 31 -21 22 -2 20 10",
        grad(-39, -60, 40, -18, hi, mid, mid, lo, shade),
    )
    sl(
        "M-22 13L-23 -2 -31 -16 -32 -26 -37 -53 -35 -63 -31 -73 -19 -82 -7 -80 0 -85 10 -85 18 -79 26 -77 34 -69 34 -60 39 -56 41 -47 37 -38 36 -30 31 -21 22 -2 20 10",
        DARK,
        2.1,
    )
    with clip(q):
        draw(
            "M-34 -55L-25 -46 -16 -17 -18 -26 -11 -12 -5 -5 -10 -19 4 -48 -1 -27 3 -15 12 -48 9 -20 16 -30 15 -23 30 -50 27 -20 38 -60 39 -22 20 13 -15 12 -14 -3 -24 -17 -24 -12 -35 -24Z",
            lo,
        )
        draw(
            "M-31 -65L-20 -73 -16 -70 -14 -65 -8 -51 -11 -60 -3 -71 8 -71 16 -60 12 -65 15 -71 25 -62 26 -55 33 -62 36 -56 40 -67 17 -95 -23 -91 -37 -72Z",
            hi,
        )
        draw(
            "M40 -62L32 -47 31 -32 27 -25 28 -39 12 -11 7 -4 12 -8 4 12 23 7 30 -9 24 -4 42 -33 M0 -44L-7 -24 -6 -29 -11 -20 -6 -12 -5 -23 0 -33Z",
            shade,
        )
        cuts(
            (-31, -62, -13, -10, 2.57, -1),
            (-9, -72, -4, -31, 1.62, -4),
            (12, -67, 1, -1, 2.03, 7),
            (25, -57, 12, -9, 2.5, 4),
            (32, -47, 20, -11, 1.28, 1),
            (-14, -22, 3, 2, 1.55, 4),
        )
        quill(
            (-17, -57, -9, -17, 2.3, -4),
            (1, -59, -5, -18, 1.8, -4),
            (22, -54, 10, -15, 2.2, 2),
            c=PAPER,
        )
        for x, y, a, k in [
            (-22, -65, -26, 1.07),
            (-1, -68, -12, 1.11),
            (19, -62, 9, 0.98),
            (31, -51, 22, 0.84),
        ]:
            knuckle(x, y, k, a, is_gojo)
        sl(
            "M-33 -62L-25 -57 -21 -52 M-8 -75L-7 -68 -3 -65 M13 -73L14 -65 M27 -67L30 -61 27 -53 M-17 -17L-13 -12 -12 -7 M-27 -26L-22 -17 M19 -17L12 -5",
            D36,
            1.08,
        )
        etch(15, -15, 13, -26, 7, 12, 15, 0.85)
        scratch(-27, -28, 11, 45, 12, 0.9, 0.31, 1.41)
        lightpen(
            "M-33 -57L-32 -65 -27 -72 -19 -79 -8 -77 M-5 -76L1 -81 7 -81 M15 -77L22 -74 29 -67 M32 -45L30 -36 M-28 -41L-25 -30",
            1.2,
        )
        scratch(-4, -17, 9, -42, 5, 0.81, 0.31, 1.23, D36, 0.71, 392)
    quill(
        (-35, -47, -30, -23, 3.3, 1),
        (-26, -76, -35, -66, 2.2, 2),
        (16, -80, 22, -76, 2),
        (36, -56, 40, -44, 2, -1),
        (37, -32, 26, -12, 2.9, 0),
    )


def talon(x, y, s, a=0):
    return None


def digit(x, y, s, a=0, k=0, b=0, is_gojo=0, dorsal=0, i=1, claw=0):
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    with tr(x, y, s, a):
        # depth contraction of first, second and third phalanges
        f = cl(k, 0, 1)
        length = 64 - 44 * f**1.25
        y0 = -26 + 13 * f**2
        y1 = -45 + 32 * f**1.5
        y2 = -length
        dx = b * (1 + f * 1.5)
        w = 8.14 + (0.67 if is_gojo else 0.57)
        wt = w * (0.77 + 0.39 * f)
        wm = w * (0.9 + 0.23 * f)

        def pathd():
            return (
                P()
                .moveTo(-w - 0.93, 5)
                .quadTo(-w - 0.76, y0 * 0.47, -w + 1, y0 + 6)
                .lineTo(-w, y0 + 0.5)
                .lineTo(-w + 1.79, y0 - 5)
                .lineTo(-wm + dx * 0.43 - 0.9, y1 + 3)
                .lineTo(-wm + dx * 0.5, y1 - 2)
                .lineTo(-wt + dx - 0.61, y2 + 7)
                .quadTo(-wt + dx + 0.43, y2 - 1, dx - 1, y2 - 2)
                .quadTo(dx + wt, y2 - 1, dx + wt, y2 + 5)
                .lineTo(wm + dx * 0.48, y1)
                .lineTo(wm + dx * 0.37 - 0.62, y1 + 3)
                .lineTo(w + 0.6, y0 - 2)
                .lineTo(w + 0.8, y0 + 5)
                .quadTo(w - 1.45, y0 * 0.34, w + 0.92, 4)
            )

        q = draw(pathd(), grad(-w, -25, w, -28, mid, hi, mid, lo))
        with clip(q):
            draw(
                [
                    (w + dx, y2 - 1),
                    (dx + wt * 0.63, y2 + 9),
                    (dx - 1, y1 + 4),
                    (dx + 4, y1 + 2),
                    (0.5, y0 - 6),
                    (1.5, y0 + 0.7),
                    (-3, 2),
                    (w + 3, 9),
                    (w + 12, -80),
                ],
                lo,
                o=0.95,
            )
            draw(
                [
                    (-w - 1, y0 - 1),
                    (-1, y0 - 2),
                    (w + 1, y0 - 6),
                    (2, y0 + 1),
                    (1, y0 + 4),
                    (-w - 1, y0 + 2),
                ],
                lo,
                o=0.91,
            )
            draw(
                [(-w - 1, y0 + 7), (-w + 1, -4), (0, -6), (-3, -13), (6, -11), (w, 3), (-w - 2, 6)],
                mid,
                o=0.82,
            )
            if dorsal:
                ridge(0, y0 + 1, 0.79, 10)
                nail(dx, y2 + 7 - 2 * f, 1 + 0.24 * f, b, 1, is_gojo)
                if f < 0.7:
                    crease(dx * 0.45, y1, 0.71, 7)
            else:
                crease(0, y0, 0.78, -5)
                if f < 0.53:
                    ridge(dx * 0.5, y1, 0.74, 4)
                else:
                    nail(dx, y2 + 6, 1.12, 4 + b, 1, is_gojo)
            scratch(-w + 0.3, y0 + 2, 7, 53, 6, 0.7, 1.2, -0.27)
            scratch(w - 3, y1 + 1, 6, 124, 4, 0.57, 0.12, 1.21)
            cuts((-w + 0.8, -1, -w + 1, y0 - 1, 1.86, 2), (w + 1, y0, w * 0.8 + dx, y1, 1.81, 1))
            quill(
                (-w + 3, y0 + 5, -w + 1, -1, 1.24),
                (-w + 4, y1 + 2, -w + 2, y0 - 1, 1.46),
                (-wt + dx + 2, y2 + 5, -wt + dx + 1, y1, 1.31),
                c=PAPER,
            )
        sl(q, DARK, 1.58)
        if f > 0.36:
            draw(
                P()
                .moveTo(-wt + dx, y2 + 4)
                .quadTo(dx, y2 + 7 + f * 15, dx + wt, y2 + 3)
                .quadTo(dx, y2 + 7 + f * 21, -wt + dx, y2 + 4),
                DARK,
                o=cl((f - 0.36) * 3),
            )
        if is_gojo and claw > 0.04:
            talon(dx + 1, y2 + 1, max(0.1, claw), b * 2 - 4)


def thumb(x, y, s, a, is_gojo=0, dorsal=0, claw=0):
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    with tr(x, y, s, a):
        q = draw(
            "M-9 14 Q-18 3 -12 -13 L-13 -27 -11 -37 -9 -49 -6 -54 1 -55 5 -51 7 -40 6 -35 11 -26 11 -16 15 -4 11 4",
            grad(-13, -20, 9, -25, hi, mid, lo),
        )
        with clip(q):
            draw(
                "M5 -53L-2 -42 1 -31 -6 -37 -1 -30 2 -21 -2 -23 0 -20 0 -12 -8 -5 -2 -5 -3 4 -9 14 9 9 20 -17Z",
                shade,
                o=0.8,
            )
            draw("M-11 -13L-9 -25 -7 -16 -4 -28 0 -22 -2 -13 -7 -8 -5 0 -13 7Z", hi)
            crease(-2, -32, 0.95, -13)
            if dorsal:
                nail(-2, -46, 1.14, 7, 1.1, is_gojo)
            else:
                sl("M-8 -40L-7 -46 -4 -49 M-5 -35L-1 -36 4 -36", D90, 0.8)
            sl("M-8 -22L-4 -18 2 -16 M7 -25L7 -21 M-8 -8L-10 -5 -9 -1", D36, 1)
            scratch(-10, -28, 7, 63, 7, 0.65, 1.48, -0.45)
            scratch(6, -23, 8, 118, 7, 0.82, 0, 1.75)
            cuts((-10, -48, -12, -15, 1.66, 2), (5, -34, 9, -11, 2.23, -4), (2, -14, 12, -12, 1.4, -2))
            if is_gojo:
                scratch(-11, -16, 8, 83, 8, 1.31, 1.3, 0.44)
            lightpen("M-10 -19L-10 -24 M-9 -38L-7 -49 -3 -52 0 -52 M-10 -14L-11 -4", 1.35)
        sl(q, DARK, 1.71)
        if is_gojo and claw > 0.03:
            talon(-3, -54, claw, -4)


def palmplate(is_gojo=False, dorsal=False, spread=1, bend=0, claw=0, web=0):
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    if type(bend) in (tuple, list):
        bn = list(bend)
        if len(bn) < 5:
            bn.append(bn[0])
    else:
        bn = [cl(bend * m) for m in (1.1, 0.9, 1, 1.06, 1.18)]
    pts = (
        (-27, -63, 1.0, -4 - 16 * spread, 4),
        (-8, -69, 1.073, -1 - 3 * spread, 1),
        (11, -66, 0.986, 2 + 10 * spread, -2),
        (28, -56, 0.807, 6 + 23 * spread, -3),
    )
    th = (-32 + bn[0] * 11, -23 - bn[0] * 5, 1.04, -24 - 32 * spread + 49 * bn[0])
    if dorsal:
        thumb(*th, is_gojo, 1, claw)
    q = draw(
        "M-21 10Q-19 0 -24 -5 L-43 -19 -45 -31 -39 -39 -36 -53 -37 -67 -30 -71 -16 -68 -12 -78 0 -76 15 -74 22 -65 32 -63 37 -54 35 -35 29 -18 20 3 21 11",
        grad(-21, -65, 16, 3, mid, hi, mid, lo),
    )
    sl(
        "M-21 10Q-19 0 -24 -5 L-43 -19 -45 -31 -39 -39 -36 -53 -37 -67 -30 -71 -16 -68 -12 -78 0 -76 15 -74 22 -65 32 -63 37 -54 35 -35 29 -18 20 3 21 11",
        DARK,
        1.9,
    )
    with clip(q):
        draw(
            "M-37 -55L-32 -39 -24 -35 -14 -20 -12 -9 -15 -12 -14 -9 -22 -13 -11 -9 2 -15 -1 -10 16 -28 25 -42 34 -65 52 -13 12 15 -22 11 -49 -27Z",
            lo,
            o=0.88,
        )
        draw(
            "M-8 9L-16 -4 -11 -2 -12 -6 -4 -3 0 -9 6 -5 22 -28 19 -27 32 -43 26 -17 27 9Z",
            shade,
            o=0.84,
        )
        inkfold(
            "M-43 -30L-32 -39 -36 -51 -31 -48 -30 -62 -24 -58 -25 -42 -15 -25 -21 -31 -19 -17 -33 -27Z",
            c=lo,
        )
        etch(13, -8, 14, -28, 9, 6, 13, 0.63)
        teeth((-24, -13), (-11, -5), 10, 54, 10, 0.91)
        lightpen("M-41 -25L-35 -16 -27 -12 M-17 -7L-6 -5 M3 -11L15 -20 M19 -24L25 -36")
        if dorsal:
            draw(
                "M-24 -60L-11 -40 -5 -13 -26 -49 M-8 -65L-1 -30 -4 -37 -8 -50 M15 -61L8 -17 6 -38 M30 -55L13 -19 26 -38Z",
                lo,
            )
            cuts(
                (-27, -60, -11, -10, 1.45, -6),
                (-9, -63, -2, -8, 1.38, -2),
                (12, -62, 3, -8, 1.55, 2),
                (26, -51, 7, -6, 1.2, 2),
                (-28, -37, -27, -18, 1.32, 3),
            )
            quill(
                (-26, -54, -11, -13, 2.41, -4),
                (-9, -53, -2, -26, 2, -2),
                (9, -49, 4, -12, 1.7, 1),
                (24, -49, 12, -17, 2.21, 7),
                c=hi,
            )
            if is_gojo:
                pelt(-3, -19, 1.31, -8)
                pelt(3, -8, 0.92, -16)
        else:
            draw(
                "M-36 -44Q-14 -43 -8 -28L-2 -18 -7 -11 -22 -9 -39 -20 M-28 -59L-13 -48 6 -47 9 -50 25 -45 34 -49 19 -60 6 -56 -3 -60 -18 -57Z",
                lo,
            )
            cuts(
                (-38, -44, -5, -15, 2.01, -11),
                (-17, -31, -12, -18, 1.32, -3),
                (-34, -50, 13, -38, 1.67, -6),
                (-18, -48, 26, -55, 1.75, 9),
                (21, -41, 3, -17, 1.55, -6),
                (23, -37, 6, -14, 0.93, -7),
            )
            sl(
                "M-25 -58Q-19 -51 -12 -52 M-13 -43L2 -40 15 -43 M-2 -13L7 -19 M17 -45L21 -47 30 -46 M-16 -25L-12 -21 M-27 -16L-23 -12 -10 -11",
                bk,
                1,
            )
            scratch(-28, -51, 11, 51, 12, 0.82, 1.5, 0.38)
            scratch(-16, -33, 9, 3, 8, 0.9, 0.85, 1.61)
            cuts(
                (-17, -23, -14, -18, 1.07, -0.4),
                (6, -28, 21, -39, 1.04, -1.3),
                (-9, -42, 10, -45, 0.83, 0.76),
            )
            teeth((16, -44), (21, -35), 12, -44, 7, 0.67, D36)
    for j in (3, 2, 1, 0):
        x, y, s, a, b = pts[j]
        kf = bn[j + 1]
        if kf < 0.915:
            digit(x, y, s, a - 5 * web * (j - 1.25), kf, b, is_gojo, dorsal, j, claw)
            if dorsal:
                knuckle(x, y + 4, s * 0.89, a * 0.74, is_gojo)
            elif kf < 0.5:
                ridge(x, y + 3, 0.86 * s, a * 0.87)
        else:
            hook(x, y + 14, s, a * 0.62, j, is_gojo)
        if j != 0 and kf < 0.7:
            tx, ty = ip(pts[j - 1][:2], (x, y), 0.5)
            quill((tx, ty, tx * 0.83, ty + 13, 2.02, 2), (tx - 1, ty, tx - 5, ty + 8, 1.09, 0))
    if not dorsal:
        if 1052 <= p.F < 1068 and not is_gojo:
            with tr(
                th[0], th[1], 0.984, th[3] - (6 if p.F > 1054 else 3), 0.87 - 0.12 * sm(1055, 1062, p.F)
            ):
                thumb(0, 0, 1, 0, is_gojo, 0, claw)
        else:
            thumb(*th, is_gojo, 0, claw)
    if bn[0] > 0.64 and not dorsal:
        with tr(*th):
            nail(-2, -45, 1.12, 0, 1, is_gojo)
    if not dorsal:
        cuts((-41, -36, -20, -32, 1.72, -7), (-34, -25, -17, -10, 1.41, 2), (-22, -7, -17, 6, 1.7, 1))
    quill((-36, -56, -42, -35, 2.75, 1), (35, -52, 28, -19, 2.57, -2), (29, -21, 19, 3, 2, 0))


def crossplate(is_gojo=False, gap=0):
    # Crossed seal. Index over middle. Two fingertips can break apart.
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    digit(3, -63, 1.11, -4 + gap * 23, 0, -3, is_gojo, 0, 1)
    fistplate(is_gojo)
    draw(
        "M-33 -63L-32 -76 -18 -82 -5 -76 2 -74 8 -75 13 -65 11 -57 -10 -58 -22 -64 -30 -58Z",
        grad(-20, -76, -11, -60, mid, lo, shade),
    )
    sl("M-33 -60L-33 -72 -28 -77 M-3 -77L4 -69 9 -58 M1 -73L2 -66 M-13 -66L-8 -57", DARK, 1.22)
    digit(-21, -65, 1.17, 31 - gap * 45, 0, -4, is_gojo, 0)
    crease(-15, -68, 0.99, 1)
    scratch(-24, -63, 9, -31, 7, 0.84, 1.41, 0.31)


def pointplate(is_gojo=False, gap=0, doub=False, snap=False):
    hi, mid, lo, shade, bk = handcolors(is_gojo)
    fistplate(is_gojo, detached=snap)
    if doub:
        digit(4, -66, 1.16, 1 + gap * 21, 0, 3, is_gojo, 0, 1)
    digit(-19, -64, 1.13, -2 - gap * 8, 0, 3, is_gojo, 0, 0)
    draw("M-27 -72L-28 -61 -23 -58 -13 -61 -11 -70 -18 -74Z", mid)
    crease(-20, -65, 1.16, -15)
    teeth((-29, -68), (-28, -60), 12, 41, 6, 0.73)
    if snap:
        thumb(-32, -28, 1.02, -40 * gap - 34, is_gojo, dorsal=1)
        cuts((-36, -26, -19, -21, 1.75, -3), (-37, -41, -24, -17, 1.61, -7))


def gesture(
    x, y, s=1, a=0, kind="open", flip=1, is_gojo=0, spread=None, bend=None, claw=None, wrap=False
):
    if not framevisible(x, y, s * 182):
        return
    with tr(x, y, s * flip, a, s):
        if kind == "whip":
            release_hand(p.F)
        elif kind == "fist":
            fistplate(is_gojo)
        elif kind in ("punch", "backfist"):
            punchplate(is_gojo)
        elif kind in ("point", "two", "snap"):
            pointplate(is_gojo, spread or 0, kind == "two", kind == "snap")
        elif kind in ("sign", "cross"):
            crossplate(is_gojo, spread or 0)
        else:
            sp, cr, clw = {
                "curl": (0.52, (0.47, 0.27, 0.39, 0.62, 0.88), 0.09),
                "talon": (1, (0.26, 0.22, 0.3, 0.48, 0.68), 0.92),
                "grip": (0.27, (0.58, 0.57, 0.78, 0.94, 0.98), 0.66),
                "open": (0.88, 0, 0),
                "flat": (0.035, 0, 0),
                "cast": (0.91, (0.35, 0.06, 0.21, 0.72, 0.91), 0.34),
                "drop": (0.13, (0.25, 0.23, 0.38, 0.48, 0.61), 0),
                "back": (0.69, 0, 0),
                "reach": (0.96, (0.16, 0, 0.07, 0.22, 0.38), 0.6),
                "guard": (0.23, (0.21, 0.02, 0.1, 0.2, 0.33), 0.19),
            }.get(kind, (0.5, 0, 0))
            palmplate(
                is_gojo,
                kind in ("back", "drop", "reach", "guard"),
                sp if spread is None else spread,
                cr if bend is None else bend,
                clw if claw is None else claw,
            )
        if wrap and not is_gojo:
            from regalia import wristink

            wristink(0, 8, 1.0)


def release_hand(t):
    # Pronation at the end of the cast. The outer edge of the hand is nearest
    # the camera. Three fingertips overlap as the index sweeps past the thumb.
    fan = sm(1281.25, 1284.8, t)
    kick = sm(1279.75, 1281.35, t) * (1 - fan)
    with tr(0, 2, 0.98, 3 + 6 * kick, 1.02):
        # flexing thumb
        with tr(13, -19, 1.01, 10 + 15 * kick - 3.8 * fan, 0.82):
            draw(
                "M-11 16L-9 -20 2 -37 13 -46 20 -60 21 -72 25 -81 32 -84Q39 -82 38 -73L36 -55 33 -47 32 -39 22 -18 12 1 4 9Z",
                grad(3, -57, 30, -31, D140, D220, D140, D36),
                DARK,
                1.86,
            )
            draw("M9 -13L18 -39 24 -55 22 -53 26 -71 29 -74 30 -53 27 -46 20 -27 16 -17Z", D90)
            sl("M22 -59L29 -57 35 -61 M23 -54L30 -52 M15 -31L25 -32 M18 -20L23 -24", K, 1.06)
            nail(31, -76, 0.91, -1, 1, True)
            teeth((28, -43), (20, -21), 8, -152, 9, 0.84)
        # little finger peeks from the shadow of the hand
        with tr(-2, -44, 1, 4 - 3 * fan):
            draw(
                "M-2 3L25 -4 30 -21 28 -32 31 -48 30 -57 29 -67 24 -71 19 -68 14 -60 13 -32 8 -23 5 -15Z",
                D90,
                K,
                1.57,
            )
            sl("M15 -40L24 -44 M19 -29L27 -34 M14 -54L22 -58", D36, 1.02)
            nail(24, -65, 0.94, 7, 0.93, True)
            talon(24, -69, 0.38, 8)
        # back, heel and tendons
        draw(
            "M-21 9L-23 -13 -26 -32 -22 -59 -24 -69 -16 -81 -15 -90 -10 -96 16 -92 23 -81 25 -68 20 -46 21 -31 17 -8 19 5 13 9 3 6 -8 10Z",
            grad(-22, -36, 18, -43, D220, PAPER, D180, D140, D64),
            K,
            1.61,
        )
        draw(
            "M-19 0L-22 -13 -24 -41 -17 -57 -11 -37 -10 -71 -2 -52 1 -27 -5 -1 -4 -28 -9 -32 -13 -10Z M15 6L8 -11 6 -44 9 -65 11 -25 19 -58 19 -16Z",
            D110,
        )
        draw(
            "M16 -31L19 -66 23 -71 19 -46 20 -29 15 -15 M-17 -11L-23 -31 -17 -55 -20 -27 -13 -18Z", D36
        )
        cuts(
            (-18, -7, -22, -35, 1.46, 3),
            (-12, -8, -16, -56, 1.42, -3),
            (-6, -7, -9, -65, 1.13, -4),
            (4, -21, 3, -70, 1.26, -3),
            (13, -14, 16, -51, 1.25, 3),
        )
        pelt(-9, -16, 0.88, -17)
        teeth((18, -20), (20, -50), 11, -149, 13, 0.79)
        # offset distal joints, slightly dissimilar finger lengths and direction
        for i, (x, y, z, r) in enumerate(
            ((11, -65, 0.891, 2), (-3, -69, 1.0, -1), (-16, -61, 0.888, -3))
        ):
            with tr(x, y, z, r + (i - 1) * (-9 * kick + 2 * fan) + 2.1 * fan):
                draw(
                    "M-9 5L-12 -8 -9 -19 -8 -33 -7 -44 -3 -55 -1 -66 3 -70 9 -69 13 -64 13 -54 10 -39 11 -33 7 -20 8 -9 5 -1 2 4Z",
                    grad(-8, -30, 9, -31, D220, D220, D180, D110, D64),
                    K,
                    1.39,
                )
                draw(
                    "M-7 -2L-5 -16 -7 -17 -4 -29 0 -41 -1 -47 6 -58 1 -41 3 -39 2 -33 -1 -16 -5 -13Z",
                    D140,
                )
                sl(
                    "M-9 -15L-2 -19 6 -17 M-4 -32L4 -36 10 -33 M-4 -51L5 -49 10 -52 M-10 -6L-6 -11 -7 -14 M2 -20L4 -29 M-4 -37L2 -39",
                    K,
                    1.04,
                )
                nail(6, -64, 1.02, 12, 0.92, True)
                talon(7, -67, 0.43, 22)
                teeth((6, -29), (9, -37), 8, -151, 5, 0.83)
                lightpen("M-10 -7L-6 -30 M-5 -38L-1 -53", 1.22)
        sl("M-13 -57L-9 -61 -4 -58 M-3 -63L4 -68 6 -61 M8 -55L14 -58", D36, 1.15)
        lightpen("M-20 -4L-25 -27 -23 -51 M-21 -53L-19 -66 M8 -19L6 -31", 1.64)
