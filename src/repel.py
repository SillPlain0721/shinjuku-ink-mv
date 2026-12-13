"""第 4 幕 ｜ 肩臂锁定、近距离的赫、赫·白闪等分镜。"""

import random
from blocking import gojo_pose, sukuna_pose, armcel, bindhand, blastgust, keyact, shiftarm
from celluloid import dust, gradekey
from choreo import pose, put
from court import redrush
from district import hail, pebble
from energy import boltpaths
from hell import cardinal, courtyards, nibburst
from kinetics import prismatic
from lens import cel, plane
from math import cos, sin
from paint import blade, cl, draw, fill, glow, grad, ip, line, off, oval, polar, pulse, seg, sm, tr
from pencil import slash
from performers import focuspt
from studio import track
from violet import ash
from weather import cloud, texturize


# 镜头 092 · 肩臂锁定。60 fps 第 3786 至 3809 帧。
def clinch(s):
    t = s.F
    u = sm(1893.4, 1896.6)
    v = sm(1897, 1904.1)
    w = sm(1903.14, 1905)
    m = pulse(1894.62, 1.56)
    s.lens(
        134 - 157 * u - 83 * v - 74 * w,
        36 * m - 11 * v + 38 * u,
        1.0 + 0.003 * u + 0.023 * v + 0.22 * w,
        -5.3 + 5 * u + 8 * w,
        0.74,
    )
    s.blur(-51 * m - 65 * w, 123 * m - 45 * w, 0.073 * m, 2.57 * m - 2.4 * w)
    redrush(s, 1.3)
    with plane(s, 1):
        glow(416, 608, 479, "f30f39", 0.53 * u, 268)
    b = pose(
        1893,
        sukuna_pose(
            (567, 287, 1.77, 0.92, 457, 669, 21),
            (657, 153, 21, 0.94, 0.99),
            (439, 573, 597, 711, 1.1, 141, "fist", 2),
            (841, 397, 971, 582, 1.07, 126, "open", 0),
            wind=-97,
            twist=13,
            rag=0.26,
        ),
        1895.8,
        sukuna_pose(
            (502, 268, 1.83, 0.94, 486, 658, 4),
            (559, 169, 17, 0.89, 0.98),
            (277, 517, 469, 589, 1.0, 111, "open", 2, 1, 0.37),
            (753, 531, 892, 687, 0.96, 152, "guard", 0),
            wind=-56,
            twist=16,
            rag=0.27,
        ),
        1899,
        sukuna_pose(
            (511, 264, 1.8, 0.87, 472, 658, 11),
            (566, 176, 24, 0.85, 0.98),
            (258, 506, 449, 576, 0.99, 117, "guard", 2, 1, 0.46),
            (759, 501, 902, 606, 0.97, 158, "grip", 0),
            wind=-34,
            twist=19,
            rag=0.27,
        ),
        1903.41,
        sukuna_pose(
            (493, 274, 1.82, 0.86, 451, 632, 16),
            (565, 176, 24, 0.79, 0.98),
            (241, 507, 429, 550, 1.0, 109, "guard", 2, 1, 0.59),
            (758, 504, 883, 623, 1.0, 151, "grip", 0),
            wind=-19,
            twist=26,
            rag=0.27,
        ),
        1905,
        sukuna_pose(
            (424, 311, 1.91, 0.74, 372, 730, 21),
            (503, 166, 11, 0.89, 1.01),
            (208, 472, 347, 606, 1.06, 142, "fist", 2),
            (638, 425, 783, 607, 1.04, 141, "guard", 0),
            wind=-64,
            twist=23,
            rag=0.27,
        ),
        f=t,
        flow=0.87,
    )
    q = pose(
        1893,
        gojo_pose(
            (1123, 577, 1.87, 0.61, 1517, 703, -41),
            (993, 674, -92, 2, 1.01),
            (822, 371, 617, 431, 1.14, -100, "grip", 0),
            (883, 709, 693, 771, 1.17, -111, "fist", 2),
            (1087, 486, 653, 495, 41, 1.0, -1, 1.03, 1),
            (1221, 826, 1111, 1132, -16, 0.91, 1),
            back=True,
            wind=91,
            twist=-59,
            seat=0.51,
            tail=False,
            rag=0.61,
        ),
        1894.87,
        gojo_pose(
            (885, 269, 1.92, 0.77, 1117, 672, -26),
            (729, 131, -54, 2, 1.01),
            (563, 336, 425, 258, 1.08, -32, "grip", 0),
            (641, 435, 489, 242, 1.13, -22, "guard", 2),
            (694, 591, 322, 776, -26, 0.95, -1, 1.06, 1),
            (782, 736, 543, 973, -12, 1.0, 1),
            back=True,
            wind=74,
            twist=-14,
            seat=0.66,
            tail=False,
            rag=0.61,
        ),
        1896.91,
        gojo_pose(
            (851, 286, 1.95, 0.81, 938, 634, -19),
            (895, 127, -20, -0.8, 0.992),
            (556, 245, 517, 41, 0.89, -6, "fist", 0),
            (451, 354, 456, 141, 0.95, -5, "grip", 2),
            (497, 563, 261, 892, 31, 0.99, -1, 1.12, 1),
            (746, 821, 472, 894, -21, 0.99, 1),
            back=True,
            wind=76,
            twist=-6,
            seat=0.61,
            tail=False,
            rag=0.61,
        ),
        1903.41,
        gojo_pose(
            (844, 286, 1.97, 0.79, 912, 652, -14),
            (872, 143, -22, -0.79, 0.996),
            (532, 241, 493, 53, 0.94, -11, "grip", 0),
            (438, 354, 441, 133, 0.95, 6, "grip", 2),
            (492, 556, 208, 877, 41, 0.99, -1, 1.14, 1),
            (754, 838, 432, 995, -10, 1.0, 1),
            back=True,
            wind=49,
            twist=-7,
            seat=0.6,
            tail=False,
            rag=0.61,
        ),
        1905,
        gojo_pose(
            (979, 189, 2.07, 0.87, 937, 622, -21),
            (861, 93, -18, -0.83, 1.06),
            (606, 227, 514, 71, 1.0, -34, "grip", 0),
            (633, 229, 421, 168, 1.08, -76, "fist", 2),
            (491, 523, 161, 791, 39, 1.02, -1, 1.16, 1),
            (694, 1023, 576, 1366, -17, 0.99, 1),
            back=True,
            wind=86,
            twist=17,
            seat=0.69,
            tail=False,
            rag=0.61,
        ),
        f=t,
        lead=0.067,
        drag=0.32,
    )
    with plane(s, 2):
        keyact(
            s,
            b,
            key=gradekey("cypress", "scarlet", 0.16),
            op=0.76 - 0.09 * u,
            gaze=0.57,
            smile=0.11,
            power=0.28,
            pitch=0.27,
            shade=0.16,
            blue=0.04,
            rim="fff2e9",
            edge=2.9,
            side=1,
        )
        keyact(
            s,
            q,
            key=gradekey("cypress", "under", 0.19),
            edge=2.66,
            rim="ffd2c8",
            op=0.69,
            gaze=-0.66,
            shade=0.12,
            power=0.31,
            side=1,
            eyes=t > 1895.6,
        )
        if t > 1895.76:
            keyact(
                s,
                b,
                headonly=True,
                key=gradekey("cypress", "scarlet", 0.16),
                op=0.72,
                gaze=0.67,
                smile=0.11,
                power=0.26,
                pitch=0.19,
                shade=0.16,
                blue=0.04,
                rim="ffe3d6",
                side=1,
                edge=2.67,
            )
            armcel(b, 0, 0, gradekey("cypress", "scarlet", 0.16), "ffeddf", 1, 2.9, 0.12)
            armcel(q, 1, 0, gradekey("cypress", "under", 0.19), "ffeddf", 1, 2.5, 0.17)
        fill(grad(543, 758, 543, 381, ("11040e", 0.91), ("110511", 0.36), ("190619", 0)))
    with plane(s, 3):
        if t > 1894.5:
            cloud(
                481 + 183 * v,
                682,
                321,
                0.39 * sm(1894.5, 1896.6) * sm(1904, 1897),
                "341220",
                "d59d80",
                47,
                11 * v,
            )
        ash(s, 31, 831, 2.21, 1, "120509", 0.71)


