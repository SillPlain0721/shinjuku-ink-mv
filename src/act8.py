"""第 8 幕 ｜ 余烬 · 镜头分派表。"""

from __future__ import annotations
from collapsewall import cinder
from equinox import detonation
from lastlook import survivor
from steps import footfall

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "detonation": detonation,  # 162  虚式茈·爆发
    "cinder": cinder,  # 163  宿傩倚墙
    "footfall": footfall,  # 164  落脚与余烬
    "survivor": survivor,  # 165  五条悟从烟中走出
}


def sequence(s):
    SHOTS[s.name](s)
