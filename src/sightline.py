"""人物与动作 ｜ 视线、上下眼睑、虹膜位置和眼部光效。"""

import paint as p
from math import cos, sin
from noir import K, WH
from paint import (
    cl,
    clip,
    draw,
    fill,
    flare,
    glow,
    grad,
    layer,
    line,
    mix,
    off,
    oval,
    polar,
    rad,
    sm,
    smooth,
    tr,
)
from pencil import (
    D140,
    D220,
    D36,
    D64,
    D90,
    DARK,
    PAPER,
    cuts,
    detail,
    join,
    lightpen,
    quill,
    sl,
    slash,
    taper,
    tear,
    teeth,
)
from studio import applyxy


def mark_at(z, *keys):
    # smooth cubic interpolation through the five hand-authored turns
    t = cl(z) * (len(keys) - 1)
    i = min(int(t), len(keys) - 2)
    u = t - i
    a, b = keys[i : i + 2]
    dp = b - keys[max(i - 1, 0)]
    dn = keys[min(i + 2, len(keys) - 1)] - a
    return mix(a, b, smooth(u)) + 0.5 * u * (1 - u) * ((1 - u) * dp - u * dn)


def turn(q, pitch):
    z = q.view
    if z is None:
        z = q.faceangle * (0.955 + 0.034 * abs(q.qa)) if abs(q.faceangle) == 1 else q.qa * 0.712
    if z == 2:
        return 1, 1.0, 0.0
    d = 1 if z >= 0 else -1
    h = cl(pitch + q.dip, -1.0, 1.0)
    # A small amount of orbit is lost in the outer quarter of a flat drawing.
    # Reserve the near profile for the strong silhouette.
    z = cl(abs(z))
    return d, z, h


def sockets(go, z, h):
    # Each returns the eye centre and signed size. Positive x in isolated
    # eye coordinates is the temporal corner. The far orbit narrows faster.
    M = lambda *v: mark_at(z, *v)
    sy = (1.0 - 0.168 * abs(h)) * (1.0 if go else 0.94)
    ys = (-6 if go else -4) + 31 * h
    near = (
        M(-44, -22, 1, 31, 56),
        ys + (6 + 9 * h) * z,
        -M(1.0, 1.041, 1.04, 0.931, 0.746),
        -(2.6 + 14 * h) * z,
        sy,
        -1,
    )
    far = (
        M(44, 61, 75, 84, 85),
        ys + (2 - 25 * h) * z,
        M(1.0, 0.88, 0.66, 0.35, 0.19) * sm(0.883, 0.755, z),
        (3 + 9 * h) * z,
        sy * (1 - 0.26 * sm(0.49, 0.95, z)),
        1,
    )
    return near, far


def eyebox(q, pitch):
    d, z, h = turn(q, pitch)
    pair = sockets(q.is_gojo, z, h)
    for x, y, k, a, r, b in pair if d == 1 else pair[::-1]:
        yield d * x, y, k * d, a * d, r, b * d


def irislocation(gaze, side, z, go):
    # the pupils converge a little for a very close look
    dx = cl(6.65 * gaze + side * max(z - 0.45, 0) * 1.03, -8.0, 8.0)
    return dx - (0.96 if go else 0.62), (-0.36 if go else -0.1)


def pupil(q, gaze, pitch):
    if q.faceangle == 2:
        return []
    d, z, h = turn(q, pitch)
    out = [
        q.skull(*applyxy(irislocation(gaze * b, b, z, q.is_gojo), x, y, k, a, r))
        if abs(k) > 0.085
        else None
        for x, y, k, a, r, b in eyebox(q, pitch)
    ]
    return [out[0] or out[1], out[1] or out[0]]


def absent(q, i):
    d, z, h = turn(q, 0)
    return (z > 0.84 and i == int(d > 0)) or (q.is_gojo and 2938 <= p.F < 3004 and i == 0)


