"""第 7 幕 ｜ 手腕互锁。"""

from blocking import gojo_pose, sukuna_pose, armcel, bindhand, keyact, shiftarm
from celluloid import dust, dyes, gradekey, windline
from choreo import put
from dataclasses import replace
from district import highrise
from figure import radianshort
from gestures import band
from lens import cel, plane
from metropolis import face4
from paint import (
    add,
    angle,
    clip,
    draw,
    fill,
    glow,
    grad,
    ip,
    mix,
    off,
    oval,
    polar,
    pulse,
    seg,
    sm,
    tr,
)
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
    teeth,
)
from portent import disintegrate
from rebuild import thaw
from studio import minus, times, track
from weather import iceflare


def backwall(s, x, y=307, k=1.0, roll=-12.0, facing=1, drift=0, ink="iron", haze0=0.1, defocus=3.0):
    with plane(s, 0):
        fill(grad(519, -163, 399, 639, "020619", "103066", "4e81b7", "d1d0dc", "fffbef", "ffffff"))
        glow(1076, 673, 756, "ffffff", 0.82)
        dust(s, 113, 182, 0.73, 0.81, 0.43, "f6feff", 2.11, 19)
        with cel(0.29 + haze0, 7.61):
            oval(449, -391, 651, 619, None, "d2e4f5", 23)
    s.midblur = defocus
    with plane(s, 1):
        with tr(x, y, k * facing, roll, k):
            # one complete corner, glass laid on contrasting levels
            face4([(0, -922), (1906, -844), (1906, 1119), (0, 1187)], ink, 651, 22, 28, 1, 0, 1, 1.91)
            for j in range(8):
                xx = 251 * j
                draw([(xx - 4, -977), (xx + 21, -987), (xx + 21, 1177), (xx - 4, 1177)], "020511")
                seg(xx + 24, -918, xx + 24, 1117, "6f6c78", 2.67)
                for g in range(7):
                    yy = g * 331 - 931
                    draw([(xx, yy), (xx + 251, yy + 1), (xx + 251, yy + 19), (xx, yy + 18)], "010411")
            with clip("M0 -911L1681 -799 1648 1111 0 1177Z"):
                glow(519, 367 - drift, 521, "ffe7e3", 0.21, 284)
                glow(369, -316 + drift, 467, "ffb8d4", 0.18, 331)
                for i in range(4):
                    with tr(217 + 491 * i, 100 + drift, 1, 31):
                        draw("M-66 -941L4 -921 81 951 -74 931Z", ("e4eeff", 0.07))
                        seg(-79, -913, -91, 932, "e6f2fd", 7.3, 0.06)
                fill("181226", haze0)
            seg(-3, -817, -3, 1158, "020414", 15)
            seg(-12, -818, -12, 1158, "fffafe", 4.91, 0.68)
        if haze0 > 0.17:
            glow(511, 417, 943, "deecff", haze0 * 0.41)


