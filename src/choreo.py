"""人物与动作 ｜ 全身姿势的分段插值，控制手腕、落脚和衣摆节奏。"""

import paint as p
from arms import Arm
from dataclasses import fields, replace
from figure import Fighter, radianshort
from math import hypot, sqrt
from paint import angle, cl, mix, off, smooth
from stride import Leg
from studio import minus

# Transitions operate on a whole key drawing. Separate clocks for the wrists,
# leading foot and loose costume elements keep the line of action continuous.
_DISCRETE = {"kind", "flip", "z", "d", "front", "sole", "back", "is_gojo", "face", "pole"}


# 对连续属性做 Hermite 插值，手型、遮挡次序等离散属性在中点换档。
def hermite_mixer(v, t, flow):
    n = len(v)
    if n == 2 or t <= v[0]:
        return v[1], None
    if t >= v[-2]:
        return v[-1], None
    for i in range(2, n, 2):
        if t > v[i]:
            continue
        a, b = v[i - 2], v[i]
        aa = v[max(0, i - 4)]
        bb = v[min(i + 2, n - 2)]
        u = (t - a) / (b - a)
        e = smooth(u)
        u0 = flow * (b - a) / (b - aa) * u * (1 - u) ** 2 if a != aa else 0.0
        u1 = -flow * (b - a) / (bb - a) * u * u * (1 - u) if b != bb else 0.0
        p0, p1, p2, p3 = v[max(1, i - 3)], v[i - 1], v[i + 1], v[min(n - 1, i + 3)]

        def interpolate(x, y, z, w, attr=""):
            fn = y if u < 0.5 else z
            if attr in _DISCRETE or y is None or z is None or type(y) in (str, bool):
                return fn
            if x is None:
                x = y
            if w is None:
                w = z
            if type(y) in (Leg, Arm, Fighter):
                return type(y)(
                    **{
                        f.name: interpolate(
                            getattr(x, f.name),
                            getattr(y, f.name),
                            getattr(z, f.name),
                            getattr(w, f.name),
                            f.name,
                        )
                        for f in fields(y)
                    }
                )
            if isinstance(y, (tuple, list)):
                if not isinstance(z, (tuple, list)):
                    return fn
                if not isinstance(x, (tuple, list)):
                    x = y
                if not isinstance(w, (tuple, list)):
                    w = z
                return tuple(
                    interpolate(*a, attr="angle" if k == 2 and attr in ("head", "hip") else "")
                    for k, a in enumerate(zip(x, y, z, w))
                )
            if type(y) in (int, float):
                if type(z) not in (int, float):
                    return fn
                if type(x) not in (int, float):
                    x = y
                if type(w) not in (int, float):
                    w = z
                if attr in ("shot", "tw", "angle", "tilt", "a"):
                    x = y + radianshort(x - y)
                    w = z + radianshort(w - z)
                    delta = radianshort(z - y)
                    w = y + delta + (w - z)
                    z = y + delta
                return mix(y, z, e) + (z - x) * u0 + (w - y) * u1
            return fn

        return interpolate(p0, p1, p2, p3), interpolate


def interp(*v, f=None, flow=0.84):
    return hermite_mixer(v, p.F if f is None else f, flow)[0]


def pose(*v, f=None, flow=0.84, drag=0.0, delay=(0, 0), swivel=0, arc=0, step=0, lead=0, legs=0):
    t = p.F if f is None else f
    if step:
        t = mix(t, t - t % 2, step)
    fg = interp(*v, f=t, flow=flow)
    if drag or swivel or arc or delay != (0, 0) or lead or legs:
        changes = {}
        if drag:
            b = interp(*v, f=t - drag, flow=flow)
            changes.update(wind=b.wind, lift=b.lift)
        if lead:
            b = interp(*v, f=t + lead, flow=flow)
            changes.update(head=b.head, turn=b.turn)
        if legs:
            changes.update(legs=interp(*v, f=t - legs, flow=flow).legs)
        if swivel or arc or delay != (0, 0):
            arms = list(fg.arms)
            for j in range(2):
                if arms[j] is None:
                    continue
                far = interp(*v, f=t - delay[j], flow=flow).arms[j]
                old = interp(*v, f=t - delay[j] - 0.51, flow=flow).arms[j]
                new = interp(*v, f=t - delay[j] + 0.51, flow=flow).arms[j]
                if not far or not old or not new:
                    continue
                d = minus(new.w, old.w)
                addY = cl(arc * sqrt(hypot(*d)), -51, 51)
                tw0 = swivel * radianshort(angle(old.e, old.w) - angle(new.e, new.w))
                arms[j] = replace(far, w=off(far.w, 0, -addY), tw=far.tw + cl(tw0, -17, 17))
            changes["arms"] = tuple(arms)
        fg = replace(fg, **changes)
    return fg


def put(fg, x=None, y=None, s=None, a=None, **kw):
    return replace(
        fg,
        x=fg.x if x is None else x,
        y=fg.y if y is None else y,
        s=fg.s if s is None else s,
        a=fg.a if a is None else a,
        **kw,
    )


def change(items, i, value):
    return tuple(value if j == i else x for j, x in enumerate(items))


def newarm(fg, i, v=None, **kw):
    return replace(fg, arms=change(fg.arms, i, replace(v or fg.arms[i], **kw)))
