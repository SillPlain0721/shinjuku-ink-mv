"""第 7 幕 ｜ 墙体破裂。"""

import random
from blocking import gojo_pose, sukuna_pose, keyact
from celluloid import dust, dyes, gradekey, windline
from district import hail
from ensemble import godlimb
from hell import nibburst
from lens import cel, plane
from manifest import sweepink
from math import sin
from metropolis import face4
from paint import blade, fill, glow, off, seg, sm
from portent import disintegrate
from studio import point
from summon import avatar
from weather import cloud, iceflare

gravel = ("01030b", "101521", "2d323e", "53515b", "a59793", "fef6e5")
ivory = ("020308", "151320", "3a3742", "695e63", "b7a69b", "fff9d8")


# 镜头 150 · 墙体破裂。60 fps 第 5410 至 5417 帧。
def riven(s):
    t = s.F
    u = sm(2705, 2708.6)
    v = sm(2705, 2706.7)
    s.lens(38 - 97 * u, -97 + 71 * u, 1.347 - 0.37 * v, -13 + 11 * u, 0.64, 8.1)
    s.blur(18 * (1.0 - v), -7 * (1.0 - v), -0.044 * (1.0 - v), -0.23, 620, 385)
    s.bloom = 0.31
    s.edge = 0.81
    s.tone = 0.14
    s.grain = 0.61
    s.vign = 0.57
    with plane(s, 0):
        fill("00030b")
        face4([(-331, -191), (1633, -294), (1791, 1106), (-479, 1014)], "dark", 118, 21, 23, 1)
        fill("010207", 0.63)
        for j in range(7):
            y = -137 + 179 * j
            seg(237, y, 1621, y + 21, "94cfeb", 1.59, 0.86)
            if j % 2:
                seg(-61, y, 284, y + 15, "e7e8ef", 7.41)
        for x in (46, 287, 979, 1183):
            seg(x - 11, -331, x + 4, 881, "fff9ec", 4.73, 0.81)
            seg(x + 3, -311, x + 19, 937, "04050a", 29.0)
        glow(341, -61, 584, "95cdf1", 0.5)
        glow(-113, 676, 473, "1447b4", 0.51)
        glow(1291, 621, 218, "70cdf1", 0.61)
    q = gojo_pose(
        (791, 207 - 96 * u, 2.36 - 0.31 * u, 0.11, 940, 694, -23),
        (782, 17 - 101 * u, -5, -0.41, 1.07),
        (397, 191, 214, 437, 1.0, -139, "fist", 0),
        (1241, 420, 991, 623, 1.1, -117, "grip", 2),
        (856, 801, 561, 1111, 41, 0.98, -1, 1.18),
        (1281, 927, 1512, 1167, 27, 1.11, 1, 1.29),
        twist=6,
        wind=71,
        seat=-0.21,
    )
    b = sukuna_pose(
        (519 + 42 * u, 398, 1.48, 0.76, 631, 622, -33),
        (558 + 96 * u, 281, 39, 0.43, 1.14),
        (218, 409, 46, 394, 1.0, -64, "guard", 2),
        (852, 457, 1041, 411, 1.0, 66, "punch", 2),
        (461, 822, 307, 1041, 14, 1.0, -1),
        (921, 693, 1117, 1139, 4, 1.0, 1),
        twist=-17,
        wind=-131,
        seat=-0.31,
        rag=1,
        lift=0.76,
    )
    with plane(s, 1):
        for j in range(73):
            rng = random.Random(795 + j)
            a = rng.uniform(-167, 177)
            blade(
                (673, 409),
                point((673, 409), 431 + 381 * u, a),
                rng.uniform(1.0, 6.0),
                "dedce8",
                rng.uniform(0.14, 0.64),
            )
        glow(621, 441, 413, "fbf9ed", 0.43 * (1.0 - u))
    with plane(s, 2):
        with dyes(gravel, "faffff", -1, 5.33, 0.52 + 0.17 * u, shine=0.95):
            sweepink(s, q, (-471, 879), "788896", 0, 1.71)
        avatar(s, q, key=gravel, side=-1, rim="e0f6ff", edge=6.3, shade=0.59 + 0.16 * u, bark=0.29)
        with cel(0.96, 1.4 * (1.0 - u), effect=disintegrate(177, 0.17 * (1.0 - u), 1)):
            keyact(
                s,
                b,
                key=gradekey(gravel, "steel", 0.24),
                side=1,
                rim="ffedcb",
                edge=4.71,
                shade=0.51 + 0.24 * u,
                eyes=False,
                power=0.11,
                mark=0.89,
                blue=0.09,
                op=0.37,
                smile=-0.11,
            )
        with dyes(gravel, "fff3dd", -1, 3.21, 0.54 + 0.21 * u):
            with q.canvas():
                godlimb(q, 1)
        for j in range(6):
            pt = 622 + 88 * j, 511 + 51 * sin(j * 71)
            blade(pt, off(pt, -51 - 41 * j, -411), 1.01 + sin(j) ** 2 * 4.13, "0a070d", 0.93)
        nibburst(s, 623, 411, 0.327, 0.38, 131, "09070e", 74, 93)
        hail(s, (714, 381), 46, 0.073 + 0.231 * u, 1.11, 863, "asphalt", 178, 1.16, (35, 351), 13)
    with plane(s, 3):
        for i in range(6):
            cloud(
                206 + 221 * i,
                436 + 191 * sin(i * 71) - 141 * u,
                511,
                0.249 * (1.0 - u),
                "34323f",
                "e4e4df",
                63 + i,
                u * 31 - 11,
                0.83,
            )
        dust(s, 147, 866, 0.77, 0.61, 0.81, "e1fbff", 2.31, -131)
        windline(s, 47, 0.81, -169, 0.67 * (1.0 - u), 77, "e2e3ef", (65, 293), 1.12)
        iceflare(s, 291, 73, 613, 0.69, "dcf2ff", 531, 1, 0.48)
