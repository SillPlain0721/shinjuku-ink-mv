"""第 7 幕 ｜ 苍赫相合、虚式茈·爆发。"""

import paint as p
import random
from arms import A
from celluloid import dust, gradekey, player
from ensemble import circ
from figure import Fighter, gojo_rig
from gestures import band
from lens import cel, plane
from math import cos, sin
from noir import K, WH, scratch
from paint import (
    angle,
    blade,
    clip,
    dist,
    draw,
    fill,
    flare,
    glow,
    grad,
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
    D220,
    D36,
    D64,
    D90,
    DARK,
    PAPER,
    cuts,
    framevisible,
    lightpen,
    quill,
    sl,
    slash,
    teeth,
)
from performers import focuspt
from studio import track
from vertigo import onhead
from violet import ash
from weather import cloud, sky

nowlight = ("00020b", "06091a", "33323b", "736c62", "b2a68f", "fff8d9")
penumbra = ("000207", "030512", "11111c", "34303a", "47434a", "8c8780")
solstice = ("090012", "1b0039", "580e84", "a920cf", "ef72fb", "ffefff")


def spreadarms(s):
    t = s.F
    v = sm(2939, 2944)
    a = sm(2946, 2973)
    u = sm(2971, 2984)
    l = sm(2981, 3002)
    # Collar carries the sternum. Arms uncurl out of a supinated guard, the
    # fingers relax separately on the second lap of the two lights.
    j = sm(2977, 2983)
    g = sm(2982, 2995)
    k, y = track(
        2938,
        (3.81, 821),
        2939,
        (3.76, 731),
        2940,
        (3.66, 605),
        2942,
        (3.36, 417),
        2943,
        (3.273, 361),
        2944,
        (3.09, 341),
        2948,
        (3.03, 375),
        2955,
        (2.81, 398),
        2966,
        (2.69, 385),
        2971,
        (2.23, 394),
        2975,
        (1.74, 344),
        2977,
        (1.43, 328),
        2980,
        (1.12, 323),
        2985,
        (0.982, 315),
        2990,
        (0.954, 313),
        2997,
        (0.927, 302),
        3004,
        (0.93, 299),
        flow=0.92,
    )
    arms = (
        A(
            -225 - 9 * j,
            174 - 33 * j + 6 * g,
            -321 - 45 * j,
            241 - 43 * j + 9 * g,
            0.914,
            -21 + 19 * j - 7 * g,
            "open",
            1,
            -1,
            0.13 + 0.14 * g,
            (0.77, 0.19, 0.28, 0.43, 0.62),
            shot=-97 - 3 * g,
        ),
        A(
            204 + 31 * j,
            151 - 4 * j - 6 * g,
            341 + 33 * j,
            224 - 22 * j + 6 * g,
            0.871,
            11.0 - 2 * g,
            "open",
            1,
            1,
            0.13 + 0.13 * j,
            (0.78, 0.23, 0.29, 0.43, 0.63),
            shot=93 + 4 * g,
        ),
    )
    h = -89 - 13 * v - 6 * a + 6 * u
    q = gojo_rig(
        640 - k * (2.0 - 2 * v + 1.9 * l),
        y - k * h,
        k,
        a=0.61 - 1.11 * j + 0.39 * g,
        d=1,
        q=0.064 * (1.0 - a),
        hip=(-7 + 6 * g, 239.0 + 17.0 * u, 1),
        head=(6.3 - 2.3 * v - 3.0 * u, h, 2.0 - 3 * v + 0.9 * u, 1.576 - 0.081 * a - 0.312 * u),
        arms=arms,
        view=0.016 * sm(2940, 2945) - 0.011 * a,
        tilt=-3.1 + 3 * u,
        wind=-34 + 49 * sin(t * 0.16) + 11 * a,
        rag=1,
        tail=False,
    )
    return Ascendant(**vars(q))


