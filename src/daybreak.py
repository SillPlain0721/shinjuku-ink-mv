"""第 5 幕 ｜ 轰鸣揭白、宿傩反应特写、五条悟抬头等分镜。"""

import rotation as rotink
from blocking import gojo_pose, armcel, forcecurl, keyact
from boundary import fixedrays
from celluloid import dust, dyes, gradekey, windline
from choreo import put
from district import hail
from ensemble import ironwheel
from hell import courtyards, frontprayer, prayer
from lens import cel, plane
from metropolis import skyline
from noir import WH
from paint import blade, clip, fill, glow, grad, pulse, sm, tr
from pencil import teeth
from performers import focuspt
from reliquary import shrineplate
from repel import concussion
from studio import track
from vertigo import onhead, streaks
from weather import halo, iceflare, sky


# 镜头 104 · 轰鸣揭白。60 fps 第 4064 至 4067 帧。
def thunderclap(s):
    eruption2(s)


# 镜头 105 · 宿傩反应特写。60 fps 第 4068 至 4101 帧。从原画第 2035 帧转到 startle2。专用原画见 stagger.py。
def eruption2(s):
    t = s.F
    v = sm(2031.92, 2035)
    s.lens(-32 + 18 * v, 23 * v, 1.0 + 0.22 * v, -3 + 6 * v, 1.71, 4.18)
    s.blur(3, -4, 0.113 if t < 2034 else 0.084, 1.08, 493, 358)
    s.bloom = 0.53
    s.vign = 0.18
    s.tone = 0.23
    s.grain = 0.43
    s.edge = 0.81
    with plane(s, 0):
        fill("181718")
        courtyards(s, 691, 983, 1.27, -7, 1, 1.21)
        fill(grad(612, 584, 613, 208, ("120a10", 0.09), ("140707", 0.77)))
    with plane(s, 1):
        with dyes(gradekey("silver", "snow", 0.74), "fff7df", 1, 2.3, 0.08):
            shrineplate(1, 757, 426, 1.74, 2.31)
        concussion(
            s, 638, 286, 537 + 117 * v, 0.06 + 0.69 * v, ("1a1012", "f99553", "f1efdf", "fffadf"), 189
        )
        hail(s, (699, 372), 387, 0.09 + 0.27 * v, 1.38, 316, "warm", 41, 1.36, (0, 360), 36, 0.73)
        for x, y, r in ((613, 283, 381), (764, 337, 361), (481, 396, 411)):
            glow(x, y, r, "fffde6", 1 - v * 0.74)
        fixedrays(s, 583, 331, 246, 997, 0.81, 1.0, WH, 57, 662)
    with plane(s, 2):
        q = prayer(465 - 24 * v, 318, 0.73 + 0.071 * v, a=-6, bodyyaw=-0.64, wind=111)
        q = put(q, rag=0.35)
        with dyes(gradekey("amber", "silver", 0.62), "fffbe4", -1, 2.7, shine=1.0):
            ironwheel(421 - 27 * v, 119 - 16 * v, 118.0, 57 - 31 * (1 - v), -6, 0.39)
        keyact(
            s,
            q,
            key="silver",
            rim="ffffee",
            edge=5.1,
            op=0.86,
            mark=0.53,
            extra=frontprayer,
            blue=0.14,
            power=0.36,
        )
        fill(grad(-86, 751, 440, 219, ("fcfcfe", 0.65), ("fffcfc", 0)))
    with plane(s, 3):
        dust(s, 471, 687, 1.2, 2.4, 0.58, "fffaf2", 2, -29, sparks=True)
        hail(s, (673, 387), 91, 0.22 + 0.24 * v, 1.0, 123, "warm", 113, 1.46, (-183, 180), 71, 0.44)
        if t < 2034:
            glow(813, 329, 671, "fffdf0", 0.49)
            fill(grad(39, 641, 1168, 113, ("ffffef", 0.23), ("fffbee", 0.054), ("ebebff", 0)))
            glow(624, 314, 212, "fffee6", 0.87)
            fixedrays(s, 608, 329, 92, 686, 0.87, 0.97, "fff8e6", 179, 709)
            s.mark(691, 291, 281, "fff7e5", 0.69, 0.91, 218)
    if t >= 2034:
        s.light = []
        s.negative = (0, 188, 3.51, 1)
        s.edge = 0
        s.bloom = 0.0


