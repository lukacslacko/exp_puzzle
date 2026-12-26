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

    @property
    def path(self):
        a = self.a
        pts = [(a,a)]
        for j in range(self.m):
            y = a if j%2 else -a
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


if __name__ == '__main__':
    Cross().export('cross')
    Cross(5).export('five')