def lastsky(s):
    t = s.F
    u = sm(2938, 3007)
    with plane(s, 0):
        sky(
            s,
            ("001333", "7597b6", "fffdf6", "eae6e8", "fffbd5"),
            -313 + 31 * u,
            -207 + 31 * u,
            1.113,
            -0.43,
            0.979,
            mist=0.831,
            seed=181,
            side=0.044,
        )
        fill(
            grad(
                0,
                -21,
                34,
                718,
                ("001b3d", 0.69),
                ("083058", 0.41),
                ("4b6991", 0.15),
                ("eee5e9", 0.81),
                ("fffefa", 0.89),
                ("fefdea", 0.97),
                stops=(0, 0.181, 0.27, 0.52, 0.77, 1),
            )
        )
        glow(969, 577, 741, "fffddf", 0.34)
    with plane(s, 1):
        for j in range(19):
            x = -97 + j * 91 + 57 * u
            y = 201 + 38 * sin(j * 71) + 16 * u
            cloud(
                x,
                y,
                169 + 54 * cos(37 * j),
                0.61 if j % 3 else 0.19,
                "233456" if j % 3 else "ada0a5",
                "faf2ea",
                j * 71 + 4,
                11 * sin(j) + 3 * u,
                0.266 + 0.053 * cos(j),
            )
        for j in range(8):
            x = 121 + j * 161 + 89 * u
            cloud(
                x,
                262 + 39 * sin(j * 713) + 44 * u,
                181 + 51 * cos(j * 91),
                0.53,
                "cec1c2",
                "fff9e9",
                27 + j * 3,
                12 * sin(31 * j),
                0.16,
            )
        glow(1134, 361, 116, "fff8df", 0.34, 414)
        glow(1196, 302, 321, "fff0db", 0.34, 299)
        dust(s, 187, 741, 1.51, 0.71, 0.47, "fcf8ed", 2.11, -147)
        ash(s, 201, 77, 0.51, 1, "1e2331", 0.61)


def arcs2(t):
    # Space trajectory sampled on the 30Hz pencil test; red and blue pass
    # in front of and behind the chest alternately.
    r = track(
        2976,
        (39, 1011, 79),
        2977,
        (66, 716, 57),
        2978,
        (219, 681, 51),
        2979,
        (474, 665, 37),
        2980,
        (642, 677, 34),
        2981,
        (789, 635, 32),
        2982,
        (917, 613, 29),
        2983,
        (997, 617, 27),
        2984,
        (1078, 609, 24),
        2985,
        (1102, 565, 22.4),
        2986,
        (1057, 517, 18),
        2987,
        (929, 489, 17),
        2988,
        (751, 491, 17),
        2989,
        (529, 471, 17),
        2990,
        (356, 446, 15),
        2991,
        (256, 451, 21),
        2992,
        (222, 413, 22),
        2993,
        (344, 386, 18),
        2994,
        (581, 377, 17),
        2995,
        (809, 355, 15.0),
        2996,
        (915, 323, 21.0),
        2997,
        (847, 271, 20),
        2998,
        (662, 214, 17),
        2999,
        (507, 208, 16.0),
        3000,
        (429, 167, 21),
        3001,
        (535, 116, 21),
        3002,
        (640, 88, 23),
        flow=1.0,
        f=t,
    )
    b = track(
        2976,
        (1321, 1064, 42),
        2977,
        (1116, 711, 34),
        2978,
        (942, 687, 31),
        2979,
        (801, 655, 29),
        2980,
        (637, 674, 21),
        2981,
        (511, 635, 22),
        2982,
        (396, 611, 19),
        2983,
        (313, 591, 16),
        2984,
        (233, 581, 14),
        2985,
        (206, 571, 16),
        2986,
        (245, 506, 14),
        2987,
        (361, 484, 13),
        2988,
        (558, 480, 14),
        2989,
        (754, 459, 16),
        2990,
        (925, 436, 17),
        2991,
        (1027, 451, 14),
        2992,
        (1067, 417, 13),
        2993,
        (935, 387, 9),
        2994,
        (721, 362, 10),
        2995,
        (471, 355, 11),
        2996,
        (366, 319, 14),
        2997,
        (433, 265, 14),
        2998,
        (614, 215, 14),
        2999,
        (769, 206, 15),
        3000,
        (819, 168, 14),
        3001,
        (736, 119, 12),
        3002,
        (640, 88, 23),
        flow=1.0,
        f=t,
    )
    return r, b


