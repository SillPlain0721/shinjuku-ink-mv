"""第 7 幕 ｜ 穿过办公层。"""

import paint as p
import random
from PIL import Image as I, ImageDraw as Dr
from aftermath import gravel, ivory
from blocking import gojo_pose, keyact
from celluloid import dust, dyes, gradekey
from concrete import ragcut
from district import hail, pebble
from energy import boltpaths
from functools import lru_cache
from halo8 import axle
from lens import cel, plane
from math import cos, sin, tau
from noir import K, scratch
from paint import (
    Canvas,
    angle,
    blade,
    cl,
    draw,
    fill,
    glow,
    grad,
    ip,
    line,
    mat,
    off,
    oval,
    pulse,
    rad,
    seg,
    sm,
    tr,
)
from pencil import D110, D140, D180, D220, D36, D64, D90, DARK, PAPER, join, sl, slash, teeth
from performers import focuspt
from scenery import savebrush
from studio import track
from viaduct import dangling
from weather import cloud, iceflare, mount

coal = "0a0b14"
raisin = "292632"
stone = "6a6263"
birch = "d4c0a4"
ochre = "9c8471"
ivorywhite = "ffefd4"
rubble = ("090a12", "262631", "4f4449", "7a6961", "ad9681", "f6dfbb")


def desk(x, y, k, a=0, d=1, loose=False):
    with tr(x, y, k * d, a, k):

        def post(x, y, rr):
            with tr(x, y, 1, rr):
                draw("M-7 -3L-5 119 7 117 7 -2Z", grad(-7, 0, 7, 0, raisin, coal, stone), coal, 1.88)
                seg(-5, 11, -4, 111, birch, 0.94)
                seg(-3, 11, 0, 111, coal, 0.97)
                draw("M-7 108L8 109 8 121 -6 121Z", coal)
                teeth((-3, 21), (1, 47), 11, -33, 8, 0.83, coal)

        draw("M-121 85L87 59 141 109 23 156 -117 171 -176 126Z", coal, o=0.44)
        post(-67, -17, 8)
        post(109, -25, -3)
        draw("M-61 -29L127 -37 127 -26 -61 -18Z", raisin, coal, 1.42)
        draw("M-97 9L81 5 77 43 -93 49Z", grad(20, 3, 29, 46, coal, raisin, stone), coal, 2.42)
        post(-99, 9, 11.0 if loose else 4)
        post(61, 3, -9 if loose else -3)
        draw(
            "M-113 9L82 5 135 -32 134 -18 84 17 -111 22Z",
            grad(-133, -11, 138, 3, coal, raisin, stone, raisin),
            coal,
            2.03,
        )
        draw(
            "M-114 8L-71 -36 134 -34 82 6Z",
            grad(-74, 15, 66, -36, stone, "b2a092", "706369", birch),
            coal,
            2.1,
        )
        sl("M-109 11L82 8 128 -23 M-62 -32L124 -30", birch, 1.84)
        teeth((-99, 19), (31, 14), 12, -32, 31, 0.99, coal)
        if loose:
            draw(
                "M-23 -3L-43 -72 -41 -97 -19 -111 78 -106 94 -89 94 -31 73 -17Z",
                grad(-13, -106, 81, -16, coal, raisin, stone),
                coal,
                3.0,
            )
            sl("M-37 -84L-29 -96 68 -95 79 -87 80 -47 M-22 -2L76 -13", ochre, 1.73)
            draw(
                "M-14 -17L-71 -37 -22 -61 43 -32Z",
                grad(-39, -54, 21, -16, "dacbb5", birch, stone),
                raisin,
                1.71,
            )
            for j in range(5):
                seg(-33 - 5 * j, -50 + 3 * j, 19 - 6 * j, -31 + 3 * j, raisin, 0.92)
            sl("M4 -27L54 -14 81 -31 M-37 -77L-78 -73 -82 -46", coal, 2.0)
        else:
            draw("M-76 -6L-39 -31 35 -21 1 2Z", birch, raisin, 1.2)
            sl("M-54 -8L-16 -4 M-42 -14L13 -9 M-38 -21L19 -14", stone, 1.44)


