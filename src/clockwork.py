"""时间与合成 ｜ 音轨采样、实测鼓点、四层视差相机。"""

import json
from bisect import bisect_right
from dataclasses import dataclass
from math import ceil, floor
from paint import mat
from pathlib import Path

an = json.loads(
    (Path(__file__).resolve().parents[1] / "media" / "beats.json").read_text(encoding="utf-8")
)
SR = 48000
samples = round(an["duration"] * SR / 1024) * 1024
duration = samples / SR
dt = 60 / an["BPM"]
ts = [b[0] for b in an["beats"]]
onsets = an["onsets"]


# 将鼓点序号映射到秒。非整数拍在附近寻找对齐的瞬态。
def peak(grid):
    i = floor(grid)
    if i < 0:
        return 0
    if i >= len(ts):
        return duration
    if grid == i:
        return ts[i]
    q = ts[i] + (grid - i) * dt
    j = bisect_right(onsets, q)
    u = min(onsets[max(0, j - 1) : j + 1], key=lambda x: abs(x - q))
    return u if abs(u - q) < dt * 0.11 else q


# 将原曲时长向上取整到整帧，最终显示时长由音频采样数决定。
def nv(fps):
    return ceil(samples * fps / SR)


AZ = "48D8FF"


# 以 (640, 360) 为中心按图层计算变换。cx、cy 单位为画纸像素，tilt_deg 单位为度。
@dataclass
class Camera:
    cx: float
    cy: float
    zoom: float
    tilt_deg: float

    def matrix(self, level=2):
        k = (0.18, 0.50, 1.0, 1.85)[level]
        a = self.tilt_deg * (0.62 + 0.38 * k)
        return mat(640, 360, max(0.5, 1 + (self.zoom - 1) * k), a) @ mat(
            -640 + self.cx * k, -360 + self.cy * k
        )
