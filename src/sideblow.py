"""第 7 幕 ｜ 双向交锋、重击反相、旋身反击等分镜。"""

import paint as p
import random
from PIL import Image as I
from anvil import redcut
from blocking import gojo_pose, sukuna_pose, bindhand, keyact
from cascade import duskglass, pearl
from celluloid import dust, dyes, gradekey, windline
from choreo import put
from energy import boltpaths
from hell import nibburst
from kinetics import coronaedge, strand
from lens import cel, plane
from math import cos, sin
from noir import K, WH, scratch
from paint import blade, cl, clip, draw, fill, glow, grad, ip, line, off, polar, pulse, sm, tr
from pavement import centeractor
from pencil import D140, D180, D200, D220, D36, D64, D90, DARK, PAPER, cuts, join, sl, slash, teeth
from performers import focuspt
from pin import redbounce
from portent import disintegrate
from rebuild import thaw
from reversal import inkspray
from scenery import savebrush
from studio import point, track
from violet import ash
from weather import iceflare
from window import curtain

brass = ("030511", "141423", "42343a", "806b66", "c8a091", "fff3d8")
scarlet = ("08000a", "19010c", "5f0e19", "c22b31", "ff8064", "fffdd9")
flashinks = ("030001", "040001", "100002", "750000", "fffaf3", "ffffff")


