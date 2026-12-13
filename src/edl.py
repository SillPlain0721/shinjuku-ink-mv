"""时间与合成 ｜ 八幕分镜、冲击帧与每帧状态。"""

import random
from bisect import bisect_right
from clockwork import Camera, an, dt, nv, onsets, ts
from functools import lru_cache
from math import cos, exp, sin
from paint import cl, mix

# 分镜表采用 30 Hz 原画编号，每组数字为下一镜的入点。
# 60 fps 的画面在两张原画之间另外计算一次动作、光效和镜头位置。
# 修改单个切点时，注意检查相邻两镜使用的绝对原画帧 F。
parts = [
    # 第 1 幕 · 决战前夜
    """
       0  leader
       5  winter
      54  diptych
     110  address
     128  rooftop
     181  hello
     218  startled
     242  answer
     264  strings
     294  offering
     323  whirl
     358  goodbye
     394  students
     420  visitors
     446  promise
    """,
    # 第 2 幕 · 帐与仪式
    """
     487  pause
     503  awakening
     542  challenger
     575  overlook
     609  solo
     644  screen
     686  spectacles
     707  current
     752  dancerfoot
     766  mudra
     780  laurel
     794  lake
     813  chord
     831  arpeggio
     849  stormfront
     921  stitches
     946  vigil
    """,
    # 第 3 幕 · 虚式与近战
    """
     969  invocation
    1006  palm
    1017  filament
    1030  block
    1041  launch
    1052  catch
    1068  blueeye
    1079  aim
    1094  eruption
    1112  streets
    1126  firsthook
    1137  grapple
    1157  catapult
    1176  stripes
    1187  push
    1209  apex
    1220  runway
    1237  sundog
    1240  bridge
    1253  underdeck
    1262  overturn
    1282  pitch
    1288  endwall
    1322  windup
    1335  whiplash
    1338  rift
    1353  follow
    1367  listen
    1377  collapse
    1391  shaft
    1428  shutter
    1450  reverse
    1471  knuckles
    1478  split
    """,
    # 第 4 幕 · 领域对撞
    """
    1496  hush
    1502  infinity
    1525  malevolent
    1546  gape
    1566  maw
    1584  sanctum
    1611  whisper
    1625  chant
    1638  jugular
    1660  recoil
    1669  reversal
    1683  heal
    1693  returnseal
    1702  incursion
    1721  bloodgate
    1728  lattice
    1757  above
    1782  sentry
    1799  stormcut
    1819  breach
    1837  duck
    1846  strikeback
    1858  floorhit
    1861  tiles
    1875  recoverstance
    1893  clinch
    1905  shortfuse
    1919  eclipse
    1921  expelled
    1934  horizon
    1950  close
    """,
    # 第 5 幕 · 反击与黑闪
    """
    1953  skid
    1967  warning
    1985  stunned
    2002  alley
    2017  blood
    2025  counterpart
    2032  thunderclap
    2034  eruption2
    2051  recover
    2073  bluewind
    2084  barrage
    2105  compress
    2115  smash
    2118  roundhouse
    2130  vanish
    2138  evasion
    2162  spiral
    2176  bead
    2185  vermilion
    2187  ignition
    2196  intercept
    2202  threshold
    2212  blackout
    2214  blackprep
    2220  blackflash
    2243  aftershock
    """,
    # 第 6 幕 · 法轮与追击
    """
    2264  wheel
    2277  emergence
    2299  colossus
    2311  premonition
    2323  scarbind
    2336  crescent
    2357  clash
    2367  channel
    2377  knees
    2390  loss
    2412  witness
    2427  vertical
    2443  pursuit
    2476  skyfall
    2497  trajectory
    2510  cobalt
    2529  implosion
    2541  drag
    2553  horizon2
    """,
    # 第 7 幕 · 无限制虚式
    """
    2574  regrowth
    2615  crossfire
    2629  crush
    2632  counter
    2666  turnshot
    2667  contact
    2686  flung
    2705  riven
    2709  atrium
    2738  twinlights
    2761  redshift
    2780  loft
    2791  zenith
    2813  pupils
    2826  pursuit2
    2839  updraft
    2878  satellite
    2906  airborne
    2938  conjunction
    """,
    # 第 8 幕 · 余烬
    """
    3004  detonation
    3041  cinder
    3110  footfall
    3157  survivor
    3269  tailblack
    """,
]
shots = []
for idx, part in enumerate(parts):
    v = part.split()
    assert not len(v) % 2
    for i in range(0, len(v), 2):
        frame = int(v[i])
        shots.append((frame, v[i + 1], "ref", idx + 1))
