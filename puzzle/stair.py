"""One-sided, all-cuboid guides. Local r and s swap on alternate layers."""
import json
from pathlib import Path
from dataclasses import dataclass
from functools import cached_property
from .solid import block, M, checked, write
from .check import check_sweep


def reflect(p):
    return p.transform([[0,1,0,0],[1,0,0,0],[0,0,1,0]])


@dataclass(frozen=True)
class Stair:
    fit: float=.20
    play: float=.40
    run: int=6
    pitch: int=8
    R: int=31
    L: int=21

    def guide(self,combined):
        c,d=self.fit,self.run
        t=(-self.L,self.L)
        bottom=-16+c if combined else -1
        # The long spine does two jobs at a transverse displacement 2d.
        return [
            (t,(0,2),(bottom,6)),
            (t,(0,2*d-c),(3,6)),
            (t,(2*d+2+c,2*d+4),(0,6))]

    @property
    def boxes(self):
        c,d,l,r=self.fit,self.run,self.L,self.R
        b=1.6+self.play
        deck=(-7.5,-3)
        t=(-l,l)
        w=r+4*d+4
        return [
            (t,(-14,w),(-3,0)),                           # roof
            (t,(-14,-9-b),deck),                         # sides
            (t,(9+b,w),deck),
            ((-l,-9-b),(-14,14),deck),                   # closed end
            ((-9+b,-3-b),(-9+b,14),deck),                # three comb teeth
            ((-3+b,3-b),(-14,9-b),deck),
            ((3+b,l),(-9+b,14),deck),
            ((d-1.6,d+1.6),(d-1.6,d+1.6),(0,4)),        # peg
            (t,(r+2+c,r+2*d+2),(-16+c,-13-c)),          # return lip
            *((x,(a+r+2*d,b+r+2*d),z) for x,(a,b),z in self.guide(True))]

    @cached_property
    def part(self):
        assert len(self.boxes)==12
        return sum((block(*b) for b in self.boxes),M())

    @cached_property
    def base(self):
        d,l,r=self.run,self.L,self.R
        lower=block((-16,68),(-12,68),(-12,-8))
        upper=block((-l,l),(0,2*d+4),(-8,0))
        for b in self.guide(False):
            lower+=block(*b).translate((d,r+d,-8))
            upper+=block(*b)
        return lower+reflect(upper.translate((2*d,r+2*d,0)))

    def place(self,i,q):
        if not i:return self.base
        p=self.part.translate((self.run*i+9-6*q,self.run*i,8*i))
        return p if i%2 else reflect(p)

    def verify(self):
        checked(self.part)
        checked(self.base)
        check_sweep(self.place(1,0),(-200,0,0),self.base,'first')
        check_sweep(self.place(2,0),(0,-200,0),self.base,'second')
        check_sweep(self.place(3,0),(-200,0,0),self.place(1,3),'two apart')
        # Layers three apart have a gap of at least two in Z.
        for j,g in enumerate((3,0,3)):
            check_sweep(self.place(1,0),(-18,0,0),self.place(2,j),'crossbar')
            check_sweep(self.place(2,j),(0,-6 if j<2 else -200,0),self.place(1,g),'riser')
            for wrong in (1.5,3-g):
                assert (self.place(1,wrong)^self.place(2,j+.5)).volume()>1
        print('Passed full sliding sweeps and blocked gates',self)

    def export(self):
        Path('docs/blocks.json').write_text(json.dumps(self.boxes)+'\n')
        write(self.base,'stair-stand')
        write(self.part,'stair-x',(0,-90,0))
        write(reflect(self.part),'stair-y',(90,0,0))


if __name__=='__main__':
    Stair(0,0).verify()
    stairs=Stair()
    stairs.verify()
    stairs.export()
