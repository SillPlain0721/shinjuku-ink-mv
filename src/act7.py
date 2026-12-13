"""第 7 幕 ｜ 无限制虚式 · 镜头分派表。"""

from __future__ import annotations
from aftermath import riven
from armlock import contact
from equinox import conjunction
from launchpad import pupils, pursuit2
from occult import twinlights, redshift, loft, zenith
from rebuild import regrowth
from roomplate import atrium
from sideblow import crossfire, crush, counter, turnshot
from upwards import updraft, airborne
from vault import flung

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "regrowth": regrowth,  # 143  断臂再生
    "crossfire": crossfire,  # 144  双向交锋
    "crush": crush,  # 145  重击反相
    "counter": counter,  # 146  旋身反击
    "turnshot": turnshot,  # 147  瞬间转场
    "contact": contact,  # 148  手腕互锁
    "flung": flung,  # 149  甩向楼宇
    "riven": riven,  # 150  墙体破裂
    "atrium": atrium,  # 151  穿过办公层
    "twinlights": twinlights,  # 152  暗处双眼
    "redshift": redshift,  # 153  赫·起势
    "loft": loft,  # 154  高举手臂
    "zenith": zenith,  # 155  赫·升空
    "pupils": pupils,  # 156  宿傩的瞳孔
    "pursuit2": pursuit2,  # 157  魔虚罗追击
    "updraft": updraft,  # 158  抬头看向天际
    "satellite": updraft,  # 159  苍与赫的轨迹
    "airborne": airborne,  # 160  空中截击
    "conjunction": conjunction,  # 161  苍赫相合
}


def sequence(s):
    SHOTS[s.name](s)