def chestplate(x, y, k, roll, pressure):
    h = pressure
    with tr(x, y, k, roll):
        draw("M-46 -121L146 -126 161 249 11 239 -49 171 -73 62Z", D36)
        torso = draw(
            join(
                (19, 54),
                (-111, 11, -146, -131),
                (-146, -158),
                (-187, -158, -195, -232),
                (-206, -266),
                (-182, -299),
                (-193, -353, -127, -439),
                (-102, -563),
                (691, -572),
                (704, 587),
                (-71, 533),
                (-53, 371),
                (-19, 268),
                (3, 167),
                (-3, 117),
                (-72, 73),
                (-88, 28),
                (-84, 11),
                (6, 9),
            ).close(),
            grad(-244, -276, 384, 377, D180, D140, D90, D64, D36, DARK),
            DARK,
            5.02,
        )
        with clip(torso):
            for i in range(4):
                with tr(205 + i * 17, 18 - 142 * i, 1, 9):
                    draw(
                        "M-63 -94Q-30 -172 39 -163Q124 -184 167 -143L217 -131 316 -49 258 29 104 33 22 49 -26 31 -52 -11Z",
                        grad(-54, -123, 172, -17, D140, D180, D90, D64, D36),
                        K,
                        3.8,
                    )
                    draw(
                        "M-56 -71L-30 -122 37 -146 -2 -111 1 -108 42 -119 -7 -67 -2 -93 -32 -58 -32 -72Z",
                        D200,
                    )
                    draw(
                        "M-27 1L22 -31 15 -21 111 -61 68 -27 81 -29 223 -78 156 -23 221 -51 269 -27 160 21 41 42Z",
                        D36,
                    )
                    cuts(
                        (-27, -67, 19, -127, 3.6, 5),
                        (46, -117, 81, -144, 1.73, 5),
                        (79, -17, 147, -59, 5.0, -5),
                        (88, -61, 142, -83, 2.33, 4),
                        (101, -120, 137, -147, 2.03, 3),
                    )
                    teeth((34, -5), (117, -21), 48, -57, 23, 2.11, DARK)
                    scratch(36, -91, 37, -23, 22, 2.1, 4.6, 0.44, DARK, 0.91)
            draw(
                "M-186 -154L-147 -138 -126 -101 -126 -114 -82 -57 -112 -129 -83 -102 -121 -191 -56 -143 28 -59 56 -87 102 -58 191 -137 145 -69 153 -72 343 -137 229 -18 127 59 171 34 138 87 -13 176 -25 118Z",
                D36,
            )
            draw("M26 34L71 -15 123 -24 93 -3 164 -22 119 8 148 1 70 43 96 40 59 83 51 58 23 41Z", D90)
            draw(
                "M-164 -183L-105 -190 -14 -265 -42 -206 19 -233 -11 -173 91 -233 37 -157 123 -231 108 -216 189 -237 241 -264 118 -208 77 -191 33 -138 -28 -132 -97 -144Z",
                D64,
            )
            for j in range(7):
                slash(
                    (-127 + j * 37, -127 - 53 * sin(9 * j)),
                    (-63 + 29 * j, -264 - 27 * j),
                    -26 + j,
                    2 + j % 4,
                    DARK,
                )
                teeth((-53 + j * 61, -113), (-11 + j * 61, -93), 63, -57, 21, 1.54, D36, 0.67)
            for j in range(3):
                scratch(-41 + 53 * j, 29 + 31 * j, 117, -27, 31, 1.81, 8.1, 0.01, DARK, 0.91, j + 131)
            sl(
                "M-219 -286L-138 -281 -111 -263 -62 -249Q-97 -349 13 -389M-167 -188L-119 -133 -97 -89 M-211 -359Q-110 -364 -57 -294 M66 -236L11 -162 46 -178 M23 -211L83 -272 -7 -221",
                D36,
                4.1,
            )
        # Faceted folding muscle, compressed around the actual point of contact.
        u = 15 + 43 * h
        g = draw(
            join(
                (-125, -397),
                (-62, -431),
                (144, -478),
                (293, -462),
                (359, -401, 361, -242),
                (344, -172),
                (299, -111, 242, -86),
                (260, -96),
                (203, -52),
                (165, -37),
                (112, -16),
                (71, 7),
                (68, 5),
                (46, -4),
                (u, -7 * h),
                (12, 6),
                (-2, -3),
                (-19, -1),
                (-44, -21 - 14 * h),
                (-101, -41 - 14 * h, -149, -142),
                (-181, -299, -125, -397),
            ).close(),
            grad(-119, -344, 203, 21, D180, D220, D180, D140, D90, D64),
            K,
            3.87,
        )
        with clip(g):
            draw(
                "M-82 -379L-63 -321 -92 -348 -117 -288 -104 -304 -119 -241 -102 -261 -146 -119 -149 -43 -216 -161 -142 -461Z",
                D220,
            )
            draw(
                "M-133 -99L-92 -111 -115 -121 -86 -125 -117 -151 -62 -126 -68 -166 -19 -91 -31 -161 7 -110 14 -39 71 -107 65 -79 182 -173 153 -121 209 -145 109 -46 126 -61 277 -96 162 13 -39 6 -57 -7Z",
                D90,
            )
            draw(
                "M-81 -22L-25 -18 -66 -53 3 -24 -19 -44 29 -19 63 -46 42 -28 109 -47 68 -19 182 -44 58 21 -31 14Z",
                D36,
            )
            for j in range(10):
                with tr(-16 + 11 * j, -14 + 5 * cos(j * 481), 1, (j - 4) * 9, 1):
                    slash((0, 9), (-21, -39 - 89 * h * sin(j * 12.23) ** 2), -8, 4.36, DARK, 0.76)
                    teeth((13, 6), (26, 1), 61 + 37 * h, -125, 11, 1.46, D36, 0.93)
            scratch(190, -258, 106, -31, 38, 2.35, 5.3, 0.6, DARK, 0.61, 347)
            scratch(-39, -220, 72, -33, 28, 2.08, 6.31, 0.9, DARK, 0.81, 31)
            scratch(84, -191, 112, -44, 35, 2.08, 6.31, 0.9, DARK, 0.81, 112)
            teeth((240, -131), (293, -174), 86, -179, 32, 1.96, K, 0.87)
            cuts(
                (-141, -255, -127, -294, 3.61, 11),
                (-58, -131, -14, -79, 4.61, -2),
                (31, -201, 49, -219, 3.2, -1),
                (94, -261, 161, -308, 2.6, 7),
                (285, -279, 240, -221, 4.2, 7),
                (162, -263, 118, -244, 3.2, -7),
                (176, -179, 213, -239, 2.23, 5),
            )
            sl("M-138 -187L-134 -209 -125 -222 M-108 -90L-93 -74 M-78 -355L-59 -367", WH, 4.13)
        sl("M-121 -399Q-218 -191 -84 -55L-48 -31 M-73 44L-49 88", PAPER, 4.01)
        # Belt and trousers extend outside the frame
        draw(
            "M-4 99L103 112 247 66 537 -87 639 742 -504 789 -441 486 -289 337 -146 291 -81 238Z",
            grad(-336, 349, 466, 229, D36, DARK, D64, DARK, K),
            K,
            4.6,
        )
        for i in range(17):
            u = i / 16
            pt = (-479 + 451 * u, 447 + 53 * sin(i * 0.74) + 176 * u)
            blade(pt, (-57 + 31 * sin(i), 139 + 3 * i), 18.0 + 18 * sin(i * 1.41), D64, 0.86, -16)
            slash(pt, (-79, 133), 32, 3.7, K)
            if i % 3 == 0:
                teeth(off(pt, 6, -19), off(pt, 41, -106), 53, 13, 31, 1.55, D90)
        draw(
            "M-16 98L27 84Q144 69 290 -57L559 -129 473 43 328 131 263 153 223 183 78 215 12 213 -69 227 -42 184 -66 181 -31 131Z",
            grad(-61, 96, 220, 143, D64, D90, D36, DARK, D36),
            K,
            3.41,
        )
        for j in range(7):
            slash((-27 - 4 * j, 131 + 13 * j), (421, -79 + 21 * j), 56, 5.0, DARK)
            slash((-19 - 4 * j, 130 + 13 * j), (304, 6 + 21 * j), 91 - j * 5, 2.0, D90)
        teeth((-33, 117), (97, 101), 163, 34, 53, 2.11, DARK)
        sl("M-33 133L-15 101 82 81 M-58 178L-27 153", D180, 3.1)


