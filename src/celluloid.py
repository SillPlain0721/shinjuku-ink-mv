"""画笔与空间 ｜ 黑白底稿的分色、边缘光、眼神与蒙版。"""

import numpy as np
import paint as p
import random
import rotation as rotink
from PIL import Image as I, ImageChops as Ch
from choreo import put
from contextlib import contextmanager
from figure import gojo_rig, loc, sukuna_rig
from math import copysign, cos, sin
from overture import align
from paint import Canvas, cl, dist, ip, mix, oval, polar, rgb, seg, sm, tint
from performers import alphaedge, focuspt, gradebook
from scenery import BI, alpha, dye, fit
from studio import minus, point

washbook = {
    "snow": ("080a12", "1b191e", "766d66", "afa69b", "e5e0cf", "fffdf3"),
    "milk": ("050809", "171719", "4c5152", "979c94", "e6e7d8", "fffffa"),
    "bonewhite": ("030505", "10121a", "636563", "b2b5ae", "f2f3ec", "ffffff"),
    "sunlight": ("0a0b11", "222228", "6a6664", "bab2a3", "fbf6e8", "fffffe"),
    "shade": ("030509", "080d10", "293138", "525f60", "a9a69a", "e8e1cb"),
    "dusk": ("010209", "070914", "0d1829", "244365", "5787a7", "b7def5"),
    "vigil": ("020306", "0a0f14", "162638", "3a4d67", "798fad", "c5e3fc"),
    "backs": ("060810", "161d24", "424949", "9e9f97", "e2e0d2", "fff9e3"),
    "scarlet": ("020205", "10090c", "38131d", "794345", "c18071", "ffe2bc"),
    "crimson": ("030305", "090507", "26111c", "4a212d", "733535", "b1675b"),
    "carbon": ("020204", "050407", "060708", "0e1114", "242933", "5f6569"),
    "nightred": ("010003", "050407", "0e0c16", "231825", "4b313c", "9e6f65"),
    "nightblue": ("000103", "020305", "08090d", "10161c", "212e37", "56687a"),
    "steel": ("020407", "070b0f", "23333b", "485866", "9aadb2", "f4f5ed"),
    "sea": ("000102", "02070e", "0b2031", "245677", "70b4cd", "f4ffff"),
    "charcoal": ("010104", "050509", "0d0c11", "191a24", "353644", "635660"),
    "under": ("010002", "070206", "1a0f18", "39242f", "724853", "dfaca4"),
    "mirror": ("000002", "08070e", "172332", "313854", "6272a1", "bccef2"),
    "ultra": ("05030b", "0c0b18", "302744", "705b8a", "aa9dd0", "e1deff"),
    "cypress": ("030305", "0e0c11", "342c39", "705051", "ba9891", "fbe6da"),
    "pale": ("020409", "10121c", "65666c", "afa99e", "dad6c7", "fbf9ea"),
    "dayrim": ("010408", "0a1116", "414745", "70776e", "aea996", "ece8d9"),
    "amber": ("06030e", "1c0e17", "4f2530", "9b5e44", "ebac6a", "ffe9bc"),
    "sunset": ("0d0910", "29141e", "603539", "ae7360", "f3cba2", "fffae3"),
    "rooftop": ("00020a", "0b1117", "242d32", "404f56", "727e7b", "b0aca0"),
    "cloud": ("02060a", "0a1016", "2b424e", "5a879d", "adc7d7", "e8f9ff"),
    "lacquer": ("030106", "13090c", "371520", "722a31", "ce5b3a", "ffcd82"),
    "scorch": ("030106", "0f060d", "31121a", "69292a", "b05131", "e69863"),
    "silver": ("000106", "080a10", "45484c", "817e7d", "c9c1b7", "fff4da"),
    "sil": ("000000", "000104", "010207", "030407", "040811", "121111"),
}
gradebook.update(washbook)


def tones(k):
    return gradebook[k] if isinstance(k, str) else k


def gradekey(key1, key2, u):
    return tuple(tint(a, b, u) for a, b in zip(tones(key1), tones(key2)))


