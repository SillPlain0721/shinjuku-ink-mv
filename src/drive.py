"""人物与动作 ｜ 关节和手背的附加明暗。"""

from gestures import handcolors
from math import sin
from noir import K, WH
from paint import angle, cl, clip, dist, draw, grad, mix, tr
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
    join,
    lightpen,
    sl,
    slash,
    teeth,
)


def knuckled(gojo=True, twist=0, grip=0.5):
    # Reverse of an oncoming fist, tendons and thumb-joint, strong local perspective.
    high, middle, under, shadow, ink = handcolors(gojo)
    with tr(0.5, -1, 1, twist, 0.99):
        base = draw(
            "M-27 13 L-25 1 -31 -5 -41 -11 Q-48 -16 -51 -29 L-48 -47 -43 -58 -24 -72 9 -67 31 -51 44 -27 37 -16 26 -8 23 5 20 13Z",
            grad(-28, -57, 27, -11, middle, under, shadow, DARK),
            DARK,
            2.13,
        )
        with clip(base):
            draw(
                "M-32 3L-42 -20 -22 -10 -21 -14 -12 -6 -17 -16 -9 -12 6 -36 9 -26 21 -38 41 -22 24 -11 17 -10 8 -6 6 4 2 -3 -11 1 -15 6 -24 0 -28 13Z",
                shadow,
            )
            slash((-29, -36), (-8, 7), 3, 2, K)
            slash((9, -12), (26, -9), 4, 1.49)
            teeth((-18, -7), (14, -11), 16, -135, 11, 1.04, K)
            teeth((-19, -7), (8, -14), 11, 75, 10, 1.13, D110)
            cuts(
                (-27, -22, -16, -2, 1.23, 5),
                (-21, -6, -3, -4, 1.24, -2),
                (-15, 6, 9, -3, 1.12),
                (-14, 0, -1, -2, 0.92),
                c=D110,
            )
        for j in (3, 2, 1, 0):
            x, y, a, r = [
                (-32, -61, -7, 1.02),
                (-9, -65, -2, 1.14),
                (15, -60, 6, 1.09),
                (35, -50, 15, 0.93),
            ][j]
            with tr(x, y, r, a + grip * (j - 1.5) * 3, r):
                q = draw(
                    "M-11 0Q-13 -13 -8 -17L-4 -20 6 -19 11 -16 13 -5 12 4 11 7 10 24 5 31 -3 32 -12 25 -14 16 -13 4Z",
                    grad(-1, -20, 0, 34, high, middle, under, under, shadow, D36),
                    K,
                    1.71,
                )
                with clip(q):
                    draw("M-12 -10L-6 -15 3 -17 8 -14 11 -3 9 -1 4 -4 -4 -5 -11 3Z", high)
                    draw(
                        "M13 -18L7 -8 8 -1 3 5 5 7 -6 12 -3 10 -11 11 -7 0 -14 -3 -15 29 12 31Z",
                        shadow,
                        o=0.82,
                    )
                    draw("M14 -6L7 11 -4 11 2 13 -13 17 -8 21 5 19 1 24 5 26 -3 31 12 39Z", DARK)
                    draw("M-9 9 L-3 4 4 3 9 6 3 7 -6 10 -8 13Z", high)
                    sl(
                        "M-10 -8L-8 -14 -6 -15 M2 -14L5 -12 M-11 0L-5 -3 0 -2 M7 1L10 -3 M-9 6L-5 4 M-8 8L-4 6 M4 11L9 9 M-6 19L5 16",
                        DARK,
                        1.0,
                    )
                    slash((-12, 7), (8, 4), -5, 1.46)
                    slash((-6, 13), (10, 7), 1, 1.43)
                    slash((-4, -6), (12, -2), 2.1, 0.79, D90)
                    teeth((-9, 12), (8, 10), 10, 125, 8, 0.95)
                    if detail(0.83):
                        teeth((-9, -15), (-9, 0), 8, -49, 6, 0.76, D90, 0.91, 34 + j)
                        teeth((7, 6), (11, -6), 6, 116, 8, 0.84, DARK)
                        teeth((-3, 2), (11, -3), 7, -42, 6, 0.75, D64, 0.89)
                        etch(-5, 18, 6, 3, 5, 7, 4, 0.91, D36)
                    lightpen("M-12 -6L-9 -15 -4 -17 6 -16 M-11 5L-7 1 M1 -10L6 -8 M9 -9L11 -6", 1.32)
                cuts(
                    (-13, 9, -6, 26, 2.46, 4), (12, -6, 11, 12, 1.27, -2), (-10, -18, 5, -20, 1.06, -2)
                )
        # thumb crossing middle and index finger in foreshortening
        q = draw(
            "M-47 -48 Q-48 -40 -30 -36 L-21 -39 -10 -39 3 -44 11 -42 16 -38 16 -32 12 -27 1 -24 -4 -24 -19 -18 -29 -15 -39 -17 -50 -26 -52 -35Z",
            grad(-31, -41, -21, -16, high, middle, under, shadow),
            DARK,
            1.81,
        )
        with clip(q):
            draw(
                "M-51 -35Q-36 -24 -30 -28L-17 -25 -22 -29 -11 -27 6 -32 18 -36 16 -22 -25 -10 -44 -14Z",
                shadow,
            )
            draw("M-43 -35L-36 -35 -29 -32 -23 -36 -14 -36 -19 -33 -12 -34 -27 -29 -37 -29Z", high)
            cuts(
                (-21, -37, -16, -26, 1.71, -2),
                (-24, -34, -21, -27, 1.14, -1),
                (-46, -37, -24, -28, 1.32, 9),
                (-12, -36, -14, -29, 0.87, -2),
                (-12, -23, -3, -31, 1.21, -2),
            )
            with tr(-3, -37, 0.88, -11):
                draw("M0 0L9 -3 15 -1 17 6 6 9 2 9 -1 5Z", middle, K, 1.08)
                slash((1, 1), (13, 0), -2, 1.49, WH)
                slash((5, 7), (16, 4), 2.0, 1.31, D64)
            teeth((-31, -19), (-12, -25), 9, -114, 11, 0.94, K)
            lightpen("M-48 -35L-44 -39 M-22 -37L-15 -38 -5 -39 M0 -41L6 -42 11 -41", 1.0)
        if gojo:
            teeth((-31, -17), (-12, -21), 12, 147, 7, 1.23, D36)
            cuts(
                (2, -19, 33, -30, 2.8, 2),
                (-5, -13, 33, -21, 2.03, 4),
                (-45, -28, -32, -24, 1.77, 2),
                c=K,
            )