ix = {n: i for i, (_, n, _, _) in enumerate(shots)}
assert len(ix) == len(shots) and all(a[0] < b[0] for a, b in zip(shots, shots[1:]))
# (起始原画帧, 60 fps 持续帧数, 效果, 冲击中心 x, y)
hits = [
    (649, 2, "light", 624, 528),
    (651, 2, "light", 624, 528),
    (1092, 3, "ink", 399, 209),
    (1126, 2, "glint", 709, 311),
    (1154, 3, "ring", 407, 353),
    (1207, 2, "plant", 521, 511),
    (1223, 2, "glint", 579, 377),
    (1299, 3, "slash", 732, 355),
    (1305, 3, "slash", 878, 359),
    (1340, 3, "slash", 512, 253),
    (1342, 2, "slash", 512, 253),
    (1475, 3, "ink", 570, 332),
    (1642, 3, "light", 600, 413),
    (1723, 3, "ink", 516, 420),
    (1725, 2, "ink", 531, 401),
    (1728, 3, "ink", 516, 420),
    (1837, 2, "glint", 664, 360),
    (1861, 3, "ink", 644, 497),
    (1919, 3, "ink", 600, 383),
    (2034, 2, "ink", 641, 385),
    (2095, 2, "ring", 481, 407),
    (2118, 2, "ring", 515, 320),
    (2186, 3, "red", 820, 339),
    (2196, 2, "red", 736, 307),
    (2220, 3, "red", 771, 275),
    (2222, 3, "red", 811, 261),
    (2269, 2, "ring", 641, 360),
    (2312, 3, "slash", 841, 327),
    (2314, 2, "light", 782, 318),
    (2340, 2, "slash", 740, 301),
    (2367, 3, "red", 511, 346),
    (2390, 3, "slash", 396, 481),
    (2392, 2, "light", 632, 334),
    (2447, 2, "ring", 831, 517),
    (2454, 2, "ring", 642, 449),
    (2470, 2, "ring", 539, 347),
    (2499, 2, "ring", 633, 347),
    (2529, 3, "ink", 440, 408),
    (2629, 3, "red", 802, 371),
    (2631, 2, "red", 802, 371),
    (2668, 2, "ring", 683, 427),
    (2773, 2, "red", 641, 372),
    (2791, 2, "red", 640, 63),
    (2833, 2, "slash", 654, 353),
    (3004, 2, "light", 645, 181),
]


# 返回镜头边界、冲击帧以及音乐拍点。边界末项是全片帧数。
@lru_cache(4)
def frameplan(fps=60):
    return (
        [round(i * fps / 30) for i, _, _, _ in shots] + [nv(fps)],
        [(round(i * fps / 30), max(1, round(m * fps / 60)), typ, x, y) for i, m, typ, x, y in hits],
        [round(t * fps) for t in ts],
    )


# 按镜头名和归一化进度获取输出帧号。
def frames(name, fps=60, progress=0.5):
    i = ix[name]
    ls = frameplan(fps)[0]
    return round(mix(ls[i], ls[i + 1] - 1, progress))