def atomglide(s, j):
    x, y, r = arcs2(s.F)[j]
    xx, yy, rr = arcs2(s.F - (0.29 if j or s.F <= 2985 else 0.53))[j]
    col = "099cff" if j else "ec0b12"
    core = "fffef9" if j else "ff080f"
    angle0 = angle((x, y), (xx, yy))
    speed0 = min(211, dist((x, y), (xx, yy)))
    if j:
        speed0 *= 0.58
    with tr(x, y, 1, angle0):
        glow(0.29 * speed0, 0, r * 4.7 + 0.58 * speed0, col, 0.74 if j else 0.22, r * 4.1)
        with cel(1.0, max(1.0, r * (0.27 if j else 0.32))):
            if j:
                blade((0, 0), (speed0, 0), r * 1.6, "9ce1ff", 0.8)
                oval(0, 0, r * 1.16, r * 1.2, "62dcff")
            else:
                oval(0.53 * speed0, 0, r * 1.46 + 0.51 * speed0, r * 1.43, "1c0324", o=0.91)
                oval(0.5 * speed0, 0, r * 1.21 + 0.53 * speed0, r * 1.11, "d40214", o=0.97)
                oval(0.44 * speed0, 0, r * 0.91 + 0.42 * speed0, r * 0.61, "f0000b", o=0.71)
                seg(0, 0, speed0, 0, col, r * 1.91, 0.97)
        if j:
            oval(0, 0, r, r, WH)
            for m in range(4):
                a = 29 * s.F + m * 98
                circ(0, 0, r * 1.17, a, 138, 1.4, WH, 0.83, m + 4, 1, 0.86, 0.17)
            glow(0, 0, r * 1.63, "ffffff", 0.91)
        else:
            oval(0, 0, r * 0.76, r * 0.79, core, o=0.64)
            seg(-r * 0.2, 0, speed0, 0, "f80213", r, 0.56)
        for m in range(6):
            y0 = sin(m * 54 + s.t * 38) * r * (1.0 + 0.17 * m)
            slash((7, y0), (speed0 * (0.91 + 0.24 * m), y0 * 0.43), -0.43, 0.94, col, 0.57)
    if j:
        focuspt(s, x, y, r * 6.1, "0587ff", 0.65, 0.93, 109)
        focuspt(s, x, y, r * 3.7, "c6eaff", 0.81, 0.93, 69)
    else:
        focuspt(s, x, y, r * 2.4, "c90012", 0.24, 0.83, 0)


def whitepoint(s, x, y, r, k=1, a=0, reach=461):
    with tr(x, y, 1.0, a):
        glow(0, 0, r * 4.67, "a509ff", 0.81 * k)
        glow(0, 0, r * 2.73, "ff32eb", 0.81 * k, r * 1.96)
        oval(0, 0, r, r, "ffffff", o=k)
        for j in range(9):
            r0 = r * (1.69 + 1.21 * sin(j * 12.71) ** 2)
            tp = polar(r0, 23 + 40 * j)
            blade((0, 0), tp, r * 0.21, "ffe2ff", 0.97 * k)
        glow(0, 0, r * 1.43, "ffffff", k)
        focuspt(s, 0, 0, reach * 0.45, "b237ff", k, 0.77, reach * 1.31)
        focuspt(s, 0, 0, reach * 0.25, "ff82ff", k, 0.82, reach * 0.84)
    flare(x, y, reach, "ea05ff", 0.96 * k, r * 0.13)
    slash((x - reach * 0.71, y), (x + reach * 0.81, y), -0.07, 2.3, "ffbcff", k)


def corona0(s, y, rad0, z, pulse0=1):
    seed = int(s.F * 2)
    rd = random.Random(seed)
    with tr(641, y, rad0 / 97.0, 0):
        pts = []
        for j in range(107):
            amp = rd.uniform(0.96, 1.07)
            if j % 7 == 0:
                amp *= 1.11
            pts.append(polar(97 * amp, 360.0 * j / 107))
        for j in range(83):
            a = j * 137.5
            u = rd.uniform(101, 147)
            slash(
                polar(79, a),
                polar(u, a),
                rd.uniform(-6, 5),
                rd.uniform(1.0, 9.0),
                "e000ef",
                rd.uniform(0.29, 0.71),
            )
        glow(0, 0, 314, "1814eb", 0.91)
        glow(0, 0, 218, "6900ff", 0.98)
        glow(0, 0, 178, "9700ff", 1.0)
        glow(0, 0, 149, "f001ff", 1.0)
        glow(0, 0, 157, "ff00ff", 0.99)
        draw(pts, "ffffff", "ff01ff", 4.73)
        glow(0, 0, 113, "fffaff", 1.0)
        draw(pts, "ffffff")
    flare(641, y, 791 + 281 * z, "eb0eff", 0.99, 21)
    flare(641, y, 769 + 311 * z, "feafff", 1.0, 9)
    blade((-63, y), (1398, y), 7.1, "fffaff", 1.0)
    with tr(641, y):
        glow(0, 0, 566, "ef00ff", 0.54, 21)
        glow(0, 0, 554, "fff4ff", 0.91, 9)
        if z < 0.76:
            glow(-352, 0, 61, "da03ff", 0.91, 23)
            glow(-353, 0, 24, "fffeff", 1.0, 9)
            focuspt(s, -347, 0, 94, "2321ff", 0.59, 0.76, 71)
            glow(548, 229, 36, "cc0aff", 0.41, 55)