def duel(t):
    b = pose(
        1905,
        sukuna_pose(
            (153, 248, 4.57, -0.83, 123, 1281, -24),
            (179, -184, 17, 0.91, 0.91),
            (-373, 891, -237, 1411, 1.0, 158, "open", 0),
            (772, 952, 1136, 431, 1.0, 12, "grip", 2, -1, 0.31),
            back=True,
            wind=-66,
            twist=19,
            rag=0.26,
        ),
        1907.5,
        sukuna_pose(
            (119, 288, 2.99, -0.63, 22, 951, -18),
            (212, 46, 19, 0.99, 0.97),
            (-224, 734, -86, 1036, 1.0, 119, "open", 0),
            (583, 759, 973, 668, 1.0, 46, "grip", 2, -1, 0.4),
            back=True,
            wind=-62,
            twist=29,
            rag=0.26,
        ),
        1910,
        sukuna_pose(
            (121, 271, 2.82, -0.59, -43, 922, -11),
            (184, 24, 14, 0.94, 0.972),
            (-262, 578, -163, 949, 1.0, 131, "open", 0),
            (548, 703, 834, 671, 1.0, 34, "grip", 2, -1, 0.16),
            back=True,
            wind=-68,
            twist=34,
            rag=0.27,
        ),
        1917,
        sukuna_pose(
            (122, 249, 2.83, -0.61, -69, 907, -7),
            (204, 19, 16, 0.93, 0.99),
            (-276, 571, -181, 938, 1.0, 138, "open", 0),
            (533, 701, 834, 679, 1.03, 26, "grip", 2, -1, 0.16),
            back=True,
            wind=-47,
            twist=29,
            rag=0.27,
        ),
        1921,
        sukuna_pose(
            (56, 291, 2.94, -0.52, -69, 911, -11),
            (132, 44, 22, 0.91, 1.0),
            (-256, 668, -166, 947, 1.0, 133, "open", 0),
            (536, 791, 868, 703, 1.03, 35, "open", 2, -1, 0.31),
            back=True,
            wind=-89,
            twist=33,
            rag=0.27,
        ),
        f=t,
    )
    q = pose(
        1905,
        gojo_pose(
            (586, -269, 3.1, -0.73, 509, 386, 19),
            (467, -471, 17, -0.66, 1.0),
            (462, -586, 811, -478, 1.13, 88, "fist", 2),
            (914, -414, 1006, -808, 0.97, 23, "open", 0),
            (233, 615, 24, 1157, 26, 1.0, -1, 1.0, 0),
            (1044, 979, 777, 1298, 27, 1.0, 1),
            wind=73,
            twist=31,
            rag=0.63,
        ),
        1907,
        gojo_pose(
            (757, 22, 2.09, -0.73, 537, 464, 37),
            (711, -138, 14, -0.51, 1.0),
            (1099, 32, 836, -189, 1.17, -63, "fist", 2),
            (1068, 148, 1228, -24, 0.98, 23, "guard", 0),
            (66, 336, -391, 654, 1, 1.0, -1),
            (881, 778, 1016, 1316, 19, 0.99, 1),
            wind=89,
            twist=16,
            rag=0.63,
        ),
        1908.6,
        gojo_pose(
            (867, 263, 1.79, -0.67, 597, 563, 27),
            (948, 123, -4, -0.51, 1.01),
            (917, 36, 701, 148, 1.2, -138, "snap", 2, -1, 0.58),
            (1047, 471, 1251, 464, 1.0, 53, "guard", 0),
            (257, 385, -103, 631, -24, 0.99, -1),
            (958, 803, 1133, 1223, 11, 1.02, 1),
            wind=117,
            twist=19,
            rag=0.63,
        ),
        1910.4,
        gojo_pose(
            (974, 345, 1.62, -0.45, 691, 578, 32),
            (1099, 214, -21, -0.6, 1.05),
            (748, 228, 617, 247, 0.93, -94, "snap", 2, -1, 0.67),
            (1175, 537, 1375, 522, 0.99, 69, "guard", 2),
            (391, 507, 57, 759, -14, 1.03, -1, 1.12),
            (925, 866, 889, 1261, 11, 1.0, 1),
            wind=76,
            twist=31,
            rag=0.63,
        ),
        1916.9,
        gojo_pose(
            (959, 356, 1.62, -0.46, 671, 569, 31),
            (1087, 218, -19, -0.54, 1.06),
            (759, 257, 632, 247, 0.96, -95, "snap", 2, -1, 0.61),
            (1151, 549, 1386, 519, 1.06, 63, "guard", 2),
            (386, 514, 51, 764, -14, 1.05, -1, 1.13),
            (909, 891, 874, 1297, 12, 1.0, 1),
            wind=82,
            twist=33,
            rag=0.63,
        ),
        1921,
        gojo_pose(
            (1038, 352, 1.68, -0.51, 731, 604, 29),
            (1173, 222, -14, -0.49, 1.07),
            (792, 242, 665, 205, 1.02, -82, "snap", 2, -1, 0.68),
            (1263, 481, 1467, 442, 1.03, 66, "open", 2),
            (401, 523, 116, 748, -13, 1.07, -1, 1.16),
            (956, 918, 878, 1322, 8, 0.99, 1),
            wind=113,
            twist=38,
            rag=0.63,
        ),
        f=t,
        lead=0.05,
    )
    # Push the shoulder towards camera as the turn opens the other side for a thrust.
    hd = b.head
    b = put(b, head=(hd[0] - 9, hd[1] - 17, hd[2], hd[3]), face=2, view=2)
    b = shiftarm(
        b,
        1,
        w=track(
            1905,
            (1172, 449),
            1907.5,
            (1016, 523),
            1910,
            (896, 613),
            1916.4,
            (820, 626),
            1919.4,
            (781, 669),
            1921,
            (804, 727),
            f=t,
        ),
    )
    return q, b


