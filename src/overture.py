"""画笔与空间 ｜ 按世界坐标对齐姿势。"""

from choreo import put


def align(q, pos, dest):
    return put(q, x=q.x + dest[0] - pos[0], y=q.y + dest[1] - pos[1])