# 镜头 161 · 苍赫相合。60 fps 第 5876 至 6007 帧。专用原画见 eclipseface.py。
def conjunction(s):
    t = s.F
    if t >= 3003:
        return supernova(s)
    head = sm(2941.67, 2943.91)
    v = sm(2953, 2978)
    u = sm(2971, 2984)
    z = sm(3001.5, 3002)
    s.lens(
        -1.6 + 2 * u, 1.3 * cos(t * 0.31), 1.018 - 0.013 * v, -0.81 + 0.71 * head + 0.13 * v, 0.14, 0.31
    )
    s.tone = 0.208
    s.grain = 0.39
    s.vign = 0.146
    s.bloom = 0.306 + 0.21 * z
    s.edge = 0.52
    j = pulse(2941.67, 1.51)
    s.soft = track(
        2938,
        3.6,
        2941,
        6.1,
        2943,
        6.6,
        2945,
        2.1,
        2948,
        0.04,
        2951,
        0.01,
        2956,
        3.41,
        2962,
        0.03,
        2969,
        0.01,
        2974.4,
        4.44,
        2977,
        0.63,
        2980,
        0,
        3000,
        0,
        3002,
        0.11,
    )
    s.blur(0, -36 * j, -0.043 * pulse(2975.6, 2.6), 1.3 * j)
    lastsky(s)
    q = spreadarms(s)
    pitch = 1.0 - 1.15 * head - 0.23 * v
    g = -0.063 + 0.057 * v
    op = 0.03 + 0.76 * head + 0.12 * u
    with plane(s, 2):
        if 2976.63 < t < 3002:
            back0 = 1 if t < 2983.0 or t >= 2995.83 else 0
            if abs(t - 2980) > 0.77 and abs(t - 2988.5) > 1.0 and abs(t - 2998) > 0.735:
                atomglide(s, back0)
            if 2993.76 <= t < 2994.76:
                atomglide(s, 1)
        key0 = gradekey(penumbra, nowlight, head * 0.992 + 0.008 * u)
        q = player(
            s,
            q,
            key=key0,
            highkey=True,
            rim="fffce5",
            side=-1,
            edge=3.5 - 1.6 * u,
            shade=0.24 - 0.217 * head + 0.012 * v,
            eyes=False,
        )
        from eclipseface import gleam

        with onhead(q):
            gleam(s, q)
        if 2976.63 < t < 3002 and not 2993.76 <= t < 2994.76:
            atomglide(s, 1 - back0)
        if u > 0.04:
            glow(131, 551, 291, "ffefce", 0.23 * u, 219)
            glow(1137, 562, 287, "fff3de", 0.29 * u, 216)
            glow(161, 609, 154, "fffce4", 0.43 * u, 111)
            glow(1114, 611, 171, "fffbf0", 0.43 * u, 106)
        if z > 0.01:
            whitepoint(s, 641, 88, 26 + 33 * (t - 3002), z, 21 + 43 * (t - 3002), 777)
            glow(644, 131, 191, "9a16ff", 0.31 * z, 491)
    with plane(s, 3):
        dust(s, 133, 31, 1.36, 0.91, 0.56, "ede9db", 2.4, -91)
        if t > 2944:
            ash(s, 61, 13, 0.74, -1, "0c1222", 1.6)
        if z:
            for i in range(4):
                xx, yy = (644 + 13 * cos(i * 21), 254 + 113 * i)
                glow(xx, yy, 27 + 13 * i, "f03ef4", 0.39 * z, 7 + 4 * i)
            glow(641, 338, 33, "de21fd", 0.18 * z, 413)