def fixture(x, y, k, a=0, bent=False):
    with tr(x, y, k, a):
        for xx in (-64, 81):
            if bent:
                seg(xx, -73, xx, -11, coal, 1.9)
            draw([(xx, -26), (xx + 8, -27), (xx + 7, -9), (xx, -9)], raisin, coal, 1.47)
        draw(
            "M-119 -6L-94 -18 112 -17 111 9 81 19 -117 22Z",
            grad(-34, -17, -40, 18, "736867", raisin, stone),
            coal,
            2.24,
        )
        draw(
            "M-113 -4L80 -5 107 -13 106 8 81 17 -112 17Z",
            grad(-97, 14, 71, 5, coal, stone, raisin),
            coal,
            1.61,
        )
        draw("M-107 7L85 5 96 -2 95 8 82 13 -107 15Z", stone, coal, 1.7)
        sl("M-101 9L76 8 M-91 -11L83 -13 M73 1L104 -8", birch, 2.3)
        if bent:
            sl("M96 7Q105 19 91 37L44 17 M-87 11L-113 55 -101 75", coal, 1.59)
            with tr(-39, 34, 1, -22):
                seg(-97, 0, 79, 0, raisin, 5.0)
                seg(-93, 1, 77, 1, birch, 2.1)


def holechips(cx=634, cy=252, ra=219, rb=179, seed=873):
    rd = random.Random(seed)
    pts = []
    for i in range(27):
        a = i * tau / 27
        r = rd.uniform(0.867, 1.09) * (
            1.13 if i in (0, 1, 10, 11, 17, 24) else 0.89 if i in (4, 14) else 1.0
        )
        pts.append((cx + cos(a) * ra * r, cy + sin(a) * rb * r))
    contour = []
    for j, pt in enumerate(pts):
        contour.extend(
            ragcut(pt, pts[(j + 1) % len(pts)], seed + j, rd.uniform(5, 14), rd.randint(3, 8), 1)[:-1]
        )
    return contour


def blasted_shell(edge, seed=525):
    rd = random.Random(seed)
    n = len(edge)
    m = (634, 252)
    for j, a in enumerate(edge):
        b = edge[(j + 1) % n]
        if j % 5 == 0:
            h0 = ip(m, a, rd.uniform(1.13, 1.21))
            draw([a, edge[(j + 7) % n], h0], stone, raisin, 1.31, 0.68)
            if j % 10 == 0:
                c = ip(m, h0, rd.uniform(1.1, 1.37))
                v = boltpaths(a, c, seed + j, 0.116, 3)
                line(v, coal, 1.87)
                line([off(xx, 1.13, 2) for xx in v[:6]], birch, 0.79)
                line(boltpaths(v[3], off(c, -17.0, -39.0), seed + j + 71, 0.11, 2)[:4], raisin, 1.41)
        if j % 2 == 1:
            teeth(a, b, 20, angle(m, a) + 31, 5, 1.18, raisin, 0.89, seed + j)
        a2 = ip(m, a, 0.916 + 0.027 * cos(j * 1.34) + 0.024 * sin(j * 0.57))
        b2 = ip(m, b, 0.916 + 0.027 * cos((j + 1) * 1.34) + 0.024 * sin((j + 1) * 0.57))
        c = rd.choice((coal, raisin, stone, "4f4040", "4b4345", ochre, birch))
        draw([a, b, b2, a2], c, raisin, 1.46)
        if j % 3:
            seg(*a2, *b2, ivorywhite if j % 5 else stone, rd.uniform(1.0, 2.87))
        seg(*b, *a, coal, 2.17)
        if j % 4:
            seg(*ip(a, a2, 0.4), *ip(b, b2, 0.4), coal, 1.17)
        if j % 5 == 0:
            pebble(*a, rd.uniform(3, 15), rd.randrange(166), "iron", j)
            teeth(a, a2, 14, angle(a, a2) + 41, 7, 0.73, coal)
        if j % 11 == 0:
            c0 = ip(m, a, 0.81)
            c1 = off(c0, rd.uniform(-23, 23), 23)
            line([a, c0, c1], coal, 2.83)
            line([off(d0, 1, 1) for d0 in [a, c0, c1]], ochre, 1.0)
    # Broken reinforcing grid at the top and rear wall
    for g in range(5):
        dangling(
            502 + 61 * g,
            43 + 11 * sin(7 * g),
            63 + 18 * (g % 3),
            14 * cos(g * 31),
            3.91,
            1,
            coal,
            ochre,
        )
    for g in range(9):
        x = 523 + g * 26
        line([(x, 427), (x + 6, 401), (x + 4 - 14 * cos(g), 373 - 36 * sin(g * 54))], raisin, 2.41)


