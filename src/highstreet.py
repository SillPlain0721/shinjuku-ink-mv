"""环境与气氛 ｜ 商业街店面与反射光。"""

import random
from lens import plane
from metropolis import face4
from paint import clip, draw, fill, glow, grad, line, mix, seg, tr
from pencil import slash
from weather import texturize


def redavenue(s, u):
    t = s.F
    rd = random.Random(983)

    def quad(x, y, a, b, c, e=None, m=1.0, o=1.0):
        return draw([(x, y), (a, y), (a, b), (x, b)], c, e, m, o)

    with plane(s, 0):
        fill(grad(650, 513, 652, -166, "d51520", "4a0712", "040106"))
        # Stair-stepped skyline visible through a narrow gap.
        for j, (x, b, w, seed) in enumerate(
            (
                (677, 468, 272, 184),
                (369, 421, 183, 149),
                (858, 440, 186, 201),
                (261, 476, 237, 746),
                (453, 453, 221, 268),
                (940, 458, 91, 471),
            )
        ):
            rise = rd.uniform(213, 381)
            far = 36 + j * 3
            q = [(x - 3, -rise), (x + w + 3, 2 - rise), (x + w, b), (x, b - 5)]
            face4(q, "carmine", seed, 9, 30, 1 + j % 6, 0.236, 1, 1.11)
            seg(x + 3, -rise, x + 3, b, "0d0105", 4.0)
            if j in (0, 1, 4):
                for k in range(18):
                    quad(x + 6, b - 21 - k * 29, x + w - 6, b - 13 - k * 29, "200308", o=0.56)
                for k in range(2, 19):
                    y = b - 6 - k * 29
                    draw(
                        [
                            (x + w, y),
                            (x + w + 29, mix(442, y, 0.76)),
                            (x + w + 29, mix(442, y + 19, 0.76)),
                            (x + w, y + 19),
                        ],
                        grad(x + w, y, x + w + 30, y, "8c4347", "b3686f", "561422"),
                        "1b0208",
                        1.19,
                    )
        fill(grad(632, -12, 632, 446, ("080004", 0.76), ("210208", 0.45), ("5b0209", 0.6)))
        for j in range(6):
            yy = 389 + j * 19.0
            for i in range(8):
                x = 803 + 17 * i
                quad(x, yy, x + 11, yy + 12, "1c0208")
        seg(795, 385, 952, 384, "a9252b", 3.0)
        glow(978, 433, 254, "e8151e", 0.41, 174)
        texturize(s, 0.17, 91)
    with plane(s, 1):
        with tr(-14 * u, -5 * u, 1 + 0.016 * u, 0.067):
            # Perspective falls towards a vanishing point just behind the defender.
            V = (804, 437)

            def rail(x0, y0, x1):
                return x1, V[1] + (y0 - V[1]) * (x1 - V[0]) / (x0 - V[0])

            dark = "080104"
            draw(
                [(-181, 478), (776, 454), (869, 456), (1443, 489), (1431, 891), (-231, 882)],
                grad(658, 443, 637, 828, "150206", "1a0207", "2f090a"),
                dark,
                1.13,
            )
            draw(
                [(-91, 618), (734, 453), (754, 453), (-237, 776)],
                grad(48, 633, 684, 481, "a00b10", "450309", "140206"),
            )
            draw(
                [(895, 462), (1322, 504), (1531, 849), (836, 867)],
                grad(961, 468, 934, 866, "59000a", "c20b15", "b4111d"),
                dark,
                1.74,
            )
            for i in range(11):
                f = (i + 1) * 0.09
                x = 885 - 38 * f * f
                y = 472 + 446 * f * f
                line([(x, y), (1408, y + 19 * f)], "370309", f * 1.8, 0.73)
            for i in range(5):
                seg(896 + i * 23, 458, 812 + 216 * i, 936, "3d0208", 2.71, 0.82)
            line([(-84, 687), (755, 454)], "f52524", 2.92, 0.56)
            line([(895, 458), (826, 845)], "e32124", 4.24, 0.89)
            line([(899, 462), (830, 845)], "420509", 3.31, 0.67)
            for i in range(184):
                x = rd.uniform(0, 1296)
                y = rd.uniform(483, 837)
                if 632 < x < 849:
                    continue
                slash(
                    (x, y),
                    (x + rd.uniform(2, 51), y + rd.uniform(-3, 3)),
                    0.41,
                    rd.uniform(0.86, 4.9),
                    "500008" if i % 3 else "ff8585",
                    rd.uniform(0.061, 0.31),
                )
            # Recessed block, five warm sidelight panes.
            quad(314, -99, 486, 499, "1d0207", dark, 2.57)
            for j in range(6):
                y = 438 - j * 78
                quad(345, y, 371, y + 43, "0c0104")
                quad(417, y, 451, y + 43, "0d0003")
            for k in range(5):
                y = 382 - k * 79
                pts = [(487, y), rail(487, y, 618), rail(487, y + 42, 618), (487, y + 42)]
                draw(pts, grad(487, y, 616, y, "9c3039", "ab3548", "480714"), dark, 4.3)
                for x in (504, 524, 544, 562, 581, 596, 608):
                    seg(*rail(487, y, x), *rail(487, y + 43, x), dark, 2.3)
            # The street face is a black slab broken by lit glass.
            draw(
                [(-183, -233), (390, -197), (390, 529), rail(390, 529, -182)],
                grad(230, 99, 116, 631, "060105", "030003", "0c0005"),
                dark,
                3.0,
            )
            for j, (y, h) in enumerate(((351, 89), (161, 111), (-28, 119), (-221, 132))):
                p0 = [
                    rail(390, y, -120),
                    (365, rail(390, y, 365)[1]),
                    rail(390, y + h, 365),
                    rail(390, y + h, -120),
                ]
                with clip(p0):
                    fill(
                        grad(
                            -61,
                            y,
                            366,
                            y + h - 26,
                            "850218" if j == 0 else "430211",
                            "c51a2f" if not j else "a32039",
                            "c4545d",
                        )
                    )
                    for g, x in enumerate((-31, 58, 132, 194, 244, 290, 330, 366)):
                        seg(x, -372, x, 593, "0c0006", 6.5 if g % 3 == 1 else 4.42)
                        seg(x + 4, -231, x + 4, 592, "fd969a", 0.91, 0.42)
                        draw(
                            [
                                (x - 61, y - 136),
                                (x + 11, y - 128),
                                (x - 48, y + 163),
                                (x - 83, y + 156),
                            ],
                            "fff1f4",
                            o=0.047,
                        )
                    for g in range(27):
                        x = rd.uniform(-19, 361)
                        yy = rd.uniform(y - 87, y + h)
                        seg(
                            x,
                            yy,
                            x + rd.uniform(0, 7),
                            yy + rd.uniform(2, 20),
                            "330009",
                            rd.uniform(0.53, 2.2),
                            0.57,
                        )
                line(p0 + [p0[0]], "170105", 3.61)
            # Standing entrance with a rounded corner and a stack of fluorescent bands.
            quad(
                916, 338, 1185, 501, grad(933, 398, 1186, 402, "46030e", "890715", "44040a"), dark, 2.0
            )
            quad(1002, -202, 1233, 319, grad(1004, 137, 1223, 133, "1d0309", "580416", "130307"))
            quad(962, 296, 1197, 366, "49030d")
            for j in range(16):
                y = 458 - j * 43
                lo = 925 if j < 3 else 967 if j < 4 else 1017
                h = 30.4
                quad(
                    lo,
                    y,
                    1182,
                    y + h,
                    grad(
                        lo,
                        y,
                        1187,
                        y + 3,
                        "df777e" if j < 3 else "efb4c7",
                        "fff2fa",
                        "fff5ff",
                        "eeb5cf",
                    ),
                    "350211",
                    3.45,
                )
                xx = lo + 21
                quad(xx, y - 7, xx + 18, y + h + 3, "4f0411")
                if j >= 4:
                    quad(lo + 52, y - 7, lo + 58, y + h + 3, "700314")
                seg(lo, y + h + 2, 1187, y + h + 2, "f2434e", 2.33, 0.47)
            quad(1071, -222, 1161, 153, grad(1071, -32, 1167, -32, "34040b", "180008", "69060d"))
            for j in range(3):
                y = 97 - j * 42
                quad(
                    1079,
                    y,
                    1152,
                    y + 31,
                    grad(1080, y, 1152, y, "e8a2b3", "fffafd", "fff4f7"),
                    "25000a",
                    1.72,
                )
            draw(
                [(1166, -172), (1439, -202), (1438, 638), (1168, 527)],
                grad(1174, 376, 1363, 344, "69070d", "b91213", "570710"),
                dark,
                4.67,
            )
            for k in range(7):
                y = 444 - 65 * k
                seg(1167, y, *rail(1167, y, 1431), "360007", 3.81)
                if k in (3, 4, 6):
                    draw(
                        [(1173, y), rail(1173, y, 1431), rail(1173, y + 58, 1431), (1173, y + 58)],
                        "fff3fa",
                        "2b0008",
                        3.4,
                    )
            for x in (1218, 1283, 1359):
                seg(x, -214, x, 546, "2b0105", 5.3)
            glow(1091, 259, 277, "ff6580", 0.44, 128)
            glow(1181, 576, 342, "f61527", 0.38, 307)
        texturize(s, 0.14, 791)
