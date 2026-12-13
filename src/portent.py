"""第 6 幕 ｜ 预感、斩痕与应对。"""

import numpy as np
import random
from PIL import Image as I
from blocking import keyact
from celluloid import dust, dyes
from figure import gojo_rig
from lens import cel, plane
from math import sin
from noir import K
from overture import align
from paint import blade, clip, draw, fill, glow, grad, oval, pulse, seg, sm, tr
from pencil import D110, D200, D220, D36, D64, D90, DARK, cuts, sl, teeth
from performers import focuspt
from pin import brightpin, emberfan, redbounce
from reversal import inkspray
from studio import track
from weather import halo, iceflare, texturize


# 镜头 127 · 预感。60 fps 第 4622 至 4645 帧。
def premonition(s):
    t = s.F
    u = sm(2311, 2315)
    v = sm(2315, 2319)
    w = sm(2321, 2323)
    x, y, z1 = track(
        2311,
        (567, 291, 9.31),
        2312,
        (377, 264, 6.66),
        2314,
        (353, 244, 6.46),
        2320,
        (354, 243, 6.37),
        2321,
        (361, 246, 6.36),
        2322,
        (485, 294, 4.87),
        2323,
        (603, 317, 3.51),
    )
    s.lens(0, 0, 1.0, -1.17 * u, 0.73, 2.11)
    s.soft = 12.61 * pulse(2317, 1.48)
    s.edge = 0.67
    s.vign = 0.39
    s.grain = 0.53
    s.tone = 0.21
    s.bloom = 0.36
    g = 0.71 - 0.16 * u
    q = gojo_rig(
        0, 0, z1 / 0.633, 4.3, 1, 0.31, head=(9, -74, -13), wind=-89 + 21 * v, view=-0.11, rag=0.83
    )
    q = align(q, q.eyes(g, 0.13)[-1], (x, y))
    with plane(s, 0):
        fill("fffefd")
    with plane(s, 1):
        with dyes("shade", "ffffff", 1, 7.91, 0.33):
            with tr(-31 * u, 17 * u):
                shape0 = draw(
                    "M-419 453L607 -45 Q933 -29 1286 133L1565 731 1473 914 -487 912Z",
                    grad(568, 37, 1176, 388, D64, DARK, D36, DARK),
                    K,
                    5.81,
                )
                with clip(shape0):
                    draw(
                        "M771 -11L1112 93 1027 66 1107 136 980 71 1046 131 783 35Z M702 519L821 229 856 199 1027 176 971 284 1199 113 1106 237 1261 142 1247 199 1341 177 1271 244 1302 249 1146 272 1163 275 946 336 1041 288Z M661 686L839 501 1151 422 1201 429 1017 476 1309 445 1087 512 946 506Z",
                        D90,
                    )
                    cuts(
                        (702, 583, 1193, 461, 9.13, -74),
                        (688, 637, 1297, 449, 11.2, -31),
                        (772, 588, 1223, 522, 7.22, -16),
                        (801, 446, 1212, 177, 6.11, -71),
                        (1103, 92, 1484, 314, 7.45, -76),
                        c=D200,
                    )
                    teeth((837, 173), (981, 142), 121, -58, 19, 5.12, D220, 0.83)
                    teeth((1131, 132), (1288, 162), 146, 112, 23, 3.61, D220, 0.89)
                    teeth((894, 566), (1118, 484), 113, -29, 26, 4.79, D110, 0.81)
    with plane(s, 2):
        keyact(
            s,
            q,
            key="steel",
            side=1,
            rim="f9ffff",
            shade=0.382,
            edge=6.61,
            power=0.94,
            gaze=g,
            pitch=0.13,
            fury=0.63,
            smile=-0.07,
            op=1.18,
            narrow=0.67,
            headonly=True,
            highkey=True,
        )
        fill(grad(-18, 431, 556, 348, ("000104", 0.87), ("040812", 0.32), ("070914", 0.0)))
        halo(s, x, y, 191.0, "10b9fd", 0.42, 0.89, 0.47)
        focuspt(s, x, y, 44, "b4ffff", 0.76)
        if 2312 <= t < 2315:
            oval(x, y, 49, 53, "020207")
            with tr(x, y, 1.03, -9):
                draw(
                    "M-77 -27Q-63 -71 10 -90L87 -86 Q60 -30 71 12 38 64 15 59 Q-29 81 -59 39Z", "060607"
                )
            fill(grad(430, 381, 1087, 692, ("080811", 0), ("d7d9d8", 0.161), ("eceae8", 0.244)))
            draw("M1137 -182L681 787 686 825 761 654 851 489 902 318Z", "000005")
            from memoryink import quills

            quills(
                "M1076 -94Q879 362 703 771 M1127 -92Q897 426 721 785 M1122 -108Q973 259 873 371 M868 429Q797 596 762 628",
                7.1,
                "040303",
                0.97,
            )
        if t > 2311.51:
            x1 = 1142 - 149 * u
            blade(
                (x1, -246), (x1 - 542, 948), 19, "090a0d" if t < 2315 else "fffdf9", sm(2317, 2314), 14
            )
            blade((x1 - 7, -213), (x1 - 552, 957), 3.1, "feffff", 0.88, 14)
            if t > 2313.2:
                inkspray(
                    s,
                    (942, 129),
                    min((t - 2313) / 30, 0.42),
                    101,
                    1.24,
                    0.79,
                    "9f1226",
                    "380a12",
                    512,
                    187,
                    0.79,
                )
                iceflare(s, 967, 54, 512, 0.91, "efffff", 842, -1, 0.37)
    with plane(s, 3):
        dust(s, 179, 991, 1.24, 0.81, 0.54, "e6fbff", 2.14, 96)
        glow(996, -117, 553, "ffffff", u * 0.763)
        if t >= 2315:
            glow(1094, -87, 519, "ffffff", 0.56, 361)
            glow(492, -17, 413, "ffe3ce", 0.29, 229)
    if 2312 <= t < 2315:
        s.light = []
        s.edge = 0.0
        s.tone = 0.04
        s.vign = 0.06
        s.bloom = 0.04
        s.negative = (0, 64 if t < 2314 else 182, 3.9, t >= 2314)
    s.blur(0, 0, -0.06 * w, 0.29, x, y)