def shape_of(go, op, fury):
    t = cl(op, 0, 1.36)
    # The tired lower lid is a broken, shallower curve, the upper lid
    # draws upward under the brow with a sharp outer corner.
    w = 1 if go else 1.04
    u = (12.95 if go else 9.15) * t * (1 - 0.072 * cl(fury))
    x = 21.65 * w
    inn = 4.6 + 1.65 * fury
    corner = -5.0 - 3.3 * fury - 2.0 * u / 12
    top = -u - 0.74
    low = 0.9 * u + 1.06
    if go:
        arc = join((-x, inn), (-16, top + 1.1, -3.2, top + 0.16), (8.1, top - 1.3, x, corner))
        rim = join(
            (-x, inn),
            (-16, top + 1.1, -3.2, top + 0.16),
            (8.1, top - 1.3, x, corner),
            (20, low - 6.2, 11.4, low - 1.6),
            (4, low + 1.36, -10.5, low - 1.31, -x, inn),
        ).close()
    else:
        arc = join((-x, inn), (-14, top + 2.88, -2, top + 1.2), (10, top - 0.7, x, corner - 0.97))
        rim = join(
            (-x, inn),
            (-14, top + 2.88, -2, top + 1.2),
            (10, top - 0.7, x, corner - 0.97),
            (18, low - 4, 9, low - 0.6),
            (-5, low + 1.1, -x, inn),
        ).close()
    return rim, arc, x, inn, corner, top, low


def eye_size(go, op, fury):
    # A micro-iris at the zenith and a fully revealed iris in motion.
    r = 9.04 if go else 7.74
    r *= cl(1.03 - 0.06 * fury + 0.025 * op, 0.847, 1.13)
    if go:
        if 5 <= p.F < 54:
            r *= 1.026
        if 1335 <= p.F < 1353:
            r *= 0.89
        if 1502 <= p.F < 1525:
            r *= 0.96
        if 1985 <= p.F < 2002:
            r *= 0.747
        if 2311 <= p.F < 2323:
            r *= 0.61
        if 3157 <= p.F < 3269:
            r *= 0.653
    if not go and 2813 <= p.F < 2826:
        r *= 0.35
    return r


def eye_glass(x, y, go, r, narrow, o, glint, colored=True, minor=False):
    # Rings of needles in the iris, two crescent reflections, a small circular
    # central pupil. Ink shapes are also useful when the light is off.
    if colored:
        if go:
            c0, c1, c2, c3, c4, c5 = "041335", "006ab1", "11d5ff", "cbfbff", "d8feff", "4e84ca"
        else:
            c0, c1, c2, c3, c4, c5 = "220109", "a70c23", "ff1b21", "ff9381", "ffdccb", "5c0413"
    else:
        c0, c1, c2, c3, c4, c5 = K, D64, D140, D220, WH, D36
    if o < 0.01:
        return
    sx, sy = getattr(p, "sight_scale", (1.0, 1.0))
    if minor:
        sx *= 0.91
        sy *= 1.0
    with tr(x, y, r * 0.1 * sx, -3.5, r * 0.1 * sy):
        with layer(cl(o)):
            oval(0, 0, 10, 10.12, grad(0, -9, 0, 9, c0, c1, c2, c3, stops=(0, 0.31, 0.63, 1)), c0, 0.73)
            oval(0, 0, 9.31, 9.72, None, c1, 0.56)
            oval(0, 1, 5.3, 5.34, rad(0, 0, 5.54, c3, c2, (c3, 0.008)), o=0.82)
            slash((-8.31, 3.21), (8.57, 3.06), 12.1, 1.76, c3)
            if detail(0.59) and not minor:
                for i in range(33 if go else 19):
                    a = i * 137.512
                    start = polar(9.69 - 0.6 * sin(i * 4.51), a)
                    end = polar(5.63 + 1.79 * cos(7.45 * i), a + 2.69)
                    slash(
                        start,
                        end,
                        0.35,
                        0.32 + 0.245 * (0.5 + 0.5 * sin(i * 54)),
                        c4 if i % 3 == 0 else c5,
                        0.77,
                    )
                oval(0, 0, 7.63, 7.72, None, c4, 0.17, 0.62)
                oval(0, 0, 5.49, 5.32, None, c1, 0.22, 0.51)
            if getattr(p, "macroeye", False) and not minor:
                for i in range(99):
                    a = i * 137.511 + 4.2 * sin(p.T * 3.7)
                    r0 = 4.1 + 0.93 * sin(i * 3.97)
                    t = polar(r0, a)
                    w = 0.055 + 0.13 * (1 + cos(i * 43.71))
                    slash(
                        polar(8.75 + 0.587 * cos(i * 14), a + 6), t, -0.31, w, c4 if i % 4 else c0, 0.76
                    )
                    if i % 5 == 0:
                        oval(*polar(5.7 + 0.7 * sin(i), a), w * 0.91, w * 0.61, c4)
                for j in range(3):
                    oval(0, 0, 3.3 + j * 0.75, None, None, c4, 0.123, 0.51)
            if go:
                oval(0, 0, 2.61, 2.47, c3)
                oval(0.05, 0.06, cl(2.2 * narrow, 1.18, 2.51), cl(2.23 * narrow, 1.38, 2.61), c0)
            else:
                if 2813 <= p.F < 2826:
                    oval(0, 0, 9, 9, c2)
                else:
                    oval(0, 0, 6.44, 6.4, None, c0, 0.69)
                    oval(0, 0, 4, 4, None, c0, 0.54)
                    oval(0.15, 0.38, 1.87, 2.47, c0)
                    slash((-5, 6.24), (5, 6.0), 2.69, 0.67, c4)
            draw(
                "M-9.57 -2.51Q-7.77 -10.19 -.17 -9.81Q6.17 -9.66 9.49 -3.3 Q2.17 -7.3 -9.57 -2.51Z",
                c0,
                o=0.55,
            )
            if go or minor or p.F < 2813 or p.F >= 2826:
                oval(-3.11 - glint, -3.48, 1.81 if go else 1.23, 1.38 if go else 0.92, WH)
                if go:
                    draw(
                        "M-4.71 -6.94L-4 -4.29 -1.61 -4.21 -3.88 -3.44 -3.48 -.66 -4.6 -3.14 -7.78 -2.44 -4.64 -3.9Z",
                        WH,
                    )
                oval(3.8, 4.25, 0.7, 0.56, c4)
                oval(5.1, 2.9, 0.36, 0.31, c4)
                if go:
                    slash((-7.34, 4.53), (-4.32, 6.4), 0.83, 0.54, WH)
            if glint > 0.06 and colored and not minor:
                flare(-3.66, -3.3, 17.1, c4, glint * 0.39, 0.26)