def scarstar(s, pt, z, charges=1, weight=1, seed=746, rot0=0):
    # A calligraphic halo contracts to the bead at the index fingertip.
    if z < 0.04 or weight < 0.003:
        return
    x, y = pt
    rd = random.Random(seed)
    with tr(x, y, z, rot0):
        halo0 = "fe210c"
        glow(0, 0, 184, halo0, 0.63 * weight, 137)
        if charges > 0.001:
            for j in range(16):
                a = j * 22.5 + rd.uniform(-10, 10)
                r = rd.uniform(36, 164) * (1.15 + charges * 1.9)
                l = rd.uniform(0.47, 0.91)
                blade(
                    polar(r * l, a),
                    polar(r, a + 0.84),
                    rd.uniform(1, 6),
                    halo0,
                    0.91 * weight * charges,
                )
            for j in range(4):
                a = j * 90 - 12 + 18 * charges
                draw(
                    [
                        polar(26, a - 71),
                        polar(168 * charges + 11, a - 6),
                        polar(1235 * charges, a + 1),
                        polar(167 * charges, a + 4),
                        polar(27, a + 56),
                    ],
                    grad(0, 0, *polar(715, a), "ff432a", "d10908"),
                    o=weight * charges,
                )
            oval(0, 0, 77 * charges + 19, 77 * charges + 19, halo0, o=weight * charges)
        for j in range(6):
            a0 = rd.uniform(1, 360)
            arcpoints = [
                polar(
                    (36 + 14 * j + 59 * charges * charges + 0.65 * sin(i * 0.82 + j))
                    * rd.uniform(0.95, 1.02),
                    a0 + 6 * i,
                )
                for i in range(29)
            ]
            line(arcpoints, "0b0306" if j % 2 == 1 else "ff2830", rd.uniform(1.7, 4.7), weight * 0.92)
        for j in range(17):
            phi = rd.uniform(1, 360)
            r0 = rd.uniform(49, 203)
            blade(
                polar(21, phi),
                polar(r0, phi + rd.uniform(-7, 7)),
                rd.uniform(1, 4.66),
                "240407" if j % 3 == 1 else "ff3d1f",
                weight * 0.82,
            )
        oval(0, 0, 22, 22, "160100", halo0, 3.61, weight)
        oval(0, 0, 14, 14, "fb4834", "570000", 1.72, weight)
        oval(0, 0, 5.6, 5.6, "ffefe8", o=weight)
        focuspt(s, 0, 0, 98, halo0, 0.66 * weight, 0.76, 154)