def roomfloor(rd):
    # VP at x=662, y=230
    draw(
        "M-401 416L1782 416 1782 1232 -404 1232Z",
        grad(623, 417, 588, 1123, "c8b19a", "aba099", "555361", "242738", "0b0f18"),
        coal,
        2.03,
    )
    for j in range(-22, 23):
        x = 662 + 61 * j
        seg(x, 417, 662 + 267 * j, 1048, raisin, 1.21, 0.79)
    for j in range(17):
        y = 230 + 187 * 1.137**j
        seg(-411, y, 1737, y, raisin, 1.3, 0.84)
        if j % 3:
            seg(-411, y + 1.89, 1737, y + 1.89, birch, 1.03, 0.63)
        for s0 in range(11):
            x = rd.randrange(-51, 1429)
            seg(x, y + 1, x + rd.randrange(11, 61), y + 1, coal, 1.7)
    draw("M48 414L519 414 272 1105 -209 1061Z", coal, o=0.53)
    draw("M826 415L1488 443 1511 832 1153 742 964 691Z", raisin, o=0.37)
    draw("M594 418L788 418 1162 966 612 911 629 654Z", ivorywhite, o=0.18)
    for j in range(91):
        x, y = rd.uniform(117, 1222), rd.uniform(428, 876)
        l = rd.paretovariate(1.79) * 12
        blade((x, y), (x + l, y + rd.uniform(-5, 5)), 1.51, coal, 0.87)
        if j % 3:
            h = rd.uniform(1, 5)
            oval(x, y - h, h, h * 0.61, ochre, raisin, 1.16)
    for j in range(13):
        a = (711 + rd.uniform(-96, 162), rd.uniform(412, 471))
        b = (a[0] + rd.uniform(-193, 271), rd.uniform(539, 817))
        line(boltpaths(a, b, j * 71, 0.1, 3), coal, 1.21, 0.53)
    for j in range(147):
        y = 421 + min(381, rd.expovariate(0.017))
        x = rd.gauss(637, 131 + (y - 421) * 0.13)
        r = rd.uniform(2, 7) + min(32, rd.expovariate(0.13))
        draw(
            [(x - r, y), (x + 2 * r, y), (x + 7 * r, y + 2 * r), (x + 2 * r, y + 1.61 * r)],
            raisin,
            o=0.46,
        )
        pebble(
            x, y, r, rd.randrange(176), rubble, 649 + j, rd.uniform(0.51, 0.91), 1 if j % 12 == 0 else 0
        )
    for x, y, k, a in (
        (43, 589, 1.29, 0),
        (246, 524, 0.89, -7),
        (101, 735, 1.39, 23),
        (345, 752, 1.46, 1),
    ):
        desk(x, y, k, a, 1, x != 246)
    desk(411, 649, 1.07, -69, -1, True)
    fixture(518, 648, 1.32, -43, True)
    for j in range(23):
        x, y = rd.gauss(481, 44), rd.uniform(512, 651)
        pebble(
            x, y, rd.uniform(13, 42), rd.randrange(157), rubble, j * 513, rd.uniform(0.56, 1.61), j % 2
        )
    for j in range(28):
        x, y = rd.gauss(551, 236), rd.uniform(455, 733)
        with tr(x, y, rd.uniform(0.38, 1.1), rd.randrange(153), rd.uniform(0.21, 0.65)):
            draw("M-18 -11L12 -13 16 11 -13 14 -19 8Z", birch, raisin, 1.1, 0.81)
            seg(-11, -7, 8, -7, stone, 1.14)
            seg(-13, -2, 5, -2, stone, 1.33)