def startle2(s):
    t = s.F
    v = sm(2036.42, 2039.46)
    u = sm(2039, 2050.9)
    s.lens(-11, -1, 1.01, 0, 0.47)
    s.grain = 0.47
    s.tone = 0.17
    s.edge = 0.31
    s.vign = 0.12
    s.bloom = 0.17
    s.blur(
        19 * pulse(2037.34, 0.93),
        -59 * pulse(2037.53, 0.87),
        0.044 * s.arrive,
        1.97 * pulse(2037.5, 0.93),
        761,
        308,
    )
    s.soft = 7.4 * pulse(2037.36, 0.83) + 3.24 * pulse(2044.93, 1.49) + 1.83 * sm(2048.7, 2051)
    with plane(s, 0):
        fill("ffffff")
    with plane(s, 1):
        dust(s, 41, 6, 0.86, 0.29, 0.62, "8e9598", 0.99, 66)
    with plane(s, 2):
        import stagger

        stagger.aftermath(s, u, v)
    with plane(s, 3):
        dust(s, 61, 701, 0.61, -0.78, 0.21, "010007", 1.31, -73)


def lightreturn(s):
    t = s.F
    u = sm(2051, 2055)
    v = sm(2058, 2062.4)
    w = sm(2067.74, 2073)
    s.vign = 0.19
    s.grain = 0.44
    s.tone = 0.21
    s.edge = 0.69
    s.bloom = 0.39
    with plane(s, 0):
        sky(
            s,
            ("031329", "2778ae", "f8ffff", "8da9bc", "fcffff"),
            sun=(971, 571, 477, 1.21),
            seed=493,
            side=0.11,
            mist=0.19,
        )
        fill(grad(673, -71, 677, 632, ("1d4189", 0.56), ("c2eaff", 0.52), ("fcffff", 0.96)))
    with plane(s, 1):
        skyline(s, "roof", 95 - 101 * v - 71 * w, 881, 1.23, 17, 0, True, sy=1.0, a=-0.76)
        glow(594, 556, 691, "fafbfb", 0.46, 93)
        halo(s, 1126, 548, 327, "ddf7ff", 0.99, 0.72, 0.91)
        glow(41, 521, 633, "f9fbff", 0.53, 183)
        dust(s, 241, 664, 1.01, 0.14, 0.77, "e3efff", 1.11, 37)
    with plane(s, 3):
        iceflare(s, 1123 - 181 * w, 561, 252, 0.48, "b9f4ff", 733, 1, 0.27)
        glow(1065, 395, 637, "c9eeff", 0.11, 476)
        z0 = pulse(2061.1, 0.71)
        if z0 > 0.02:
            with tr(919, 481, 1, -27):
                glow(0, 0, 558, "e6ffff", 0.55 * z0, 166)
                blade((311, -21), (-560, -43), 11.3, "fffdfe", z0 * 0.72)
                blade((113, -49), (-377, -86), 24.0, "c5f6ff", z0 * 0.31)
            focuspt(s, 782, 452, 376, "c4f5ff", z0 * 0.81, 0.61, 311)
        dust(s, 119, 297, 0.81, 0.33, 0.56, "e6f9ff", 1.36, 61)


