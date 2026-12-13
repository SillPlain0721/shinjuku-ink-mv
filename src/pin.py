"""第 5 幕 ｜ 反手引弧、指尖红光、赫·反相。"""

import paint as p
import random
from PIL import Image as I, ImageChops as Ch
from blocking import gojo_pose, keyact
from celluloid import dust, dyes, gradekey
from choreo import pose
from gestures import band, pelt
from interchange import crossroad
from kinetics import glitter
from lens import cel, gauss, plane
from math import cos, sin
from noir import K
from paint import (
    blade,
    cl,
    clip,
    draw,
    fill,
    glow,
    grad,
    off,
    oval,
    polar,
    pulse,
    rad,
    rgb,
    seg,
    sm,
    tr,
)
from pencil import D110, D140, D180, D220, D36, D64, D90, DARK, PAPER, etch, lightpen, sl, teeth
from performers import focuspt
from scenery import BI
from weather import halo, iceflare


def brightpin(s, x, y, r=17, force=1, seed=137, between=0):
    if r < 0.4 or force < 0.01:
        return
    with tr(x, y, r / 16.0, s.F * 11.5):
        c = "ff1007"
        halo(s, 0, 0, 91, c, 0.59 * force, 1.0, 0.51 * force)
        glow(0, 0, 45, "df0500", 0.59 * force)
        rd = random.Random(seed)
        for i in range(7):
            a = i * 75
            rr = rd.uniform(16, 37) + between * 41
            blade(polar(12, a), polar(rr, a - 13.0), 1.15, "ff5241", 0.62 * force, 0.7)
        oval(
            0, 0, 16, 16, rad(-4, -3, 16, "ffa181", "ff2408", "d80611", "9f0105"), "ff0800", 1.8, force
        )
        oval(-2, 1, 3.5, 3.5, "ffb194", o=force * 0.96)
        if between:
            glitter(s, (0, 0), 22, "ef1706", between, 25, 117)


def emberfan(s, x, y, z, k, seed=739, n=25, d=1, ang=0, life=20, c="f1180f", range0=241):
    if k < 0.015:
        return
    rd = random.Random(seed)
    t = s.F
    with tr(x, y, z, ang):
        for i in range(n):
            size = rd.uniform(0.38, 1.36)
            phase = ((t / rd.uniform(0.79, 1.41)) / life + 0.32813 * i) % 1.0
            v = phase if d == 1 else 1 - phase
            a = rd.uniform(0, 360)
            r = rd.uniform(0.69, 1.46) * range0
            xx, yy = polar(17 + r * v, a)
            val = cl(4.93 * min(phase, 1 - phase)) * k
            with tr(xx, yy, size, a + rd.uniform(-21, 21)):
                ll = rd.uniform(9, 43) * (1 + 0.44 * v)
                glow(0, 0, ll * 1.42, c, 0.62 * val, ll * 1.03)
                blade((-ll, 1), (ll * 0.92, 0), 7.2, c, val)
                blade((-ll * 0.72, 1), (ll * 0.86, 0), 3.64, "ffcdc1", val)
                blade((-ll * 0.61, 0.47), (ll * 0.54, 0), 2.48, "fffefa", val)