def rainburn(s, h, roll=-23, xc=664, yc=549):
    with plane(s, 0):
        fill(
            grad(
                343,
                -73,
                224,
                494,
                *gradekey(
                    ("071435", "133a5e", "5885aa", "c9cad4", "f2edf6", "ffffed"),
                    ("06000a", "190213", "6f0826", "c74854", "ff918a", "fffcdc"),
                    h,
                ),
            )
        )
        glow(xc, yc - 181, 779, "662031" if h > 0.36 else "d3e5ff", 0.31, 252)
        glow(xc, yc - 101, 611, "ffddd4", 0.99 * h)
        glow(xc, yc - 146, 356, "fff8e7", 0.91 * h)
        dust(s, 341, 71, 1.0, 0.71, 0.67, "ffffff", 1.31, 79)
    curtain(
        s,
        644,
        yc,
        roll,
        1.33,
        0.61,
        s.F * 0.014,
        0,
        0.03,
        False,
        gradekey(duskglass, ("060109", "180009", "24010b", "470417", "880815", "e88581"), h),
    )
    with plane(s, 1):
        glow(0, 444, 534, "fffbea", 0.7 * (1 - h * 0.59))
        glow(0, 629, 351, "ff3271", 0.48 * h)


def redcrouch(t):
    x, y, z, a = track(
        2615,
        (64, 741, 0.73, 47),
        2617,
        (376, 306, 0.769, 19),
        2619,
        (473, 229, 0.711, 8),
        2624,
        (496, 191, 0.699, -11),
        2626,
        (508, 187, 0.697, -16),
        2628,
        (742, 259, 0.781, -38),
        2629,
        (826, 293, 0.819, -41),
        f=t,
    )
    j = sm(2617, 2626, t)
    u = sm(2626, 2629, t)
    q = gojo_pose(
        (489, 171, 0.681, -0.55, 513, 253, 7),
        (451, 222 + 6 * j, 19 + 11 * j, -0.43 + 0.23 * j, 1.06),
        (
            539 + 27 * j,
            79,
            428 - 31 * j + 211 * u,
            126 - 27 * j + 38 * u,
            1.07,
            -111 + 13 * j + 164 * u,
            "punch",
            3,
        ),
        (593, 214, 569, 299, 1.07, 214, "grip", 1),
        (362, 282, 444, 379, 11, 0.97, -1, 1.21),
        (552, 389, 457, 369, 73, 1.0, 1, 1.27),
        twist=21,
        seat=-0.39,
        rag=0.87,
        wind=111,
        tail=False,
    )
    return put(q, x=x, y=y, s=z, a=a)