def grapplers(t):
    # Across the line. On the close plate we see both shoulders, not a mirrored pair.
    u = sm(2667, 2670, t)
    v = sm(2670, 2674, t)
    w = sm(2673, 2681, t)
    d0 = sm(2681, 2684.5, t)
    x, y, z = track(
        2667,
        (1518, 907, 1.69),
        2668,
        (1274, 623, 1.72),
        2670,
        (967, 397, 1.68),
        2672,
        (888, 357, 1.71),
        2675,
        (979, 348, 1.67),
        2681,
        (1028, 348, 1.64),
        2682.5,
        (981, 353, 1.67),
        2684,
        (721, 341, 1.81),
        2685.8,
        (83, 398, 2.19),
        f=t,
    )
    ax, ay = track(
        2667,
        (861, 927),
        2669.97,
        (553, 813),
        2671,
        (336, 648),
        2672,
        (269, 481),
        2673,
        (237, 471),
        2675.1,
        (329, 493),
        2682,
        (381, 491),
        2683,
        (216, 468),
        2684,
        (121, 411),
        2685,
        (-307, 199),
        f=t,
    )
    ax += 59 * v
    ay += 7 * v - 111 * d0 - 58 * sm(2678.5, 2682.6, t)
    close = sm(2668.4, 2671.7, t) * sm(2684.61, 2683, t)
    y -= 32 * close
    x += 17 * close
    xd, yd = ip((x - 117, y + 36), (ax, ay), 0.49)
    b = sukuna_pose(
        (x, y, z, -0.47 - 0.19 * w, x + 231 - 113 * v, y + 302 + 27 * v, -23),
        (
            x - 86 + 63 * v,
            y - 117 - 4 * w,
            -25.0 - 13 * pulse(2671, 1.1, t) + 7 * v - 11 * w,
            -0.563 + 0.027 * w,
            0.986,
        ),
        (xd - 3, yd + 64 - 39 * v, ax, ay, 0.98, -131 + 39 * v + 11 * d0, "punch", 2),
        (
            x + 294 - 114 * d0,
            y + 84 - 116 * d0,
            x + 136,
            y + 84,
            0.84,
            -103 + 11 * d0,
            "guard",
            2,
            -1,
            0.22,
        ),
        wind=-72 + 37 * v + 61 * d0,
        twist=-18 + 7 * v - 13 * d0,
        rag=0.94,
        seat=-0.41,
    )
    x0, y0 = track(
        2667,
        (-389, 743),
        2668,
        (-207, 501),
        2669.7,
        (293, 423),
        2671,
        (319, 327),
        2673,
        (402, 376),
        2676,
        (454, 344),
        2681,
        (483, 341),
        2683,
        (466, 316),
        2684,
        (482, 353),
        2685.7,
        (637, 356),
        f=t,
    )
    y0 -= 36 * close
    eh, w0, ang = track(
        2668,
        (230, 77, -4),
        2670,
        (493, -41, 11),
        2671,
        (514, 287, 91),
        2672,
        (611, 399, 63),
        2673,
        (621, 412, 31),
        2682,
        (684, 418, 37),
        2684,
        (373, 313, -86),
        2685.5,
        (241, 337, -127),
        f=t,
    )
    ex, ey = ip((x0 + 111, y0), (eh, w0), 0.53)
    q = gojo_pose(
        (x0, y0, 1.59 + 0.06 * v, 0.37, x0 - 118 - 76 * v, y0 + 307 + 71 * v, 21),
        (
            x0 - 23 + 114 * v - 21 * pulse(2670, 1.0, t),
            y0 - 113 + 8 * v,
            -16 + 41 * v + 6 * w,
            0.21 + 0.31 * v + 0.045 * w,
            1.005,
        ),
        (x0 - 314, y0 + 29 - 76 * v, x0 - 26, y0 + 91, 0.84, 117, "punch", 2, -1),
        (ex - 11, ey + 91 * v, eh, w0, 0.883, ang, "guard", 2, -1),
        twist=-12 + 14 * v,
        wind=-116 + 81 * v,
        rag=0.91,
        tail=False,
        seat=0.19,
    )
    k = sm(2669.78, 2672.2, t)
    k0 = sm(2670.8, 2673.4, t)
    # Shoulder check, then trap the wrist above the joint.
    p1 = ip(b.limb(0), b.top(0), 0.71 - 0.24 * d0)
    p2 = ip(b.wrist(0), b.limb(0), 0.27)
    elbow = ip((ex - 17, ey), off(b.limb(0), -33 + 31 * w, -81), k)
    q = bindhand(
        q,
        1,
        ip(q.hand(1, 0, -74), off(p1, -16, -39), k),
        mix(ang, 63 - 61 * d0, k),
        m=74,
        elbow=elbow,
        kind="grip" if k > 0.77 else "guard",
    )
    q = bindhand(
        q,
        0,
        ip((x0 - 89, y0 - 47), off(p2, 4, -21), k0),
        113 - 37 * d0,
        m=61,
        elbow=(x0 - 324 + 41 * d0, y0 + 41 - 77 * v),
        kind="grip" if k0 > 0.6 else "open",
    )
    if t >= 2672.5:
        q = put(
            q,
            arms=(
                replace(
                    q.arms[0], kind="reach", space=0.19, bend=(0.39, 0.47, 0.56, 0.71, 0.81), claw=0.14
                ),
                replace(
                    q.arms[1], kind="guard", space=0.15, bend=(0.33, 0.49, 0.58, 0.73, 0.84), claw=0.05
                ),
            ),
        )
    if 2671.5 <= t < 2684.5:
        s0 = sm(2671.5, 2673.1, t)
        s1 = sm(2672.6, 2674.1, t)
        loosen = sm(2678.6, 2681.8, t) * sm(2683.26, 2682.1, t)
        target = off(ip(b.limb(0), b.top(0), 0.442), -11, -35 + 39 * loosen)
        elbow0 = off(b.limb(0), -55 - 11 * w, 54 + 7 * s1)
        q = shiftarm(
            q,
            1,
            e=ip(q.limb(1), elbow0, s0),
            w=ip(q.wrist(1), target, s0),
            ang=64 + 11 * loosen - 6 * s0,
        )
        q = shiftarm(
            q,
            0,
            e=ip(q.limb(0), (x0 - 367, y0 - 65 - 29 * loosen), s0),
            w=ip(q.wrist(0), off(p2, -84, -72 - 54 * loosen), s0),
            ang=113 - 7 * s1 - 11 * loosen,
        )
    if t > 2682.5:
        f = sm(2682.8, 2684.65, t)
        q = shiftarm(
            q,
            1,
            e=ip(q.limb(1), off(q.top(1), -201, 113), f),
            w=ip(q.wrist(1), off(q.top(1), -418, 84), f),
            ang=58 - 131 * f,
            hand="grip",
        )
        q = shiftarm(
            q,
            0,
            e=ip(q.limb(0), off(q.top(0), -189, 71), f),
            w=ip(q.wrist(0), off(q.top(0), -437, 39), f),
            ang=113 - 183 * f,
            hand="grip",
        )
        q = put(
            q, view=0.64 - 1.24 * sm(2682, 2685.5, t), head=(*q.head[:2], q.head[2] - f * 15, q.head[3])
        )
    # The two palms follow the opposing forearm along different axes. The
    # upward effort comes from raising his leading arm, never unhooking his grip.
    if 2671.72 < t < 2683.86:
        grip = sm(2671.72, 2672.67, t) * sm(2683.86, 2682.98, t)
        effort = sm(2678.54, 2682.7, t)
        tangent = angle(b.wrist(0), b.limb(0))
        near = off(ip(b.wrist(0), b.limb(0), 0.147 + 0.075 * effort), -9, -55 + 6 * effort)
        far = off(ip(b.limb(0), b.top(0), 0.69 - 0.07 * effort), -36, -58 + 8 * effort)
        for i, target, theta, ax0, ay0 in (
            (0, near, tangent + 15.0 - 7 * effort, 64, 5),
            (1, far, angle(b.limb(0), b.top(0)) - 7.0 + 6 * effort, 68, 0),
        ):
            r = q.s * q.arms[i].scale
            targetW = minus(target, times(add(polar(ax0, theta), polar(ay0, theta + 90.0)), r))
            e = q.limb(i)
            if i == 1:
                e = off(e, 4, -27 * effort)
            if i == 0:
                e = off(e, 13, 11 - 11 * effort)
            me = q.a + q.arms[i].ang()
            q = shiftarm(
                q,
                i,
                e=ip(q.limb(i), e, grip),
                w=ip(q.wrist(i), targetW, grip),
                ang=me + radianshort(theta + 90 - me) * grip,
            )
    raiseup = sm(2668, 2669.93, t) * sm(2671.27, 2670.19, t)
    if raiseup:
        q = shiftarm(q, 1, e=ip(q.limb(1), (473, 251), raiseup), w=ip(q.wrist(1), (417, -48), raiseup))
        q = shiftarm(q, 0, e=ip(q.limb(0), (-46, 406), raiseup), w=ip(q.wrist(0), (-135, 622), raiseup))
    return b, q


