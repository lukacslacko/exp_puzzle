"""The two alternating dovetail chains and pin maze.

The plate at level i has top height 8*i. Its +X axis rotates by a
quarter turn each time. The frame supplies both initial pairs of rails.
"""
from dataclasses import dataclass
from functools import cached_property
from .solid import block, profile_yz, write, M


@dataclass(frozen=True)
class Cross:
    m: int = 3
    fit: float = .20   # extra female rail allowance in Y and in depth
    play: float = .40  # channel clearance on each side of the pin
    pitch: float = 8
    gap: float = .5
    pin: float = 1.6   # half-width

    def __post_init__(self):
        assert self.m >= 3 and self.m % 2
        assert self.pin + self.play < 3

    @property
    def a(self):
        return 3*self.m

    @property
    def length(self):
        return self.a + 9  # half length of dovetail

    @property
    def rail(self):
        return self.length + self.a + 8

    @property
    def width(self):
        return self.rail + 5.5

    def key(self, c=0.):
        # Female profile overshoots the open end caps. Cheeks are 1:2.
        d = self.length + (1 if c else 0)
        return profile_yz([(-3.2-c,-3-c),(3.2+c,-3-c),(1.7+c,0),
                           (1.7+c,1),(-1.7-c,1),(-1.7-c,0)],(-d,d))

    def sockets(self, part):
        for s in (-1, 1):
            part -= self.key(self.fit).translate((0,s*self.rail,0))
        return part

    @cached_property
    def base(self):
        l, w, h = self.length, self.width, self.pitch
        low = self.sockets(block((-l,l),(-w,w),(-6,0))).translate((0,0,-h))
        high = self.sockets(block((-l,l),(-w,w),(-6-h,0))).rotate((0,0,90))
        return low + high

    return_mm = 0

    @property
    def path(self):
        a = self.a
        pts = [(a,a)]
        for j in range(self.m):
            y = a-self.return_mm if j%2 else -a
            pts.extend([(a-6*j,y), (a-6*(j+1),y)])
        return pts + [(-self.length-2,-a)]

    @cached_property
    def plate(self):
        l, w, h, r = self.length, self.width, self.pitch, self.rail
        z = -h+self.gap
        p = block((-l,l),(-w,w),(z,0))
        for s in (-1,1):
            leg = block((-l,l),(-5.5,5.5),(-2*h+.45,z+1))
            tongue = self.key().translate((0,0,-2*h))
            p += (leg + tongue).translate((0,s*r,0))
        p = self.sockets(p)
        d = self.pin
        p += block((-d,d),(-d,d),(-1,4.5))
        b = d+self.play
        for (x,y),(u,v) in zip(self.path, self.path[1:]):
            p -= block((min(x,u)-b,max(x,u)+b), (min(y,v)-b,max(y,v)+b),
                       (z-1,z+4.65))
        return p

    def place(self, i, q):
        if i == 0:
            return self.base
        return self.plate.translate((6*q-self.a,0,self.pitch*i)).rotate((0,0,90*(i-1)))

    def export(self, label):
        write(self.base, label+'-stand')
        write(self.plate, label+'-plate', (0,90,0))


class MarkedCross(Cross):
    """Readable at either end. Only the outermost 0.6 mm of the cheeks changes."""
    depth = .6
    face = 15.55

    @cached_property
    def base(self):
        stand = super().base
        w = self.width
        # The two pairs of sockets lie at different heights.
        for side in (-1, 1):
            band = (w-self.depth, w+1) if side == 1 else (-w-1, -w+self.depth)
            stand -= block((-.8,.8),band,(-15,-7))
            stand -= block(band,(-.8,.8),(-15,1))
        return stand

    @cached_property
    def end_marks(self):
        # Coordinates in the end face. X grows toward the solid end.
        # Height t is measured DOWN from the deck. Cutting the two
        # faces from a common drawing mirrors the reading automatically.
        from manifold3d import CrossSection as CS
        a, h = self.a, self.face
        def rect(x, width, top, bottom):
            return CS.square((width,bottom-top)).translate((x-width/2,top))
        def dot(x, t, radius):
            return CS.circle(radius,24).translate((x,t))

        marks = rect(a,1.6,-1,h+1) + rect(a,5.4,3.5,5.1)
        marks += dot(-a,4.3,2.5)
        if self.return_mm:
            # Truncated points leave a printable flat at each tip.
            t = a-self.return_mm
            marks += CS([(t-1.5,-1),(t+1.5,-1),(t+1.5,0),
                         (t+.25,2.9),(t-.25,2.9),(t-1.5,0)])
        for j in range(1,self.m+1):
            x = a-6*j
            marks += rect(x,1.1,-1,3.5) + rect(x,1.1,h-3.2,h+1)
            # Gate j-1 reads the pin immediately below.
            if j%2:
                marks += dot(x+3,9.55,1.8)
            elif self.return_mm:
                marks += CS([(x+1,7.9),(x+5,7.9),(x+3.25,11.3),(x+2.75,11.3)])
            else:
                marks += rect(x+3,3.9,8.95,10.15) + rect(x+3,1.2,7.6,11.5)
        return marks

    @cached_property
    def plate(self):
        w = self.width
        cutter = self.end_marks.extrude(self.depth+1).rotate((-90,0,0)).translate((0,w-self.depth,0))
        return super().plate - cutter - cutter.mirror((0,1,0))


class ShortCross(MarkedCross):
    """Returning 3 mm short of home keeps the next lower pin captive."""
    return_mm = 3


if __name__ == '__main__':
    MarkedCross().export('cross')
    MarkedCross(5).export('five')
    for m in (3,5):
        write(ShortCross(m).plate,f'short-{m}-plate',(0,90,0))