# 镜头 144 · 双向交锋。60 fps 第 5230 至 5257 帧。
def crossfire(s):
    t = s.F
    u = sm(2615, 2622)
    v = sm(2622, 2629)
    j = pulse(2616.4, 1.23)
    g = pulse(2627.3, 0.78)
    s.lens(7, 13 - 23 * u, 1.09 - 0.09 * u + 0.03 * v, -8 + 9 * u, 0.41)
    s.blur(66 * j + 47 * g, -41 * j + 19 * g, -0.066 * j - 0.02 * g, 3 * j - 2 * g, 597, 268)
    s.edge = 1.01
    s.tone = 0.31
    s.vign = 0.21
    s.foreblur = 0.69 + 9 * (1.0 - u)
    rainburn(s, 0.0, -19 - 3 * u, 534, 503 - 133 * u + 58 * v)
    q = redcrouch(t)
    with plane(s, 2):
        with cel(0.99, 7.1 * j + 7 * pulse(2619, 1.1) + 1.81 * g, effect=disintegrate(784, 0.6 * j)):
            keyact(
                s,
                q,
                key=gradekey(pearl, thaw, 0.54),
                rim="ffffe3",
                edge=3.0,
                shade=0.14,
                gaze=0.19,
                op=0.84,
                power=0.26,
                smile=0.13,
            )
            if t >= 2617:
                pt = q.hand(0, 0, -73)
                a = sm(2616.8, 2618) * sm(2629, 2627)
                coronaedge(s, q, 0, "ed1d2c", a, 0.91, 91)
                xx, yy = pt
                lst = [
                    (xx + 13, yy),
                    (xx - 38, yy - 25),
                    (xx + 18 * sin(t), yy - 61),
                    (xx + 18, yy - 97),
                    (xx - 21, yy - 113),
                    (xx + 58, yy - 184),
                    (xx + 43, yy - 281),
                ]
                strand(s, lst, 16, "ff3634", 34, a, 0.64, "62040a", 0.84, 1.81)
                for i in (1, -1):
                    pts = boltpaths(
                        pt,
                        off(pt, i * (97 + 44 * sin(t)), -13 + 107 * sin(t * 1.24 + i * 31)),
                        i * 17 + int(t) * 413,
                        0.24,
                        4,
                    )
                    line(pts, "4a000d", 2.84, a)
                    line(pts, "fb1223", 1.73, a)
                glow(*pt, 164, "fc1f0c", 0.53 * a)
                glow(*pt, 71, "ffa176", 0.44 * a)
                focuspt(s, *pt, 198, "ff2720", 0.29 * a, 0.79, 74)
    with plane(s, 3):
        with dyes(brass, "fff8eb", -1, 5.33, 0.163, shine=1):
            chestplate(1253 - 211 * u - 77 * v, 457 - 51 * u - 49 * v, 1.44, -24 + 11 * v, 0)
        dust(s, 92, 715, 0.87, 0.82, 0.71, "fff7e6", 2.45, -49)
        iceflare(s, -16, 518, 411, 0.37, "fff4d3", 617, 1, 0.27)


def hardright(t):
    u = sm(2629, 2634, t)
    v = sm(2634, 2656, t)
    w = sm(2658, 2663, t)
    x = 537 - 102 * u + 298 * v + 13 * w
    y = 273 + 21 * u + 29 * v + 19 * w
    z = 0.86 - 0.14 * u + 0.013 * v
    q = gojo_pose(
        (x, y, z, -0.43, x - 63 + 34 * u, y + 164, 1 - 18 * w),
        (x + 36 - 17 * v, y - 71, -19 + 6 * v + 41 * w, 2, 1.11),
        (x - 97 - 51 * w, y + 112, x + 11 - 19 * w, y + 159, 0.94, 121, "fist", 0),
        (x + 186, y + 47, x + 293, y + 38, 1.09, 93, "fist", 2),
        (
            x - 23 - 7 * u - 11 * v,
            y + 296 + 21 * v,
            x + 59 + 31 * v,
            y + 384 + 21 * v,
            -4.0,
            1.0,
            1,
            1.24,
        ),
        (
            x + 137 - 46 * u + 19 * v,
            y + 233 - 35 * u + 14 * v - 78 * w,
            x + 132 + 17 * u - 7 * v,
            y + 353 + 14 * v - 114 * w,
            35 + 8 * w,
            0.951,
            1,
            1.35,
            1,
        ),
        twist=13 - 23 * u + 19 * w,
        wind=-114 + 73 * v - 47 * w,
        rag=0.87,
        tail=False,
        back=True,
        seat=-0.26,
    )
    return q


