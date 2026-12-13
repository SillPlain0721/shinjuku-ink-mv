"""第 5 幕 ｜ 反击与黑闪 · 镜头分派表。"""

from __future__ import annotations
from anvil import blackout, blackprep, blackflash
from crossing import barrage, compress, smash, roundhouse, vanish
from crosslight import ignition, intercept, threshold
from daybreak import thunderclap, eruption2, recover, bluewind, startle2
from ginza import skid
from halo8 import aftershock
from interchange import evasion
from pin import spiral, bead, vermilion
from repercussion import warning
from vertigo import stunned, alley, blood, counterpart

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "skid": skid,  # 098  路口急停
    "warning": warning,  # 099  五条悟伸手
    "stunned": stunned,  # 100  术式过载
    "alley": alley,  # 101  红色巷道
    "blood": blood,  # 102  血迹与阴影
    "counterpart": counterpart,  # 103  宿傩的回应
    "thunderclap": thunderclap,  # 104  轰鸣揭白
    "eruption2": eruption2,  # 105  宿傩反应特写
    "recover": recover,  # 106  五条悟抬头
    "bluewind": bluewind,  # 107  苍缠上指节
    "barrage": barrage,  # 108  连拳突进
    "compress": compress,  # 109  抱架防守
    "smash": smash,  # 110  重拳命中
    "roundhouse": roundhouse,  # 111  回旋踢
    "vanish": vanish,  # 112  速度残影
    "evasion": evasion,  # 113  擦身躲避
    "spiral": spiral,  # 114  反手引弧
    "bead": bead,  # 115  指尖红光
    "vermilion": vermilion,  # 116  赫·反相
    "ignition": ignition,  # 117  红光点燃
    "intercept": intercept,  # 118  背后追击
    "threshold": threshold,  # 119  伏身冲刺
    "blackout": blackout,  # 120  黑场切点
    "blackprep": blackprep,  # 121  黑闪·压拳
    "blackflash": blackflash,  # 122  黑闪·命中
    "aftershock": aftershock,  # 123  掠过法轮
}


def sequence(s):

    if s.name == "eruption2" and s.F >= 2035:
        startle2(s)
        return
    SHOTS[s.name](s)