@lru_cache(2)
def roomstock(aa=1.92):
    rd = random.Random(723)
    ww = round(1920 * aa)
    hh = round(1458 * aa)
    with savebrush():
        p.SCALE = aa
        p.C = Canvas(I.new("RGBA", (ww, hh)), mat(0, 0, aa) @ mat(311, 326))
        edge = holechips()
        fill(grad(-228, 146, 1328, 166, "101522", "3a3642", "7a6964", "c1b19d", "786763", "383545"))
        draw(
            "M-511 67L1851 67 1851 -441 -511 -441Z",
            grad(-86, -73, 1548, 81, coal, stone, ochre, "b2a99c", stone, raisin),
        )
        for j in range(-11, 11):
            seg(626 + j * 117, 64, 626 + j * 391, -439, raisin, 1.46)
        for y in (-313, -217, -127, -51, -1, 44):
            seg(-519, y, 1769, y, raisin, 1.05)
        draw("M-422 56L1683 56 1683 99 -422 99Z", grad(0, 56, 1, 99, stone, raisin, coal), coal, 2.33)
        seg(-414, 56, 1662, 56, birch, 3.04)
        fixture(174, -19, 1.2, 1, True)
        fixture(884, -16, 0.93, -26, True)
        for j in range(13):
            x = rd.uniform(-31, 1365)
            sl(join((x, -61), (x + 11, -14, x + rd.randrange(-41, 52), 31)), coal, 1.17)
        # Soundproof panels, light switches, service pipes, recessed door
        for j in range(21):
            x = 161 + j * 77
            seg(x, 98, x, 456, raisin, 1.44)
            seg(x + 2, 98, x + 2, 421, birch, 0.9, 0.33)
            for g in range(17):
                y = 115 + g * 21
                oval(x + 6, y, 0.99, 1.21, coal, o=0.57)
        draw(
            "M-321 61L213 61 213 451 -321 451Z",
            grad(16, 55, 21, 451, coal, "30343d", "1c1d26", coal),
            coal,
            3.16,
        )
        for j in range(4):
            x = -188 + 77 * j
            draw(
                [(x, 123), (x + 71, 123), (x + 71, 397), (x, 397)],
                grad(x, 219, x + 71, 231, coal, raisin, "3e3a41", coal),
                coal,
                3.17,
            )
            for g in range(15):
                y = 134 + 16 * g
                seg(x + 9, y, x + 67, y, coal, 2.49)
                seg(x + 14, y + 3, x + 66, y + 3, stone, 1.27)
        for x in [214, 336, 961, 1337]:
            draw(
                [(x, 64), (x + 64, 64), (x + 64, 445), (x + 34, 461), (x, 461)],
                grad(x, 91, x + 64, 91, raisin, stone, "595459", "a29786", stone, raisin),
                coal,
                3.1,
            )
            seg(x + 37, 69, x + 37, 449, coal, 1.71)
            seg(x + 39, 63, x + 39, 446, birch, 2.13)
            teeth((x + 6, 81), (x + 36, 81), 223, 89, 10, 1.06, coal, 0.41)
        for y in (379, 389, 399, 411):
            seg(302, y, 1366, y, raisin, 5.7)
            seg(307, y - 3, 1366, y - 3, birch, 0.96)
        for j in range(197):
            x, y = rd.randrange(23, 1167), rd.randrange(72, 421)
            slash(
                (x, y),
                (x + rd.uniform(-12, 27), y + rd.uniform(-4, 32)),
                2.11,
                rd.uniform(0.8, 2.4),
                coal,
                0.6,
            )
        roomfloor(rd)
        # The sky remains visible in the cut-out, even when the room goes dark.
        mask = I.new("L", (ww, hh), 255)
        Dr.Draw(mask).polygon([((x + 311) * aa, (y + 326) * aa) for x, y in edge], fill=0)
        p.C.im.putalpha(mask)
        blasted_shell(edge)
        return p.C.im


