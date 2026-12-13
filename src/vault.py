"""第 7 幕 ｜ 甩向楼宇。"""

from armlock import backwall
from blocking import gojo_pose, sukuna_pose, armcel, bindhand, keyact
from cascade import pearl
from celluloid import dust, gradekey, windline
from choreo import pose, put
from lens import cel, plane
from manifest import sweepink
from math import cos, radians, sin
from overture import align
from paint import angle, blade, glow, ip, off, pulse, sm
from performers import focuspt
from rebuild import thaw
from sideblow import brass, forwardspike
from studio import track
from summon import avatar
from weather import iceflare


def spun(t):
    # First the camera overtakes the throw. Torso draws an arc with both hands
    # approaching the same catch; heels lag on the second rotation.
    q = pose(
        2686,
        gojo_pose(
            (-313, 339, 1.07, -0.71, -133, 456, -73),
            (-367, 261, 7, 0.43, 1.14),
            (-513, 371, -611, 467, 1.0, -79, "grip", 2),
            (-477, 406, -591, 455, 1.0, -117, "grip", 2),
            (-231, 631, -426, 697, -28, 1.11, -1, 1.21),
            (-339, 572, -469, 696, -11, 0.91, -1, 1.17),
            twist=-37,
            seat=-0.46,
            back=True,
            tail=False,
            rag=0.94,
            wind=-94,
        ),
        2688.7,
        gojo_pose(
            (108, 283, 1.1, 0.41, 251, 464, -34),
            (61, 202, -11, 0.61, 1.06),
            (-98, 431, -234, 489, 1.0, -117, "guard", 2),
            (-31, 447, -221, 496, 1.0, -117, "grip", 2),
            (48, 509, -68, 731, -37, 1.16, -1, 1.27, 1),
            (116, 617, 94, 816, -3, 1.11, -1, 1.36, 1),
            twist=-24,
            seat=-0.49,
            back=True,
            tail=False,
            rag=0.94,
            wind=-91,
        ),
        2691.2,
        gojo_pose(
            (294, 224, 1.04, 0.56, 373, 449, -14),
            (255, 132, 7, 0.53, 1.08),
            (131, 279, 47, 313, 1.0, -83, "guard", 2),
            (208, 351, 47, 344, 1.0, -79, "grip", 2),
            (136, 518, 33, 697, -16, 1.08, -1, 1.27, 1),
            (233, 575, 157, 811, 11, 1.11, -1, 1.36, 1),
            twist=-13,
            seat=-0.37,
            back=True,
            tail=False,
            rag=0.94,
            wind=-108,
        ),
        2696.1,
        gojo_pose(
            (371, 229, 1.08, 0.57, 395, 454, -6),
            (327, 119, 9, 0.63, 1.11),
            (182, 299, 104, 242, 0.94, -46, "grip", 2),
            (243, 299, 111, 255, 1.0, -69, "guard", 2),
            (182, 477, 124, 703, -41, 1.11, -1, 1.26),
            (222, 549, 117, 756, -39, 1.21, -1, 1.38, 1),
            twist=-3,
            seat=-0.39,
            back=True,
            tail=False,
            rag=0.94,
            wind=-81,
        ),
        2698.2,
        gojo_pose(
            (607, 223, 1.12, 0.64, 499, 463, 29),
            (642, 153, 31, 0.49, 1.09),
            (447, 193, 372, 157, 1.0, -34, "guard", 2),
            (559, 231, 358, 151, 0.99, -69, "grip", 2),
            (269, 479, 119, 601, 8, 1.08, -1, 1.31),
            (301, 573, 138, 688, 17, 1.17, -1, 1.35, 1),
            twist=21,
            seat=-0.62,
            back=True,
            tail=False,
            rag=0.94,
            wind=-96,
        ),
        2700,
        gojo_pose(
            (672, 221, 1.11, 0.61, 573, 467, 26),
            (696, 151, 31, 0.47, 1.07),
            (538, 192, 429, 141, 1.0, -34, "guard", 2),
            (563, 193, 441, 158, 1.0, -69, "grip", 2),
            (341, 477, 169, 629, 18, 1.11, -1, 1.37),
            (362, 571, 153, 637, 11, 1.17, -1, 1.41, 1),
            twist=24,
            seat=-0.43,
            back=True,
            tail=False,
            rag=0.94,
            wind=-101,
        ),
        2701.5,
        gojo_pose(
            (591, 234, 1.04, 0.27, 548, 461, 21),
            (616, 151, 23, 2, 1.02),
            (391, 278, 301, 309, 1.0, -113, "grip", 1),
            (791, 197, 881, 255, 0.93, 111, "open", 0),
            (451, 626, 378, 714, -6, 1.16, -1, 1.23),
            (638, 654, 723, 872, 36, 1.07, 1, 1.19),
            twist=7,
            seat=0.17,
            back=True,
            tail=False,
            rag=0.94,
            wind=137,
        ),
        2703.2,
        gojo_pose(
            (419, 281, 1.117, 0.53, 334, 469, 17),
            (528, 227, 34, 2, 1.04),
            (252, 203, 154, 321, 0.97, -147, "fist", 2),
            (588, 424, 551, 303, 1.0, -13, "grip", 0),
            (273, 601, 117, 581, -33, 0.96, -1, 1.14),
            (481, 668, 459, 862, 24, 1.09, 1, 1.27),
            twist=16,
            seat=0.37,
            back=True,
            tail=False,
            rag=0.94,
            wind=111,
        ),
        2705,
        gojo_pose(
            (37, 341, 1.47, 0.14, -48, 653, 11),
            (97, 233, 31, 2, 1.09),
            (-172, 167, -367, 331, 1.0, -117, "fist", 1),
            (256, 496, 178, 291, 1.0, -14, "grip", 2),
            (-162, 891, -383, 809, 41, 1.0, -1, 1.25),
            (169, 896, 186, 1131, 27, 1.0, 1, 1.24),
            twist=9,
            seat=0.16,
            back=True,
            tail=False,
            rag=0.94,
            wind=121,
        ),
        f=t,
        flow=0.83,
        lead=0.1,
        legs=0.59,
        drag=0.39,
    )
    q = put(
        q,
        head=(*q.head[0:3], q.head[3] * (0.832 - 0.041 * sm(2695, 2698, t) + 0.09 * sm(2700, 2704, t))),
    )
    if t > 2700.65:
        q = put(q, face=2)
    return q