def outrush(s, x, y, z, h):
    q = sukuna_pose(
        (x, y, z, 0.24, x + 41 * z, y + 187 * z, -19),
        (x - 13 * z, y - 78 * z, -9, 0.43, 1.11),
        (x - 84 * z, y + 111 * z, x + 62 * z, y + 86 * z, 0.96, 57, "grip", 2),
        (x + 97 * z, y + 99 * z, x + 24 * z, y + 4 * z, 1.0, -41, "cast", 2, -1, 0.44),
        (x + 82 * z, y + 395 * z, x + 137 * z, y + 548 * z, 63, 1.0, -1, 1.03),
        (x + 162 * z, y + 382 * z, x + (192 - 31 * h) * z, y + 562 * z, 48, 0.92, 1, 1.17),
        twist=-13,
        seat=0.11,
        wind=-63 + 24 * h,
        rag=0.92,
        lift=0.17,
    )
    keyact(
        s,
        q,
        key=gradekey(pearl, "sunlight", 0.29),
        rim="fff7e3",
        side=-1,
        edge=3.7,
        shade=0.1,
        blue=0.43,
        power=0.71,
        gaze=0.77,
        op=0.86,
        mark=0.91,
        fury=0.79,
        smile=0.11,
    )
    if h < 0.02:
        return
    for j0, a in enumerate((18, -127, -54, 211)):
        n = j0 % 2
        center = q.where((11, 32))
        inkspray(s, center, 0.29 * h, a, 0.71, 0.54, "8a1029", "52051a", 714 + j0 * 751, 109, h**0.79)
        if h > 0.21:
            with tr(*center, z, a):
                rng = random.Random(j0 * 114 + 347)
                gl = 0.036 * s.F
                for j in range(28):
                    pt = polar((rng.uniform(37, 311) * h**1.45), rng.gauss(0, 17))
                    pt = off(pt, 0, 8 * sin(j * 8.11 + gl * 0.37))
                    v1 = rng.uniform(3.31, 55) * h
                    blade(
                        pt,
                        off(pt, v1, -9 + 7 * sin(j * 33)),
                        cl(rng.paretovariate(1.5) * h * 1.97, 0.47, 7.13),
                        "ae1529" if j % 3 else "540112",
                        h * 0.94,
                        -1,
                    )
                if h > 0.71:
                    lst = [(-67, 0), (77, 8 + 21 * sin(2.16 * s.F)), (161, 7), (213, -17), (277, 9)]
                    strand(
                        s, lst, 6, "a70921", 639 + j0, sm(0.71, 1, h) * 0.71, 0.69, "470517", 0.94, 2.01
                    )
    glow(x, y + 157, 294, "ff1d4d", 0.11 * h)