def recurve(t):
    def q1(b, h, i, w, a, v=-0.49):
        x, y, z, u, *_ = b
        return gojo_pose(
            b,
            h,
            i,
            (x + 242, y + 72, x + 144, y + 102, 0.86, -87, "punch", 0),
            (421, 861, 178, 1202, 6, 1.0, -1),
            (982, 913, 1023, 1304, 11, 1.13, 1),
            wind=w,
            seat=v,
            twist=a,
            rag=0.68,
            tail=False,
        )

    return pose(
        2162,
        q1(
            (628, 144, 2.11, 0.08, 738, 567, 1),
            (683, 47, 14, 0.29, 1.04),
            (349, 407, 604, 552, 1.13, 87, "snap", 3, 1, 0.17),
            -61,
            9,
        ),
        2163.3,
        q1(
            (701, 304, 1.79, 0.21, 661, 602, -10),
            (755, 227, 19, 0.17, 1.06),
            (398, 489, 474, 654, 1.04, 112, "snap", 3, 1, 0.22),
            -63,
            -3,
        ),
        2164.6,
        q1(
            (744, 356, 1.56, -0.32, 775, 647, 5),
            (826, 295, 26, -0.26, 1.13),
            (388, 413, 411, 496, 1.04, 126, "snap", 3, 1, 0.12),
            -61,
            -12,
        ),
        2165.3,
        q1(
            (741, 355, 1.49, -0.22, 736, 632, -16),
            (833, 297, 34, -0.29, 1.13),
            (367, 215, 334, 291, 1.0, 163, "snap", 3, 1, 0.27),
            -76,
            2,
        ),
        2166,
        q1(
            (752, 337, 1.48, -0.13, 724, 628, -13),
            (841, 317, 33, -0.31, 1.09),
            (361, 139, 449, 53, 0.98, 99, "snap", 2, 1, 0.04),
            -61,
            16,
        ),
        2167,
        q1(
            (747, 313, 1.49, -0.31, 681, 627, 7),
            (853, 296, 35, -0.28, 1.08),
            (344, 128, 483, 79, 1.03, 85, "snap", 2, 1, 0.11),
            -43,
            19,
        ),
        2168,
        q1(
            (766, 347, 1.51, -0.13, 725, 628, -11),
            (836, 316, 26, -0.26, 1.06),
            (374, 267, 363, 149, 1.06, 26, "snap", 2, 1, 0.09),
            -71,
            11,
        ),
        2168.62,
        q1(
            (804, 341, 1.68, -0.27, 766, 647, -14),
            (872, 278, 14, -0.31, 1.07),
            (434, 317, 244, 292, 0.98, -85, "point", 2, -1, 0.07),
            -58,
            4,
        ),
        2169.4,
        q1(
            (897, 353, 1.84, -0.66, 846, 665, -32),
            (1023, 266, 15, -0.18, 1.04),
            (542, 393, 303, 463, 0.88, -107, "point", 2, -1, 0.03),
            -19,
            -11,
            -0.37,
        ),
        2171,
        q1(
            (967, 356, 1.93, -0.74, 934, 732, -12),
            (1073, 266, 14, -0.28, 1.06),
            (574, 409, 353, 488, 0.89, -103, "point", 2, -1, 0.08),
            16,
            -13,
            -0.22,
        ),
        2176,
        q1(
            (963, 376, 1.91, -0.74, 920, 735, -18),
            (1073, 271, 11, -0.38, 1.07),
            (564, 429, 336, 493, 0.94, -102, "snap", 2, -1, 0.23),
            43,
            -14,
            -0.41,
        ),
        f=t,
        flow=0.86,
        drag=0.23,
    )


# 镜头 114 · 反手引弧。60 fps 第 4324 至 4351 帧。
def spiral(s):
    t = s.F
    u = sm(2162, 2165)
    g = sm(2168, 2170)
    m = pulse(2168.6, 0.69)
    s.lens(
        35 * (1 - u) + 6 * g,
        -64 * (1 - u),
        1 + 0.44 * (1 - u) - 0.044 * g,
        -2 + 2.44 * u - 1.5 * g,
        0.53,
    )
    s.blur(-58 * m, 27 * (1 - u) - 18 * m, -0.061 * (1 - u), 1.45 * m, 571, 311)
    s.bloom = 0.34
    s.edge = 0.99
    s.vign = 0.26
    s.grain = 0.54
    s.tone = 0.27
    s.midblur = 1.13
    crossroad(
        s,
        -296 + 54 * u + 96 * g,
        -283 + 174 * u - 19 * g,
        1.21 + 0.23 * (1 - u),
        0.25 - 1.21 * g,
        0.31,
        0.08,
    )
    with plane(s, 1):
        fill(grad(312, 33, 361, 747, ("8c9498", 0.214), ("758085", 0.116), ("101e2e", 0.074)))
        glow(1127 - 215 * g, -37, 428, "d6ede7", 0.27, 327)
        with cel(0.55, 26):
            oval(747, 712, 391, 181, "060607")
    with plane(s, 2):
        q = recurve(t)
        keyact(
            s,
            q,
            key="pale",
            rim="ecffff",
            side=-1,
            edge=2.97,
            op=0.86,
            gaze=-0.16,
            power=0.51,
            smile=0.19 - 0.17 * g,
            pitch=-0.16,
        )
        pt = q.hand(0, -27, -154)
        if 2162.4 < t < 2169.4:
            pts = [recurve(t - i * 0.043).hand(0, -27, -154) for i in range(11)]
            for j in range(10):
                v = 0.89 * (1 - j * 0.09)
                seg(*pts[j], *pts[j + 1], "fe1703", 8.11, v * 0.42)
                seg(*pts[j], *pts[j + 1], "f9694d", 2.11, v * 0.64)
        brightpin(s, *pt, 16 - 3.9 * g + 0.9 * sin(t * 1.52))
    with plane(s, 3):
        dust(s, 122, 413, 1.3, 0.95, 0.73, "ff5642", 1.98, -36)
        emberfan(s, 556, 302, 0.87, 0.61, 512, 19, -1, 31, 23, range0=813)