def scar_slot(op, fury, z, side):
    # Outer, lower socket. Visible even when the upper lid is down.
    u = cl(0.42 + 0.64 * op + 0.09 * fury)
    r = 3.66 * u
    return join(
        (-10, 2.1), (-2, -r - 0.5, 8.7, -3.6), (11, -6.1), (9, r + 2, -2, r + 0.27, -10, 2.1)
    ).close()


def minor_at(z, side):
    return 18 - 2.9 * z, 16.5 - 0.66 * z, 1.0, -18 + 7 * z, 0.95


def second_sight(op, fury, z, side, gaze, lighting=0, onlyglass=False):
    if side > 0 and z > 0.42:
        return
    with tr(*minor_at(z, side)):
        socket = scar_slot(op, fury, z, side)
        if not onlyglass:
            draw(socket, grad(0, -5, 0, 4, D64, D140, D220), K, 1.07)
            taper((-10, 2.4), (9, -4.1), 1.32, K, 1, -4.5)
            cuts(
                (10, -5.6, 12, -8.3, 1.01),
                (-5.5, 4.5, 8.0, 2.1, 0.78, 1.5),
                (-7, 2, -15, 3.4, 1.12, -1),
            )
            teeth((-7, 4), (-1, 6), 4, 109, 5, 0.52, K, 0.7)
        with clip(socket):
            eye_glass(
                -0.3 + 1.36 * gaze,
                0.17,
                False,
                3.9,
                0.83,
                lighting if onlyglass else 1.0,
                0.28,
                onlyglass,
                True,
            )