def risehead(t):
    x, y, z, r, view, pit = track(
        2051,
        (633, 283, 3.76, -3, -0.01, 0.94),
        2054,
        (645, 421, 2.93, -6, -0.037, 0.91),
        2057,
        (651, 425, 2.79, -4, -0.04, 0.83),
        2060,
        (654, 416, 2.66, -4, -0.08, 0.89),
        2060.92,
        (766, 291, 2.49, 12, -0.18, 0.19),
        2061.9,
        (848, 287, 2.27, 23, -0.13, -0.24),
        2064,
        (859, 291, 2.22, 17, -0.061, -0.16),
        2068,
        (847, 293, 2.28, 16, -0.044, -0.15),
        2070,
        (856, 276, 2.41, 14, -0.059, -0.14),
        2071,
        (812, 257, 2.83, 9, -0.071, -0.09),
        2072.04,
        (736, 221, 3.68, -1, -0.044, -0.14),
        2073,
        (681, 178, 4.99, -17, -0.034, -0.16),
        f=t,
    )
    wx, wy, mag, ang = track(
        2051,
        (266, 1526, 1.0, -22),
        2059.7,
        (722, 1261, 0.77, -16),
        2060.52,
        (679, 849, 0.82, -17),
        2061.08,
        (617, 662, 0.89, 11),
        2061.64,
        (443, 509, 0.96, -19),
        2062.3,
        (285, 496, 0.86, -19),
        2067,
        (286, 491, 0.88, -21),
        2070,
        (244, 487, 0.87, -21),
        2073,
        (-370, 654, 1.2, -37),
        f=t,
    )
    k = z / 0.633
    v = sm(2059, 2062, t)
    ex = wx - 114 * v
    ey = wy + 1.16 * k * 152
    q = gojo_pose(
        (x - 21 - 110 * v, y + z * (119 + 11 * v), k, 0.16, x + 17, y + z * 525, 11),
        (x, y, r, view, 1.0),
        (ex, ey, wx, wy, mag, ang, "fist", 3, -1),
        (1529, 911, 1793, 1504, 1.0, 168, "open", 0),
        wind=44 - 126 * v,
        twist=-12 + 17 * v,
        rag=0.63,
    )
    return q, pit


# 镜头 106 · 五条悟抬头。60 fps 第 4102 至 4145 帧。
def recover(s):
    t = s.F
    u = sm(2051, 2055)
    v = sm(2060.1, 2062.3)
    w = sm(2068, 2073)
    k = pulse(2061.03, 0.64)
    s.lens(0, 0, 1.0, -0.47 + 1.0 * u - 1.14 * v, 0.44)
    s.blur(
        -11 * s.arrive + 32 * k,
        41 * s.arrive - 36 * k,
        -0.12 * s.arrive + 0.092 * sm(2071, 2072.9),
        3.7 * k,
        771,
        341,
    )
    lightreturn(s)
    q, pitch = risehead(t)
    with plane(s, 2):
        with cel(1.0, 4.34 * pulse(2059, 1.43) + 4.1 * k + 2.76 * s.arrive):
            keyact(
                s,
                q,
                body=False,
                key=gradekey("steel", "pale", 0.43 + 0.35 * v),
                edge=4.7,
                side=1,
                rim="edf8ff",
                op=0.04 + 0.78 * v,
                smile=-0.24 + 1.07 * v,
                pitch=pitch,
                gaze=0.16,
                fury=0.59 + 0.31 * v,
                say=0.04 + 0.32 * v,
                shade=0.13,
                power=0.18 + 0.39 * v,
                streak=0.04,
                omit=(0,),
                eyes=t >= 2060.5,
            )
            streaks(q, pitch, "0e0f13", amount=0.92, spill=1 - v * 0.46, wipe=v * 0.58)
            if v < 0.99:
                with onhead(q):
                    from inkhead import Planes

                    d, z, h = rotink.refer(q, pitch)
                    with tr(0, 0, d, 0, 1), clip(Planes(True, z, h).projection()):
                        fill(
                            grad(
                                0,
                                -64,
                                0,
                                53,
                                ("01060e", 0),
                                ("080d11", 0.53),
                                ("0b1119", 0.81),
                                ("232d30", 0.48),
                            ),
                            0.87 * (1 - v),
                        )
                fill(grad(677, -16, 694, 521, ("010b17", 0.54), ("191f26", 0)), 0.72 * (1 - v))
            else:
                glow(1234, 618, 356, "e2fbff", 0.31, 221)
        if t >= 2059.8:
            armcel(q, 0, 2, gradekey("milk", "dayrim", 0.13), "feffff", -1, 4.33, 0.034)
        if t > 2061.1:
            glow(1291, 682, 471, "ddffff", 0.4 * v, 224)