def detailink(source, ink0, shade=0.0, d=1, blue=0.0, tonal=None):
    if isinstance(ink0, str) and ink0.startswith("#"):
        return I.new("RGB", source.size, rgb(ink0[1:]))
    key = tones(ink0)
    result = dye(source, key)
    if blue > 0.015:
        # Cyan pigment is applied exclusively to marked locks. Ink and silver highlight remain.
        m = Ch.subtract(source.getchannel("B"), source.getchannel("R")).point(
            lambda v: round(255 * cl((v - 21) * 0.033) * blue)
        )
        t = ("03070e", "0b1621", "203452", "5378a1", "9bc7f7", "e0f3ff")
        c = dye(source, t)
        result.paste(c, mask=m)
    if shade > 0.001 or tonal:
        w, h = result.size
        x = np.linspace(-0.5, 0.5, 128, dtype="f")[None, :]
        y = np.linspace(-0.5, 0.5, 72, dtype="f")[:, None]
        if tonal:
            weights = tonal(x, y)
        else:
            weights = np.clip((0.43 - d * x + 0.49 * y + 0.67 * np.maximum(0, y)), 0, 1) * shade
        mask = I.fromarray(fit((weights + np.zeros((72, 128), "f")) * 255)).resize(result.size, BI)
        result.paste(rgb(key[0]), mask=mask)
    return result


@contextmanager
def dyes(key, rim=None, side=1, edge=1, shade=0.0, opacity=1, blue=0, tonal=None, shine=0.5):
    old = p.C
    buf = I.new("RGBA", old.im.size)
    p.C = Canvas(buf, old.m, old.org)
    try:
        yield
    finally:
        p.C = old
    rect = buf.getbbox()
    if rect and opacity > 0.003:
        x, y, r, b = rect
        frag = buf.crop(rect)
        a = frag.getchannel(3)
        result = detailink(frag, key, shade, side, blue, tonal)
        if edge > 0 and rim:
            # Silhouette picks up a key only on its lit contour. Suppress artificial
            # contour along the edges of the field of view.
            ir = round(edge * p.SCALE)
            if ir > 0:
                for frac, amount in ((1, cl(shine)), (0.53, min(1, shine * 1.32))):
                    dx = round(-side * ir * frac)
                    dy = round(ir * 0.54 * frac)
                    mask = alphaedge(a, dx, dy)
                    if not x and dx > 0:
                        mask.paste(0, (0, 0, min(mask.width, dx), mask.height))
                    if r == old.w and dx < 0:
                        mask.paste(0, (max(0, mask.width + dx), 0, mask.width, mask.height))
                    if not y and dy > 0:
                        mask.paste(0, (0, 0, mask.width, min(mask.height, dy)))
                    result.paste(
                        rgb(rim),
                        mask=mask if amount > 0.99 else mask.point(lambda v: round(v * amount)),
                    )
        result.putalpha(a)
        old.im.alpha_composite(alpha(result, opacity), (x, y))


def iris(s, q, gaze, op, fury, pitch, power, streak, narrow, protect=True):
    if q.faceangle == 2 or op < 0.069 or power < 0.01 or p.C.m.z / p.SCALE * q.s < 0.17:
        return
    active = []
    for i, (x, y) in enumerate(q.eyes(gaze, pitch)):
        if rotink.occlude(q, i):
            continue
        block = False
        if protect:
            for arm in q.arms:
                if not arm or arm.z < 3:
                    continue
                a = q.where(arm.e)
                b = q.where(arm.w)
                dx, dy = minus(b, a)
                ux, uy = minus((x, y), a)
                t = cl((ux * dx + uy * dy) / (dx * dx + dy * dy + 1.0e-5))
                if dist((x, y), ip(a, b, t)) < q.s * mix(30, 35 * arm.scale, t):
                    block = True
                X, Y = loc((x, y), *b, max(0.01, q.s * arm.scale), arm.ang() * q.d + q.a, q.d)
                if -134 < Y < 5 and abs(X) < 34:
                    block = True
        if block:
            return
        active.append((x, y))
    if not active:
        return
    rotink.glass(
        q,
        op,
        gaze,
        pitch,
        fury,
        narrow,
        min(0.99, 0.42 + power * 0.64),
        0.21 + s.vox * 0.33 + 0.17 * sin(s.t * 5),
    )
    for j, (x, y) in enumerate(active):
        c = "55e8ff" if q.is_gojo else "ff1231"
        r = q.s * q.headscale
        lum = cl(power - 0.24, 0.0, 1.8) * (0.78 + s.drum * 0.18 + 0.06 * sin(s.t * 8)) * cl(op * 1.72)
        focuspt(
            s, x, y, r * mix(34, 66, cl(power)), c, lum, 0.75, r * (streak if not j else streak * 0.73)
        )


