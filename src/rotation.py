"""人物与动作 ｜ 耳廓局部墨线。"""

from noir import K, WH
from paint import draw, grad, tr
from pencil import D140, D200, D64, D90, sl, slash, teeth
from sightline import absent as occlude, light_eyes as glass, pupil, turn as refer

__all__ = ["earlobe", "occlude", "glass", "pupil", "refer"]


def earlobe(x, y, z, h):
    with tr(x, y, 0.82 + 0.19 * z, 6 - 14 * z, 1):
        draw(
            "M-10 1 Q2 -14 11 -10Q19 -6 15 7 Q12 18 4 25L-5 27 -9 22 -11 9Z",
            grad(7, -8, -4, 23, D200, D140, D90),
            K,
            1.4,
        )
        draw("M-7 2 L0 -5 7 -6 10 -3 6 -2 0 9 3 13 -3 21 -11 20Z", D64)
        sl("M-5 3Q5 -8 9 -2 M5 4L0 9 2 15 -3 19 M5 15L10 6 M-6 25L3 22", K, 1.03)
        slash((-2, 0), (8, -4), -2, 1.57, WH)
        teeth((0, 7), (10, 2), 10, 116, 5, 1.1)