# 镜头 093 · 近距离的赫。60 fps 第 3810 至 3837 帧。
def shortfuse(s):
    t = s.F
    u = sm(1905, 1910)
    v = sm(1909.51, 1916.6)
    w = sm(1917, 1919)
    kick = pulse(1906.4, 0.99)
    s.lens(
        -84 * (1 - u), 18 * (1 - u), 1.0 + 0.08 * (1 - u) + 0.037 * v, -2.1 + 1.81 * u + 0.17 * v, 0.33
    )
    s.blur(23 * kick, -21 * kick, 0.067 * kick, -1 * kick)
    s.vign = 0.27
    s.tone = 0.21
    s.grain = 0.49
    s.bloom = 0.36
    s.edge = 0.63
    cardinal(s, 1, 2, 477, 662, 1046, "e92212")
    with plane(s, 1):
        glow(462, 412, 852, "ff5837", 0.57, 568)
        dust(s, 357, 787, 1.1, -1.03, 0.87, "ff8a59", 1.13, -104, sparks=True)
        dust(s, 117, 622, 1.18, 1.82, 0.49, "ffb699", 1.65, 121)
    q, b = duel(t)
    with plane(s, 2):
        keyact(
            s,
            q,
            key=gradekey("cypress", "under", 0.31),
            shade=0.064,
            op=0.87,
            gaze=-0.94,
            pitch=-0.09,
            power=0.46 + 0.13 * v,
            smile=0.11,
            side=-1,
            streak=0.18,
            rim="ffd7bd",
        )
        keyact(
            s,
            b,
            key=gradekey("cypress", "scarlet", 0.22),
            shade=0.08,
            blue=0.044,
            edge=3.0,
            rim="fff3db",
            op=0.84,
            gaze=0.93,
            power=0.19,
            smile=0.03,
            side=1,
        )
        if t >= 1908:
            armcel(q, 0, 2, gradekey("tan", "snow", 0.76), "fffcde", -1, 3.2, 0.007)
        if t > 1909.1:
            pt = q.hand(0, -22, -148)
            k = sm(1909.3, 1910)
            scarstar(s, pt, 0.68 + 0.29 * (1 - v), sm(1916.1, 1910.1), k, 791, (t - 1910) * 33)
            if t < 1918:
                armcel(q, 0, 3, gradekey("tan", "snow", 0.88), "fff2d7", -1, 3.07, 0.005)
                glow(*pt, 64, "ff1f0a", 0.61 * k, 37)
                oval(*pt, 6, 6, "fffede", o=0.74 * k)
            if t >= 1917.28:
                blastgust(s, pt, "ff695f", 1.83, w, 81)
            if t >= 1918.91:
                x, y = pt
                draw(
                    [(-446, y - 287), (x - 13, y - 27), (x + 57, y), (x - 17, y + 26), (-421, y + 65)],
                    "ffffff",
                )
                glow(*pt, 294, "fffeff", 0.93)
    with plane(s, 3):
        dust(s, 204, 374, 1.65, 1.51, 0.99, "ff8154", 3.17, -61, sparks=True)
        for j in range(41):
            # Incandescent debris clings to the far plane for an extra half-beat.
            vx = (31 * j + 331 * cos(3 * j) + 41 * (t - 1905)) % 1647 - 117
            vy = (536 + j * 163 - 10.5 * (t - 1905)) % 943 - 141
            hz = 1.31 + 0.9 * sin(t * 0.57 + j * 7)
            glow(vx, vy, hz * 8.4, "fa1a13", 0.74, hz * 9.0)
            seg(vx, vy, vx + 3 * hz, vy - 7 * hz, "ff824a", 2.1 * hz, 0.89)
            oval(vx, vy, hz, hz * 1.46, "fffcea")
        dust(s, 79, 423, 1.0, 0.57, 0.62, "fff2dd", 1.39, -32)
        fill(grad(549, 731, 631, 419, ("67040b", 0.26), ("ae1202", 0)))
    if t >= 1918:
        rev = 1919 <= t < 1920
        big = t >= 1920
        pt = q.hand(0, -22, -148)
        with plane(s, 3):
            if big:
                glow(*pt, 433, "fffffe", 0.89)
        key = ("010004", "030002", "4c0001", "d00000", "ffe1dd", "ffffff")
        prismatic(s, pt, rev, 1.2, 277, False, 180 if rev else 47 if big else 114, key, handdraw=False)
        if rev:
            s.white = 0.88
        else:
            s.blur(14, 0, 0.21 if big else 0.16, 1.33, *pt)


