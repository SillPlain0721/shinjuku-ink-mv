"""画笔与空间 ｜ 灰阶墨色和擦痕。"""

import random
from math import cos, radians, sin
from paint import P, cl, draw

K = "06060a"
G = "343542"
L = "9e9faa"
WH = "ffffff"


def gris(i):
    return int(cl(i, 0, 255)) * 65793


def scratch(x, y, r, t, n, w=1, dx=0, dy=0, c=K, o=0.7, seed=77):
    z = random.Random(seed)
    q = P()
    for i in range(n):
        u, v = x + dx * i + z.uniform(-1, 1), y + dy * i + z.uniform(-1, 1)
        a = radians(t + z.uniform(-9, 9))
        dist = r * z.uniform(0.35, 1.23)
        ux, uy = cos(a), sin(a)
        x1, y1 = u + dist * ux, v + dist * uy
        mx, my = (u + x1) * 0.5, (v + y1) * 0.5
        th = w * z.uniform(0.5, 1.3)
        bend = z.uniform(-1, 1)
        q.moveTo(u, v).quadTo(mx - uy * (bend - th), my + ux * (bend - th), x1, y1).quadTo(
            mx - uy * (bend + th), my + ux * (bend + th), u, v
        )
    draw(q, c, o=o * 0.63)
