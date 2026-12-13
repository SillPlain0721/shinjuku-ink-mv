"""时间与合成 ｜ 读取单镜参数、插值关键帧、单独控制图层和最终构图。

这个模块只增加可选调整。values 和 keys 留空时，原始绘制结果直接通过。
"""

from __future__ import annotations

import math
import json
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "project.json"
SCHEMA = "shinjuku-ink/v7"
# 依次为默认值、下限、上限、调节步长、显示名称。中文界面也使用这一张表。
PARAMS = {
    "x": (0, -640, 640, 1, "水平位移"),
    "y": (0, -360, 360, 1, "垂直位移"),
    "zoom": (1, 0.5, 3, 0.01, "画面缩放"),
    "tilt": (0, -45, 45, 0.1, "顺时针旋转"),
    "gain": (1, 0, 2.5, 0.01, "亮度"),
    "saturation": (1, 0, 2, 0.01, "饱和度"),
    "glow": (1, 0, 3, 0.01, "高光与光晕"),
    "shutter": (1, 0, 2, 0.01, "动感模糊"),
    "grain": (1, 0, 2, 0.01, "胶片颗粒"),
    "tone": (1, 0, 2, 0.01, "网点"),
    "L0": (1, 0, 1, 0.01, "远景"),
    "L1": (1, 0, 1, 0.01, "中景"),
    "L2": (1, 0, 1, 0.01, "主体"),
    "L3": (1, 0, 1, 0.01, "前景"),
}
DEFAULTS = {name: spec[0] for name, spec in PARAMS.items()}


def _number(v, lo, hi, path):
    if type(v) not in (int, float) or not lo <= v <= hi:
        raise ValueError(f"{path} 应为 {lo} 到 {hi} 之间的数字")


def validate_shot(shot, name):
    if not isinstance(shot, dict) or set(shot) - {"title", "values", "keys", "ease"}:
        raise ValueError(f"{name} 只能包含 title、values、keys 和 ease")
    if not isinstance(shot.get("title", ""), str) or len(shot.get("title", "")) > 100:
        raise ValueError(f"{name} 镜头标题不合法")
    if shot.get("ease", "smooth") not in ("linear", "smooth", "hold"):
        raise ValueError(f"{name}.ease 应为 linear、smooth 或 hold")
    keys = shot.get("keys", [])
    if not isinstance(keys, list) or len(keys) > 2000:
        raise ValueError(f"{name}.keys 应为关键帧列表")
    last = -1
    for i, values in enumerate([shot.get("values", {}), *keys]):
        if not isinstance(values, dict):
            raise ValueError(f"{name} 参数应为对象")
        if i:
            _number(values.get("u"), 0, 1, f"{name}.keys[{i - 1}].u")
            if values["u"] <= last:
                raise ValueError(f"{name} 关键帧位置 u 必须严格递增")
            last = values["u"]
        for prop, v in values.items():
            if i and prop == "u":
                continue
            if prop not in PARAMS:
                raise ValueError(f"{name} 含未知参数 {prop}")
            _number(v, *PARAMS[prop][1:3], f"{name}.{prop}")
    return shot


def validate(doc):
    from edl import ix

    if not isinstance(doc, dict) or doc.get("schema") != SCHEMA:
        raise ValueError("请使用随附的 project.json 或本工程另存的文件")
    if set(doc) - {"schema", "title", "render", "shots"} or not isinstance(doc.get("title"), str):
        raise ValueError("工程顶层字段应为 schema、title、render、shots")
    settings = doc.get("render")
    if not isinstance(settings, dict) or set(settings) != {"width", "fps", "jobs", "encoder"}:
        raise ValueError("render 需要设定 width、fps、jobs、encoder")
    if type(settings["fps"]) != int or settings["fps"] not in (30, 60):
        raise ValueError("fps 只支持 30 或 60")
    if type(settings["width"]) != int or settings["width"] not in (640, 960, 1280, 1920):
        raise ValueError("width 可选 640、960、1280 或 1920")
    if type(settings["jobs"]) != int or not 1 <= settings["jobs"] <= 16:
        raise ValueError("jobs 应为 1 到 16 的整数")
    if settings["encoder"] not in ("auto", "libx264", "h264_nvenc"):
        raise ValueError("encoder 应为 auto、libx264 或 h264_nvenc")
    if not isinstance(doc.get("shots"), dict):
        raise ValueError("shots 应为镜头名到参数的映射")
    if set(doc["shots"]) != set(ix):
        raise ValueError(f"镜头名与 src/edl.py 不一致，差异为 {sorted(set(doc['shots']) ^ set(ix))}")
    for name, shot in doc["shots"].items():
        validate_shot(shot, name)
    return doc