def whirled(t):
    # One changing angle about the actual held wrist, not the centre of the sprite.
    catch = track(
        2686,
        (-132, 678),
        2687,
        (-157, 588),
        2688,
        (-168, 449),
        2689,
        (-117, 344),
        2690,
        (-21, 359),
        2692,
        (77, 251),
        2695,
        (124, 238),
        2696,
        (156, 218),
        2697,
        (288, 161),
        2698,
        (372, 122),
        2700,
        (404, 115),
        2701,
        (501, 166),
        2703,
        (827, 331),
        2705,
        (974, 326),
        f=t,
    )
    s = track(
        2686,
        0.91,
        2688,
        0.94,
        2696,
        0.783,
        2699,
        0.749,
        2700,
        0.72,
        2702,
        0.581,
        2704,
        0.49,
        2705,
        0.53,
        f=t,
    )
    a = track(
        2686,
        168,
        2687,
        189,
        2688,
        232,
        2689,
        274,
        2690,
        301,
        2692,
        329,
        2695,
        341,
        2696,
        352,
        2697,
        391,
        2698,
        404,
        2699,
        409,
        2700,
        411,
        2701,
        417,
        2703,
        465,
        2705,
        503,
        f=t,
    )
    r = sin(radians(a))
    lag = sm(2686, 2688.2, t) * sm(2692, 2688.4, t)
    turn = sm(2695, 2698, t)
    b = sukuna_pose(
        (275, 227, 0.81, 0.61, 176, 372, 23),
        (299, 167, 31 - 24 * turn, 0.89 - 0.4 * turn, 1.06),
        (
            116 - 24 * lag - 17 * turn,
            271 + 41 * lag,
            186 - 114 * lag - 93 * turn,
            131 + 56 * lag + 39 * turn,
            0.98,
            26 - 44 * lag - 24 * turn,
            "fist",
            0,
        ),
        (431, 191, 553, 156, 1.04, 71, "punch", 2),
        (59, 446, -87 + 17 * lag, 474 - 31 * r + 19 * lag, 61 - 13 * lag, 1.0, -1, 1.06),
        (102 + 53 * lag, 506, 1 + 47 * lag, 594 - 23 * r - 97 * lag, 46 + 21 * lag, 1.0, -1, 1.14),
        twist=-2 - 4 * turn + 7 * lag,
        seat=0.04,
        rag=0.94,
        wind=61 - 23 * r - 41 * turn,
        lift=0.07 + 0.06 * r,
    )
    b = put(b, s=s, a=a)
    b = align(b, b.wrist(1), catch)
    if t >= 2700.75:
        b = align(
            b,
            b.where((0, 105)),
            track(
                2700.5,
                (176, 129),
                2701,
                (278, 181),
                2702,
                (461, 297),
                2703,
                (779, 313),
                2704,
                (981, 328),
                2705,
                (1047, 282),
                f=t,
            ),
        )
    return b