# 镜头 148 · 手腕互锁。60 fps 第 5334 至 5371 帧。
def contact(s):
    t = s.F
    u = sm(2667, 2671)
    v = sm(2670, 2676)
    w = sm(2677, 2683)
    k = sm(2682.33, 2684.63)
    j = pulse(2668, 0.91)
    d = pulse(2684.3, 0.76)
    s.lens(
        -17 + 29 * u - 34 * w,
        41 - 14 * u + 6 * w,
        1.09 - 0.09 * u + 0.027 * v,
        -7 + 8 * u + 3 * w,
        0.47,
        5.7,
    )
    s.blur(-81 * j - 71 * d, 36 * j - 13 * d, -0.043 * j - 0.073 * d, -2.46 * j, 611, 316)
    s.vign = 0.16
    s.tone = 0.161
    s.bloom = 0.28
    s.edge = 0.82
    if t < 2667.57:
        backwall(s, 352, 326, 1.3, -23, -1, haze0=0.57, defocus=4.7)
        with plane(s, 1):
            highrise(1249, -11, 535, 981, -0.13, 0.63, 0.47, 0.24, 0.31, "iron")
            glow(533, 424, 814, "d9e7ff", 0.74)
        s.white = 0.21 - 0.71 * u
        return
    backwall(
        s,
        442 + 244 * u + 61 * v + 141 * w + 701 * k,
        318,
        1.0 + w * 0.11,
        -23 + 11 * u + 9 * w,
        -1,
        514 * v,
        "iron",
        0.13,
        1.49 + 3.2 * u,
    )
    with plane(s, 1):
        glow(521, 291, 817, "b8bbcc", 0.36, 796)
        glow(1094, 599, 643, "ffe1ce", 0.27 * v, 613)
        glow(844, 468, 726, "f1e0d9", 0.128, 670)
    b, q = grapplers(t)
    with plane(s, 2):
        cb = gradekey("silver", thaw, 0.39)
        cq = gradekey("silver", thaw, 0.61)

        def gojo():
            keyact(
                s,
                q,
                key=cq,
                shade=0.054,
                side=1,
                pitch=-0.36 + 0.37 * v,
                op=0.76 + 0.094 * u - 0.113 * v,
                edge=3.21,
                rim="fffefe",
                smile=0.037 + 0.29 * v,
                say=0.22 - 0.095 * v,
                gaze=0.76,
                power=0.43,
                omit=(0, 1),
                noface=True,
            )

        def countenance():
            keyact(
                s,
                q,
                key=cq,
                shade=0.054,
                side=1,
                pitch=-0.36 + 0.37 * v,
                op=0.76 + 0.094 * u - 0.113 * v,
                edge=2.15,
                rim="fffefe",
                smile=0.037 + 0.29 * v,
                say=0.22 - 0.095 * v,
                gaze=0.76,
                power=0.43,
                headonly=True,
            )

        def sukuna():
            keyact(
                s,
                b,
                key=cb,
                shade=0.051,
                side=1,
                pitch=0.03 - 0.31 * v + 0.2 * w,
                op=0.84,
                edge=3.14,
                blue=0.039,
                rim="f7fdff",
                smile=-0.09 - 0.18 * v + 0.12 * w,
                say=0.04,
                gaze=-0.85,
                mark=0.83,
                power=0.24,
                fury=0.97,
            )

        if t < 2683.7:
            with cel(1.0, 2.61 * j, effect=disintegrate(461, sm(2670, 2668.2) * 0.87)):
                gojo()
                armcel(q, 1, 1, cq, "fff6e6", 1, 2.98, 0.045)
                countenance()
            with cel(0.99, 4.3 * k, effect=disintegrate(117, 0.84 * k, -1)):
                sukuna()
            for i in (1, 0):
                with cel(0.99, 3.71 * k + 1.13 * j):
                    if 2672.5 <= t < 2683.5:
                        if i == 0:
                            armcel(q, i, 1, cq, "fff6e6", 1, 3.07, 0.067)
                        if i == 1:
                            armcel(b, 0, 2, cb, "fffdff", -1, 3.21, 0.041)
                        reinforced(q, i, cq)
                    else:
                        armcel(q, i, 0 if i == 0 else 2, cq, "fff6e6", 1, 2.97, 0.067)
                        if i == 1 and t >= 2671.5:
                            armcel(b, 0, 2, cb, "fffdff", -1, 3.21, 0.041)
            if t >= 2671.9 and t < 2683:
                joint0 = q.hand(1, 0, -62)
                glow(*joint0, 141, "fbd39c", 0.17)
        else:
            gojo()
            countenance()
            armcel(q, 0, 0, cq, "fff6e6", 1, 2.91, 0.081)
            with cel(0.99, 1.36, effect=disintegrate(31, 0.911 * d, -1)):
                sukuna()
            with cel(0.96, 1.57 + 0.77 * d):
                armcel(q, 1, 0, cq, "fff6e6", 1, 2.64, 0.081)
        glow(419, 271, 461, "fbeae3", 0.121)
        if t > 2671.5:
            glow(871, 471, 312, "ffd4c1", 0.126)
            glow(508, 543, 263, "ffcee6", 0.13 * pulse(2674.1, 1.3), 134)
            iceflare(s, 478, 542, 88, 0.26 * pulse(2674.1, 1.3), "ffe3c7", 113, -1, 0.1)
        if t > 2682:
            windline(s, 78, 1.1, 158, d * 0.69, 41, "080914", (163, 377), 2.1)
            windline(s, 41, 0.87, 177, d * 0.49, 701, "eaeaff", (301, 739), 1.4)
    with plane(s, 3):
        dust(s, 171, 63, 0.91, 0.61, 0.51, "fffaee", 2.41, -31)
        iceflare(s, 1284 - 33 * v, 149 - 13 * w, 446, 0.71, "f5fbff", 173, -1, 0.42)
        if 2671 < t < 2684:
            glow(1264, 527, 404, "ffd8f5", 0.38 * sm(2671, 2675) * sm(2684, 2682), 161)
            iceflare(s, 1242, 599, 179, 0.38 * sm(2671, 2675) * sm(2684, 2682), "ffe6f4", 232, -1, 0.2)
        if t < 2673:
            glow(1211, 131, 423, "eee9ff", 0.16)


