"""第 6 幕 ｜ 法轮与追击 · 镜头分派表。"""

from __future__ import annotations
from afterglow import knees, loss, witness
from altitude import vertical
from cascade import implosion, drag, horizon2
from counterlight import skyfall, trajectory, cobalt
from halo8 import wheel
from manifest import emergence, colossus
from matrixroad import crescent, clash, channel
from portent import premonition, scarbind
from window import pursuit

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "wheel": wheel,  # 124  八辐法轮
    "emergence": emergence,  # 125  魔虚罗现形
    "colossus": colossus,  # 126  神将正面
    "premonition": premonition,  # 127  预感
    "scarbind": scarbind,  # 128  斩痕与应对
    "crescent": crescent,  # 129  弧形突击
    "clash": clash,  # 130  迎面交锋
    "channel": channel,  # 131  斩击贯穿
    "knees": knees,  # 132  膝部卸力
    "loss": loss,  # 133  断袖飞起
    "witness": witness,  # 134  神将俯视
    "vertical": vertical,  # 135  垂直坠落
    "pursuit": pursuit,  # 136  玻璃幕墙追逐
    "skyfall": skyfall,  # 137  转身下落
    "trajectory": trajectory,  # 138  手部透视
    "cobalt": cobalt,  # 139  苍·凝聚
    "implosion": implosion,  # 140  苍·压缩
    "drag": drag,  # 141  引力牵引
    "horizon2": horizon2,  # 142  冲击波离开幕墙
}


def sequence(s):
    SHOTS[s.name](s)