def darkasphalt(s, dx=0, y=0, z=1, a=-19, angle0=0, k=1):
    with plane(s, 0):
        fill(grad(141, -147, 1113, 752, "1a2427", "101d22", "121719", "060c11"))
        with tr(641 + dx * 0.42, 351 + y * 0.43, z, a):
            draw(
                "M-1724 -312L1631 -297 1674 274 -1813 333Z",
                grad(391, -319, 406, 446, "151c1f", "1c2326", "151d20", "0c0f11"),
            )
            for j in range(-4, 6):
                x = j * 281
                seg(x, 6, x + 111, 6, "bd821a", 11.0, k * 0.73)
            for i in range(14):
                seg(-328, 47 * i - 291, -222, 47 * i - 291, "8a6332", 8.41, 0.31)
            for i in range(59):
                x = -1161 + i * 43
                s0 = 314 + 6 * sin(i * 3.24)
                seg(x + 1, s0, x + 41, s0 - 0.71, "686b6b", 3.23, 0.45)
            seg(-1313, -237, 1612, -248, "aaad9e", 4.78, 0.57)
            texturize(s, 0.34, 351)
            glow(518, 38, 697, "73757c", 0.13 * k)
    with plane(s, 1):
        with tr(641 + dx, 351 + y, z, a):
            sh = draw(
                "M45 -207L-44 -218 -96 -228Q-131 -243 -139 -311 L-176 -1158 2227 -1114 2073 -216Z",
                grad(779, -698, 738, -117, "929899", "e6dccc", "bcb7ab", "414849"),
                "181c21",
                5.26,
                k,
            )
            with clip(sh):
                sl("M-139 -502L-104 -304 -88 -268 -61 -251 6 -239 1673 -261", K, 5.27, 0.7 * k)
                for i in range(19):
                    x = 101 * i + 86
                    seg(x, -220, x + 11, -732, "3e4048", 2.41, 0.67 * k)
                texturize(s, 0.29 * k, 81)
            sl("M-164 -517L-118 -294 -103 -274 -82 -248 0 -220 1698 -235", "d8e0dd", 5.6, 0.92 * k)
            draw(
                "M91 911L239 291 284 272 345 267 1796 248 1881 997Z",
                grad(234, 260, 266, 596, "a7acb4", "606568", "414a4b", "0e1217"),
                "060809",
                4.91,
                k,
            )
            seg(303, 231, 1663, 216, "c98129", 7.11, 0.51 * k)
            if angle0:
                fill("021020", angle0)