def supernova(s):
    t = s.F
    u = sm(3003, 3004)
    k = sm(3004, 3005.5)
    v = sm(3005, 3007)
    b = sm(3007, 3008)
    s.grain = 0.09
    s.edge = 0
    s.vign = 0
    s.tone = 0.04
    s.bloom = 0.121
    s.lens(2.0, -1.0, 1.01, -0.17, 0.0, 1.1)
    with plane(s, 0):
        fill("ffffff")
        if t < 3005.0:
            trace = [(-55, -30), (1362, -90), (1357, 301)]
            rd = random.Random(839)
            for i in range(98):
                x = 1321 - i * 14.3
                y = 339 - 139 * abs(cos(0.0037 * x)) + rd.uniform(-9.0, 9.0) + u * 361
                trace.append((x, y))
            draw(trace, grad(643, 79, 642, 694, "000002", "090012", "370d8d"), "9904ff", 2.0)
    q = spreadarms(s)
    with plane(s, 2):
        key0 = gradekey(
            ("000000", "000002", "000000", "020004", "080015", "d40eff"), solstice, u * 0.69 + 0.11 * k
        )
        player(
            s,
            q,
            key=key0,
            highkey=True,
            rim="cf11ff",
            side=-1,
            edge=3.81,
            shade=0.24,
            op=0.86,
            gaze=-0.04,
            pitch=-0.36,
            fury=0.6,
            smile=0.76,
            say=0.17,
            eyes=False,
        )
        if t < 3005.0:
            corona0(s, 89, 107 + 301 * u, u)
            glow(639, 95, 489 + 594 * u, "dc00ff", 0.24, 92 + 411 * u)
            glow(641, 83, 191 + 448 * u, "fffaff", 0.83, 129 + 437 * u)
        else:
            glow(641, 127, 213, "ea24ff", 0.63, 379)
            glow(641, 9, 376, "ffffff", 0.91, 169)
            focuspt(s, 640, 84, 278, "f711ff", 0.41, 0.81, 0)
            for side in (1, -1):
                glow(641 + 551 * side, 606, 301, "ffffff", 1.0, 469)
                glow(641 + 419 * side, 661, 161, "dc0cff", 0.47, 167)
    with plane(s, 3):
        for side in (-1, 1):
            glow(641 + 476 * side, 593, 209, "ea11ff", 0.53, 101)
        if k:
            glow(641, 84, 482, "ffffff", 0.69 * (1.0 - v), 347)
            glow(641, 6, 442, "ffffff", 0.96, 239)
    s.blur(0.0, -7.0 * k, 0.023 + 0.123 * u + 0.106 * k - 0.131 * v, 0.38, 641, 88)
    s.white = 0.36 * pulse(3005, 0.361) + b * 0.91
    if t >= 3005:
        with plane(s, 3, local=True):
            for side in (-1, 1):
                glow(641 + 487 * side, 639, 369, "fffaff", 0.956, 417)
            glow(642, 149, 276, "fb03ff", 0.33, 404)
            if t < 3006:
                glow(641, 27, 577, "fffaff", 0.81, 266)
    s.soft = 0.21 + 1.51 * u - 1.0 * v


# 镜头 162 · 虚式茈·爆发。60 fps 第 6008 至 6081 帧。
def detonation(s):
    if s.F < 3008:
        return supernova(s)
    s.base = "fdfdfd"
    s.grain = 0
    s.bloom = 0
    s.vign = 0
    s.tone = 0
    s.edge = 0


