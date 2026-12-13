"""人物与动作 ｜ 角色关键姿势、手脚接触点及动作弧线。"""

import paint as p
import random
from arms import A
from celluloid import dust, dyes, player, windline
from choreo import put
from dataclasses import replace
from district import hail
from figure import gojo_rig, loc, radianshort, sukuna_rig
from kinetics import coronaedge, strand
from lens import cel, plane
from math import cos, sin
from metropolis import citykeys, face4
from noir import WH
from paint import (
    add,
    angle,
    blade,
    cl,
    draw,
    fill,
    flare,
    glow,
    grad,
    ip,
    off,
    oval,
    polar,
    seg,
    sm,
    tr,
)
from pencil import slash
from performers import focuspt
from stride import L
from studio import minus, rot, times
from weather import halo, iceflare, sky, texturize


# 将衣领、骨盆、头部和四肢的画面坐标转换为人物局部坐标。见《工程说明》中的姿势表。
def blockpose(
    gojo,
    b,
    h,
    leftarm=None,
    rightarm=None,
    leftleg=None,
    rightleg=None,
    wind=0,
    lean=0,
    twist=0,
    seat=None,
    back=False,
    d=1,
    tail=None,
    **kw,
):
    # b is collar x/y, scale, yaw, pelvis x/y, belt inclination. h is center of
    # the cranium, roll, yaw and head scale. All control marks are on the camera page.
    x, y, z, v, x1, y1, bang = b
    xh, yh, ha, vh, hs = h
    aa = radianshort(angle((x, y), (x1, y1)) - 90) + lean

    def on(x0, y0):
        return loc((x0, y0), x, y, z, aa, d)

    hp = (*on(x1, y1), d * radianshort(bang - aa))
    hd = (*on(xh, yh), d * radianshort(ha - aa), hs)
    q = (gojo_rig if gojo else sukuna_rig)(
        x,
        y,
        z,
        aa,
        d,
        v,
        hp,
        hd,
        tilt=d * radianshort(twist - aa),
        wind=wind,
        seat=seat,
        back=back,
        face=2 if vh == 2 else 0,
        tail=tail,
        view=vh,
        **kw,
    )

    def arm(j, pt):
        if not pt:
            return q.arms[j]
        ex, ey, wx, wy, r, a, kind, lvl, *options = pt
        side, spread, foc, bend = (options + [0, None, 1, None][len(options) :])[:4]
        target = angle((ex, ey), (wx, wy)) + 90 if a is None else a
        toward = radianshort(target - angle((ex, ey), (wx, wy)) - 90)
        return A(
            *on(ex, ey),
            *on(wx, wy),
            r,
            d * toward,
            kind,
            lvl,
            side,
            spread,
            bend,
            foc=foc,
            shot=d * radianshort(target - aa),
        )

    def leg(j, pt):
        if not pt:
            return q.legs[j]
        kx, ky, fx, fy, a, *options = pt
        mag, flip, sk, front, sole = (options + [1, 0, 1, 0, 0][len(options) :])[:5]
        return L(*on(kx, ky), *on(fx, fy), d * radianshort(a - aa), mag, flip, sk, front, sole)

    return put(q, arms=(arm(0, leftarm), arm(1, rightarm)), legs=(leg(0, leftleg), leg(1, rightleg)))


# 由领口和骨盆的七元组、头部的五元组构造五条悟姿势。
def gojo_pose(*a, **kw):
    return blockpose(True, *a, **kw)


# 同一套坐标约定，用于宿傩的姿势。
def sukuna_pose(*a, **kw):
    return blockpose(False, *a, **kw)


def section(q, i, r=0):
    # i = arm slot. r = 0 entire arm, 1 upper arm, 2 forearm, 3 hand
    with q.canvas():
        q.arm(i, r)
        if r in (0, 1):
            q.shoulderblend(i)


def shiftarm(q, i, e=None, w=None, ang=None, hand=None, lvl=None):
    a = q.arms[i]
    ee = q.local(e) if e else a.e
    ww = q.local(w) if w else a.w
    v = radianshort(ang - q.a) * q.d if ang is not None else a.ang()
    b = replace(
        a,
        e=ee,
        w=ww,
        shot=v,
        tw=radianshort(v - angle(ee, ww) - 90),
        kind=hand or a.kind,
        z=a.z if lvl is None else lvl,
    )
    return put(q, arms=tuple(k if j != i else b for j, k in enumerate(q.arms)))


def bindhand(q, i, pt, ang=None, m=66, side=1, k=1, elbow=None, **kw):
    if kw:
        q = put(q, arms=tuple(replace(a, **kw) if j == i else a for j, a in enumerate(q.arms)))
    return q.aim(
        i,
        pt,
        None if ang is None else radianshort(ang - q.a) * q.d,
        m,
        side,
        k,
        None if elbow is None else q.local(elbow),
    )


