"""人物与动作 ｜ 五条悟与宿傩共用的姿势、关节约束和身体遮挡顺序。"""

import paint as p
import rotation as rotink
from arms import A, joint, putarm
from dataclasses import dataclass, replace
from jersey import deltoidlink, gojo_jersey
from paint import Matrix, angle, cl, draw, grad, ip, polar, tr
from pencil import D140, D220, D64, DARK, framevisible
from sinew import braid, tension
from stride import L, putleg
from studio import applyxy, minus, project, rot, times
from waist import belt_yoke, obi


def radianshort(t):
    return (t + 180) % 360 - 180


def loc(a, x, y, s=1, ang=0, d=1):
    x1, y1 = rot((a[0] - x, a[1] - y), -ang)
    return x1 * d / s, y1 / s


def invtrans(a, x, y, ang):
    return rot((a[0] - x, a[1] - y), -ang)


# 共用姿势表。is_gojo 为真时画五条悟，为假时画宿傩。q 表示转身幅度，d 表示朝向。
@dataclass
class Fighter:
    is_gojo: bool = True
    x: float = 640
    y: float = 311
    s: float = 1
    a: float = 0
    d: int = 1
    q: float = 0.16
    hip: tuple = (0, 245, 0)
    head: tuple = (0, -99, -5, 1)
    arms: tuple = None
    legs: tuple = None
    tilt: float = 0.0
    wind: float = 0.0
    back: bool = False
    face: int = None
    lift: float = 0.0
    rag: float = 0.0
    turn: float = None
    seat: float = None
    tail: object = None
    far: float = 0.88
    wide: float = 1.0
    depth: float = 1.0
    coat: float = 0.0
    view: float = None
    dip: float = 0.0
    pole: int = None
    depthlow: float = 1.0

    def __post_init__(self):
        if len(self.head) < 4:
            self.head = (*self.head, 1.0)
        if len(self.hip) < 3:
            self.hip = (*self.hip, 0.0)
        if self.arms is None:
            self.arms = (
                (A(-151, 148, -147, 292, 1.0, -7, "drop", 2), A(142, 136, 149, 269, 0.92, 8, "fist", 0))
                if self.is_gojo
                else (
                    A(-125, 136, -171, 269, 1, -10, "drop", 2),
                    A(116, 138, 169, 256, 0.96, 9, "drop", 0),
                )
            )
        if self.legs is None:
            self.legs = (
                (L(-105, 473, -141, 670, 0, 1, -1, 1, 0), L(116, 448, 180, 655, 0, 0.97, 1, 0.99, 0))
                if self.is_gojo
                else (L(-50, 437, -42, 652, 0.5, 1, -1), L(64, 440, 91, 643, 1, 0.95, 1))
            )

    @property
    def yaw(self):
        return cl(self.q, -1.0, 1.0)

    @property
    def seaturn(self):
        return cl(self.q * 0.71 if self.seat is None else self.seat, -1, 1)

    @property
    def yscale(self):
        return 245 if self.is_gojo else 227

    @property
    def headscale(self):
        return self.head[3] * (0.633 if self.is_gojo else 0.662)

    @property
    def qa(self):
        return cl((self.q if self.turn is None else self.turn), -1, 1)

    @property
    def faceangle(self):
        return self.face if self.face is not None else (2 if self.back else 0)

    @property
    def fararm(self):
        return int(self.q >= 0) if not self.back else int(self.q < 0)

    @property
    def nearleg(self):
        return int(self.seaturn < 0) if not self.back else int(self.seaturn >= 0)

    def where(self, u):
        return applyxy(u, self.x, self.y, self.s * self.d, self.a, self.s)

    def local(self, u):
        return loc(u, self.x, self.y, self.s, self.a, self.d)

    def image(self, u):
        return project(*self.where(u))

    def canvas(self):
        return tr(self.x, self.y, self.s * self.d, self.a, self.s)

    def shoulder(self, i):
        m = i * 2 - 1
        q = (1 - abs(self.yaw) ** 1.72 * 0.79) * self.wide
        offy = (4.0 - 8 * m * self.yaw) if self.is_gojo else (3.0 - 6 * m * self.yaw)
        return rot((m * q * (104.5 if self.is_gojo else 99), offy), self.tilt)

    def top(self, i):
        return self.where(self.shoulder(i))

    def legroot(self, i):
        return applyxy(
            (
                (i * 2 - 1) * (1 - 0.53 * abs(self.seaturn) ** 1.23) * (51 if self.is_gojo else 48),
                17 if self.is_gojo else 15,
            ),
            *self.hip[:2],
            1,
            self.hip[2],
        )

    def topR(self, i):
        if i == self.fararm:
            return 1 - (1 - self.far) * (0.32 + 0.68 * abs(self.yaw))
        return 1 + 0.16 * abs(self.yaw)

    def hand(self, i, x=0, y=-72):
        v = self.arms[i]
        side = (
            v.flip
            if v.flip
            else (i * 2 - 1) * (-1 if v.kind in ("punch", "drop", "guard", "reach", "back") else 1)
        )
        return self.where(
            applyxy((x * side, y), *v.w, v.scale * (1 if self.is_gojo else 0.94), v.ang())
        )

    def wrist(self, i):
        return self.where(self.arms[i].w)

    def limb(self, i):
        return self.where(self.arms[i].e)

    def sole(self, i, x=0, y=41):
        v = self.legs[i]
        return self.where(applyxy((x * (v.flip or (2 * i - 1)), y), *v.foot, v.r, v.angle))

    def skull(self, x=0, y=0):
        a, b, j, h = self.head
        return self.where(applyxy((x, y), a, b, self.headscale, j))

    def eyes(self, gaze=0, pitch=0):
        return rotink.pupil(self, gaze, pitch)

    def fixfoot(self, i, anchor, x=0, y=41, world=0, side=None, l1=218, l2=209, k=1):
        Ls = list(self.legs)
        leg = Ls[i]
        f = minus(
            self.local(anchor),
            rot(
                (x * (leg.flip or 2 * i - 1) * leg.r, y * leg.r),
                leg.angle if not world else -self.a * self.d,
            ),
        )
        knee = joint(self.legroot(i), f, l1, l2, side or (1 - 2 * i), k)
        Ls[i] = replace(leg, foot=f, knee=knee, angle=leg.angle if not world else -self.a * self.d)
        return replace(self, legs=tuple(Ls))

    def aim(self, i, target, ang=None, length=79, side=1, k=1, elbow=None, focus=None):
        vec = list(self.arms)
        arm = vec[i]
        b = self.shoulder(i)
        pt = self.local(target)
        v = angle(b, pt) + 90 if ang == None else ang
        s = arm.scale * (1 if self.is_gojo else 0.94)
        w = minus(pt, rot((0, -s * length), v))
        if elbow is None:
            e = joint(b, w, 155 if self.is_gojo else 143, 147, side, k)
        else:
            e = elbow
        vec[i] = replace(
            arm,
            w=w,
            e=e,
            shot=v,
            tw=radianshort(v - angle(e, w) - 90),
            focus=arm.focus if focus is None else focus,
        )
        return replace(self, arms=tuple(vec))

    def matrix(self):
        u = polar(self.wide * (1 - 0.295 * abs(self.yaw) ** 1.47), self.tilt)
        # separate foreshortening at the belt and slight taper of the receding side
        L = cl(self.depthlow * (1 + 0.19 * (abs(self.yaw) - abs(self.seaturn))), 0.61, 1.49)
        r = 1 / L
        v = times(self.hip, r / self.yscale)
        return Matrix(
            u[0],
            v[0],
            0,
            u[1],
            v[1],
            0,
            -self.yaw * 0.00031 if self.back else self.yaw * 0.00031,
            (r - 1) / self.yscale,
            1,
        )

    def arm(self, i, seg=0):
        v = self.arms[i]
        if v is None:
            return
        putarm(self.shoulder(i), v, self.is_gojo, 2 * i - 1, self.topR(i), self.wind, seg)

    def showarm(self, i, seg=0):
        with self.canvas():
            self.arm(i, seg)

    def leg(self, i, frag=0):
        putleg(
            self.legroot(i),
            self.legs[i],
            i * 2 - 1,
            self.is_gojo,
            1 if i == self.nearleg else 0.96,
            frag,
        )

    def knees(self):
        return [invtrans(self.legs[i].knee, *self.hip) for i in range(2)]

    def low(self, stage=0):
        if not self.is_gojo and p.F >= 2629 and stage in (0, 2) and framevisible(*self.hip[:2], 920):
            from celluloid import dyes

            with dyes(("010109", "0a0a12", "111017", "242231", "413e49", "605968"), shade=0.0, edge=0):
                self.lower_half(stage)
        else:
            self.lower_half(stage)

    def lower_half(self, stage):
        if not framevisible(*self.hip[:2], 920):
            return
        h = self.hip
        n = self.nearleg
        far = 1 - n
        q = self.seaturn
        if stage == 0:
            with tr(*h[:2], 1, h[2]):
                draw(
                    "M-82 -33L-104 -3 -109 31 -76 68 -40 77 -18 74 0 78 33 71 63 71 105 28 95 -11 83 -35Z",
                    grad(-74, 6, 56, 66, D140, D220, D140, D64),
                    DARK,
                    2.23,
                )
            for i in (far, n):
                if self.legs[i].front == 0:
                    self.leg(i)
            with tr(*h[:2], 1, h[2]):
                belt_yoke(q, self.back)
        elif stage == 1:
            with tr(*h[:2], 1, h[2]):
                if self.is_gojo:
                    from regalia import sash

                    sash(q, self.wind, self.back)
                else:
                    from regalia import hem

                    obi(q, self.back)
                    hem(q, self.back, self.wind, self.rag)
            for i in (far, n):
                if self.legs[i].front == 1:
                    self.leg(i)
        elif stage == 2:
            for i in (far, n):
                if self.legs[i].front >= 2:
                    self.leg(i)

    def trunk(self):
        if not framevisible(*ip((0, 0), self.hip, 0.43), 324):
            return
        with tr():
            p.C.concat(self.matrix())
            if self.is_gojo:
                gojo_jersey(self.yaw, self.back, self.rag)
                braid(self)
            else:
                from regalia import habit

                habit(self)

    def shoulderblend(self, i):
        v = self.arms[i]
        if v is None:
            return
        u = self.shoulder(i)
        r = self.topR(i)
        d = 2 * i - 1
        if not framevisible(*u, 113 * r):
            return
        if self.is_gojo:
            if i != self.fararm or abs(self.yaw) < 0.62:
                deltoidlink(d, u, v, r, self.yaw, self.back)
        else:
            if i != self.fararm or abs(self.yaw) < 0.41:
                from regalia import seam

                seam(self, u, v, r, d)
        if i != self.fararm or abs(self.yaw) < 0.32:
            tension(self, u, v, r, d)

    def collar(self):
        if not framevisible(0, -25, 241):
            return
        from regalia import collar

        collar(self)

    def faceart(
        self, gaze=0.34, op=1, fury=0.7, say=0, hurt=None, pitch=0, power=0.78, smile=0.6, mark=1
    ):
        x, y, a, _ = self.head
        s = self.headscale
        if not framevisible(x, y, s * 257):
            return
        with tr(x, y, s, a):
            if self.faceangle == 2:
                import locks7

                locks7.rear(
                    self.is_gojo, self.wind, pitch + self.dip, self.qa, -1 if self.qa < 0 else 1
                )
            else:
                import inkhead

                inkhead.head(
                    self, gaze, op, fury, say, self.rag if hurt is None else hurt, pitch, power, smile
                )

    def draw(self, lower=True, noface=False, omit=(), **facekw):
        with self.canvas():
            front = lambda i: self.arms[i].z if self.arms[i] is not None else -99
            order = sorted(
                (
                    i
                    for i in [self.fararm, 1 - self.fararm]
                    if i not in omit and self.arms[i] is not None
                ),
                key=front,
            )
            if self.coat:
                from mantle import cape

                cape(self, 0)
            elif not self.is_gojo and 495 <= p.F < 1070:
                from regalia import haori

                haori(self, 0)
            for i in order:
                if front(i) < 0:
                    self.arm(i)
            if lower:
                self.low()
            for i in order:
                if front(i) == 0:
                    self.arm(i)
                if front(i) == 1:
                    self.arm(i, 1)
            self.trunk()
            if lower:
                self.low(1)
            for i in order:
                if front(i) >= 2:
                    self.arm(i, 1)
                self.shoulderblend(i)
            self.collar()
            if self.coat:
                cape(self, 1)
            elif not self.is_gojo and 495 <= p.F < 1070:
                haori(self, 1)
            for i in order:
                if front(i) == 1 or front(i) == 2:
                    self.arm(i, 2)
            if not noface:
                self.faceart(**facekw)
            if lower:
                self.low(2)
            for i in order:
                if front(i) >= 3:
                    self.arm(i, 2)
        return self


def gojo_rig(
    x=640,
    y=310,
    s=1,
    a=0,
    d=1,
    q=0.16,
    hip=(0, 245, 0),
    head=(0, -99, -4),
    arms=None,
    legs=None,
    tilt=0,
    wind=0,
    back=False,
    **kw,
):
    return Fighter(True, x, y, s, a, d, q, hip, head, arms, legs, tilt, wind, back, **kw)


def sukuna_rig(
    x=640,
    y=310,
    s=1,
    a=0,
    d=1,
    q=-0.23,
    hip=(0, 227, 0),
    head=(0, -108, 3),
    arms=None,
    legs=None,
    tilt=0,
    wind=0,
    back=False,
    **kw,
):
    return Fighter(False, x, y, s, a, d, q, hip, head, arms, legs, tilt, wind, back, **kw)