# 镜头 107 · 苍缠上指节。60 fps 第 4146 至 4167 帧。
def bluewind(s):
    t = s.F
    u = sm(2073, 2076)
    w = sm(2080.21, 2084)
    v = sm(2076, 2081)
    s.lens(0.0, -11 + 24 * v, 1.0 + 0.19 * w, -3 + 2 * u - 6 * w, 0.78)
    s.blur(46 * (1 - u) - 47 * w, -12 * w, 0.047 * (1 - u) + 0.061 * w, 2.0 * w, 433, 384)
    s.vign = 0.16
    s.grain = 0.39
    s.edge = 0.63
    s.tone = 0.17
    s.bloom = 0.21
    with plane(s, 0):
        fill("fdfcfb")
    with plane(s, 1):
        windline(s, 93, 3.71, -26, 0.24, 557, "838991", (59, 431), 1.88)
        glow(513, 311, 767, "ffffff", 0.97)
    x, y, z, a = track(
        2073,
        (923, 187, 2.89, 18),
        2075,
        (919, 291, 2.96, 16),
        2077,
        (909, 297, 3.19, 15),
        2081,
        (922, 308, 3.36, 11),
        2082,
        (983, 259, 3.58, 12),
        2083,
        (1178, 204, 3.76, 16),
        2084,
        (1794, 146, 4.11, 27),
    )
    wx, wy, m, ang = track(
        2073,
        (454, 882, 0.59, -116),
        2075,
        (439, 642, 0.62, -105),
        2078,
        (426, 543, 0.73, -109),
        2081,
        (441, 433, 0.76, -88),
        2082,
        (495, 428, 0.81, -83),
        2084,
        (619, 362, 0.83, -94),
    )
    q = gojo_pose(
        (x + 109, y + z * 87, z / 0.633, -0.73, x + z * 313, y + z * 211, -42),
        (x, y, a, -0.44 + 0.17 * u, 1.0),
        (721 + 93 * w, 569 + 46 * (1 - u) - 174 * w, wx, wy, m, ang, "drive", 0, 1),
        (1457, 816, 1766, 1161, 0.92, 134, "open", 0),
        twist=-37,
        wind=118,
        rag=0.48,
    )
    with plane(s, 2):
        keyact(
            s,
            q,
            body=False,
            key=gradekey("steel", "snow", 0.51),
            edge=6.63,
            rim="fcffff",
            gaze=-0.83,
            op=0.92 - 0.08 * u,
            pitch=0.66,
            fury=1.0,
            smile=0.89,
            say=0.46,
            power=0.66,
            streak=0.47 + 0.24 * v,
            side=-1,
        )
        if t >= 2082.5:
            armcel(q, 0, 2, "silver", "fafeff", -1, 6.3, 0.13)
        if t < 2082:
            with onhead(q):
                teeth((-1, 9), (13, 39), 19, -8, 12, 0.93, "0c1013", 0.74)
        sz = 157 + 42 * w
        forcecurl(s, q, 0, "15caf5", sz, 1, 0.87, 293, 93 - 6 * v, 0.94 - w * 0.3)
        glow(10, 345, 373, "ffffff", 0.77, 628)
        glow(394, 0, 635, "eeffff", 0.19, 313)
        glow(1284, 686, 448, "fcffff", 0.17, 329)
    with plane(s, 3):
        iceflare(s, 879, 278, 347, 0.16 * v, "5fdbff", 484, 0.93, 0.11)
