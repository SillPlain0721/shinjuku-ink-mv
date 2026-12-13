"""第 3 幕 ｜ 虚式与近战 · 镜头分派表。"""

from __future__ import annotations
from blast import invocation, palm, filament, block, launch
from cityblast import eruption
from concrete import overturn, pitch, endwall
from elevator import shaft, shutter, reverse, knuckles, split
from flick import blueeye, aim
from melee import streets, firsthook, grapple
from pavement import catapult, stripes, push
from shear import windup, whiplash, rift, follow, listen, collapse
from viaduct import apex, runway, sundog, bridge, underdeck
from warding import catch

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "invocation": invocation,  # 033  输出 200% · 蓄力
    "palm": palm,  # 034  宿傩抬掌
    "filament": filament,  # 035  紫光收束
    "block": block,  # 036  迎击的手
    "launch": launch,  # 037  茈·释放
    "catch": catch,  # 038  双掌抵挡
    "blueeye": blueeye,  # 039  六眼近景
    "aim": aim,  # 040  弹指瞄准
    "eruption": eruption,  # 041  紫光贯穿街区
    "streets": streets,  # 042  近身突入
    "firsthook": firsthook,  # 043  横拳被挡
    "grapple": grapple,  # 044  高踢与擒拿
    "catapult": catapult,  # 045  甩向街面
    "stripes": stripes,  # 046  贴地着陆
    "push": push,  # 047  蹬地追击
    "apex": apex,  # 048  凌空翻身
    "runway": runway,  # 049  高架路面
    "sundog": sundog,  # 050  逆光闪切
    "bridge": bridge,  # 051  越过护栏
    "underdeck": underdeck,  # 052  桥下仰视
    "overturn": overturn,  # 053  掀起混凝土
    "pitch": pitch,  # 054  投掷
    "endwall": endwall,  # 055  碎墙压镜
    "windup": windup,  # 056  宿傩蓄势
    "whiplash": whiplash,  # 057  五条悟抬颏
    "rift": rift,  # 058  斩线掠过
    "follow": follow,  # 059  肩前交锋
    "listen": listen,  # 060  六眼侧写
    "collapse": collapse,  # 061  楼体崩塌
    "shaft": shaft,  # 062  坠入电梯井
    "shutter": shutter,  # 063  宿傩踏门
    "reverse": reverse,  # 064  五条悟反身
    "knuckles": knuckles,  # 065  双拳对冲
    "split": split,  # 066  电梯断裂
}


def sequence(s):
    SHOTS[s.name](s)
