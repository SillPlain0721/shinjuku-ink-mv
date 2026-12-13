"""第 1 幕 ｜ 白发与飞鸟、咒术回战·双页题字、新宿·十二月二十四日。"""

import numpy as np
import random
from PIL import Image as I, ImageChops as Ch, ImageDraw as Dr, ImageFilter as Fi
from arms import A
from celluloid import dust, player, windline
from figure import gojo_rig, sukuna_rig
from functools import lru_cache
from lens import cel, gauss, plane
from math import ceil, cos, radians, sin
from noir import WH
from optics import font
from paint import blade, cl, dist, fill, glow, ip, layer, out, oval, path, pulse, seg, sm, tint
from pencil import slash
from scenery import alpha, savebrush, setup
from studio import track
from weather import iceflare, sky, sparrow

# Stroke skeletons for the title. Shape is cut back after inking to produce an
# uneven hollow gold edge, with separate hooked starts and widening downstrokes.
kanji = (
    (
        ("M10 56Q13 78 12 116", 12),
        ("M13 66Q20 60 39 62L40 110Q27 121 13 116", 12),
        ("M62 15L64 71Q88 80 119 75L126 70 125 13", 13),
        ("M65 24Q88 20 124 23", 14),
        ("M68 52Q93 46 117 49", 8),
        ("M83 76Q87 98 67 109Q55 118 54 140L48 200", 13),
        ("M105 78Q103 97 122 104Q136 110 135 132L141 198", 14),
    ),
    (
        ("M40 11Q33 40 5 54", 12),
        ("M40 53Q37 80 6 92", 12),
        ("M30 80L28 198", 14),
        ("M43 57Q72 53 100 55", 12),
        ("M72 13Q68 80 73 198", 14),
        ("M54 72Q52 129 46 178", 10),
        ("M89 76L96 171", 10),
        ("M86 14Q98 23 102 34", 9),
        ("M116 31Q134 28 152 28", 11),
        ("M107 80Q134 76 152 78", 12),
        ("M129 81Q128 133 130 192L118 179", 13),
    ),
    (
        ("M16 15Q30 31 33 47Q33 57 8 67", 11),
        ("M8 75L37 74Q26 85 11 112L40 111", 12),
        ("M22 112Q11 138 9 185", 12),
        ("M34 112Q37 152 60 158C84 166 132 156 154 196", 13),
        ("M53 19L57 125Q57 138 72 138L136 137Q147 135 145 121L145 17", 12),
        ("M57 31L142 29", 12),
        ("M84 57L85 105Q96 109 115 106L115 57Q101 51 84 57", 12),
    ),
    (
        ("M9 11L21 33", 10),
        ("M35 9L50 33", 11),
        ("M83 6Q80 23 69 34", 12),
        ("M8 53L10 106Q21 112 73 109Q84 109 82 97L82 55Q78 43 12 48Z", 12),
        ("M11 78L78 78", 11),
        ("M46 52Q47 84 46 195", 13),
        ("M4 136Q47 133 89 134", 13),
        ("M88 67L145 62", 13),
        ("M105 10Q102 64 112 109Q123 171 150 191", 12),
        ("M129 17L143 35", 11),
        ("M143 98Q130 136 82 174", 11),
    ),
)


@lru_cache(20)
def titleletter(j, sz):
    k = sz / 175.0
    with savebrush():
        buf = setup(sz, round(227 * k), k, (8 * k, 8 * k))
        for a, w in kanji[j]:
            q = path(a)
            for pts in q.data:
                tot = 0
                obj = [pts[0]]
                for c, d in zip(pts, pts[1:]):
                    length = dist(c, d)
                    l = max(1, ceil(length / 2.5))
                    obj.extend([ip(c, d, v / l) for v in range(1, l + 1)])
                u = np.arange(len(obj), dtype="f")
                v = u / max(1, len(obj) - 1)
                widths = (
                    (0.91 + 0.069 * np.sin(0.63 * u + j) + 0.035 * np.sin(0.8 * u + 0.77 * j)) * w * 0.5
                )
                widths *= np.minimum(np.minimum(0.37 + 4.9 * v, 0.19 + 7 * (1 - v)), 1)
                for k1, (a0, b0) in enumerate(zip(obj, obj[1:])):
                    h = widths[k1]
                    seg(*a0, *b0, WH, h * 2)
                    oval(*a0, h, h, WH)
        f = buf.getchannel("A")
        n = max(1, round(k * 0.87))
        border = Ch.subtract(f.filter(Fi.MaxFilter(2 * n + 1)), f.filter(Fi.MinFilter(2 * n + 1)))
        # fine inner black, warm outer shell and the pale wire at center
        tile = I.new("RGBA", buf.size, (0, 0, 0, 0))
        tile.paste((0, 0, 0, 247), mask=f.filter(Fi.MaxFilter(2 * n + 1)))
        tile.paste((233, 229, 151, 255), mask=border)
        return tile