def disintegrate(seed, t, bias=1):
    # Brush-swept smearing of the actor alone. Background stays legible between streaks.
    def smear0(im):
        if t < 0.001:
            return im
        w, h = im.size
        z = h / 700.0
        rng = np.random.default_rng(seed)
        r = np.asarray(im)
        xx = np.arange(w, dtype="f")[None, :]
        yy = np.arange(h, dtype="f")[:, None]
        rows = int((h + w * 0.76 + 31))
        v = rng.standard_normal(rows).astype("f")
        j = (yy + xx * 0.57).astype("i")
        shift = (
            (
                3.3 * v
                + np.sin(np.arange(rows) * 0.35) * 7.1
                + 31 * np.cos(np.arange(rows) * 0.027)
                + 18 * np.sin(np.arange(rows) * 0.16)
            )
            * z
            * (0.911 + 1.21 * t)
            * t
        ).astype("i")[j]
        ox = (xx + shift * bias - 49 * t * z).astype("i")
        oy = (yy - shift * 0.57 * bias + 29 * t * z).astype("i")
        frag = r[oy.clip(0, h - 1), ox.clip(0, w - 1)]
        y = j / float(max(1, z))
        frag[:, :, 3][
            (ox < 0)
            | (ox >= w)
            | (oy < 0)
            | (oy >= h)
            | (np.sin(y * 0.067) + v[j] * 0.65 < (-4 + 5 * t))
        ] = 0
        return I.fromarray(frag)

    return smear0


# 镜头 128 · 斩痕与应对。60 fps 第 4646 至 4671 帧。专用原画见 inrush.py。
def scarbind(s):
    t = s.F
    u = sm(2323, 2330)
    v = sm(2329, 2332)
    w = sm(2333.1, 2335.6)
    s.lens(0, 0, 1.0, -0.61 + u, 0.61)
    s.blur(21 * pulse(2324, 0.91) + w * 54, -17 * w, -0.088 * pulse(2324.31, 1.2), 0.53, 616, 236)
    s.edge = 0.71
    s.tone = 0.21
    s.vign = 0.36
    s.bloom = 0.32
    s.midblur = 2.7
    s.bgblur = 1.2
    darkasphalt(s, -231, 74, 1.19, 27.0, 0.31 + 0.41 * v, 0.31 + 0.29 * u)
    import inrush

    with plane(s, 2):
        with cel(1.0 - w * 0.93, 0, effect=disintegrate(819, w)):
            tip = inrush.firing(s, v)
        if w < 0.44 and v > 0.11:
            redbounce(s, 0.77 * v, 0.98)
        if w > 0.17:
            s.light = []
            with tr(0, 641, 1.0, -26):
                for j in range(41):
                    rng = random.Random(j * 67)
                    x0 = rng.uniform(34, 772)
                    y0 = rng.uniform(-168, 104)
                    ln = rng.uniform(94, 549)
                    blade(
                        (x0, y0),
                        (x0 + ln, y0 - rng.uniform(6, 51)),
                        (18.6 if j % 4 else 71.1) * w,
                        "030409" if j % 3 else "142026",
                        0.78 * w,
                    )
        if t >= 2327:
            x0, y0 = tip
            c = sm(2328.3, 2331.5)
            brightpin(s, x0, y0, 11.3, c)
            emberfan(s, x0, y0, 1.38, c * 0.98, 719, 19, -1, 7, 9.0, "fb3918", 201)
            emberfan(s, x0 + 14, y0 + 21, 1.43, c * 0.91, 512, 12, 1, 35, 14.0, "ff5936", 241)
            if v:
                glow(729, 194, 384, "ff3e40", v * 0.16)
                iceflare(s, 554, 36, 261, v * 0.49, "ff6756", 131, 1, 0.26)
    with plane(s, 3):
        dust(s, 113, 911, 0.87, 0.91, 0.64, "f7fafe", 1.43, -47)