def supplication(i, a):
    # Supinated, separated fingers, pinky near camera. At the crossover the
    # index falls, then lifts against the approaching rim. +x is distal.
    with tr(0, 0, 1.0, 3.0 - 7 * a):
        # thumb at the cleft, visible beyond the far edge of the palm
        draw(
            "M5 -3L19 -21 32 -26 54 -24Q71 -28 81 -36Q89 -37 91 -31L84 -18 72 -9 58 1 25 9Z",
            grad(38, -29, 43, 2, PAPER, D180, D110, D64),
            K,
            1.97,
        )
        draw("M19 -11L33 -22 59 -22 73 -25 64 -18 82 -24 56 1 44 -1Z", D110)
        sl("M66 -19L63 -23 M64 -17L60 -22 M85 -27L86 -30 90 -32 M45 -13L55 -18", D36, 1.16)
        lightpen("M27 -23L34 -25 57 -23 67 -26 M78 -33L85 -35")
        teeth((22, -13), (39, -21), 12, 58, 9, 1.17, D36)
        for j, (px, py, sc, ang) in enumerate(
            ((64, -9, 1.0, -3), (67, -1, 1.07, -1), (65, 6, 0.99, 4), (60, 13, 0.82, 9))
        ):
            with tr(px, py, sc, ang - 4.7 * sin(i + j * 0.74 + a * 2.21)):
                draw(
                    "M-19 -6L2 -10 21 -11 35 -16 47 -18 59 -24Q72 -26 68 -17L53 -5 39 2 21 7 1 11 -16 12Z",
                    grad(19, -13, 22, 9, PAPER, D220, D180, D140, D110),
                    DARK,
                    1.61,
                )
                draw(
                    "M-9 1L16 2 5 -3 24 1 20 -5 30 -3 41 -7 40 -4 66 -17 54 -7 34 2 18 7 5 11 -17 11Z",
                    D110,
                )
                draw("M49 -17L55 -21Q72 -31 69 -22L63 -17 57 -15Z", D36, K, 1.1)
                sl(
                    "M17 -9L22 -5 17 -3 M20 -10L24 -5 M37 -15L41 -10 38 -8 M33 -14L37 -10 M48 -16L51 -12 M54 -18L57 -20 64 -22",
                    D36,
                    1.09,
                )
                teeth((3, 5), (17, 4), 7, -121, 7, 1.14, D36, 0.84)
                lightpen("M-7 -7L7 -9 18 -9 M22 -10L34 -14 46 -17 M58 -21L63 -23", 1.11)
        draw(
            "M-17 -19L8 -18 29 -22Q46 -22 57 -16L69 -18 89 -11 74 1 83 8 70 17 58 25 35 29 15 23 -19 19Z",
            grad(31, -25, 23, 31, PAPER, D220, D180, D140, D64),
            DARK,
            1.81,
        )
        draw(
            "M-4 -13L21 -14 38 -19 59 -12 75 -15 82 -12 64 -6 61 2 69 -1 66 9 58 9 64 12 57 18 37 22 31 18 38 8 26 16 7 6 24 4 10 -5 -5 -1Z",
            D180,
        )
        draw(
            "M-2 2L18 11 17 4 29 16 45 17 63 10 67 0 71 6 77 2 75 9 56 23 35 27 13 21 -8 17Z M9 -11L34 -8 26 -14 50 -10 40 -5 32 -6 38 2 29 1Z",
            D110,
        )
        sl(
            "M6 -14L19 -16 42 -15 M12 -2Q32 4 46 -11 M42 11L55 2 57 -10 M53 14L67 6 M39 -5L58 -10 M24 13L39 16 44 13 M64 -8L76 -10 88 -11",
            D36,
            1.51,
        )
        quill(
            (4, 6, 46, 16, 1.7, 4),
            (18, -18, 50, -14, 1.83, -4),
            (28, 14, 51, -7, 1.61, -5),
            (22, -6, 42, -9, 1.71, 4),
        )
        teeth((5, 13), (43, 24), 14, 223, 16, 1.11, D36)
        teeth((51, 12), (62, 11), 21, -44, 7, 1.0, D64)
        scratch(13, 9, 13, 21, 12, 1.0, 0.83, 0.91, D64, 0.71, 14)
        lightpen("M-9 -17L6 -17 30 -21 42 -21 M25 -12L38 -11 M47 -13L55 -13 68 -16 M59 -4L72 -6", 1.6)
        with tr(-4, 0, 0.95, 105):
            band(0, 1, 1.0, 6)