# 镜头 094 · 赫·白闪。60 fps 第 3838 至 3841 帧。
def eclipse(s):
    shortfuse(s)


def concussion(
    s, x, y, r, age, colors=("2b050b", "ea2123", "ffa685", "fef2c1"), seed=55, fade=1, spindrift=1
):
    # Overlapping lobes with different spin and drag produce a boiling upper edge.
    if r < 1 or fade <= 0.006:
        return
    dark, warm, bright, white0 = colors
    b = cl(age)
    rd = random.Random(seed)
    with tr(x, y, r / 180, 0, r / 180):
        for j in range(28):
            a = j * 137.5 + rd.uniform(-9, 9) + age * rd.uniform(-14, 24)
            d = rd.uniform(54, 168)
            xx, yy = polar(d, a)
            zz = rd.uniform(49, 124)
            if j < 16:
                cloud(
                    xx,
                    yy - 48 * b * (1 + sin(j)),
                    zz,
                    fade * 0.84,
                    dark,
                    warm,
                    seed + j,
                    a + 54 * b,
                    rd.uniform(0.8, 1.3),
                    1,
                )
                if spindrift and j % 4 == 0:
                    pts = boltpaths((xx * 0.42, yy * 0.5), (xx * 1.43, yy * 1.23), seed + j, 0.063, 3)
                    line(pts, dark, 2.7, fade * (1 - b) * 0.87)
            else:
                cloud(
                    xx * 0.72,
                    yy * 0.79 - 37 * b,
                    zz * 1.21,
                    fade * 0.89,
                    dark,
                    bright,
                    seed + 5 + j % 4,
                    a - b * 54,
                    1.06,
                )
                glow(xx * 0.57, yy * 0.81, 96, warm, 0.35 * fade * (1 - b))
        glow(-8, -52, 216, warm, 0.43 * fade, 183)
        for j in range(11):
            xx, yy = polar(rd.uniform(27, 139), rd.uniform(0, 360) + 23 * age)
            cloud(
                xx,
                yy - 54 * age,
                rd.uniform(55, 99),
                (0.88 - 0.27 * b) * fade,
                dark,
                bright,
                seed + j % 6,
                -66 * b,
                1.18,
            )
        glow(0, -5, 121, white0, 0.81 * fade * (1 - b) ** 2)
        if spindrift:
            for j in range(64):
                a = rd.uniform(0, 360)
                st = rd.uniform(151, 227)
                blade(
                    polar(st, a),
                    polar(st * rd.uniform(1, 1.9), a),
                    rd.uniform(0.96, 3.13),
                    warm if j % 4 == 2 else dark,
                    0.76 * fade * (1 - b) ** 2,
                )