def wristbite():
    # Dorsal view; the palm hooks round the far side of the flared fabric.
    # Each curled fingertip has a rear minor crease, near ridge and nail edge.
    draw(
        "M12 9L18 27Q29 40 45 41L57 37 63 28 61 22 43 21 37 6Z",
        grad(11, 15, 23, 40, D140, D64, D36),
        DARK,
        1.62,
    )
    draw(
        "M-9 -19L6 -21 18 -26 42 -29 54 -28 63 -23 71 -22 79 -15 79 -8 84 -5 88 4 84 12 85 20 76 28 66 33 53 31 47 35 26 29 16 22 0 20 -9 17Z",
        grad(-6, -19, 31, 33, D110, D220, PAPER, D180, D110, D64),
        DARK,
        1.69,
    )
    draw(
        "M-7 1L17 9 32 4 21 9 29 10 41 6 27 16 56 9 42 19 67 14 63 9 78 0 69 16 76 21 55 27 33 26 20 18 3 14 -7 16Z",
        D90,
    )
    draw(
        "M-5 -18L12 -21 22 -16 43 -25 20 -8 22 -14 5 -6 8 -14 -4 -10 M4 13L17 13 37 21 27 13 53 20 45 29 23 25 17 19 1 19Z",
        D64,
    )
    draw(
        "M10 0L39 -16 35 -10 52 -24 63 -21 55 -18 58 -18 44 -9 49 -12 39 -3 29 -5 35 -7 19 -4 26 -8Z",
        PAPER,
    )
    for k, (x, y, l, a) in enumerate(
        ((66, -18, 0.876, 33), (68, -8, 1.01, 41), (67, 3, 0.97, 53), (59, 13, 0.81, 67))
    ):
        with tr(x, y, l, a):
            draw(
                "M-11 -4L-4 -8 6 -8 24 -4 30 0 34 8 34 17Q33 23 28 24L22 22 15 11 8 8 -7 7Z",
                grad(-2, -7, 27, 15, D180, D220, D180, D110, D64),
            )
            draw(
                "M-8 4L1 2 15 7 11 2 21 5 25 11 28 12 23 6 33 9 33 19Q32 23 27 23L20 19 15 11 6 8 -8 7Z",
                D90,
            )
            sl("M-13 -3L-5 -8 6 -8 23 -5 31 0 34 8 34 18Q32 24 27 24L21 22 15 11 8 8 -6 7", DARK, 1.47)
            sl("M9 -5L15 -4 24 -1 28 4 M10 6L14 3 M16 5L13 8 M23 6L28 4 M23 8L27 7", D36, 0.86)
            draw("M27 9Q32 6 34 10L34 18Q34 24 30 24L26 20Z", D140, DARK, 0.84)
            sl("M28 10L32 9 M31 10L32 14", D200, 0.93)
            teeth((0, 5), (12, 8), 7, -113, 7, 0.8, D36, 0.91)
            lightpen("M-2 -7L7 -7 16 -4 M25 -3L30 1", 1.24)
    quill(
        (-3, -13, 27, -23, 1.4, -2),
        (9, -6, 54, -22, 1.91, -3),
        (10, 1, 58, -10, 1.31, -1),
        (13, 4, 57, 0, 2.07, -3),
        (26, 9, 52, 12, 1.87, -3),
        (38, -27, 52, -25, 1.21, 1),
    )
    cuts(
        (44, -18, 48, -11, 1.0, 0),
        (48, -19, 47, -16, 0.91, 1),
        (42, -7, 45, 0, 1.1, 2),
        (48, -8, 48, -3, 0.97, 0),
        (46, 2, 46, 8, 1.13, -1),
        (36, 10, 37, 13, 1.0, 0),
        (50, 16, 54, 18, 1.0, 2),
    )
    lightpen("M-4 -19L9 -20 21 -25 39 -28 49 -28 54 -26 M21 -1L42 -9 M24 4L44 2", 1.57)
    teeth((7, 15), (42, 26), 14, 212, 16, 0.93, D36)
    teeth((4, -17), (24, -24), 11, 107, 11, 0.97, D36)
    with tr(2, 0, 0.89, 79):
        band(0, 1, 1.0, -4)


