"""Two-centre rotary variant. The same side carries both pin and foot."""
from dataclasses import dataclass
from functools import cached_property
import numpy as np
from manifold3d import CrossSection as C, OpType
from .solid import M, write


def turn(a):
    return np.exp(1j*np.deg2rad(a))


def point(w):
    return float(w.real),float(w.imag)


def locus(u,v):
    """Upper peg (angle v) in lower coordinates (angle u)."""
    return (96-(48+35j)*turn(v))*turn(-u)


def moves():
    # Degrees. Three circular arcs about the hub and three offset arcs.
    return [(-12,-12),(12,-12),(12,-4),(-12,-4),(-12,4),(12,4),(12,22)]


def path():
    corners=moves()
    for (u,v),(x,y) in zip(corners,corners[1:]):
        for t in np.linspace(0,1,int(max(abs(u-x),abs(v-y))/1.0),endpoint=False):
            yield point(locus(u+t*(x-u),v+t*(y-v)))
    yield point(locus(*corners[-1]))


def arc(profile):
    return C(profile).revolve(240,104).rotate((0,0,-59))


@dataclass(frozen=True)
class Fan:
    fit: float=.24
    allowance: float=.40
    pin: float=1.6
    pitch: float=8.4
    gap: float=.60
    vents: bool=True

    @property
    def socket(self):
        c=self.fit
        return [(13.3+c,0),(14.8+c*1.5,-3-c),(8.2-c*1.5,-3-c),(9.7-c,0)]

    @cached_property
    def cutter(self):
        disc=C.circle(self.pin+self.allowance,48)
        stamps=[disc.translate(p) for p in path()]
        sweep=C.batch_boolean([C.batch_hull([a,b]) for a,b in zip(stamps,stamps[1:])],OpType.Add)
        return sweep.simplify(.008).extrude(5).translate((0,0,-4))

    @cached_property
    def blade(self):
        h=-2*self.pitch
        d=-self.pitch+self.gap
        p=arc([(6,h+.45),(9.7,h+.45),(9.7,h),(8.2,h-3),(14.8,h-3),
               (13.3,h),(13.3,h+.45),(17,h+.45),(17,d),(77,d),
               (77,0),*self.socket,(6,0)])
        if self.vents:
            # Rounded, fanned windows, kept away from the contact region.
            for lo,hi,r in [(-54,-36,40),(-29,-11,40),(-4,8,70),(14,26,70),(32,40,47)]:
                outline=[point(30*turn(lo+3)),point((r-3)*turn(lo+2)),
                         point((r-3)*turn(hi-2)),point(30*turn(hi-3))]
                aperture=C.hull_points(outline).offset(2.05,quality=32)
                p-=aperture.extrude(10).translate((0,0,-9))
        p+=M.cylinder(4.4,self.pin,quality=48).translate((48,35,d-3.9))
        return p-self.cutter

    @cached_property
    def base(self):
        bridge=C.batch_hull([C.circle(18,96).translate((x,0)) for x in (-48,48)])
        p=bridge.extrude(5).translate((0,0,-19))
        for sign in (-1,1):
            z=-self.pitch if sign<0 else 0
            hub=arc([(6,-15-z),(17,-15-z),(17,0),*self.socket,(6,0)])
            p+=hub.rotate((0,0,180 if sign>0 else 0)).translate((48*sign,0,z))
        return p

    def place(self,i,q):
        if not i:return self.base
        return self.blade.rotate((0,0,(0 if i%2 else 180)+q)).translate(
            (-48 if i%2 else 48,0,i*self.pitch))

    def export(self):
        write(self.base,'fan-stand')
        write(self.blade,'fan-blade',(180,0,0))


if __name__=='__main__':
    Fan().export()