def bracegun(t):
    u = sm(2176, 2178.3, t)
    v = sm(2183.38, 2184.23, t)
    q = gojo_pose(
        (518, 385 - 81 * u, 1.93, -0.18 + 0.36 * u, 552 + 117 * u, 808 - 38 * u, -14),
        (631 - 61 * u, 217 - 76 * u - 16 * v, 19 - 8 * u, -0.04 + 0.31 * u, 1.01),
        (
            492 - 13 * u,
            692 - 156 * u,
            777 - 45 * u + 19 * v,
            629 - 153 * u - 108 * v,
            1.41 + 0.034 * u,
            105 - 1.5 * u - 23 * v,
            "snap",
            3,
            1,
            0.81 - 0.68 * v,
        ),
        (821, 526, 954, 832, 1.0, 153, "fist", 0),
        wind=-63 + 49 * u - 57 * v,
        seat=0.23,
        twist=11 + 7 * u,
        tail=False,
        rag=0.69,
    )
    return q


def release_plate(s):
    t = s.F
    u = sm(2176, 2178.21)
    v = sm(2183.3, 2185)
    g = sm(2185, 2186)
    hard = t >= 2185.0
    s.lens(
        -91 * u + 15 * v, 37 * u - 16 * v, 1.053 - 0.052 * u + 0.071 * v, -0.81 + 1.52 * u, 0.31, 4.1
    )
    s.blur(18 * (1 - u), -28 * (1 - u), -0.05 * (1 - u) + 0.038 * v, 0.61 * v, 984, 419)
    s.midblur = 1.62
    s.edge = 0.78
    s.bloom = 0.38
    s.vign = 0.41
    s.tone = 0.24
    crossroad(s, 0 + 97 * u, 209 - 26 * u, 0.99 + 0.24 * u, 0.26, 0.48 + 0.16 * u, 0.07)
    with plane(s, 1):
        fill(grad(226, 269, 292, 656, ("000004", 0.04), ("04030a", 0.69)))
    with plane(s, 2):
        q = bracegun(t)
        keyact(
            s,
            q,
            key=gradekey("silver", "shade", u * 0.72),
            side=1,
            rim="fff2ed",
            op=0.82,
            smile=0.34,
            pitch=0.13,
            power=0.87,
            gaze=0.41,
            edge=6.5 + 3.1 * u,
            shade=0.41 + 0.11 * u,
            body=False,
            omit=(0,),
            streak=0.1,
        )
        with dyes("silver", "ffefed", 1, 6.9 + 2.41 * u, 0.38 + 0.23 * u, shine=0.97):
            with q.canvas():
                q.arm(0, 1)
                q.arm(0, 4)
                fore = q.arms[0]
                with tr(*fore.w, fore.scale, fore.ang() - 105):
                    hand_at_red(t)
        if not hard:
            redbounce(s, (0.31 + 0.4 * u) * (1.0 - v * 0.28), 1.08)
        pt = bracegun(min(t, 2183.25)).hand(0, -31, -132)
        pin = off(pt, 7 * u, 9 * u)
        if not hard:
            x, y = pin
            halo(s, x - 228, y - 173, 414, "ff3934", 0.064 + 0.06 * v, 0.91, 0.13)
            if u > 0:
                for x1, y1, c1 in [
                    (*q.skull(85, 1), 0.42),
                    (*q.hand(0, -52, -41), 0.31),
                    (*q.hand(0, -41, -128), 0.26),
                ]:
                    glow(x1, y1, 135, "ff7961", c1 * u)
                    focuspt(s, x1, y1, 96, "ff6b51", 0.73 * c1 * u, 1)
                emberfan(s, x - 117, y - 97, 1.16, 0.89 * u, 651, 15, -1, -11.0, 17.0, range0=382)
            brightpin(s, x, y, 18 + 6 * u + 2.18 * cos(t * 1.76), 1, 138, 0.21 + v)
        if t >= 2184:
            with tr(*pin, 1.0, 17.0 - 9 * g):
                draw("M0 0L407 -75 1691 -204 1831 647 481 151Z", "fc0d0b" if not hard else "ffffff")
                draw("M0 0L188 -33 1413 -148 1500 496 317 88Z", "fff8f6")
                oval(0, 0, 21, 21, "fff4ee")
                blade((-486, 0), (669, 0), 7.33, "ffffff")
                for k in (1, -1):
                    blade((-8, 1), (1143, k * 218), 4.72, "ffede8")
                glow(117, 1, 196, "fffcf9", 0.69, 109)
            if not hard:
                iceflare(s, *pin, 563, 0.98, "ff5636", 964, -1, 0.1)
                focuspt(s, *off(pin, 96, 33), 197, "fffefa", 1.65)
    with plane(s, 3):
        dust(s, 154, 63, 0.79, 0.93, 0.69, "ff9178", 1.51, -43)
        if t < 2184.81:
            emberfan(s, 735, 341, 1.53, 0.68 * u, 516, 9, 1, 19.0, 17.0, range0=451)
    if hard:
        s.light = []
        s.bloom = 0.12
        s.vign = 0.06
        s.edge = 0
        s.tone = 0.06
        s.grain = 0.25
        s.negative = (0, 188 if t < 2186 else 209, 9.0, t >= 2186)
        s.mark(*(s.cam.matrix(2).mapXY(*pin)), 294, "ff1108", 1.41, 0.85, 771)
        if t >= 2186:
            s.mark(632, 412, 466, "cc080b", 0.41, 0.71, 72)


