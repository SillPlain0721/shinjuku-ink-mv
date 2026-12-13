"""第 6 幕 ｜ 玻璃幕墙追逐。"""

import random
from afterglow import gojo_half
from altitude import curvedspine, wardplan
from blocking import gojo_pose, sukuna_pose, dragink, keyact, shiftarm
from celluloid import dust, dyes, gradekey, windline
from choreo import pose, put
from lens import cel, plane
from manifest import sweepink
from math import cos, floor, sin
from paint import blade, clip, draw, fill, glow, grad, ip, mix, off, oval, pulse, seg, sm, tr
from pavement import plumetrail
from pencil import sl
from portent import disintegrate
from summon import avatar
from weather import cloud, halo, iceflare, mount, texturize


def curtain(
    s, x=631, y=133, rot0=0, zw=1.0, ratio=1.0, advance=0, white=0, sky0=0, mirror=False, key=None
):
    # x/y are the page vanishing point; all uprights meet at this point.
    # y0 is the end of the visible building.
    s.midblur = 1.1
    with plane(s, 1):
        with tr(x, y, zw, rot0, zw):
            distant = 104 * ratio
            near = 1671.0
            cs = key or ("030610", "0c1623", "192331", "283341", "445465", "83959c")

            def at0(v, dep):
                return v * dep, dep

            bounds = [
                at0(n, k) for n, k in ((-8.1, distant), (7.57, distant), (7.57, near), (-8.1, near))
            ]
            # Keep broad reflected areas detached from the narrow recesses of the mullions
            r0 = draw(
                bounds, grad(-91, distant, 122, 791, cs[1], cs[3], cs[2], cs[1], cs[2]), cs[0], 5.7
            )
            with clip(r0):
                if mirror:
                    fill(
                        grad(
                            -469,
                            113,
                            583,
                            453,
                            ("fffeff", 0.0),
                            ("efffff", 0.01),
                            ("e3eff7", 0.41),
                            ("fffefc", 0.97),
                            ("f3ffff", 0.46),
                        )
                    )
                else:
                    fill(
                        grad(
                            -348,
                            89,
                            839,
                            138,
                            ("00010d", 0.11),
                            ("030309", 0.22),
                            ("dde5f3", 0.14),
                            ("365475", 0.03),
                        )
                    )
                # Nonrepeating office bank values; the scale contracts with distance.
                rng = random.Random(819)
                gap = 0.183
                a0 = floor(advance)
                for m in range(-2, 29):
                    i = m - a0
                    depth0 = distant * 1.178 ** (m + advance - a0)
                    if depth0 > 1381:
                        break
                    a = depth0
                    b = depth0 * 1.178
                    if b < distant:
                        continue
                    for xx in range(-31, 32):
                        u = (xx + 0.31) * gap
                        v = u + gap
                        if min(abs(u), abs(v)) * a > 1247:
                            continue
                        rng.seed(1727 + i * 612 + xx * 31)
                        if rng.random() < 0.44:
                            draw(
                                [at0(u, a), at0(v, a), at0(v, b), at0(u, b)],
                                rng.choice((cs[0], cs[5], cs[3], cs[1])),
                                o=rng.uniform(0.031, 0.146),
                            )
                    th = a / 259
                    seg(*at0(-7.36, a), *at0(7.36, a), cs[0], max(0.9, th * 1.58))
                    seg(
                        *at0(-7.36, a + 1.47 * th),
                        *at0(7.36, a + 1.47 * th),
                        cs[5],
                        max(0.5, th * 0.78),
                        0.67,
                    )
                    if not i % 6:
                        draw(
                            [at0(-8, a), at0(8, a), at0(8, a + 6.1 * th), at0(-8, a + 6.1 * th)],
                            cs[0],
                            o=0.97,
                        )
                for j in range(-39, 40):
                    l = (j + 0.31) * gap
                    a = distant
                    b = near
                    col0 = cs[0]
                    draw(
                        [at0(l - 0.002, a), at0(l + 0.003, a), at0(l + 0.003, b), at0(l - 0.002, b)],
                        col0,
                        o=0.84,
                    )
                    seg(*at0(l + 0.004, a), *at0(l + 0.004, b), cs[-1], 1.3, 0.49)
                    if j % 7 == 4:
                        wid = 0.038 * (1.071 + 0.28 * abs(l))
                        draw(
                            [at0(l - wid, a), at0(l + wid, a), at0(l + wid, b), at0(l - wid, b)],
                            grad(*at0(l - wid, 401), *at0(l + wid, 401), cs[3], cs[4], cs[5], cs[3]),
                            cs[0],
                            3.01,
                        )
                        draw(
                            [
                                at0(l + wid, a),
                                at0(l + wid * 1.31, a),
                                at0(l + wid * 1.31, b),
                                at0(l + wid, b),
                            ],
                            "040608",
                            o=0.91,
                        )
                        seg(*at0(l - wid, a), *at0(l - wid, b), "dee4e8", 2.37, 0.68)
                        if mirror:
                            seg(*at0(l + 0.011, a), *at0(l + 0.011, b), "ffffff", 4.7, 0.48)
                if white:
                    fill("f7f4fa", white)
                if sky0:
                    glow(383, 261, 623, "92baff", sky0, 291)
                texturize(s, 0.21, 728)
            seg(*bounds[0], *bounds[1], cs[0], 5.67)
            seg(*off(bounds[0], 0, -4), *off(bounds[1], 0, -4), cs[-1], 4.61)