def legpin(q, i, pt, a=0, knee=None, d=0, offset=(0, 0)):
    ls = list(q.legs)
    l = ls[i]
    f = minus(q.local(pt), rot(times(offset, l.r), (a - q.a) * q.d))
    knee = q.local(knee) if knee else l.knee
    ls[i] = replace(l, foot=f, angle=radianshort(a - q.a) * q.d, knee=knee, flip=d or l.flip)
    return put(q, legs=tuple(ls))


def keyact(s, q, **kw):
    opts = dict(
        key="tan",
        rim="fffbee",
        side=-1,
        edge=3.21,
        shade=0.04,
        blue=0.03 if q.is_gojo else 0.22,
        shine=0.94,
        gaze=0.49 if q.is_gojo else -0.55,
        op=0.82,
        pitch=0.16,
        fury=1.03,
        smile=0.21 if q.is_gojo else 0.24,
        mark=0 if q.is_gojo else 0.69,
        power=0.1 if q.is_gojo else 0.13,
    )
    opts.update(kw)
    return player(s, q, **opts)


def armcel(
    q, i, kind=2, key="tan", rim="fffbed", side=-1, edge=2.91, shade=0.04, opacity=1, extra=None
):
    with dyes(key, rim, side, edge, shade, opacity, shine=0.91):
        section(q, i, kind)
        if extra:
            extra()


def shreds(s, x, y, ang=0, number=32, k=1, seed=42, dist0=154, c="fff5cd", rev=1):
    rng = random.Random(seed)
    for j in range(number):
        amp = rng.uniform(0.51, 1.5)
        d = ang + rng.gauss(0, 31) * rev
        e = rng.uniform(0.16, 1.41)
        pt = add((x, y), polar(dist0 * 0.81 * e, d))
        a = add((x, y), polar(dist0 * 0.17 * e, d + 4))
        blade(a, pt, amp * 3.4, c, k * 0.91, amp * 1.61)
        if j % 6 == 1:
            q = ip(pt, a, 0.24)
            oval(*q, 3 * amp, 1.5 * amp, c, o=k)


def blastgust(s, pt, color="edffff", sz=1, energy=1, seed=451, debris=False):
    if energy < 0.009:
        return
    x, y = pt
    rd = random.Random(seed)
    with tr(x, y, sz):
        for j in range(37):
            phi = rd.uniform(-180, 180)
            r = rd.uniform(28, 98) * (1.53 - 0.85 * energy)
            a = polar(r, phi)
            b = polar(r * 2.4, phi + 1.91)
            blade(a, b, rd.uniform(0.8, 7.1), color, energy**2, 2.6)
            if j % 5 == 3:
                oval(*b, 4.1, 2.3, color, o=energy)
        glow(0, 0, 76, color, energy * 0.66)
        focuspt(s, 0, 0, 152, color, energy * 0.86, 0.87, 114)
    if debris:
        hail(s, pt, 31, (1.0 - energy) * 0.53, sz, seed, "asphalt", 120.0, 1.0, (-174, 142), 16)


def forcecurl(s, q, i, hue, sz=74, rev=1, k=1, seed=349, ang=0, trail=1, core="00101d"):
    if k < 0.01:
        return
    x, y = q.hand(i, 0, -49)
    elbow = q.limb(i)
    v = angle(elbow, (x, y)) if ang is None else ang
    a0 = q.arms[i].scale * q.s * (1 if q.is_gojo else 0.84)
    wt = cl(a0 / 1.21, 0.44, 3.3)
    g = sm(0.1, 1, k)
    scale = (sz / 97 + 0.87 * wt) * 0.525
    if trail > 0:
        with tr(x, y, scale, v, scale * rev):
            t = s.F
            p0 = 21 * cos(t * 0.43 + seed)
            b0 = 23 * sin(t * 0.57 + seed * 31)
            z = cl(trail, 0.23, 1.39)
            a = [
                (-432 * z, -15 - 1.63 * p0),
                (-385 * z, -51 - p0),
                (-335 * z, -49 + b0),
                (-288 * z, -12 + p0),
                (-216 * z, -21 + b0 * 0.8),
                (-223 * z, -54 - p0),
                (-174 * z, -79 - p0 * 0.54),
                (-144 * z, -71 + b0),
                (-123 * z, -31),
                (-61, -14),
                (-29, -31),
            ]
            strand(s, a, 14.3, hue, seed, k, 0.59, core, 0.85, 0.63)
            # an offshoot tears from the descending tongue
            b = [
                (-116 * z, -43),
                (-101 * z, -56 + p0 * 0.51),
                (-97 * z, -72 + p0 * 0.65),
                (-86 * z, -82),
                (-64 * z, -84 - p0 * 0.67),
                (-45 * z, -63 - b0),
                (-32 * z, -43),
            ]
            strand(s, b, 9.1, hue, seed + 8, k * 0.93, 0.47, core, 0.69, 0.87)
            for j in range(6):
                pt = off(a[2 + j], cos(t * 0.17 - j * 1.53) * 17, -9 + 31 * sin(t * 0.43 + j * 1.61))
                slash(off(pt, -(17 + 3.1 * j), 3.61), pt, -4.7, 1.83, core, 0.8 * k)
                slash(off(pt, -(21 + 3.1 * j), 2.0), off(pt, -3, -1), -5, 3.17, hue, 0.69 * k)
            if g > 0.6:
                slash(a[-2], off(a[-1], 5, -4), 15, 3.3, WH, k * 0.79)
    coronaedge(s, q, i, hue, k, 1.0 + 0.14 * cos(s.F * 0.5 + seed), seed)