def heading(im, s):
    t = s.F
    if t < 56:
        return im
    c = I.new("RGBA", im.size)
    for j in range(4):
        f = 56 + 2.76 * j
        k = out(f - 1, f + 3, t)
        if t < f - 0.5:
            continue
        glyph = titleletter(j, 448)
        h = 1.0 + 0.42 * (1 - k)
        size = round(175 * s.scale)
        w = round(size * (0.89 + k * 0.11))
        height = round(227 * s.scale * h)
        a = glyph.resize((w, height), I.Resampling.LANCZOS)
        x = round((311 + 167 * j) * s.scale)
        y = round((341 + 14 * (1 - k)) * s.scale) - height // 2
        if k < 0.96:
            a = a.filter(gauss(max(0.52, (1 - k) * s.scale * 3.1)))
        c.alpha_composite(a, (x, y))
    q = "人外魔境" if t < 84 else "新宿決戦"
    vis = sm(55, 56, t)
    # Handful of small title strokes are rendered oversampled. Placed after optical shake.
    z = max(2.0, s.scale)
    f0 = font("kaiu.ttf", 49 * z)
    sub = I.new("RGBA", (round(260 * z), round(74 * z)))
    d = Dr.Draw(sub)
    d.text(
        (130 * z, 37 * z),
        q,
        font=f0,
        anchor="mm",
        fill="white",
        stroke_width=round(1.1 * z),
        stroke_fill="white",
    )
    w, h = round(260 * s.scale), round(74 * s.scale)
    sub = sub.resize((w, h), I.Resampling.LANCZOS)
    c.alpha_composite(alpha(sub, vis), (round(s.w * 0.5 - w / 2), round(s.h * 0.674 - h / 2)))
    im.paste(c, (0, 0), c)
    return im


# 镜头 004 · 新宿·十二月二十四日。60 fps 第 220 至 255 帧。
def datecard(im, s):
    visi = 1 - sm(135.0, 138.25, s.F)
    if visi <= 0:
        return im
    # single rendered plate to preserve optical alignment down to 1K
    a = I.new("RGBA", (1024, 1224))
    z = 4
    d = Dr.Draw(a)

    def fixed(t, cy, size, ft, spread=0):
        face = font(ft, size * z)
        ws = [face.getlength(c) for c in t]
        x = (a.width - sum(ws) - (len(t) - 1) * spread * z) * 0.5
        y0, y1 = face.getbbox(t, anchor="ls")[1::2]
        for c, w in zip(t, ws):
            d.text(
                (round(x), round((cy + 80) * z - (y0 + y1) / 2)),
                c,
                font=face,
                fill="white",
                anchor="ls",
            )
            x += w + spread * z

    fixed("12 月 24 日", -11.5, 22, "msyhbd.ttc", 1.05)
    fixed("THE DAY OF THE SHOWDOWN", 17, 11.5, "arialbd.ttf", 0.47)
    # Lower pin has a ring on the map, a tear outline and an open center.
    x = 512
    y = 919
    ring = [(x + z * 6.9 * cos(radians(i)), y + z * 7.1 * sin(radians(i))) for i in range(149, 392, 4)]
    ring = [(x, y + 56)] + ring + [(x, y + 56)]
    d.line(ring, "white", 7, joint="curve")
    d.ellipse((x - 9, y - 9, x + 9, y + 9), outline="white", width=5)
    d.ellipse((x - 38, y + 56, x + 38, y + 69), outline="white", width=5)
    fixed("新宿", 190, 21, "msyhbd.ttc", 1)
    ret = alpha(a.resize((round(256 * s.scale), round(306 * s.scale)), I.Resampling.LANCZOS), visi)
    im.paste(ret, (round((im.width - ret.width) / 2), round(280 * s.scale)), ret)
    return im