# 镜头 115 · 指尖红光。60 fps 第 4352 至 4369 帧。
def bead(s):
    release_plate(s)


# 镜头 116 · 赫·反相。60 fps 第 4370 至 4373 帧。
def vermilion(s):
    release_plate(s)


def redbounce(s, amount=1, edge=1, heat="ff3123", soft="ff7261"):
    # Warm halation around the existing light-facing brushstrokes only.
    # Use two falloffs. Retain the dark counter-contour and dry brush detail.
    if amount < 0.011:
        return
    im = p.C.im
    sc = p.SCALE
    m = Ch.multiply(Ch.darker(im.getchannel("G"), im.getchannel("R")), im.getchannel(3))
    cut = m.point(lambda v: round(255 * cl((v - 188) / 47)))
    a = cut.getbbox()
    if not a:
        return
    mask = cut.resize((512, 288), I.Resampling.BOX)
    for sigma, c, amp in (
        (10.63 * edge, heat, 3.81),
        (3.89 * edge, soft, 1.63),
        (1.31 * edge, "ffccac", 0.74),
    ):
        h = mask.filter(gauss(sigma)).point(lambda v: min(198, round(amount * amp * v)))
        h = h.resize(im.size, BI)
        warm = I.new("RGBA", im.size, rgb(c))
        warm.putalpha(h)
        im.alpha_composite(warm)
    white = I.new("RGBA", im.size, rgb("fff9f1"))
    white.putalpha(cut.point(lambda v: round(0.82 * v)))
    im.alpha_composite(white)