def backrunner(t):
    x, y, z, a = track(
        2686,
        (1978, 389, 0.51, -3),
        2689,
        (1376, 332, 0.48, -6),
        2691,
        (1214, 329, 0.469, -4),
        2695,
        (1062, 314, 0.472, -19),
        2701,
        (1027, 317, 0.517, -23),
        2704,
        (1033, 271, 0.734, -19),
        2705,
        (998, 214, 0.92, -23),
        f=t,
    )
    q = gojo_pose(
        (1104, 298, 0.521, 0.09, 1083, 394, 11),
        (1089, 287, 14, -0.41, 1.0),
        (986, 286, 907, 334, 0.76, -99, "fist", 1),
        (1214, 343, 1231, 433, 0.91, 173, "fist", 2),
        (959, 386, 971, 479, 31, 0.91, -1, 1.12),
        (1111, 498, 1076, 531, 13, 0.9, 1, 1.16),
        twist=9,
        seat=-0.31,
        wind=84,
    )
    return put(q, x=x, y=y, s=z, a=a)


# 镜头 149 · 甩向楼宇。60 fps 第 5372 至 5409 帧。
def flung(s):
    t = s.F
    u = sm(2686, 2694)
    r = sm(2695, 2700)
    w = sm(2700.1, 2704.5)
    j = pulse(2688.3, 1.11)
    h = pulse(2701.67, 0.91)
    s.lens(
        36 - 9 * u + 48 * r - 63 * w,
        51 - 34 * u + 63 * r - 51 * w,
        1.03 - 0.076 * u + 0.03 * r + 0.167 * w,
        -4 + 5 * u - 4 * r + 2 * w,
        0.43,
    )
    s.blur(
        -23 * j - 33 * h + 39 * pulse(2704, 0.71),
        13 * j - 9 * h,
        0.039 * h + 0.041 * w,
        -2 * h,
        934,
        351,
    )
    s.vign = 0.16
    s.tone = 0.17
    s.edge = 0.97
    s.bloom = 0.26
    backwall(
        s,
        856 - 546 * u - 84 * r - 321 * w,
        366,
        1.0 - 0.1 * u,
        -13 + 6 * u + 2 * w,
        1,
        393 * u,
        "iron",
        0.041,
        3.58 - 3.12 * r,
    )
    with plane(s, 1):
        glow(1021, 397, 701, "acb4c7", 0.25, 1143)
        glow(271, 677, 564, "faffff", 0.29, 577)
    b = whirled(t)
    q = spun(t)
    a = backrunner(t)
    if t <= 2700.65:
        tag = b.wrist(1)
        for i in (0, 1):
            pt = ip(tag, b.limb(1), 0.19) if i == 1 else ip(tag, b.hand(1), 0.23)
            ang = angle(q.top(i), pt) + 90 + (23 if i else -11)
            separate = sm(2696, 2698) * sm(2701, 2699)
            elbow = ip(ip(q.top(i), pt, 0.56), q.limb(i), 0.73)
            elbow = off(elbow, (-18 if i else 18) * separate, (59 if i else -20) * separate)
            pt = off(pt, 15 * separate if i else -6 * separate, 7 * separate if i else -11 * separate)
            q = bindhand(
                q,
                i,
                pt,
                ang,
                m=54,
                elbow=elbow,
                kind="guard" if i else "grip",
                space=0.14,
                bend=(0.26, 0.48, 0.71, 0.84, 0.96),
            )
    with plane(s, 2):
        if t >= 2688.8:
            with cel(1.0, 2.77 * j):
                sweepink(s, a, off(a.wrist(0), -147, 20), "eaffff", width=0.55)
                avatar(
                    s,
                    a,
                    key=gradekey(brass, pearl, 0.59),
                    shade=0.11,
                    bark=0.24 + 0.3 * w,
                    rim="fffefa",
                    side=-1,
                    angle0=(*a.skull(3, -251), 133 * a.s, -13, 0.394, 21 + 11 * r, 0),
                )
        cb = gradekey(pearl, "silver", 0.43)
        cq = gradekey(pearl, thaw, 0.49)

        def br():
            with cel(0.99, 1.73 * j + 2.4 * h, effect=forwardspike(0.72 * sm(2700.1, 2701), 913)):
                keyact(
                    s,
                    b,
                    key=cb,
                    rim="fffaf6",
                    side=-1,
                    edge=3.54,
                    shade=0.09,
                    gaze=0.44,
                    op=0.86,
                    blue=0.47,
                    power=0.49,
                    mark=0.89,
                )

        def cg():
            with cel(1.0, 1.77 * j + 1.34 * h):
                keyact(
                    s,
                    q,
                    key=cq,
                    side=-1,
                    shade=0.061,
                    rim="fffffe",
                    edge=3.74,
                    gaze=0.89,
                    pitch=0.27,
                    op=0.91,
                    smile=0.07,
                    power=0.52,
                )

        if t <= 2700.65:
            br()
            cg()
            armcel(b, 1, 2, cb, "faffff", -1, 2.31, 0.074)
            armcel(q, 0, 3, cq, "fff2ee", 1, 2.37, 0.081)
            armcel(q, 1, 2, cq, "fff2ee", -1, 2.51, 0.051)
            if 2690 <= t < 2700:
                glow(*b.wrist(1), 196, "ffe9e1", 0.17)
        else:
            cg()
            br()
            if t >= 2703.7:
                for j1 in range(52):
                    p0 = off(a.skull(), sin(j1 * 4.11) * 61, 91 * cos(j1 * 1.7))
                    blade(
                        p0,
                        off(p0, -169 - j1 * 0.93, -41 * sin(j1)),
                        1.11 + 3 * cos(j1) ** 2,
                        "fff3df" if j1 % 3 else "111215",
                        0.91,
                    )
                focuspt(s, *a.skull(), 194, "fff1cc", 0.31, 0.53, 354)
        glow(314, 389, 616, "eeedff", 0.086)
    with plane(s, 3):
        dust(s, 236, 448, 0.97, 0.93, 0.44, "fffae7", 1.91, -129)
        iceflare(s, 19 - 41 * r, 147 + 31 * u, 426, 0.473 - 0.31 * r, "fafff7", 871, 1, 0.33)
        if t < 2690:
            windline(s, 21, 0.84, -41, 0.41 * sm(2690, 2686), 621, "edf0f7", (74, 381), 1.19)
        if w > 0.0:
            windline(s, 41, 0.91, 176, 0.31 * w, 187, "e3d6cc", (93, 347), 1.6)