def sleevecrest(i, lift):
    # Use the clavicle and biceps to drive one silhouette through the sleeve.
    with tr(0, 0, i * 2 - 1, 0, 1):
        outline = "M24 -34L51 -24 67 -14 99 -7 124 4 145 21 172 54 185 61 181 70 175 79 166 90 153 98 129 110 111 104 103 93 93 87 85 68 67 53 31 41 16 16Z"
        q = draw(outline, grad(57, -21, 109, 88, D110, D64, D36, DARK, D36), DARK, 2.26)
        with clip(q):
            draw(
                "M9 1L51 -19 65 -12 91 -5 112 1 137 13 155 33 141 26 120 14 87 8 65 -2 30 -7 51 4 65 5 76 12 111 15 103 17 141 29 127 26 152 40 139 38 169 55 161 57 175 64 167 64 151 58 149 63 137 58 131 64 108 57 113 63 98 57 108 72 84 61 98 74 66 61 37 44Z",
                D36,
            )
            draw(
                "M48 -16L65 -11 87 -6 115 3 132 13 112 7 97 5 79 -3 69 -3 68 -6 M91 5L108 8 130 19 122 17 151 34 120 22 127 26 114 23 M65 15L83 19 71 19 101 31 79 28 114 46 95 42 73 32 82 40 61 31Z",
                D90,
            )
            draw(
                "M137 105L162 85 154 86 178 69 184 53 179 54 168 70 144 83 152 75 135 82 118 88 135 87 117 96 141 94 101 111 128 103Z M83 80L100 87 97 74 110 84 112 74 121 91 109 88 126 107 101 98Z",
                D90,
            )
            draw(
                "M153 59L132 40 149 45 124 28 147 38 167 54 159 55 167 61 153 53 M96 24L119 28 112 28 139 44 112 37 126 45 101 34 94 37 75 21 M82 54L121 66 111 68 133 71 114 78 100 68Z",
                K,
            )
            sl(
                "M66 -8L78 -5 86 -4 97 1 M91 7L113 14 144 34 M104 17L137 31 M79 16L96 20 M73 21L105 37 M123 43L148 55 M101 56L123 61 M137 65L161 72 M123 88L149 78 159 70 M118 97Q158 92 177 67",
                D110,
                1.22,
            )
            quill(
                (91, -7, 134, 17, 2.07, -6),
                (119, 14, 153, 42, 1.53, -5),
                (44, 0, 89, 10, 1.46, -4),
                (115, 104, 177, 67, 2.11, 9),
                (48, 19, 94, 37, 1.66, -4),
                (106, 74, 104, 96, 1.9, 3),
            )
            teeth((73, 5), (115, 19), 19, 25, 18, 1.16, DARK)
            teeth((113, 89), (153, 77), 19, -149, 19, 1.18, DARK)
            teeth((135, 103), (169, 84), 16, -34, 11, 1.21, D64)
            scratch(142, 28, 31, 41, 18, 1.21, 1.71, 0.25, DARK, 0.82, 813 + i * 74)
            lightpen(
                "M41 -26L56 -19 74 -11 94 -7 109 -1 M121 4L134 13 160 41 M165 47L171 54 182 63 M169 82L160 91 141 101",
                1.51,
            )
        # shirt folds tied across the upper pectoral
        draw("M29 26L43 17 75 28 98 34 107 48 90 42 107 62 91 58 75 47 90 66 73 54 52 41 38 40Z", D36)
        draw("M24 52L43 39 63 41 95 63 79 59 89 70 68 54 73 63 56 51 M45 54L83 74 43 61Z", DARK)
        cuts(
            (29, 30, 82, 34, 1.44, -1),
            (37, 40, 86, 56, 1.23, -5),
            (83, 59, 104, 93, 1.93, -4),
            (106, 89, 127, 109, 2.41, 4),
            c=D64,
        )
        teeth((89, 73), (99, 88), 19, -148, 12, 1.0, K)


class Ascendant(Fighter):
    def faceart(self, **kw):
        from eclipseface import diagram

        x, y, a, _ = self.head
        with tr(x, y, self.headscale, a):
            diagram(self)

    def trunk(self):
        with clip(
            "M-169 75L-123 15 -92 -4 -54 -23 -38 -29 0 -37 43 -28 97 -4 130 19 161 67 172 273 -171 273Z"
        ):
            super().trunk()

    def shoulder(self, i):
        return off(super().shoulder(i), 0, 38 + 1.37 * sin(p.T * 9.1 + i))

    def shoulderblend(self, i):
        sleevecrest(i, sm(2970, 2985))

    def arm(self, i, seg=0):
        if seg != 2:
            return super().arm(i, seg)
        super().arm(i, 4)
        v = self.arms[i]
        if framevisible(*v.w, 161):
            with tr(
                *v.w,
                v.scale * (i * 2 - 1),
                (-1 if not i else 1) * (11.0 - 6 * sm(2984, 2994) + 3 * sin(p.T * 5.2)),
                v.scale,
            ):
                supplication(i, sm(2980, 2996))