def hand_at_red(t):
    # Foreshortened palm seen over its heel. Index points out of the paper;
    # its far end is hidden by proximal knuckles until the release.
    pull = sm(2176.6, 2178.31, t)
    recoil = sm(2183.61, 2184.59, t)
    pressure = sm(2180, 2183.9, t) - recoil
    # Wrist and soft pad at base of thumb
    face = draw(
        "M-30 -22Q-4 -26 2 -35L7 -47 18 -53 22 -71 37 -74 46 -56 63 -51 83 -43 91 -28 101 -21 102 9 98 27 91 36 71 44 54 42 41 36 17 32 4 29 -13 23 -26 24Z",
        grad(18, -53, 36, 39, D220, D180, D140, D140, D110, D64),
        DARK,
        1.82,
    )
    with clip(face):
        draw(
            "M-18 -23L18 -38 13 -18 36 -26 34 -13 54 -21 46 6 17 -3 36 5 7 12 11 15 16 27 5 26 6 37 -41 21 M57 38L61 22 81 11 76 14 77 3 86 -15 113 -26 106 39 83 47Z",
            D90,
        )
        draw(
            "M-12 18L13 11 22 16 43 10 31 18 59 17 51 26 60 22 65 34 57 33 80 44 54 46 25 35 13 29Z",
            D64,
        )
        sl(
            "M-2 15L6 25 18 31 43 36 M4 -14L8 -35 14 -49 M26 12L49 8 M28 4L48 -5 55 -17 M44 26L57 19 71 21 M38 32L51 27 M-17 16L-8 5 M30 -19L40 -23 45 -29 M27 -7L49 -16",
            D36,
            1.34,
        )
        etch(29, 21, 7, -13, 9, 3, 9, 0.63, D36, 0.84)
        teeth((-2, 7), (13, 27), 16, -41, 16, 0.78, D36)
        pelt(2, -14, 0.81, 167)
    # thumb, its knuckle rotates toward the index as the pressure point rises
    with tr(21, -39, 1, 18 * (1 - pull) + 2 * pressure + 29 * recoil):
        draw(
            "M-13 4L-6 -13 -4 -32 -3 -40 -7 -64Q-7 -74 1 -77L7 -76 19 -66 25 -54 26 -40 26 -20 30 -11 34 -3 26 11 19 21 5 14Z",
            grad(-7, -47, 27, -45, D90, D180, D180, D220, PAPER),
        )
        draw(
            "M-7 7L-2 -16 1 -34 -1 -60 6 -51 6 -62 17 -56 15 -42 8 -37 12 -24 18 -11 22 -19 27 -8 30 2 12 -3 7 1 4 9Z",
            D110,
        )
        draw("M-4 -60L-3 -69 0 -74 6 -72 10 -65 9 -58 2 -55Z", D36, DARK, 1.13)
        sl("M-3 -63L0 -69 5 -71", D220, 1.12)
        sl(
            "M-18 19L-14 -1 -6 -13 -4 -32 -3 -40 -7 -64Q-7 -74 1 -77L7 -76 19 -66 25 -54 26 -40 26 -20 30 -11 34 -3 M-1 -39Q8 -35 22 -45 M4 -34L18 -37 M5 -29L6 -20 3 -12 M8 -9L21 -4 M17 -1L29 2 M-4 -11L-1 -27",
            DARK,
            1.51,
        )
        teeth((12, -7), (24, -4), 11, -92, 10, 0.81, D36)
        lightpen("M-1 -76L4 -77 13 -70 19 -64 M23 -57L25 -44 25 -21", 2.37)
    # curled near fingers
    for i in (2, 1, 0):
        with tr(93 - 4 * i, (-11, 5, 19)[i], 1 - i * 0.068, 7 - 14 * i - 13 * recoil):
            draw(
                "M-4 -11Q8 -14 12 -8L15 -3 13 6 9 11 -7 14 -12 20 -19 22 -23 20 -25 12 -21 5 -18 2 -8 -5Z",
                grad(5, -11, 8, 11, D220, D180, D140, D90),
                K,
                1.37,
            )
            draw("M-6 6L-3 -3 3 -1 4 7 11 4 9 10 -7 13 -11 19 -17 21 -20 17Z", D90)
            sl("M-9 -3L-3 0 1 8 0 11 M-4 5L-1 9 M5 -3L13 -2 M-19 6L-11 3 -12 8", D36, 0.97)
            lightpen("M-2 -11L6 -12 10 -10 M13 -7L14 -1 13 5", 1.68)
    # folded index angled in perspective
    with tr(46, -32, 1, -8 * pressure - 7 * recoil):
        draw(
            "M-9 3L-1 -16Q9 -22 23 -15L40 -8 51 3 53 11 47 21 43 26 46 35 43 42 34 41 30 32 32 22 27 17 10 10 3 9Z",
            grad(12, -16, 4, 14, PAPER, D220, D180, D140, D110),
            K,
            1.43,
        )
        draw(
            "M1 3L8 -1 9 -7 13 2 24 4 26 -1 36 5 44 4 49 1 49 13 42 21 42 28 35 29 31 24 32 17 19 11 12 10Z",
            D110,
        )
        draw("M25 19L33 19 35 29 41 39 42 44 34 41 29 36Z", D36, DARK, 1.12)
        sl(
            "M-11 -3L-2 6 14 11 M8 3L16 9 27 12 37 5 M3 4L22 18 32 19 M13 -11L22 -11 33 -6 M31 7L34 3 M45 10L47 14 M38 23L44 31",
            DARK,
            1.16,
        )
        teeth((30, 16), (39, 10), 9, 63, 8, 0.87, D36)
        lightpen("M1 -16Q9 -20 20 -16L36 -10 48 0 52 8 M31 25L34 32", 2.46)
    # heel wrinkles and cuff
    sl(
        "M10 -3Q31 -5 40 -24 M34 -14L47 -8 52 -6 M29 20L48 10 51 13 M39 26L55 19 62 20 M50 30L54 27 68 31",
        K,
        1.53,
    )
    teeth((27, 30), (51, 35), 12, -82, 11, 1.04, D36)
    lightpen("M79 40L92 35 98 27 M57 43L73 44 M1 23L15 31", 1.47)
    with tr(-16, 1, 1.0, 84):
        band(0, 0, 1.1, -1)
