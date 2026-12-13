"""第 1 幕 ｜ 决战前夜 · 镜头分派表。"""

from __future__ import annotations
from ceremony import rooftop
from chimes import strings
from farewell import promise
from festival import offering, whirl
from friends import startled, answer
from incipit import winter, diptych, datecard
from memoryink import hello
from parting import goodbye
from witnesses import students, visitors

# 每行对应一个镜头。左侧是剪辑表中的键名，右侧为绘图函数。
SHOTS = {
    "winter": winter,  # 002  白发与飞鸟
    "diptych": diptych,  # 003  咒术回战·双页题字
    "address": datecard,  # 004  新宿·十二月二十四日
    "rooftop": rooftop,  # 005  楼顶三人
    "hello": hello,  # 006  高专的招呼
    "startled": startled,  # 007  五条悟回首
    "answer": answer,  # 008  嘴角的回应
    "strings": strings,  # 009  琴弦初响
    "offering": offering,  # 010  歌姬起舞
    "whirl": whirl,  # 011  长袖回旋
    "goodbye": goodbye,  # 012  拍肩道别
    "students": students,  # 013  学生群像
    "visitors": visitors,  # 014  出战前的同伴
    "promise": promise,  # 015  五条悟脱下外衣
}


def sequence(s):

    if s.name == "address":
        # 日期卡在所有光学处理完成后再绘制。
        s.final = datecard
        return
    SHOTS[s.name](s)