def guardian_back(x, y, scale0, a, tilt):
    # Backlit view of the shoulder, camera at desk height
    with tr(x, y, scale0, a):
        draw(
            "M51 -244L121 -228 175 -181 238 -151 382 -207 517 -148 639 321 189 371 169 303 139 207 101 149 36 123 -18 127 -91 122 -129 101 -152 78 -176 51 -162 -34 -131 -86 -69 -112 4 -123 49 -159Z",
            grad(-131, -91, 161, 233, D220, D180, D140, D110, D64, D36),
            K,
            3.53,
        )
        draw(
            "M-129 -74L-57 -107 -14 -102 7 -111 -36 -84 -56 -87 -109 -38 M-11 71L44 19 37 43 113 -3 68 51 53 95 30 89 -2 107Z M105 114L61 79 138 84 113 71 204 78 231 48 237 67 212 99 247 90 221 129 163 161 119 145Z",
            D90,
        )
        draw(
            "M37 127L61 89 83 126 119 155 158 187 236 169 267 144 309 138 256 171 273 166 201 221 183 212 199 206 153 217 137 190Z",
            D36,
        )
        draw(
            "M32 -58L117 -87 104 -74 125 -79 66 -30 81 -34 19 10 23 -1 0 11Z M192 -106L319 -109 372 -129 318 -74 247 -69 256 -58 170 -23 199 -53Z",
            D180,
        )
        sl(
            "M-58 -35L-33 -49 27 -53 108 -117 89 -102 179 -123 M7 -17L53 -44 127 -72 M18 34L52 22 72 -13 M67 49L112 20 149 7 M162 -166L182 -122 230 -111 272 -92 M193 -117L229 -88 257 -37 279 19 276 41 M134 129L176 116 197 86 M219 51L270 34 296 12 M160 145L118 151 M83 -32L109 -39",
            D36,
            3.1,
        )
        draw("M-59 -57L-43 -91 -6 -109 4 -102 9 -84 -19 -53 -36 -39 -52 -39Z", D64, K, 3.1)
        draw("M-49 -67L-36 -89 -13 -101 2 -94 -26 -67 -43 -57Z", D140, K, 1.77)
        teeth((-57, -54), (-36, -38), 19, -37, 11, 1.64, K)
        for j in range(5):
            slash((139 + 6 * j, 23 - j * 9), (211 + 8 * j, -13 - j * 7), -3, 1.41 + j * 0.43, D36)
            slash((241 + 5 * j, 111 - j * 4), (309 + 6 * j, 89 - j * 13), -16, 2.31, D36)
            teeth((74 + 13 * j, -101 + j * 7), (93 + 17 * j, -126 + j * 11), 42, -31, 11, 1.14, D36)
            teeth((156 + 3 * j, 163 + j * 4), (226 + 6 * j, 143 + j * 4), 31, -41, 17, 1.4, D36)
        scratch(97, -101, 64, -18, 31, 1.46, 3.86, 0.41, D36, 0.89, 72)
        scratch(147, 98, 49, -25, 19, 1.87, 4.31, -1.11, D36, 0.78, 62)
        draw(
            "M-65 79L-39 86 -2 171 21 169 78 137 73 196 32 231 -86 292 -129 263 -146 201Z",
            grad(-121, 53, 69, 218, D180, D90, D64, D36),
            K,
            3.1,
        )
        for j in range(8):
            with tr(-89 + 17 * j, 234 - 8 * j, 1, 11 - 6 * j):
                sl("M-14 -41L-3 -37 3 -28 7 16 18 41", D36, 2.7)
                teeth((-7, 9), (14, 16), 49, -107, 8, 1.18, DARK)
        with tr(-118, 29, 1, tilt):
            draw(
                "M-23 -97L11 -106 63 -77 81 -30 80 11 65 31 58 69 27 101 19 113 12 162 -21 229 -34 258 -61 268 -86 259 -119 228 -123 202 -112 115 -101 87 -109 47 -98 7 -64 -41 -61 -77Z",
                grad(-132, 71, 78, 137, PAPER, D220, D180, D140, D90, D64),
                K,
                3.56,
            )
            draw(
                "M-78 109L-69 36 -88 87 -86 34 -69 4 -33 -23 -3 -44 -14 -17 16 -33 7 0 -39 61 -39 44 -58 95Z",
                D180,
            )
            draw(
                "M-11 -25L35 -3 29 14 49 0 33 44 23 45 15 79 -27 114 7 34 -3 39 18 -1 M-29 167L-8 131 -14 186 18 119 13 173 -11 222 -31 257 -57 263 -86 247 -68 247 -32 215Z",
                D90,
            )
            draw("M-122 211L-111 144 -110 157 -92 121 -107 195 -93 178 -92 209 -105 226 -99 235Z", D220)
            sl(
                "M-96 21L-65 -11 -22 -35 -9 -55 M-41 -22L-5 -6 28 -1 42 7 M-2 7L17 18 -8 66 M49 13L44 38 14 64 1 83 M-103 79L-96 47 -71 14 M-81 76L-71 48 M-48 207Q-15 177 -1 104 M-49 212L-61 219 -79 220 M-51 147L-29 111 M-29 195L-17 168 M-72 232L-48 242 -35 221",
                D36,
                3.14,
            )
            teeth((-26, 216), (-41, 172), 41, -39, 18, 1.43, D36)
            teeth((34, 12), (68, 1), 33, -58, 18, 1.3, D36)
            teeth((11, 67), (63, 33), 83, 116, 26, 1.37, K)
            scratch(-41, 202, 33, -51, 21, 2.0, 3.13, -0.37, D36, 0.73, 71)
            sl(
                "M-116 194L-118 215 -105 232 M-105 63L-93 6 -72 -16 M-58 -59L-51 -81 -25 -94",
                PAPER,
                5.83,
            )
        # Cropped trousers and raised knee silhouette, lower right.
        draw(
            "M-319 831L-336 639 -338 517 -317 436 -270 398 -222 373 -189 333 -109 313 -21 251 36 251 67 234 102 242 167 215 231 189 298 166 332 167 413 124 527 161 771 722Z",
            grad(-196, 258, 137, 677, D64, D36, DARK, K, DARK),
            K,
            3.91,
        )
        draw(
            "M-337 573L-306 459 -251 396 -181 347 -168 358 -186 386 -159 373 -196 432 -202 412 -261 464 -239 423 -294 499 -258 464Z M29 316L104 275 93 279 149 248 242 214 136 279 180 262 26 331 -11 372Z",
            D90,
            o=0.69,
        )
        for j in range(11):
            x0 = -301 + 27 * j
            with tr(x0, 473 - j * 14, 1, -14 + 4 * j):
                slash((0, 0), (-11, 191), 17, 3.93, K)
                teeth((-4, 16), (11, -13), 54, -24, 14, 1.48, DARK)
        draw(
            "M-92 299L-73 267 -53 254 -43 229 -14 237 13 221 31 194 75 182 147 216 164 244 133 276 77 277 53 310 16 327 3 383 -71 331Z",
            grad(-42, 223, 106, 295, D36, D140, D90, D36, DARK),
            K,
            4.36,
        )
        teeth((-37, 309), (23, 323), 69, -71, 31, 1.76, DARK)
        scratch(11, 261, 41, -36, 31, 1.64, 2.31, 1.14, K, 0.81, 661)
        sl(
            "M-88 287L-56 242 -11 239 M-293 391L-249 386 -230 367 -179 342 M-317 461L-299 431 -249 402",
            D140,
            2.79,
        )