def longdrop(s, x=671, y=82, aa=-7.0, z=1.0, shift=0.0, dy=0.0, roll=1.0):
    s.bgblur = 3.1
    with plane(s, 0):
        fill("0f1320")
        with tr(691 + shift, 377 + dy, 1.26, aa):
            mount(wardplan(), -1196, -1196, 2392 / 2880.0)
            fill("c6d3dd", 0.21)
            glow(-102, 149, 729, "ecf8f4", 0.27, 514)
            glow(-573, 104, 511, "e1f2ff", 0.37)
    curtain(s, x, y, aa, z, roll, s.F * 0.15, 0, 0.11, False)


def bluescreen(s, x=481, y=142, aa=3.0, z=1.0, shift=0.0, a0=1.0, mirror=True, sunset=0):
    with plane(s, 0):
        fill(grad(-47, -102, 203, 621, "01092a", "0d3375", "1863ac", "91c8e2", "f7fbfa"))
        glow(1266, 284, 679, "f7f9fb", 0.93, 371)
        if sunset:
            glow(1244, 138, 719, "ffb89f", sunset)
        dust(s, 88, 63, 0.71, 0.96, 0.33, "f6f8ff", 1.1, -14)
    curtain(s, x, y, aa, z, a0, shift, 0.0, 0.084, mirror)