def dragink(s, actor, dx, dy, a=0, n=2, opacity=0.23, key="asphalt", amount=1.61, lower=True):
    if opacity < 0.015:
        return
    # Colored smear behind the strong drawing, attached to angular displacement.
    for j in range(n, 0, -1):
        with cel(opacity / j, amount * j, tone=citykeys(key)):
            tmp = put(actor, x=actor.x + dx * j, y=actor.y + dy * j, a=actor.a + a * j)
            tmp.draw(lower=lower, gaze=0.33, power=0.12)


def bridgewall(s, x=-302, y=297, k=1, a=0, form=0, style="roof"):
    # Storefront and shaded sidewalk. The horizon is placed behind the upper body.
    ink, sill, mid, glass, light, bright = citykeys(style)
    with tr(x, y, k, a):
        for i in range(4):
            dx = 475 * i
            w = (472, 493, 461, 559)[i]
            h = 236
            with tr(dx, 0):
                if i == 2 or i == 0:
                    face4(
                        [(-2, -516), (w, -509), (w, h * 0.03), (1, 2)],
                        style,
                        86 + i,
                        11,
                        13,
                        i + 1,
                        0.11,
                        1,
                        2.0,
                    )
                draw(
                    [(-4, -236), (w, -232), (w, 1), (-4, 0)],
                    grad(0, -225, 34, 13, ink, glass, sill),
                    ink,
                    2.1,
                )
                if not i % 2:
                    for j in range(8):
                        xx = j * 58 + 2
                        draw(
                            [(xx, -197), (xx + 52, -196), (xx + 51, -9), (xx, -8)],
                            grad(xx, -192, xx + 52, -15, sill, mid, glass),
                            ink,
                            2.51,
                        )
                        seg(xx + 4, -179, xx + 4, -14, light, 2.1)
                        seg(xx + 14, -161, xx + 14, -67, bright, 1.57, 0.55)
                        seg(xx + 7, -41, xx + 47, -41, sill, 1.67)
                        seg(xx + 7, -117, xx + 35, -117, light, 2.52)
                        if j % 3 == 1:
                            seg(xx + 47, -138, xx + 48, -51, light, 5.61)
                    draw(
                        [(-11, -190), (-13, -229), (w, -233), (w, -199), (402, -187)],
                        grad(27, -229, 32, -187, mid, light, sill, ink),
                        ink,
                        3.11,
                    )
                else:
                    for j in range(12):
                        xx = j * 39
                        seg(xx, -213, xx, 0, mid, 3.61)
                        seg(xx + 17, -194, xx + 17, 0, ink, 3.11)
                        seg(xx + 24, -184, xx + 24, 0, light, 2.21)
                        for k0 in range(5):
                            seg(xx + 13, -57 - 37 * k0, xx + 33, -57 - 37 * k0, sill, 3)
                    for j in range(4):
                        xx = 60 + 115 * j
                        draw(
                            [(xx, -195), (xx + 33, -197), (xx + 34, 0), (xx, 1)],
                            grad(xx, -81, xx + 32, -83, light, glass, mid, ink),
                            ink,
                            1.63,
                        )
                seg(-6, 0, w + 1, 2, ink, 9)
                seg(1, -238, w, -235, bright, 4.3)
                for j in range(4):
                    xx = 31 + 128 * j
                    oval(xx, -131, 3.3, 3.3, bright)
                    glow(xx, -131, 22, "fffbdd", 0.23)