def beat2(s):
    t = s.F
    u = sm(2629, 2636)
    v = sm(2635, 2656)
    w = sm(2656, 2663)
    r = sm(2646, 2653)
    g = sm(2661, 2666)
    hit = t < 2632
    post = cl((t - 2631.5) / 12.5)
    h = sm(2647, 2637)
    m = pulse(2633.2, 1.71)
    s.lens(
        9 - 48 * u,
        -17 - 26 * u + 96 * w,
        1.18 - 0.18 * u + 0.013 * v,
        -8.0 + 7 * u + 4 * v + 3 * w,
        0.37,
        11.2 if hit else 13.1,
    )
    s.edge = 0.91 + 1.43 * m
    s.tone = 0.23
    s.bloom = 0.29
    s.vign = 0.136 + 0.53 * h
    s.blur(
        -23 * m + 12 * (1 - u) + 68 * pulse(2665, 0.82), 9 * m - 8 * g, -0.043 * m, -1.61 * m, 791, 325
    )
    rainburn(s, h, -21.0 - 4 * u + 5 * v, 609, 459 + 76 * u + 141 * v - 71 * w)
    if hit:
        with plane(s, 1):
            fill("080008", 0.39 if t < 2630 else 0.16)
    else:
        with plane(s, 1):
            glow(56, 461, 442, "ff2768", 0.26 * h, 496)
            glow(443, 239, 364, "ff99bd", 0.21 * h, 481)
    b = hardright(t)
    pt = track(
        2629,
        (803, 364),
        2630,
        (763, 341),
        2631,
        (812, 326),
        2632,
        (801, 284),
        2634,
        (744, 249),
        2637,
        (948, 271),
        2644,
        (995, 263),
        2656,
        (1174, 245),
        2668,
        (1206, 207),
    )
    # The last knuckle leads. Hold on contact, then let the whole figure decelerate.
    goal = ip(pt, off((b.x, b.y), 279 - 44 * w, -46 + 126 * w), sm(2633.36, 2639))
    b = bindhand(
        b,
        1,
        goal,
        86 - 11 * u + 19 * w,
        m=83,
        elbow=off(ip(b.top(1), goal, 0.437), -6, 9 - 13 * u + 21 * w),
    )
    if t >= 2646.9:
        x = track(2646, 981, 2647, 736, 2649, 511, 2652, 374, 2655, 337, 2666, 311)
        with plane(s, 1):
            s.midblur = 0.29 + 0.68 * (1.0 - r)
            with cel(1.0, 2.16 * (1.0 - r)):
                outrush(s, x, 267 + 17 * v - 29 * w, 0.664 - 0.045 * r + 0.023 * w, sm(2649.9, 2666))
            glow(321, 511, 464, "97c0f8", 0.29)
    if t < 2666:
        with plane(s, 2):
            with dyes(gradekey(brass, scarlet, h), "fff3df", -1, 5.31, 0.16, shine=1):
                chestplate(*pt, 1.2 - 0.044 * u, -14 + 7 * v, pulse(2631.51, 3.31))
            if hit:
                glow(*off(pt, -293, 6), 429, "fffdf3", 0.66 if t < 2630 else 0.87, 211)
            if not 2663 <= t < 2664:
                if t >= 2664:
                    b = centeractor(
                        b,
                        706 - 364 * sm(2664, 2666),
                        271 - 149 * sm(2664, 2666),
                        0.94,
                        8 + 31 * sm(2664, 2666),
                    )
                with cel(
                    0.99,
                    1.37 * m + 3.4 * g,
                    effect=disintegrate(939 + int(t), 0.97 * sm(2661.21, 2662.5), -1)
                    if t < 2664
                    else forwardspike(0.62 + 0.286 * sm(2664, 2666), 939 + int(t)),
                ):
                    keyact(
                        s,
                        b,
                        key=gradekey(gradekey(thaw, "silver", 0.33), scarlet, h),
                        side=-1,
                        rim="fff8dd",
                        edge=4.6,
                        shade=0.086,
                        eyes=False,
                    )
                if t >= 2664.6:
                    windline(s, 79, 0.77, 197, 0.61, 683, "050610", (331, 641), 1.1)
            if t < 2645:
                if hit:
                    pt = b.hand(1, 0, -81)
                    for j in range(87):
                        rng = random.Random(j * 23 + 63)
                        a = rng.uniform(0, 360)
                        st = rng.uniform(3, 73)
                        blade(
                            point(pt, st, a),
                            point(pt, st + rng.paretovariate(2.4) * 66, a),
                            rng.uniform(1.7, 6),
                            "faffff" if j % 3 else "000011",
                            0.93,
                        )
                    blade(off(pt, 1, -5), (-256, 353), 31, "54000b", 0.93, 3.0)
                    nibburst(s, *pt, 0.84, 0.97, 751, "020001", 126, 113)
                else:
                    nibburst(s, *pt, 0.861 * (1 - post), 0.97 * (1.0 - post), 84, "1b0007", 81, 129)
                    redcut(
                        s,
                        pt,
                        491 + int(t) * 17,
                        153 + 13 * sin(1.41 * t),
                        (0.97 + 0.17 * m) * sm(2642, 2636),
                        0.13 * m,
                        1.26 - 0.49 * post,
                        0.71,
                    )
                    if t < 2638:
                        with tr(*pt, 1, 143 + 19 * sin(0.81 * t)):
                            chain = [(0, 0), (114, 6), (251, -21), (443, 23), (721, 11), (911, -2)]
                            strand(
                                s,
                                chain,
                                22 + 17 * sin(t * 2.43),
                                "f31829",
                                477,
                                sm(2637, 2634),
                                0.94,
                                "2c0109",
                                1.81,
                                1.17,
                            )
                        glow(*pt, 331, "ff200b", 0.41 * (1.0 - post))
                    inkspray(
                        s, pt, post * 0.43, 157, 1.0, 0.61, "b00a1d", "44010f", 141, 113, 1.0 - post
                    )
            if h and not hit:
                glow(412, 359, 361, "ef0613", 0.41 * h, 431)
                redbounce(s, h * 0.87, 0.94, "ee111e", "ff9339")
                glow(459, 196, 294, "ffcc9a", 0.37 * h, 301)
                if t < 2639:
                    glow(659, 376, 687, "fb091a", 0.16 * h, 411)
                focuspt(s, 379, 231, 417, "ff7218", 0.43 * h, 0.91, 348)
    with plane(s, 3):
        if t >= 2660:
            ash(s, 64, 387, 1.0, -1, "8b0a17", 0.4)
        dust(s, 261, 418, 0.81, 0.82, 0.62, "e7ffff", 2.11, -39)
        if not hit:
            iceflare(s, 136, 604, 579, 0.7 - 0.44 * h, "fff7e8", 73, 1, 0.34)
    if hit:
        s.negative = (flashinks, 181 if t < 2630 else 156 if t < 2631 else 154, 12.0, 2630 <= t < 2631)
        s.tone = 0.084
        s.bloom = 0.037
        s.light = []
        s.edge = 0.07
        s.vign = 0.31
        s.blur(-18, 6, 0.129, -0.69, *pt)
        s.after = blowplate(pt)