def forelock():
    # A palm laid along a muscle, low enough to read the index and middle edge-on.
    draw(
        "M14 4L57 5 89 6 97 17 89 26 67 29 52 34 40 32 31 19 16 14Z",
        grad(0, 4, 2, 33, D140, D90, D36),
        DARK,
        1.79,
    )
    draw(
        "M-12 -16L9 -23 29 -29 42 -28 53 -31 74 -25 98 -15 111 -6 115 1Q115 10 104 11L92 10 72 16 61 21 43 27 23 26 2 19 -12 19Z",
        grad(2, -26, 2, 28, D180, PAPER, D220, D180, D110, D64),
        DARK,
        1.86,
    )
    draw(
        "M-5 -11L18 -21 30 -15 52 -25 44 -21 70 -16 53 -16 67 -10 39 -14 17 -8 32 -16 16 -13 3 -9 M-5 7L11 6 33 19 38 14 59 16 81 8 71 16 44 25 18 23 5 17 -7 17Z",
        D90,
    )
    draw("M-4 8L15 6 26 10 19 4 41 7 35 1 69 -2 49 6 71 5 49 12 22 11Z", D140)
    draw("M47 -24L54 -29 86 -18 108 -6 111 0 91 -7 64 -16Z", PAPER)
    for k, (x, y, l, a) in enumerate(
        ((49, -23, 0.934, 13), (51, -12, 1.029, 14), (56, -1, 0.92, 14), (54, 10, 0.742, 18))
    ):
        with tr(x, y, l, a):
            draw(
                "M-9 -3L-4 -7 14 -8 28 -6 43 -4 54 -1 61 4 61 9 56 13 46 13 38 10 17 8 2 8 -9 5Z",
                grad(10, -9, 10, 10, PAPER, D220, D180, D140),
            )
            draw("M-3 2L9 4 17 -1 15 4 30 3 48 6 42 9 60 7 57 12 49 13 37 9 18 8 -2 7Z", D110)
            if k == 0:
                sl("M-6 -6L1 -7 13 -8 28 -6 43 -4 54 -1 61 4 61 9 56 13", DARK, 1.69)
            sl("M-7 5L1 7 17 8 36 10 49 13 56 12 61 9 61 5 55 0 40 -4", DARK, 1.19)
            sl("M14 -7L13 -1 M13 3L14 6 M31 -5L30 2 M33 -4L33 1 M41 5L41 8", D36, 0.93)
            draw("M47 2L51 0 57 2 61 5 60 9 52 8 48 7Z", D140, DARK, 0.87)
            sl("M50 2L56 3 58 5", D180, 0.93)
            teeth((15, 5), (27, 7), 6, -112, 6, 0.74, D36)
            lightpen("M1 -6L13 -7 M18 -6L26 -5", 1.15)
    quill(
        (9, -17, 36, -26, 1.8, -2),
        (-4, -11, 43, -20, 1.33, -2),
        (3, -4, 38, -8, 2.07, -2),
        (8, 1, 51, 4, 1.51, -3),
        (8, 9, 46, 17, 2.1, -2),
        (16, 20, 39, 23, 1.47, -1),
    )
    draw("M-6 -16L7 -9 4 -17 23 -7 16 -18 9 -17 M-7 14L4 8 18 15 13 15 21 23 8 17Z", D36)
    teeth((1, 14), (23, 24), 14, 222, 12, 1.33, D36)
    lightpen("M-9 -15L11 -22 29 -28 38 -27 45 -29 M7 -9L28 -15 M17 0L36 -3", 1.71)
    with tr(-3, 0, 1, 103):
        band(0, 0, 1.09, 8)


def reinforced(q, i, ink):
    with dyes(ink, "fff9ea", 1, 3.26, 0.043, shine=1.0):
        with q.canvas():
            q.arm(i, 4)
            v = q.arms[i]
            with tr(*v.w, v.scale, v.ang() - 90):
                (forelock if i else wristbite)()