def light_eyes(q, op, gaze, pitch, fury, narrow, reflect, glint):
    x0, y0, a, _ = q.head
    d, z, h = turn(q, pitch)
    with q.canvas(), tr(x0, y0, q.headscale, a):
        for i, (x, y, k, w, r, side) in enumerate(eyebox(q, pitch)):
            if absent(q, i) or abs(k) < 0.13 or op < 0.20:
                continue
            with tr(x, y, k, w, r):
                rim, *rest = shape_of(q.is_gojo, op, fury)
                k0 = (
                    cl(reflect)
                    * sm(0.16, 0.46, op)
                    * (1 - 0.4 * sm(0.67, 0.84, z) if side * d > 0 else 1)
                )
                with clip(rim):
                    px, py = irislocation(gaze * side, side, z, q.is_gojo)
                    eye_glass(px, py, q.is_gojo, eye_size(q.is_gojo, op, fury), narrow, k0, glint)
                    if glint > 0.34:
                        glow(px, py, 15.6, "8eeaff" if q.is_gojo else "fd1a0e", 0.13 * glint)
                if not q.is_gojo:
                    second_sight(op, fury, z, side * d, gaze * side, k0, True)
                    if k0 > 0.41 and (side * d < 0 or z < 0.42):
                        mx, my, *_ = minor_at(z, side * d)
                        glow(mx, my, 8.31, "ff1621", k0 * 0.42, 5.28)
                        if 503 <= p.F < 575 or 1525 <= p.F < 1640:
                            flare(mx, my, 22.0, "ff2231", 0.48 * k0, 0.39)
                    if 503 <= p.F < 575:
                        with clip(rim):
                            slash((-16, 5), (19.7, -7.4), 2.76, 2.18, "ff3023", k0)


def deadeye():
    draw(
        "M-33 4L-36 -13 -23 -7 -25 -19 -16 -15 -2 -17 12 -15 17 -20 22 -16 35 -21 32 -13 42 -16 39 -9 47 -7 29 1 25 9 12 11 10 20 6 15 -5 19 -9 12 -16 15 -24 11 -32 12Z",
        K,
    )
    slash((-29, 5), (29, -9), -1.6, 1.2, D36)
    teeth((-28, -6), (-14, -13), 12, 162, 11, 1.07)
    teeth((-8, 11), (26, 3), 13, 117, 21, 1.12)
    teeth((20, -15), (35, -6), 14, -27, 16, 1.01)
    quill((17, -3, 31, -12, 0.7), (8, 3, 24, -3, 0.7), c=D90)
    tear(7, 9, 0.57, 7)