def brace(t):
    u = sm(1921, 1928, t)
    v = sm(1928, 1934, t)
    q = pose(
        1921,
        gojo_pose(
            (935, 216, 0.804, 0.62, 1071, 358, -43),
            (857, 156, -28, 2, 1.0),
            (728, 203, 614, 161, 1.0, -81, "snap", 0, -1, 0.61),
            (927, 348, 816, 277, 1.12, -38, "open", 2),
            (857, 363, 693, 546, -12, 1.1, -1, 1.13, 1),
            (899, 434, 711, 463, -31, 0.88, -1),
            wind=91,
            twist=-33,
            back=True,
            seat=0.73,
            tail=False,
            rag=0.65,
        ),
        1924,
        gojo_pose(
            (1022, 249, 0.812, 0.55, 1118, 429, -31),
            (964, 177, -21, 2, 1.05),
            (884, 182, 853, 87, 1.16, -34, "snap", 0, -1, 0.66),
            (926, 329, 862, 199, 1.03, -13, "grip", 2),
            (892, 458, 750, 612, 6, 1.14, -1, 1.09, 1),
            (979, 363, 842, 514, -11, 0.93, -1),
            wind=78,
            twist=-24,
            back=True,
            seat=0.64,
            tail=False,
            rag=0.66,
        ),
        1928,
        gojo_pose(
            (1104, 342, 0.826, 0.46, 1174, 528, -11),
            (1078, 258, -17, 2, 1.06),
            (970, 272, 919, 179, 1.12, -23, "snap", 2, -1, 0.57),
            (983, 343, 917, 245, 1.05, -14, "guard", 2, -1, 0.31),
            (946, 543, 819, 678, 12, 1.14, -1, 1.16, 1),
            (1024, 454, 879, 582, -1, 0.95, -1),
            wind=77,
            twist=-18,
            back=True,
            seat=0.69,
            tail=False,
            rag=0.67,
        ),
        1933.9,
        gojo_pose(
            (1087, 334, 0.817, 0.53, 1164, 509, -17),
            (1063, 246, -19, 2, 1.06),
            (970, 262, 928, 174, 1.08, -23, "snap", 2, -1, 0.53),
            (971, 338, 918, 236, 1.09, -12, "guard", 2, -1, 0.27),
            (954, 527, 838, 646, 11, 1.13, -1, 1.16, 1),
            (1014, 433, 873, 562, -1, 0.95, -1),
            wind=46,
            twist=-21,
            back=True,
            seat=0.72,
            tail=False,
            rag=0.67,
        ),
        f=t,
        flow=0.84,
        drag=0.37,
    )
    if t > 1924.41:
        q = bindhand(q, 1, q.wrist(0), -13, 64, elbow=q.limb(1))
    return q