def load(path=CONFIG):
    return validate(json.loads(Path(path).read_text(encoding="utf-8-sig")))


def evaluate(shot, u):
    """将单镜调整展开为一帧的参数。关键帧 u=0 为首帧，u=1 为末帧。"""
    if not shot or (not shot.get("values") and not shot.get("keys")):
        return None
    base = DEFAULTS | shot.get("values", {})
    keys = shot.get("keys", [])
    if not keys:
        return base
    # 没有手动设定首尾关键帧时，以整镜基础值作为隐含的首尾值。
    earlier = later = None
    for k in keys:
        if k["u"] <= u:
            earlier = k
        if k["u"] >= u:
            later = k
            break
    earlier = earlier or {"u": 0}
    later = later or {"u": 1}
    a, b = earlier["u"], later["u"]
    v = (u - a) / (b - a) if b > a else 0
    ease = shot.get("ease", "smooth")
    if ease == "smooth":
        v = v * v * (3 - 2 * v)
    if ease == "hold":
        v = 0
    return {p: earlier.get(p, val) * (1 - v) + later.get(p, val) * v for p, val in base.items()}


def blank(size, capture):
    for i in range(4):
        capture(i, Image.new("RGBA", size, (0, 0, 0, 255 if i == 0 else 0)))


def prepare(s, p, capture):
    """在图层合并前应用透明度。capture 需要在返回之前保存或复制画布。"""
    if not p and capture is None:
        return
    p = p or DEFAULTS
    for i, im in enumerate(s.planes):
        ratio = p[f"L{i}"]
        if im is not None and ratio != 1:
            if i == 0:
                # 最底层以纯黑为底，避免丢弃 RGB 通道后又显露隐藏背景。
                im = Image.blend(Image.new("RGBA", im.size, (0, 0, 0, 255)), im, ratio)
            else:
                im = im.copy()
                im.putalpha(im.getchannel("A").point([round(v * ratio) for v in range(256)]))
            s.planes[i] = im
        if capture is not None:
            capture(i, im if im is not None else Image.new("RGBA", s.size))
    if p["glow"] != 1:
        s.bloom *= p["glow"]
        s.light = [
            (x, y, r, c, k * p["glow"], ratio, streak) for x, y, r, c, k, ratio, streak in s.light
        ]
    s.grain *= p["grain"]
    s.tone *= p["tone"]
    if p["shutter"] != 1:
        s.motion = tuple(x * p["shutter"] for x in s.motion)


def compose(im, p):
    """镜头独立的最终构图。位移按 1280 × 720 画纸计算，画外补黑。"""
    if not p:
        return im
    if p["saturation"] != 1:
        im = ImageEnhance.Color(im).enhance(p["saturation"])
    if p["gain"] != 1:
        im = ImageEnhance.Brightness(im).enhance(p["gain"])
    if p["zoom"] == 1 and not (p["x"] or p["y"] or p["tilt"]):
        return im
    w, h = im.size
    x = w / 2 + p["x"] * w / 1280
    y = h / 2 + p["y"] * h / 720
    angle = math.radians(p["tilt"])
    c = math.cos(angle) / p["zoom"]
    d = math.sin(angle) / p["zoom"]
    inverse = (c, d, w / 2 - c * x - d * y, -d, c, h / 2 + d * x - c * y)
    return im.transform(
        im.size, Image.Transform.AFFINE, inverse, Image.Resampling.BICUBIC, fillcolor=(0, 0, 0)
    )