def ink_eye(go, op, fury, gaze, power, z, h, side, dead=False, smile=0):
    if dead:
        deadeye()
        return
    rim, cap, w, a, b, top, low = shape_of(go, op, fury)
    rage = cl(fury, 0.0, 1.4)
    glare = cl(power)
    if op < 0.205:
        # closed eye in the two memory cuts
        e = 3.0 - 7 * max(0, smile)
        bend = -3.6 - 7 * max(0, smile)
        slash((-22, 3), (22, e), bend, 2.35, K)
        slash((-14, 3), (22, e - 3.1), bend - 1, 1.12, K)
        slash((-24, 1), (16, e - 7.55), bend - 1.3, 0.71, D36)
        slash((-15, 10), (17, e + 6), 2.1, 0.76, D36)
        teeth((13, e), (21, e - 0.57), 5, -36, 5, 0.8, K)
        top = min(-6, e - 7)
        low = 5
    else:
        draw(
            join((-31, 9), (-22, -7), (-2, top - 9), (32, b - 8), (19, b + 3), (5, 3), (-23, 10)),
            grad(2, top - 5, 4, 10, (D64, 0.35), (D64, 0)),
        )
        draw(
            rim,
            grad(0, top - 1, 0, low, D140, D220, PAPER, WH, stops=(0, 0.24, 0.81, 1)),
            K,
            1.26 if not go else 0.99,
        )
        with clip(rim):
            px, py = irislocation(gaze, side, z, go)
            if go and 1985 <= p.F < 2002:
                oval(px, py, 8.64, 8.16, WH, D36, 0.94)
                oval(px, py, 1.41, 1.58, K)
                oval(px + 2.7, py - 0.3, 1.14, 0.67, D90)
                oval(px - 4.7, py - 2.4, 1.02, 1.0, D64)
                slash((px - 6, py - 4), (px + 4, py - 5), -1.21, 0.47, D140)
            else:
                eye_glass(px, py, go, eye_size(go, op, fury), 0.94, 1, 0.22, False)
            fill(grad(0, top - 1, 2, top + 7, (K, 0.75), (K, 0.03)))
        # Weight on the inboard canthus, split tips at outer corner.
        line(cap, K, 1.57 if go else 2.08)
        if go:
            draw(
                join(
                    (-w - 0.23, a + 1),
                    (-21, top + 4, -8, top - 1.67),
                    (7, top - 3, 18, b - 1.05),
                    (29, b - 3.2),
                    (22, b + 1.5),
                    (20, b + 6),
                    (19, b + 1.22),
                    (11, top - 0.16, -5, top + 0.7),
                    (-16.79, top + 2.32, -w + 0.99, a + 1),
                ).close(),
                K,
            )
            slash((-23, a - 2), (22, b - 5), -12 - 1.4 * op, 1.29, K)
            slash((-17, top + 1.04), (14, top - 2), -4, 0.6, D64)
            slash((20, b + 0.7), (12, low - 2.6), -4, 0.72, K)
            slash((-18, low - 1), (11.5, low - 0.6), 3.6, 0.89, DARK)
            slash((-6, low + 0.86), (10, low + 0.61), 2.35, 0.56, D36)
            for j in range(5):
                e = (10 + j * 2.65, mix(top, b, 0.32 + 0.14 * j))
                taper(e, off(e, 2.46 + 0.89 * j, -5 + 0.61 * j), 0.83, K, 0.94, 1.16)
            for j in range(4):
                e = (10.3 + j * 2.3, low - 1.4 - 1.12 * j - 0.41 * j * j)
                taper(e, off(e, 2 + j * 0.56, 3.93 - 0.79 * j), 0.67, K, 0.73, 0.1)
            lightpen(join((-21, top + 4), (-9, top - 6, 9, top - 4), (20, b - 3)), 0.67, 0.82)
        else:
            draw(
                join(
                    (-w - 2, a + 1),
                    (-18, top + 0.12, -3, top - 0.51),
                    (15, b - 1.2),
                    (30, b - 4),
                    (22, b + 0.53),
                    (14, b + 1),
                    (0, top + 1.5),
                    (-15, top + 3, -w + 2, a),
                    (-w, a + 3),
                ).close(),
                K,
            )
            cuts(
                (-20, a - 1.7, 20, b - 6, 1.25, -4),
                (-14, a - 6, 14, b - 8, 0.71, -4),
                (18, b, 13, low - 2, 1.08, -4),
                (-16, a + 2, 12, low + 0.7, 0.92, 4.5),
                (2, low + 1, 18, low - 1, 0.61, 2),
            )
        sl(join((-26, a - 1), (-21, a + 1), (-17, a + 4)), D36, 0.77)
        slash((-15, low + 4.4), (12, low + 2.7), 3.47, 0.71, D64, 0.93)
    # Brow inclination and lift independent of upper lid.
    own = cl((p.F - 140) / 51)
    base = min(top + 6 - (4.88 if go else 4.1), -8) - (8.4 if go else 5.6) * (1 - rage * 0.68)
    if op < 0.2:
        base -= 4
    if not go:
        base += 0.6
    outer = base - 5 - rage * (11 if go else 12)
    mid = outer - 0.62
    b0 = (-29.0, base + 2.3 * rage)
    brow = join(
        b0,
        (-19, base - 5.2, -1, mid + 1.9),
        (10, outer - 1.4),
        (31, outer - 1.6 + (1 - rage) * 4),
        (16, outer + 1.1),
        (6, outer + 2.66),
        (-9, mid + 4.7),
        (-24, base + 6.1 * rage),
        (b0[0] + 0.2, b0[1] + 3),
    ).close()
    draw(brow, D140 if go else K)
    slash(off(b0, 1.0, 3.16), (-2, mid + 3), -0.95, 1.06, K)
    slash(off(b0, 3.0, -1.0), (31, outer - 1.3), -6.7, 1.26, K)
    if go:
        slash(off(b0, 3.0, 1.0), (14, outer - 0.55), -6.53, 1.0, D220)
    if detail(0.85):
        teeth(off(b0, 0.7, 1.61), (9, outer), 6.1, -32, 14, 0.55 if go else 0.76, D36, 0.89)
        teeth((-24, a - 2), (-17, a + 5.4), 6.5, 147, 7, 0.49, D36, 0.8)
        teeth((7, low + 3), (14, low + 0.44), 4.22, 64, 6, 0.47, D36, 0.77)
        slash((-32, a - 4), (-23, base + 5), -0.31, 0.64, D36)
    if not go:
        second_sight(op, fury, z, side, gaze)