# 镜头 095 · 轰出领域。60 fps 第 3842 至 3867 帧。
def expelled(s):
    t = s.F
    u = sm(1921, 1928.6)
    v = sm(1926, 1934)
    z = sm(1921, 1934)
    x, y, k, ang = track(
        1921,
        (134, 94, 3.17, 11),
        1922,
        (66, 67, 1.91, 8),
        1923,
        (-36, 16, 1.21, 4),
        1925,
        (1, 12, 0.963, 2.1),
        1928,
        (-28, -21, 1.0, 0.43),
        1934,
        (-21, -33, 1.021, -0.66),
    )
    s.lens(x, y, k, ang, 0.66, 2.11)
    s.vign = 0.27
    s.grain = 0.44
    s.edge = 0.83
    s.tone = 0.18
    s.bloom = 0.37
    s.blur(121 * (1 - u), 9 * (1 - u), -0.16 * (1 - u), -4 * (1 - u), 466, 243)
    with plane(s, 0):
        fill("05020a")
        courtyards(s, 643, 596, 1.14, -4.36, 0, 0.81, 917, 0.46)
        fill(
            grad(
                627,
                14,
                618,
                592,
                "06090e",
                "09090f",
                ("740411", 0.43),
                ("b20a1a", 0.31),
                stops=(0, 0.27, 0.57, 1),
            )
        )
        glow(686, 438, 735, "fb1521", 0.48, 288)
        texturize(s, 0.09, 381)
    with plane(s, 1):
        with cel(0.81, 9):
            oval(1069, 634, 201, 45, "140008")
            oval(931, 652, 164, 27, "260409")
            oval(305, 391, 225, 39, "2a0305")
        for j in range(19):
            rd = random.Random(371 + j)
            tx = rd.uniform(-23, 459)
            pebble(
                tx,
                402 - 61 * tx / 450 + rd.uniform(-17, 12),
                rd.uniform(14, 68),
                rd.uniform(0, 360),
                "asphalt",
                617 + j,
                rd.uniform(0.76, 1.64),
                0,
            )
        concussion(
            s,
            297,
            273,
            156 + 78 * u + 36 * v,
            0.15 + 0.71 * z,
            ("360510", "e32237", "ff7569", "fff0de"),
            seed=56,
        )
        fl = pulse(1924.8, 3.72)
        xp = sm(1921, 1934)
        with tr(301, 242, 0.78 + 0.45 * xp):
            nibburst(s, 2, 7, 1.0, 0.72, 198, "200309", 337, 204, "ffccbb")
            nibburst(s, 2, 7, 1.16, 0.75 * fl, 948, "ff9b88", 108, 252, "fffced")
            for j in range(111):
                rd = random.Random(575 + j)
                hi = rd.uniform(-178, 179)
                if -8 < hi < 31:
                    continue
                rr = rd.uniform(112, 252) * (1 + 0.26 * xp)
                slash(
                    polar(rr, hi),
                    polar(rr * rd.uniform(0.14, 0.67), hi - 5),
                    rd.uniform(-7, 7),
                    rd.uniform(1.3, 6.3),
                    "2a0410",
                    0.49 * fl,
                )
            glow(-29, 12, 148, "ffd2ac", 0.66 * fl, 77)
        hail(
            s,
            (312, 242),
            136,
            0.07 + 0.29 * s.u,
            0.82,
            375,
            "glass",
            288,
            1.01,
            (-188, 42),
            17,
            0.62 * (1 - u),
        )
        if z < 1:
            glow(183, 238, 281, "ff2827", 0.28, 174)
    q = brace(t)
    with plane(s, 2):
        for j in range(2):
            w = sm(1924 + 2.6 * j, 1928 + 4 * j)
            xx = 840 - j * 256 - 174 * w
            if w <= 0:
                continue
            with cel(0.46 * sm(1, 0.54, w), 1.56):
                oval(xx, 316, 63 + 107 * w, 112 + 181 * w, None, "ffe7de", 4.29)
                oval(xx - 21, 316, 57 + 101 * w, 117 + 174 * w, None, "ff7061", 2.84)
        if t < 1933.5:
            x0 = 315
            end0 = 969 - 463 * sm(1922, 1934)
            p1 = (x0, 241)
            p2 = (end0, 241 + 0.168 * (end0 - 315))
            sz = 1 - v
            for w0, col, o0 in [
                (87, "fc070f", 0.11),
                (32, "ff181e", 0.24),
                (14, "ff3435", 0.91),
                (7, "fff7e8", 1.0),
            ]:
                draw(
                    [
                        off(p1, 0, -w0 * (1.3 - v)),
                        off(p2, -46, -w0 * 0.21),
                        p2,
                        off(p2, -46, w0 * 0.21),
                        off(p1, 1, w0 * (1.3 - v)),
                    ],
                    col,
                    o=o0 * sz,
                )
            focuspt(s, *ip(p1, p2, 0.43), 233, "ff041d", 0.68 * (1 - v), 0.26)
        keyact(
            s,
            q,
            key=gradekey("cypress", "silver", 0.59),
            rim="fff9ee",
            side=-1,
            edge=3.9,
            shade=0.089,
            power=0.33,
        )
    with plane(s, 3):
        ash(s, 47, 25, 1.48, -1, "130407", 0.43)
        dust(s, 169, 364, 0.67, 1.17, 0.44, "ff7b46", 1.52, 22)
        if t < 1928:
            glow(632, 366, 389, "fc1633", 0.42 * (1 - u))
        glow(321, 303, 443, "ff7e64", 0.2 * u, 443)
        s.mark(317, 267, 173, "ff3013", 0.62 * sm(1929, 1924), 0.92, 261)