def knick(u, v, s, hand, d, is_gojo, seg):
    a = angle(u, v.e)
    b = angle(v.e, v.w)
    l = dist(v.e, v.w)
    # overlapping fist projects across the arm, with no circular wrist

    r = hand
    if seg in (0, 2, 3):
        side = v.flip or d
        with tr(*v.w, r * side, v.ang(), r):
            knuckled(is_gojo, v.tw * 0.25)
            if not is_gojo:
                from regalia import wristink

                wristink(0, 12, 1.0)


def plated(u, v, h, d, is_gojo):
    # lay a long wedge over the connected elbow and wrist on incoming punches

    e, w = v.e, v.w
    s = v.scale
    rx = 1 if is_gojo else 0.8
    g = dist(e, w)
    ang = angle(e, w)
    r0 = 26 * h
    r1 = 23 * s
    with tr(*e, 1.0, ang - 90):
        # upper and lower edges turn differently
        r2 = mix(r0, r1, 0.41)
        k = g * 0.62
        shape = draw(
            join(
                (-r0, -2),
                (-r0 * 0.65, -r0 * 0.86, 0, -r0 * 0.89),
                (r0 * 0.95, -r0 * 0.72, r0 + 5, 6),
                (r2 * 1.32, 0.32 * g, r1, g),
                (r1 - 3, g + 9),
                (-r1 + 5, g + 11),
                (-r2 * 1.56, k, -r0, 0.16 * g),
            ).close(),
            grad(
                -r2,
                0,
                r2,
                g * 0.4,
                *([D64, D90, D180, D220, D140, D64] if is_gojo else [D64, D90, D180, D200, D140, D64]),
            ),
            DARK,
            2.2,
        )
        with clip(shape):
            for sign in (-1, 1):
                with tr(0, 0, sign, 0, 1):
                    draw(
                        join(
                            (r0 * 0.54, -r0 * 0.88),
                            (r2 * 0.77, g * 0.08),
                            (r2 * 0.21, g * 0.32),
                            (r2 * 0.49, g * 0.23),
                            (r2 * 0.51, g * 0.52),
                            (r1 * 0.87, g * 0.29),
                            (r1 * 0.42, g * 0.82),
                            (r1 * 0.77, g * 0.69),
                            (r1 * 0.58, g),
                            (2 * r1, g),
                            (1.62 * r0, -r0),
                        ),
                        D36,
                    )
                    for i in range(7):
                        y = g * (0.41 + 0.114 * i)
                        slash(
                            (r0 * (0.2 + sin(i * 11) * 0.31), -2 + r0 * 0.5 * sin(4.81 * i)),
                            (r1 * 0.9, y),
                            -4.0 + 4 * sin(i * 6.36),
                            1.92 if i % 3 else 2.7,
                            DARK if i % 3 else D220,
                            0.93,
                        )
                    teeth((r0 * 0.69, 6), (r2 * 0.77, k), r0 * 0.45, 67, 17, 0.96, K)
            if not is_gojo:
                from regalia import lowerink

                with tr(0, 0, cl(s, 0.7, 1.98), 0, g / 146):
                    lowerink(0.45)
        slash((-r0, -4), (-9, -r0 * 0.84), -r0 * 0.55, 1.82, PAPER)