# 镜头 002 · 白发与飞鸟。60 fps 第 10 至 107 帧。专用原画见 snowblink.py。
def winter(s):
    t = s.F
    u = s.u
    scale = track(5, 0.999, 12, 1.001, 28, 1.007, 53.5, 1.014)
    rising = sm(6, 30, t)
    dx = track(5, 0, 21, -2, 44, -8, 54, -12)
    s.lens(dx, 0, scale, 0, 0.27)
    s.vign = 0.118
    s.bloom = 0.295
    s.edge = 0.83
    s.grain = 0.44
    s.tone = 0.109
    # Near wingbacks cross the optical axis; let focus hunt on the passing feathers.
    s.actblur = 3.6 * (
        pulse(9.4, 2.37)
        + pulse(14.3, 1.84)
        + pulse(29.4, 2.12)
        + pulse(36, 2.81)
        + 0.42 * pulse(41.1, 1.67)
    )
    s.foreblur = 1.6 + 1.4 * pulse(11, 6)
    with plane(s, 0):
        sky(
            s,
            "cerulean",
            x=-200 - u * 52,
            y=-151 + 12 * u,
            sun=(137, 331, 548, 0.34),
            side=0.12,
            mist=0.39,
            seed=887,
        )
        windline(s, 230, 0.3, -25, 0.34, 849, WH, (1.5, 9.6), 0.93)
        dust(s, 430, 884, 0.78, 1.44, 0.68, "faffff", 1.58)
    with plane(s, 1):
        with cel(0.87, 3.2):
            for j, (a, b, dy, k) in enumerate(
                (
                    (20, 31, 288, 1.12),
                    (23.8, 29, 292, 0.47),
                    (25, 40, 321, 0.42),
                    (31, 40, 361, 0.62),
                    (37, 45.4, 421, 1.03),
                    (38, 50, 279, 0.61),
                    (45, 57, 316, 0.69),
                    (47, 53, 391, 0.42),
                )
            ):
                v = (t - a) / (b - a)
                if -0.13 < v < 1.16:
                    sparrow(
                        1390 - 1500 * v,
                        dy + 32 * cos(s.t * 8 + j) + 55 * v,
                        k,
                        10 * cos(v * 6.4),
                        t * 0.42 + j * 3,
                        "060913",
                        -1,
                    )
        windline(s, 95, 0.61, -34, 0.46, 31, "eaffff", (8, 47), 1.65)
    with plane(s, 2):
        from snowblink import portrait

        portrait(s)
    with plane(s, 3):
        windline(s, 39, 0.84, -34, 0.61, 763, WH, (6, 37), 1.84)
        # Wingbeats at four distinct depths. Motion streaks follow the sweep.
        for j, (a, b, dy, k) in enumerate(
            (
                (4.43, 8.66, 83, 2.32),
                (8.3, 14.47, 121, 2.81),
                (25.1, 31.26, 106, 2.38),
                (34.5, 40.57, 294, 3.38),
                (50.14, 54.18, 159, 4.63),
            )
        ):
            v = (t - a) / (b - a)
            if -0.1 < v < 1.2:
                xv = 1590 - 1862 * v if j == 0 else 1820 * v - 286
                yv = dy + (v - 0.5) * (-234 if j in (2, 3) else 120)
                with cel(1.0, 6.3):
                    for r in (-2, -1, 0, 1, 2):
                        with layer(0.2 if r else 1):
                            sparrow(
                                xv + r * (43 if j != 4 else 73),
                                yv + r * 3,
                                k,
                                -19 if j != 0 else 0,
                                t * 0.56 + j * 2.73 + 0.47,
                                "020408",
                                -1 if j == 0 else 1,
                            )
        dust(s, 46, 736, 1.57, 1.0, 0.43, WH, 1.6)
        # Silvery diagonal streaks fly between the crows and the lens. The centre
        # stays clear long enough to read his changed expression.
        rd = random.Random(81)
        for j in range(87):
            xv = (rd.uniform(0, 1701) - t * rd.uniform(11, 26)) % 1701 - 211
            yv = (rd.uniform(0, 1040) + t * rd.uniform(6, 15)) % 1040 - 191
            dist0 = cl(abs(xv - 656) / 337.0 + abs(yv - 341) / 511.0)
            o0 = (0.41 + 0.39 * sin(j * 7 + 0.066 * t)) * dist0
            d0 = rd.uniform(5, 32)
            if dist0 < 0.4 or o0 < 0.09:
                continue
            slash((xv, yv), (xv + d0, yv - d0 * 0.61), -0.71, d0 * 0.144 + 1.0, WH, o0)
            if d0 > 26:
                glow(xv + d0 * 0.56, yv - d0 * 0.34, d0 * 0.38, "e8fcff", 0.35 * o0, 7.2)
        glow(762, 51, 507, "bef8fc", 0.13, 381)
    x = 307 - 24 * u
    yy = 490 - 13 * u
    with plane(s, 3, scale=1, local=True):
        iceflare(s, x, yy, 206, 0.72, "daf5ff", 212, 1, 0.18)
    for j, (xx, ll, dy) in enumerate(((917, 122, -7), (871, 133, 11), (980, 75, 13), (807, 70, -6))):
        s.mark(xx + 8 * sin(t * 1.31 + j), yy + dy, 17, "ffffff", 1.0, 0.21, ll)
    with plane(s, 3, scale=1.0, local=True):
        for j in range(3):
            x0 = 844 + 76 * j + 12 * sin(t * 0.29 + 11 * j)
            y0 = yy + 13 * j - 9 + 3 * cos(t * 0.19 + j)
            blade(
                (x0 - 76, y0), (x0 + 94, y0 - 0.6), 2.41, "fbfeff", 0.57 - 0.13 * sin(0.2 * t + 7 * j)
            )
            glow(x0, y0, 83, "a4def4", 0.33, 6)