# 取景状态。f 是输出帧，F 是 30 Hz 原画时间，u 是本镜头从 0 到 1 的进度。
class Take:
    def __init__(self, f, fps=60, w=1920):
        self.f = f
        self.fps = fps
        self.t = t = f / fps
        self.F = f * 30 / fps
        self.w = w
        self.h = w * 9 // 16
        self.scale = w / 1280
        self.size = (w, self.h)
        cuts, imp, beats = frameplan(fps)
        self.i = i = max(0, bisect_right(cuts, f) - 1)
        self.a, self.name, self.pal, self.act = shots[i]
        self.lo, self.end = cuts[i : i + 2]
        self.start = self.a
        self.stop = self.end * 30 / fps
        self.age = self.sec = (f - self.lo) / fps
        self.left = (self.end - f) / fps
        self.u = u = (f - self.lo) / max(1, self.end - self.lo - 1)
        j = max(0, bisect_right(beats, f) - 1)
        self.j = j
        self.bt = bt = (f - beats[j]) / fps
        self.beat = j + bt / dt
        self.b = bisect_right(beats, self.lo) - 1
        self.hit = max((v for v in imp if v[0] <= f), default=(-9999, 0, "", 0, 0))
        self.late = f - self.hit[0]
        self.reverse = 0 <= self.late < self.hit[1]
        self.trauma = exp(-self.late * 15 / fps)
        m = bisect_right(an["vocal"], t)
        self.vox = exp(-(t - an["vocal"][m - 1]) * 11) if m else 0
        self.kick = exp(-max(0, bt) * 16) * cl(an["beats"][j][2] * 1.57) if bt >= 0 else 0
        j0 = bisect_right(onsets, t)
        self.snap = exp(-(t - onsets[j0 - 1]) * 19) if j0 else 0
        self.drum = max(self.kick, 0.52 * self.snap, 0.44 * self.vox)
        self.arrive = r = (1 - cl(self.age / (0.16 + 0.015 * (i % 5)))) ** 3
        self.whip = h = (1 - cl(self.left / 0.12)) ** 3
        self.release = 1 - (1 - cl(self.age / 0.49)) ** 3
        self.drama = cl(0.03 + 0.4 * self.vox + 0.8 * self.kick + 1.12 * self.trauma)
        self.light = []
        self.sgn = 1 if (17 * i + 5) % 11 < 5 else -1
        self.rnd = random.Random(i * 91 + 237)
        self.motion = (0, 0, 0, 0)
        self.axis = (640, 360)
        self.white = 0
        self.fade = 0
        self.letter = 0
        self.soft = 0
        self.glitch = 0
        self.negative = 0
        self.invert = 0
        self.flare = 0
        self.adapt = 1
        self.shake = 0
        self.edge = 0.36
        self.bloom = 0.29
        self.grain = 0.48
        self.tone = 0.18
        self.vign = 0.28
        self.foreblur = 1.1
        self.actblur = 0
        self.midblur = 0.26
        self.bgblur = 0.48
        self.cam = Camera(0, 0, 1, 0)
        self.base = "000000"
        self.shader = None
        self.blendink = None
        self.final = None
        self.after = None
        self.quality = 1.61 if w >= 1500 else 1.73 if w >= 840 else 2.0

    def lens(self, x=0, y=0, z=1, a=0, shake=0.35, thud=0):
        # The camera move for every cut is authored separately in source-frame space.
        sh = self.shake = shake * (self.drum + 0.14) + thud * (self.trauma + 0.24 * self.drum)
        self.cam = Camera(
            x + sh * sin(self.t * 99.14),
            y + 0.78 * sh * cos(self.t * 123.42),
            z + 0.0019 * sh,
            a + 0.087 * sh * sin(self.t * 90.4),
        )

    def blur(self, dx=0, dy=0, zoom=0, twist=0, x=640, y=360):
        self.motion = (dx, dy, zoom, twist)
        self.axis = (x, y)

    def mark(self, x, y, r, c, k=1, ratio=1, streak=0):
        if k > 0.005 and r > 0.1:
            self.light.append((x, y, r, c, k, ratio, streak))