def underpass(s, dx=0, y=350, k=1, a=-1, blue=0, hard=1, stage=0):
    l = sm(0, 1, blue)
    s.base = "222537"
    with plane(s, 0):
        sky(
            s,
            ("4c6f86", "cbccbc", "9b9b93", "98a3ac", "fffde1"),
            sun=(33, -11, 532, 1.23),
            side=0.03,
            seed=281,
            mist=0.23,
        )
        with tr(dx * 0.29, y, 1.31, a * 0.61, 1.0):
            face4([(-412, -639), (323, -591), (341, 42), (-287, 81)], "day", 45, 13, 21, 3, 0)
            face4([(301, -627), (551, -709), (570, 48), (311, 54)], "street", 33, 9, 24, 2, 0)
            face4([(533, -612), (963, -621), (1001, 4), (562, 57)], "day", 11, 15, 19, 6, 0)
            face4([(951, -641), (1703, -666), (1671, 3), (986, 71)], "roof", 24, 13, 31, 5, 0)
        fill(
            grad(
                108,
                16,
                1276,
                268,
                ("fff9ed", 0.86),
                ("f3ecce", 0.43),
                ("756d56", 0.08),
                ("11141a", 0.04),
            )
        )
        fill("123349", 0.33 * l)
    with plane(s, 1):
        s.midblur = 1.23 + 1.16 * l
        with tr(dx * 0.63, y, 1, a):
            bridgewall(s, 536, -2, k, 0, stage, "roof" if blue < 0.49 else "glass")
            with tr(0, 0, 1):
                draw(
                    [(-1761, -4), (2410, -6), (2408, 1205), (-1761, 1218)],
                    grad(301, 9, 300, 531, "51575b", "28323b", "111b24", "0b131b"),
                )
                draw(
                    "M-1671 -37L408 -33 115 2 -1153 41Z",
                    grad(21, -67, 23, 43, "717467", "efe6ce", "53544f", "1c2530"),
                )
                draw(
                    "M530 -4L2059 1 2107 227 238 42 270 23Z",
                    grad(319, -6, 311, 168, "b7b29c", "e5dbc6", "918675", "544536", "1f2527"),
                )
                draw(
                    "M255 32L236 44 236 56 1868 223 1933 197 386 41Z",
                    grad(275, 39, 287, 89, "e6dfca", "9a937b", "c2b9a1", "312e2a", "1d2425"),
                )
                for j in range(12):
                    x0 = 496 + 133 * j
                    seg(x0, -11, x0 * 1.17 - 123, 43 + 0.097 * (x0 - 207), "343746", 1.43, 0.6)
                    seg(
                        x0,
                        58 + 0.074 * (x0 - 229),
                        x0 + 4,
                        57 + 0.103 * (x0 - 236),
                        "2e3032",
                        1.47,
                        0.63,
                    )
                for j in range(6):
                    seg(-1718, 43 + j * 43, 2131, 127 + j * 76, "060d15", 1.47, 0.37)
                seg(-776, 2, 1865, 296, "bf9747", 7.3, 0.51)
                seg(-712, 14, 1721, 289, "d9b13f", 1.51, 0.68)
                if blue > 0.04:
                    fill("0a2336", 0.41 * l)
            texturize(s, 0.42)
        if s.name in ("streets", "firsthook"):
            lift = 1 if s.name == "streets" else 1.31
            fill(
                grad(
                    -143,
                    79,
                    1084,
                    227,
                    ("fffaff", 0.41),
                    ("fffce4", 0.39),
                    ("ffedd3", 0.137),
                    ("fff2eb", 0),
                ),
                0.74 * lift,
            )
            draw(
                [(-53, 17), (1035, 44), (553, 261), (-53, 356)],
                grad(51, 163, 853, 67, ("fffdf8", 0.74), ("fffbed", 0)),
                o=0.57 * lift,
            )
            iceflare(s, 171, 119, 315, 0.43, "ffeecd", 522, 1, 0.48)
        halo(s, 37, 98, 732, "fff5df", 0.51 * hard, 0.86, 0.47 * hard)
        iceflare(s, -17, 348, 443, 0.36 * hard, "fff6dd", 465, 1, 0.21)


def airspeed(s, count=54, xdir=-1, k=0.37, ang=0, dust0=1, c="fffce5", spark=0, speed=1, seed=371):
    windline(s, count, 2.53 * speed, ang - 4.1, k, seed, c, (28, 173), 1.42)
    dust(
        s,
        136,
        seed + 1,
        0.83,
        1.71 * xdir * speed,
        0.53 * dust0,
        c,
        6.19,
        ang + 1.66,
        sparks=bool(spark),
    )
    for j in range(4):
        y = 244 + 137 * j
        x = (p.T * 103 * xdir + 457 * j) % 1560 - 100
        flare(x, y, 217, c, 0.21 * k, 1.26)