# 镜头 145 · 重击反相。60 fps 第 5258 至 5263 帧。
def crush(s):
    beat2(s)


# 镜头 146 · 旋身反击。60 fps 第 5264 至 5331 帧。
def counter(s):
    beat2(s)


# 镜头 147 · 瞬间转场。60 fps 第 5332 至 5333 帧。
def turnshot(s):
    t = s.F
    s.lens(21, 17, 1.09, -3, 0.48)
    s.blur(23, -13, 0.054, 0.81, 479, 241)
    s.vign = 0.21
    s.bloom = 0.28
    s.edge = 1.11
    rainburn(s, 0, -12, 656, 771)
    with plane(s, 2):
        outrush(s, 404, 279, 0.89, 0.996)
        glow(461, 534, 534, "afcce4", 0.19)
    with plane(s, 3):
        dust(s, 194, 813, 0.93, 0.87, 0.63, "e6ffff", 2.7, -71)


def blowplate(pt):
    def plate(im, s):
        x, y = s.cam.matrix(2).mapXY(*pt)
        u = int(s.F) - 2629
        # The metal red glints are exposed AFTER solarization. The three
        # consecutive exposures change travel angle, pen work and polarity.
        with savebrush():
            p.begin(s.F, s.w)
            with tr(x, y, 1.0, (168, 157, 151)[u]):
                if u == 1:
                    glow(207, 11, 619, "520006", 0.41, 197)
                else:
                    glow(177, 11, 779, "b7000e", 0.46 + 0.065 * u, 84 + 61 * u)
                    glow(116, -4, 634, "fc121b", 0.46, 37)
                    glow(-131, 41, 346, "b00009", 0.51, 271)
                rng = random.Random(747 + u)
                for j in range(47):
                    a = rng.uniform(-16, 19)
                    r = rng.uniform(7, 171)
                    pt0 = polar(r, a)
                    pt1 = polar(rng.uniform(269, 1329), a)
                    color = (
                        ("ffdfd3" if j % 5 else "feffff")
                        if j % 3 and u != 1
                        else ("3e0006" if u == 1 else "cd0013")
                    )
                    blade(
                        pt0,
                        pt1,
                        rng.uniform(0.79, 3.4 if not u else 6.3),
                        color,
                        rng.uniform(0.16, 0.51 if not u else 0.69),
                        rng.uniform(-8, 8),
                    )
                blade((-14, 3), (1339, 0), 15.1, "eb1924" if u == 1 else "ffffff", 0.93)
                inkspray(
                    s,
                    (0, 0),
                    0.171 + 0.041 * u,
                    1,
                    1.0,
                    1.01,
                    "510205" if u != 2 else "fffbf9",
                    "ac0b12",
                    871,
                    131,
                    0.88,
                )
                glow(0, 0, 86, "fff9ed" if u != 1 else "a00105", 0.71)
            im.paste(p.C.im, (0, 0), p.C.im)
        return im

    return plate


def forwardspike(t, seed=934):
    # Rotate the grain axis onto the new tangent when reversing direction.
    def fn(im):
        b = im.transpose(I.Transpose.FLIP_TOP_BOTTOM)
        b = disintegrate(seed, t, 1)(b)
        return b.transpose(I.Transpose.FLIP_TOP_BOTTOM)

    return fn