def player(
    s,
    q,
    key="pale",
    rim=None,
    side=1,
    edge=1.45,
    shade=0.0,
    body=True,
    opacity=1,
    blue=None,
    gaze=0.1,
    op=0.85,
    smile=0.05,
    fury=0.62,
    say=0,
    pitch=0,
    power=0.35,
    mark=0.0,
    extra=None,
    eyes=True,
    omit=(),
    fringe=0,
    highkey=False,
    narrow=0.82,
    streak=0,
    headonly=False,
    tonal=None,
    shine=0.68,
    noface=False,
):
    blue = 0.0
    if q.is_gojo and q.view != None and 0.54 < abs(q.view) < 0.74:
        q = put(q, view=copysign(mix(0.54, 0.74, sm(0.54, 0.74, abs(q.view))), q.view))
    p.highkey = highkey
    p.fringe = fringe
    if p.C.m.z * q.s * q.headscale > 5.2:
        p.macroeye = True
    arg = dict(gaze=gaze, op=op, smile=smile, fury=fury, say=say, pitch=pitch, power=power, mark=mark)
    with dyes(key, rim, side, edge, shade, opacity, blue, tonal, shine):
        if headonly:
            with q.canvas():
                q.faceart(**arg)
        else:
            q.draw(lower=body, omit=omit, noface=noface, **arg)
        if extra:
            extra(q)
    if eyes and opacity > 0.47 and not noface:
        iris(s, q, gaze, op, fury, pitch, power, streak, narrow, not bool(omit))
    p.highkey = False
    p.fringe = 0
    p.macroeye = False
    return q


def castface(
    s,
    gojo,
    x,
    y,
    z,
    a=0,
    view=0,
    d=1,
    torso=0.0,
    wind=0,
    rag=0,
    coat=0,
    ar=None,
    headtilt=None,
    back=False,
    turn=None,
    **kw,
):
    # Face center and head-space size are independent of the drop of the shoulders.
    m = 0.633 if gojo else 0.769
    k = z / m
    t = headtilt if headtilt != None else a * 0.27
    dr = d * (a - t)
    q = (gojo_rig if gojo else sukuna_rig)(
        0,
        0,
        k,
        t,
        d,
        torso,
        head=(16 * view if turn == None else turn, -99 if gojo else -108, dr),
        view=view,
        wind=wind,
        rag=rag,
        coat=coat,
        arms=ar,
        back=back,
        face=0 if not back or view != 2 else 2,
    )
    q = align(q, q.skull(), (x, y))
    return player(s, q, body=False, **kw)


def windline(
    s, n=56, speed=1, angle0=-21, opacity=0.45, seed=1, hue="f5fbff", span=(4, 42), wide=1.3, clock=None
):
    rd = random.Random(seed)
    tt = p.T if clock is None else clock
    cs, sn = polar(speed, angle0)
    for j in range(n):
        z = rd.uniform(0.12, 1.3)
        dx = (rd.uniform(-340, 1700) + cs * z * tt * 822) % 1938 - 329
        dy = (rd.uniform(-320, 1130) + sn * z * tt * 822) % 1235 - 274
        k = rd.uniform(*span) * (z + 0.18)
        w = rd.uniform(0.38, 2.45) * wide * z
        if -k - 50 < dx < 1330 + k and -k - 40 < dy < 760 + k:
            seg(
                dx,
                dy,
                *point((dx, dy), k, angle0 + rd.uniform(-7, 6)),
                hue,
                w,
                rd.uniform(0.21, 1.0) * opacity,
            )


def dust(
    s,
    n=160,
    seed=7,
    ratio=1,
    speed=1,
    opacity=0.66,
    hue="ffffff",
    long=0,
    dir=-23,
    clock=None,
    sparks=False,
):
    rd = random.Random(seed)
    tm = p.T if clock is None else clock
    for j in range(n):
        z = rd.uniform(0.13, 1.28)
        r = rd.uniform(0.31, 1.72) * z * ratio
        vx, vy = polar(speed * rd.uniform(16, 126) * z, dir + rd.uniform(-19, 21))
        x = (rd.uniform(-211, 1554) + tm * vx + 9 * cos(tm * 3 + 56 * j)) % 1720 - 220
        y = (rd.uniform(-266, 943) + tm * vy + 9 * sin(tm * 2 + 83 * j)) % 1120 - 200
        al = opacity * rd.uniform(0.15, 0.96) * (0.77 + 0.23 * cos(tm * 5 + 12 * j))
        if -r - 30 < x < 1310 + r and -r - 30 < y < 750 + r and al > 0.02:
            if long:
                seg(
                    x,
                    y,
                    *point((x, y), long * rd.uniform(0.41, 1.71) * r, dir + rd.uniform(-25, 25)),
                    hue,
                    max(0.51, r * 1.21),
                    al,
                )
            else:
                oval(x, y, r, r * (0.71 + 0.32 * cos(tm * 5 + j * 6)), hue, o=al)
            if sparks and r > 0.91 and j % 3 == 1:
                focuspt(s, x, y, r * 16, hue, al * 0.69, 0.93, 0)
