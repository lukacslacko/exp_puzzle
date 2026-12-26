"""Crossed plates with 2^k returns per interface and k interfaces.

Each size has one repeated plate. Both files change with k. Lengths in mm.
"""
from functools import cached_property
from manifold3d import CrossSection
from .solid import block
from .cross import Cross
from .check import cross_check
from .moves import count


class OpenPlate(Cross):
    @property
    def length(self):
        # 12 mm of dovetail overlap even at opposite ends.
        return self.a+6

    @cached_property
    def base(self):
        l,w,r=self.length,self.width,self.rail
        def pair(bottom):
            bars=block((-5,5),(-r,r),(bottom,0))
            for y in (-r,r):
                bars+=block((-l,l),(y-5.5,y+5.5),(bottom,0))
            return self.sockets(bars)
        return pair(-6).translate((0,0,-8))+pair(-14).rotate((0,0,90))

    @cached_property
    def plate(self):
        plate=super().plate
        a,l=self.a,self.length
        # Both wings have a pentagonal opening. When printed on the
        # positive end the two upper faces rise at 45 degrees.
        start,end=a+6,self.rail-5.5
        mid=(start+end)/2
        corner=-l+6+(end-start)/2
        loop=[(l-6,start),(l-6,end),(corner,end),(-l+6,mid),(corner,start)]
        hole=CrossSection(loop).extrude(10).translate((0,0,-9))
        plate-=hole+hole.mirror((0,1,0))
        # Windows in the roof of the channel. The pin can be seen as
        # it passes the midpoint of each alternating short turn.
        for j in range(self.m):
            x,y=a-6*j-3,a if j%2 else -a
            plate-=block((x-1.6,x+1.6),(y-1.6,y+1.6),(-4,1))
        return plate


def design(k, ideal=False):
    assert k>=1
    return OpenPlate(2**k+1, 0 if ideal else .2, 0 if ideal else .4)


def run():
    for k in range(1,5):
        d=design(k)
        print(k,'interfaces',count(k+1,d.m),'steps',flush=True)
        for puzzle in (d,design(k,True)):
            cross_check(puzzle)
        d.export(f'scale-{k}')


if __name__=='__main__':
    run()