# 镜头 151 · 穿过办公层。60 fps 第 5418 至 5475 帧。
def atrium(s):
    t = s.F
    j = pulse(2710, 0.91)
    v = sm(2714.69, 2717.54)
    u = sm(2709, 2716)
    w = sm(2717, 2738)
    L = cl(0.941 * pulse(2709, 0.48) + 0.062 + v * 0.947)
    surge = sm(2736.23, 2737.49)
    s.lens(
        -27 + 33 * u + 14 * w + 51 * surge,
        17 - 4 * u + 61 * surge,
        1.0 + 0.036 * u + 0.094 * w + 0.436 * surge,
        -18 + 3 * u - 2.9 * w,
        0.18,
        4.63,
    )
    s.blur(-53 * j, 23 * j, -0.114 * j, -1.1 * j, 647, 253)
    s.tone = 0.154
    s.bloom = 0.16 + 0.18 * L
    s.edge = 0.83
    s.vign = 0.541 - 0.091 * surge
    s.grain = 0.6
    s.foreblur = 1.02 + 2.7 * j
    s.midblur = 0.23
    with plane(s, 0):
        fill(grad(327, -51, 471, 441, "090f1a", "232336", "494861", "ada39d", "ffdbc3"))
        cloud(524, 153 + 33 * w, 493, 0.57, "524b5c", "f5cbac", 149, 18 * u, 0.59)
        glow(557, 279, 456, "f7cfa8", 0.91 * L)
        glow(632, 361, 263, "fffafa", 0.91 * L)
    with plane(s, 1):
        a = 1.97 if s.w > 960 else 1.24
        mount(roomstock(a), -311, -326, 1 / a)
        fill("02091a", 0.636 - 0.536 * L)
        fill(rad(633, 278, 839, ("403341", 0.0), ("141b2c", 0.06), ("000615", 0.73), ("00030c", 0.84)))
        if L > 0.19:
            with cel(1.0, 5.1):
                for j1 in range(11):
                    with tr(523 + 14 * j1, 217 + 0.31 * j1, 1.0, 113 - 9 * j1):
                        draw("M-11 -28L17 -23 316 173 401 344Z", "ffe2c7", o=L * 0.057)
            glow(611, 259, 464, "fff1d9", 0.41 * L)
            glow(634, 272, 271, "fffdf2", 0.89 * L)
            glow(601, 221, 297, "f9ecd7", 0.57 * L)
            glow(627, 561, 372, "f3c692", 0.47 * L, 169)
            glow(646, 13, 419, "fbd4ae", 0.29 * L, 141)
        glow(601, 204, 212, "fffcf3", L * 0.85)
        glow(597, 188, 154, "fffdf6", L * 0.87)
        glow(614, 289, 333, "fffcf4", L * 0.47, 214)
        glow(456, 543, 362, "ffe2b1", L * 0.29, 447)
        glow(551, 106, 572, "ffefcb", L * 0.11, 167)
        for j1 in range(11):
            h0 = 0.81 * (1.0 - v) + 0.11
            cloud(
                494 + 53 * j1,
                373 + 144 * sin(j1 * 44.0) - 93 * v,
                131 + 44 * u,
                h0,
                "090c15",
                "b2a89d",
                91 + j1,
                31 * u,
                0.89,
            )
        hail(s, (631, 274), 46, 0.12 + 0.32 * u + 0.61 * w, 0.84, 84, rubble, 221, 0.64, (57, 211), 16)
    q = gojo_pose(
        (612 + 14 * w, 198 + 4 * v - 7 * w, 0.193, -0.27, 632 + 12 * w, 237 - 9 * w, -14),
        (599 + 11 * w, 181 - 4 * w, 17, 0.31, 1.13),
        (578 + 11 * w, 207 - 21 * w, 587 + 11 * w, 181 - 22 * w, 1.04, 3.0, "open", 0),
        (649 + 11 * w, 214, 664 + 19 * w, 202 - 14 * w, 0.94, 47, "fist", 2),
        (621 + 7 * w, 276, 611 + 9 * w, 307, -47, 1.0, -1, 1.37),
        (676 + 11 * w, 237, 664 + 14 * w, 278, 41, 0.94, 1, 1.41, 1),
        twist=11,
        seat=0.23,
        rag=0.96,
        tail=False,
        wind=-117 + 63 * w,
    )
    with plane(s, 2):
        if t > 2709.4:
            keyact(
                s,
                q,
                key=ivory,
                op=0.61,
                eyes=False,
                shade=0.71 - 0.19 * L,
                edge=3.19,
                side=-1,
                rim="fff7d9",
            )
            for i in range(5):
                blade((417, 321 - i * 16), (803, 71 + i * 36), 1.31, "fdf4e9", 0.13 * L)
        for j1 in range(8):
            pf = sm(2709, 2715, t)
            cloud(
                67 + j1 * 173 + 49 * pf,
                574 + 87 * sin(j1 * 53.0) - 91 * u + 96 * w,
                372,
                0.73 * (1.0 - v * 0.77),
                "070d18",
                "77676b",
                31 + j1,
                26 * u,
                0.93,
            )
        dust(s, 237, 61, 0.93, 0.71, 0.73, "f1e4df", 1.91, 136)
        # The diagonal entry ray is added after the figure so that its legs
        # are partly lost in the glare.
        glow(615, 221, 171, "fff9e4", (0.47 + 0.26 * surge) * L, 176)
        glow(621, 293, 147, "fff9e4", 0.51 * L, 121)
        glow(526, 319, 285, "fff0cc", 0.61 * L)
        glow(573, 353, 183, "fdf7f2", 0.97 * L, 114)
        focuspt(s, 479, 264, 279, "ffe3bc", 0.71 * L, 0.93, 414)
        iceflare(s, 448, 271, 392, 0.87 * L, "ffebc9", 681, 1, 0.51)
    x, y, z = track(
        2709,
        (703, 259, 1.11),
        2710,
        (1047, 234, 1.21),
        2713,
        (1002, 217, 1.105),
        2718,
        (1027, 246, 1.134),
        2738,
        (1042, 275, 1.16),
    )
    with plane(s, 3, scale=1.16):
        with cel(0.99, 3.41 * j):
            style = gradekey(gravel, ivory, L * 0.93)
            with dyes(style, "fff8d1", -1, 5.87, 0.59 - 0.36 * L, shine=0.51 + 0.48 * L):
                guardian_back(x, y, z, 13 + 4 * w, 19.0 - 6 * u)
            axle(s, x - 33 * z, y - 283 * z, 237 * z, -4, 0.34, 3 + 11 * w, 1, shine=L * 0.6)
        dust(s, 182, 816, 0.84, 0.79, 0.69, "fff2d8", 2.67, 162)
        for j1 in range(7):
            cloud(
                137 + 183 * j1,
                811 + 46 * sin(j1 * 13.0) - 221 * (1.0 - u),
                291,
                0.74,
                "010812",
                "403b48",
                197 + j1,
                86 + 17 * u,
                0.641,
            )
        if t < 2718:
            cloud(
                1411 - 263 * (1.0 - v),
                619,
                711,
                0.64 * (1.0 - v),
                "02020a",
                "433934",
                155,
                t * 0.37,
                0.73,
            )
        if t < 2710:
            glow(510, 363, 553, "fff1ce", 0.71 * L)
            iceflare(s, 539, 316, 861, 0.97 * L, "fff1da", 311, 1, 0.71)
            glare = sm(2710, 2709)
            s.soft = 2.73 * glare
        glow(x - 221 * z, y - 69, 247, "ffe7bf", 0.23 * L)
    if 2724 <= t <= 2736:
        s.bloom -= 0.06 * w
    if surge:
        s.white = 0.087 * surge
