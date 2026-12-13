"""第 2 幕 ｜ 帐与仪式 · 镜头分派表。"""

from __future__ import annotations
from boundary import screen, spectacles, current
from chimes import arpeggio
from intercut import dancerfoot, mudra, laurel, lake
from resonance import solo, chord
from storm import stormfront, stitches, vigil
from violet import awakening, challenger, overlook

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "awakening": awakening,  # 017  宿傩睁眼
    "challenger": challenger,  # 018  红光下的挑战者
    "overlook": overlook,  # 019  高楼之间的背影
    "solo": solo,  # 020  乐岩寺拨弦
    "screen": screen,  # 021  伊地知张帐
    "spectacles": spectacles,  # 022  眼镜里的反光
    "current": current,  # 023  风中撑起的帐
    "dancerfoot": dancerfoot,  # 024  踏步
    "mudra": mudra,  # 025  手指结印
    "laurel": laurel,  # 026  舞袖拂面
    "lake": lake,  # 027  水纹向外扩散
    "chord": chord,  # 028  琴颈与左手
    "arpeggio": arpeggio,  # 029  拨片扫弦
    "stormfront": stormfront,  # 030  远方咒力汇聚
    "stitches": stitches,  # 031  额间缝线
    "vigil": vigil,  # 032  远处的注视
}


def sequence(s):
    SHOTS[s.name](s)