# 镜头 003 · 咒术回战·双页题字。60 fps 第 108 至 219 帧。
def diptych(s):
    t = s.F
    u = s.u
    if t < 55:
        with plane(s, 0):
            fill("000000")
        s.grain = 0
        return
    s.lens(0, 0, 1, 0, 0.0)
    s.bloom = 0.16
    s.edge = 0.12
    s.grain = 0.18
    s.tone = 0.09
    s.vign = 0.0
    v = sm(76, 96, t)
    with plane(s, 0):
        fill("000000")
        glow(849 - 535 * v, 303, 442, tint("1c1c7c", "741629", v), 0.096, 326)
        dust(s, 165, 523, 1.2, 1, 0.86, tint("7594ff", "ff5773", v), 1.62, dir=-61)
    with plane(s, 1):
        windline(s, 58, 0.1, -56, 0.33, 73, tint("78a6ff", "ff606a", v), (2, 13), 1.0)
    with plane(s, 2):
        a = sm(80, 94, t)
        h = sm(55, 83, t)
        col = ("000000", "010103", "080c14", "231f24", "57494c", "978984")
        x = 72 - 161 * a
        if t < 94:
            with cel(1 - sm(79, 94, t)):
                q = gojo_rig(
                    x,
                    335 + h * 20,
                    1.74,
                    -6,
                    q=0.81,
                    view=0.77,
                    head=(64, -109, 22 + 0.5 * h, 1.04),
                    arms=(
                        A(-13, 146, 151, 216, 1.21, -4, "flat", 3, -1, 0.1, 0.22, shot=59 - h * 4),
                        A(74, 169, 59, 315, 0.9, 0, "drop", -1),
                    ),
                    wind=-24,
                )
                q = q.aim(
                    0,
                    (702 - 123 * h - 147 * a, 557 + 179 * h),
                    37 + 22 * h,
                    65,
                    1,
                    0.85,
                    elbow=(6, 181),
                )
                player(
                    s,
                    q,
                    col,
                    "fff8fb",
                    1,
                    4.31,
                    0.16,
                    False,
                    blue=0,
                    smile=0.61,
                    say=0.17,
                    op=0.94,
                    power=0.78 * (1 - sm(81, 92, t)),
                    streak=33,
                    tonal=lambda x, y: np.clip(0.16 + 0.47 * (y + 0.31) - 0.93 * x, 0, 0.963),
                )
        if t > 84:
            v = sm(84, 99, t)
            with cel(sm(84, 98, t)):
                q = sukuna_rig(
                    1017 + 133 * (1 - v),
                    361 - 16 * v,
                    1.58,
                    16,
                    q=-0.45,
                    view=-0.51,
                    head=(-28, -117, -31, 1.09),
                    arms=(
                        A(-92, 185, -87, 318, 0.91, 2, "drop", 0),
                        A(192, -143, 49, -118, 1.12, -6, "fist", -1),
                    ),
                    wind=66,
                )
                player(
                    s,
                    q,
                    ("000001", "070709", "241e26", "41353f", "6d5a64", "a8918a"),
                    "ffd9d8",
                    -1,
                    3.57,
                    0.16,
                    True,
                    blue=0.059,
                    smile=0.69,
                    power=0.81 * sm(83, 94, t),
                    streak=42,
                    fury=0.83,
                    mark=1,
                    tonal=lambda x, y: np.clip(0.1 + 0.39 * (y + 0.26) + 0.69 * x, 0, 0.878),
                )
    with plane(s, 3):
        dust(s, 53, 35, 1.9, 0.81, 0.83, tint("89adff", "ff7582", v), 2.23, dir=-76)
        for j in range(17):
            xx = 61 + j * 77 - 211 * u
            yy = (197 * j + 751 - 597 * u) % 991 - 97
            hue = tint("5f75ff", "fc3a61", v)
            k1 = 1.47 + sin(51 * j)
            glow(xx, yy, 6 * k1, hue, 0.36 + 0.19 * cos(18 * j), 3 * k1)
            slash((xx - 4, yy - 4), (xx + 3, yy + 7), 1, 2.94, hue, 0.89)
    s.final = heading