def gojo_chase(t):
    # The hand on the left takes the weight; right sleeve remains empty.
    return pose(
        2443,
        gojo_pose(
            (619, 327, 0.693, 0.54, 684, 477, -39),
            (665, 277, 9, 0.42, 1.03),
            (507, 334, 559, 245, 1.0, 45, "guard", 2),
            (773, 418, 814, 453, 1.0, 163, "drop", 2),
            (839, 466, 946, 592, 8, 1.13, 1, 1.19),
            (752, 591, 657, 647, 25, 1.04, 1),
            twist=2,
            seat=0.31,
            wind=-51,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2446,
        gojo_pose(
            (576, 314, 0.517, 0.36, 612, 428, -26),
            (592, 263, 14, 0.46, 1.04),
            (484, 318, 526, 223, 0.97, 26, "fist", 2),
            (705, 367, 742, 473, 1.0, 137, "drop", 1),
            (728, 399, 795, 514, 15, 1.03, 1, 1.13),
            (681, 534, 612, 603, -21, 0.91, 1),
            twist=4,
            seat=0.12,
            wind=-87,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2449,
        gojo_pose(
            (533, 285, 0.453, 0.29, 568, 389, -23),
            (545, 247, 2, 0.37, 1.09),
            (499, 222, 538, 167, 0.98, 31, "guard", 2),
            (655, 347, 743, 277, 1.0, 133, "fist", 2),
            (676, 393, 723, 488, -4, 1.09, 1, 1.27),
            (616, 484, 578, 535, 17, 0.91, 1),
            twist=7,
            seat=0.16,
            wind=-44,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2452,
        gojo_pose(
            (516, 293, 0.424, 0.34, 588, 399, -17),
            (539, 261, 16, 0.49, 1.03),
            (472, 239, 543, 213, 1.01, 73, "grip", 2),
            (637, 365, 738, 368, 0.94, 133, "drop", 2),
            (669, 407, 721, 498, -11, 1.13, 1, 1.16),
            (611, 488, 614, 542, 13, 1.0, 1),
            twist=-2,
            seat=0.24,
            wind=9,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2454.63,
        gojo_pose(
            (663, 359, 0.579, 0.23, 658, 476, 7),
            (691, 329, 27, 0.51, 1.11),
            (589, 325, 604, 224, 0.97, -11, "guard", 1),
            (791, 408, 852, 486, 0.92, 179, "drop", 2),
            (772, 491, 761, 611, 7, 1.06, 1, 1.12),
            (666, 582, 606, 701, 7, 1.0, 1),
            twist=31,
            seat=0.14,
            wind=-91,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2457,
        gojo_pose(
            (651, 365, 0.653, 0.34, 632, 507, 13),
            (703, 341, 32, 0.43, 1.09),
            (528, 412, 555, 329, 0.98, 24, "grip", 0),
            (814, 421, 895, 459, 1.0, 117, "fist", 2),
            (757, 538, 735, 657, 13, 1.11, 1, 1.18),
            (609, 624, 567, 696, 7, 1.0, -1),
            twist=16,
            seat=0.17,
            wind=71,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2466,
        gojo_pose(
            (593, 316, 0.679, 0.53, 568, 471, 23),
            (629, 277, 13, 0.71, 1.13),
            (470, 397, 515, 318, 1.0, 41, "fist", 0),
            (799, 419, 874, 476, 1.0, 148, "drop", 2),
            (726, 497, 699, 638, 8, 1.16, 1, 1.16),
            (561, 597, 511, 690, 3, 1.09, -1),
            twist=27,
            seat=0.31,
            wind=97,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2469.5,
        gojo_pose(
            (579, 327, 0.714, 0.43, 544, 478, 11),
            (611, 286, 7, 0.67, 1.14),
            (461, 386, 517, 326, 1.04, 41, "fist", 0),
            (747, 439, 835, 548, 1.0, 136, "fist", 2),
            (714, 513, 697, 661, 14, 1.15, 1, 1.18),
            (531, 612, 454, 707, 9, 1.0, -1),
            twist=17,
            seat=0.32,
            wind=113,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2470.53,
        gojo_pose(
            (482, 362, 0.82, 0.49, 408, 553, 23),
            (522, 314, 32, 0.84, 1.09),
            (342, 429, 366, 344, 1.0, 15, "guard", 0),
            (677, 505, 748, 631, 1.0, 137, "drop", 2),
            (578, 577, 562, 736, 21, 1.17, 1, 1.23),
            (397, 696, 287, 759, 21, 1.0, -1),
            twist=24,
            seat=0.14,
            wind=146,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2472,
        gojo_pose(
            (112, 694, 1.36, -0.21, 51, 972, 29),
            (194, 601, 39, 0.48, 1.11),
            (-91, 621, 14, 413, 1.0, 31, "grip", 0),
            (389, 721, 461, 872, 1.0, 142, "drop", 2),
            (-54, 1146, -265, 1451, 23, 1.19, -1, 1.27),
            (384, 1137, 598, 1273, -3, 1.0, 1),
            twist=18,
            seat=-0.09,
            wind=133,
            back=True,
            rag=0.89,
            tail=False,
        ),
        2473.52,
        gojo_pose(
            (-219, 1211, 1.93, -0.42, -516, 1559, 24),
            (-36, 1125, 41, 0.24, 1.14),
            (-501, 1063, -309, 817, 1.02, 46, "fist", 0),
            (92, 1447, 187, 1663, 1.0, 138, "drop", 2),
            (-283, 1847, -496, 2191, 4, 1.13, -1),
            (-163, 1988, 96, 2152, 9, 1.0, 1),
            twist=27,
            seat=-0.13,
            wind=141,
            back=True,
            rag=0.89,
            tail=False,
        ),
        f=t,
        flow=0.69,
        drag=0.21,
        lead=0.17,
    )


def chaseguardian(t):
    return pose(
        2443,
        gojo_pose(
            (832, -746, 1.11, -0.62, 961, -462, -23),
            (773, -719, 26, -0.71, 1.31),
            (621, -589, 608, -442, 1.0, 179, "fist", 2),
            (1097, -759, 1126, -583, 1.1, 179, "punch", 0),
            (821, -266, 779, -47, 13, 1.1, -1),
            (1097, -243, 1103, -57, 7, 1.0, 1),
            twist=-26,
            wide=1.16,
        ),
        2445,
        gojo_pose(
            (796, 46, 1.01, -0.51, 920, 267, -17),
            (749, 76, 28, -0.61, 1.24),
            (694, 259, 799, 431, 1.0, 171, "fist", 2),
            (1029, 23, 1044, 177, 1.04, 176, "fist", 0),
            (891, 457, 789, 563, 46, 1.0, -1),
            (1061, 441, 1111, 538, 12, 1.0, 1),
            twist=-16,
            wide=1.13,
        ),
        2447,
        gojo_pose(
            (817, 169, 0.928, -0.48, 900, 349, 1),
            (802, 223, 17, -0.43, 1.24),
            (752, 351, 811, 514, 1.0, 169, "fist", 2),
            (1013, 106, 1047, 211, 1.0, 157, "punch", 0),
            (763, 499, 855, 426, 77, 1.0, -1, 1.23),
            (1088, 450, 1167, 385, 1, 1.0, 1, 1.31),
            twist=-21,
            wide=1.22,
            wind=-61,
        ),
        2451,
        gojo_pose(
            (781, 202, 0.821, -0.59, 822, 377, -8),
            (735, 246, 18, -0.66, 1.19),
            (751, 394, 788, 494, 1.14, 169, "fist", 2),
            (963, 167, 994, 286, 0.97, 163, "punch", 0),
            (738, 535, 794, 452, 91, 1.1, -1, 1.23),
            (984, 425, 1086, 373, 21, 1.0, 1, 1.11),
            twist=-11,
            wide=1.17,
            wind=-41,
        ),
        2453.32,
        gojo_pose(
            (551, 209, 0.723, -0.32, 557, 361, 3),
            (534, 219, 9, -0.23, 1.21),
            (396, 255, 311, 388, 1.09, 157, "fist", 2),
            (675, 286, 664, 392, 1.0, 191, "punch", 0),
            (413, 459, 511, 578, 44, 1.0, -1),
            (669, 461, 722, 384, 17, 1.0, 1),
            twist=8,
            wide=1.19,
            wind=71,
        ),
        2455,
        gojo_pose(
            (397, 211, 0.784, 0.43, 360, 363, 4),
            (423, 171, 6, 0.67, 1.26),
            (317, 321, 203, 251, 1.11, -42, "fist", 2),
            (532, 201, 541, 94, 1.0, 16, "grip", 0),
            (203, 382, 146, 532, -31, 1.0, -1),
            (493, 485, 556, 377, 7, 1.0, 1),
            twist=-16,
            wide=1.21,
            wind=121,
        ),
        2459,
        gojo_pose(
            (371, 247, 0.714, 0.51, 353, 384, 8),
            (382, 211, 3, 0.73, 1.26),
            (271, 312, 198, 241, 0.99, -51, "fist", 2),
            (523, 243, 529, 128, 1.0, 21, "grip", 0),
            (223, 351, 138, 507, -21, 1.0, -1, 1.13),
            (452, 486, 533, 401, 37, 1.0, 1, 1.12),
            twist=-11,
            wide=1.17,
            wind=59,
        ),
        2476,
        gojo_pose(
            (413, 191, 0.483, 0.43, 383, 303, 13),
            (437, 161, 9, 0.89, 1.19),
            (326, 231, 258, 187, 1.04, -47, "fist", 2),
            (528, 183, 553, 111, 1.0, 21, "grip", 0),
            (291, 273, 211, 336, -7, 1.0, -1, 1.16),
            (466, 372, 511, 303, 21, 1.0, 1),
            twist=-11,
            wide=1.23,
            wind=14,
        ),
        f=t,
        flow=0.71,
        lead=0.13,
        drag=0.19,
    )


def wallkick(t):
    # Pivots at the hips. Heel travels in the camera plane only on contact.
    return pose(
        2461,
        sukuna_pose(
            (791, 355, 0.411, -0.22, 832, 437, -39),
            (782, 322, 21, -0.68, 1.09),
            (743, 429, 692, 407, 1.0, -41, "guard", 2),
            (881, 328, 879, 254, 1.0, 3, "fist", 1),
            (911, 412, 914, 498, 37, 1.0, -1, 1.31, 1),
            (783, 492, 857, 527, 17, 1.0, 1),
            twist=-26,
            seat=0.12,
            wind=111,
            lift=0.28,
            rag=0.83,
        ),
        2463,
        sukuna_pose(
            (924, 234, 0.527, -0.21, 965, 337, -19),
            (901, 195, 11, -0.66, 1.09),
            (804, 223, 818, 164, 1.0, 21, "guard", 2),
            (1043, 242, 1071, 313, 0.94, 139, "punch", 2),
            (1073, 292, 1103, 409, 33, 1.0, 1, 1.29, 1),
            (892, 424, 992, 449, 7, 1.0, 1),
            twist=-11,
            seat=0.21,
            wind=91,
            lift=0.19,
            rag=0.83,
        ),
        2466.9,
        sukuna_pose(
            (905, 189, 0.629, -0.46, 921, 304, -13),
            (881, 131, -7, -0.73, 1.11),
            (791, 136, 812, 47, 1.0, 23, "grip", 1),
            (1073, 229, 984, 244, 1.01, -82, "guard", 2),
            (1075, 231, 1142, 341, 13, 1.15, 1, 1.33, 1),
            (859, 431, 971, 472, 11, 1.0, 1),
            twist=21,
            seat=0.37,
            wind=48,
            lift=0.17,
            rag=0.83,
        ),
        2469.13,
        sukuna_pose(
            (863, 217, 0.726, -0.49, 923, 374, -21),
            (806, 161, -23, -0.76, 1.07),
            (756, 267, 746, 361, 0.97, 171, "guard", 1),
            (1056, 183, 1043, 93, 1.0, 14, "fist", 2),
            (904, 162, 795, 223, 21, 1.19, -1, 1.41, 1),
            (971, 514, 1098, 542, -21, 1.11, 1),
            twist=-23,
            seat=-0.27,
            wind=111,
            lift=0.23,
            rag=0.83,
        ),
        2470.12,
        sukuna_pose(
            (863, 202, 0.837, -0.59, 846, 377, 17),
            (810, 134, -31, -0.76, 1.09),
            (706, 314, 754, 229, 1.0, 37, "fist", 2),
            (1061, 161, 1024, 56, 0.98, 11, "fist", 2),
            (706, 218, 576, 288, -3, 1.38, -1, 1.39, 1),
            (957, 537, 970, 658, 26, 1.0, 1),
            twist=-17,
            seat=-0.43,
            wind=81,
            lift=0.25,
            rag=0.83,
        ),
        2471.05,
        sukuna_pose(
            (794, 191, 0.913, -0.47, 768, 372, 19),
            (733, 138, -28, -0.74, 1.06),
            (618, 321, 688, 229, 1.0, 26, "fist", 2),
            (1008, 123, 1033, 29, 1.01, 9, "fist", 2),
            (571, 357, 390, 462, -7, 1.48, -1, 1.39, 1),
            (866, 522, 943, 617, 16, 1.16, 1),
            twist=-36,
            seat=-0.42,
            wind=87,
            lift=0.27,
            rag=0.83,
        ),
        2476,
        sukuna_pose(
            (737, 201, 0.96, -0.52, 703, 386, 21),
            (655, 153, -36, -0.81, 1.08),
            (578, 298, 653, 194, 1.0, 11, "fist", 2),
            (964, 133, 991, 46, 1.0, 9, "fist", 2),
            (476, 469, 277, 576, -11, 1.37, -1, 1.29, 1),
            (815, 538, 947, 641, 8, 1.06, 1),
            twist=-22,
            seat=-0.57,
            wind=91,
            lift=0.24,
            rag=0.83,
        ),
        f=t,
        flow=0.74,
        lead=0.09,
        drag=0.38,
    )


# 镜头 136 · 玻璃幕墙追逐。60 fps 第 4886 至 4951 帧。
def pursuit(s):
    t = s.F
    u = sm(2443, 2450)
    v = sm(2452, 2456)
    w = sm(2461, 2473)
    a = sm(2466.9, 2471.7)
    j = pulse(2445.7, 0.81)
    g = pulse(2453.31, 0.93)
    h = pulse(2469.31, 0.646)
    s.lens(
        -23 + 21 * u - 12 * w,
        1,
        1 + 0.07 * (1.0 - u) + 0.043 * g + 0.03 * a,
        -2.66 + 1.93 * u + 2 * v + 4.6 * w,
        0.57,
        5.9,
    )
    s.blur(
        -36 * j - 51 * g + 42 * h,
        89 * j - 27 * g + 31 * h,
        0.077 * j + 0.053 * g + 0.071 * h,
        1.81 * g + 0.97 * h,
        638,
        351,
    )
    s.vign = 0.33
    s.tone = 0.21
    s.edge = 1.01 + 0.81 * h
    s.bloom = 0.26
    longdrop(
        s,
        695 - 111 * v + 101 * w,
        162 - 106 * u + 53 * v - 91 * w,
        -11.0 + 7 * u + 6 * v + 7 * w,
        1.19,
        106 - 54 * v,
        -407 + 31 * u - 37 * v + 49 * w,
        1.01,
    )
    q = chaseguardian(t)
    b = gojo_chase(t)
    if t < 2461.68:
        b = put(b, face=2)
        if t < 2446.3:
            n = sm(2443.61, 2446.3)
            b = shiftarm(
                b,
                0,
                e=ip((474, 273), b.limb(0), n),
                w=ip((572, 222), b.wrist(0), n),
                ang=71 - 43 * n,
                hand="guard",
            )
    else:
        b = put(b, view=mix(0.993, b.view, sm(2461.68, 2468)))
    with plane(s, 1):
        glow(337 + 276 * v, 316, 861, "5b87aa", 0.19, 661)
        glow(413 - 26 * v, 77 + 58 * w, 642, "e2f6ff", 0.12, 146)
        if 2446 <= t < 2452:
            with cel(0.63 * sm(2452, 2447), 5.3):
                phase = sm(2445, 2452)
                with tr(844, 515, 1.0, -11):
                    oval(0, 0, 310 + 351 * phase, 81 + 133 * phase, None, "cfe3ef", 21.0 - 8 * phase)
                    oval(0, 0, 304 + 351 * phase, 88 + 133 * phase, None, "d9e3f3", 5.21)
        if 2454 < t < 2464:
            r0 = sm(2455, 2460)
            plumetrail(
                s,
                251 - 132 * r0,
                496 - 31 * r0,
                153,
                9,
                491,
                0.46 * sm(2464, 2457),
                -17,
                -1,
                r0,
                ("364253", "edfaff"),
                0.91,
                0.44,
            )
        if 2453 < t < 2456:
            with tr(628, 344, 1.0, 12):
                oval(0, 0, 453, 209, None, "fefffa", 7.63, g * 0.45)
                sl("M-408 34Q-267 204 89 161Q231 144 316 41", "ffffff", 19.0, g * 0.61)
    with plane(s, 2):
        if t < 2452:
            gojo_half(
                s,
                b,
                1,
                key="silver",
                edge=3.6,
                rim="ffe9d5",
                shade=0.18,
                power=0.21,
                gaze=0.58,
                op=0.66,
            )
        with cel(0.98, 5.4 * j + 5.9 * g, effect=disintegrate(731, 0.34 * j + 0.21 * g)):
            if t < 2454.5:
                sweepink(s, q, off(q.wrist(0), 114, 218 - 16 * u), "e4f8ff", width=0.57)
            with dyes("steel", "f8fcff", 1, 3.11):
                curvedspine(q)
            avatar(
                s,
                q,
                key=gradekey("steel", "milk", 0.29),
                rim="fffff7",
                side=-1,
                shade=0.08,
                bark=0.19,
                edge=4.51,
                angle0=(*q.skull(-44, -184), 118 * q.s, 19 - 28 * v, 0.52, 21 + 3 * v, 1),
            )
        if 2452 <= t < 2473.7:
            if 2470 < t < 2472.91:
                dragink(s, b, 136, 31, 1, 3, 0.56, "grey", 6.0)
            with cel(1.0, 4.82 * g + 11 * pulse(2471.32, 0.79)):
                gojo_half(
                    s,
                    b,
                    1,
                    key="silver",
                    rim="e9f2ff",
                    side=1,
                    edge=4.1,
                    gaze=0.77,
                    power=0.21,
                    shade=0.16,
                    op=0.78,
                )
        if t >= 2460.7:
            q1 = wallkick(t)
            e = pulse(2462.3, 0.98)
            with cel(sm(2460.61, 2462.41), 5.7 * e + 3.3 * h, effect=disintegrate(493, e)):
                keyact(
                    s,
                    q1,
                    key="silver",
                    side=1,
                    edge=4.4,
                    blue=0.38,
                    gaze=-0.69,
                    op=0.91,
                    smile=0.31,
                    mark=0.81,
                    power=0.51,
                    rim="e2fdff",
                    shade=0.16,
                )
            if 2469.49 < t < 2472.11:
                aim = q1.sole(0, 47, 21)
                halo(s, *aim, 194, "ffac7c", 0.41, 0.93, 0.31)
                for j0 in range(46):
                    start = off(aim, 13 * sin(j0 * 7.91), 39 * cos(j0 * 4.17))
                    blade(
                        start,
                        off(start, -137 - 19 * (j0 % 17), 81 + 32 * sin(j0)),
                        0.81 + (j0 % 9) * 0.66,
                        "f3ede5" if j0 % 3 else "0a0812",
                        0.81 * pulse(2470.52, 0.61),
                    )
                glow(*aim, 321, "fbf1dc", 0.57 * pulse(2470.1, 0.53), 106)
    with plane(s, 3, local=True):
        dust(s, 131, 951, 1.29, 0.91, 0.64, "d4edff", 2.61, -13)
        iceflare(s, 76 + 84 * u + 169 * w, 237 - 11 * v - 61 * w, 511, 0.67, "d8f4ff", 1083, 1, 0.23)
        if v > 0.11:
            iceflare(
                s, 259 - 44 * v + 92 * w, 162 - 46 * v + 32 * w, 416, v * 0.54, "d5faff", 583, -1, 0.19
            )
        if v > 0.11:
            windline(s, 37, 0.64, 11 - 8 * w, 0.29, 153, "f3eeeb", (61, 154), 1.4)
        if 2470.51 < t < 2475:
            cloud(201, 691, 288, pulse(2472.1, 0.76), "12131a", "e9f8ed", 711, 39 * a, 0.62)
