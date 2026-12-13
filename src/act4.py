"""第 4 幕 ｜ 领域对撞 · 镜头分派表。"""

from __future__ import annotations
from court import breach, duck, strikeback, floorhit, tiles, recoverstance
from gullet import gape
from hell import incursion, bloodgate, lattice, above, sentry, stormcut
from pact import infinity, malevolent
from reliquary import maw, sanctum
from repel import clinch, shortfuse, eclipse, expelled
from reversal import whisper, chant, jugular, recoil, reversal, heal, returnseal
from sphere import horizon, close

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "infinity": infinity,  # 068  无量空处·交指
    "malevolent": malevolent,  # 069  伏魔御厨子·合掌
    "gape": gape,  # 070  祭坛巨口
    "maw": maw,  # 071  御厨子显现
    "sanctum": sanctum,  # 072  领域中的五条悟
    "whisper": whisper,  # 073  暗处低语
    "chant": chant,  # 074  宿傩结契
    "jugular": jugular,  # 075  斩击及颈
    "recoil": recoil,  # 076  承受斩击
    "reversal": reversal,  # 077  反转术式
    "heal": heal,  # 078  掌心愈合
    "returnseal": returnseal,  # 079  再次结印
    "incursion": incursion,  # 080  闯入神龛
    "bloodgate": bloodgate,  # 081  斩线开门
    "lattice": lattice,  # 082  交错斩网
    "above": above,  # 083  俯瞰领域
    "sentry": sentry,  # 084  宿傩垂眸
    "stormcut": stormcut,  # 085  斩线横扫
    "breach": breach,  # 086  杀入近身
    "duck": duck,  # 087  俯身闪避
    "strikeback": strikeback,  # 088  蓝拳反击
    "floorhit": floorhit,  # 089  坠地一击
    "tiles": tiles,  # 090  碎砖迸裂
    "recoverstance": recoverstance,  # 091  调整重心
    "clinch": clinch,  # 092  肩臂锁定
    "shortfuse": shortfuse,  # 093  近距离的赫
    "eclipse": eclipse,  # 094  赫·白闪
    "expelled": expelled,  # 095  轰出领域
    "horizon": horizon,  # 096  领域外壳
    "close": close,  # 097  球体闭合
}


def sequence(s):
    SHOTS[s.name](s)
