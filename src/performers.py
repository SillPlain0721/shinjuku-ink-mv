"""画笔与空间 ｜ 人物用色表与焦点坐标。"""

import paint as p
from PIL import ImageChops as Ch
from scenery import shift_ch
from studio import project

# Six-step inking lookup. Keeping the cold shadows close to black leaves space for neon.
gradebook = {
    "frost": ("02030b", "0b1222", "2a384d", "8193ac", "e6f2ff", "fffefe"),
    "azure": ("01020c", "081124", "203350", "6386ab", "b5eaff", "f7ffff"),
    "wine": ("060207", "140b16", "3b1e30", "895165", "f4b6aa", "fff4ee"),
    "white": ("040408", "100f17", "323043", "786e85", "e1d9e4", "fffcff"),
    "night": ("02030b", "080b16", "14182b", "3a425b", "8c9eae", "e4edf3"),
    "black": ("030208", "08040a", "110917", "291320", "48182a", "843345"),
    "blackblue": ("02030a", "040a17", "10192b", "283957", "406889", "82d5fa"),
    "ember": ("040308", "0d080b", "2d171a", "644139", "be7351", "ffdfab"),
    "sun": ("050207", "140b11", "3e1c1c", "955436", "ffb968", "fff6d2"),
    "gold": ("11080c", "2f130f", "8a3b13", "d77822", "ffd65a", "ffffd0"),
    "bone": ("030310", "161221", "474053", "8f8999", "e3dddc", "ffffef"),
    "scar": ("030108", "120810", "32232f", "84606a", "e8ac93", "fffcee"),
    "emberdark": ("040208", "0c0609", "1b0c10", "321414", "602319", "ba5626"),
}


def focuspt(s, x, y, r, c, q=0.6, ratio=1.0, st=0):
    xx, yy = project(x, y)
    scale = p.C.m.z / max(0.001, p.SCALE)
    s.mark(xx, yy, scale * r, c, q, ratio, scale * st)


def alphaedge(a, dx, dy):
    # one-sided key light. Keep the outer boundary of an illustration clean.
    edge = shift_ch(a, dx, dy)
    return Ch.subtract(a, edge)
