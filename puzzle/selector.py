"""One fixed pair of meshes with a choice of 3, 5, 9 (or 17) sections.

Every pin in the stack selects the SAME channel, by setting the centres
in the matching interval before inserting. All coordinates in mm.
"""
from functools import cached_property
from dataclasses import dataclass
from fractions import Fraction
from manifold3d import CrossSection
from .solid import block,checked
from .check import check_sweep
from .scale import OpenPlate
from .moves import count,bfs,solution


def sections(k):
    return 2**k+1


@dataclass(frozen=True)
class Selector(OpenPlate):
    compact:bool=True
    play:float=.25

    @property
    def zones(self):
        if self.compact:
            return ((-30,-21),(-16.5,-1.5),(3,30))
        return ((-52,-43.75),(-40.25,-26.5),(-23,1.75),(5.25,52))

    @property
    def length(self):
        return 36 if self.compact else 58

    @property
    def rail(self):
        return 73 if self.compact else 117

    @property
    def dx(self):
        return .75 if self.compact else .625

    @property
    def dy(self):
        return 1.25 if self.compact else 1

    @property
    def step(self):
        return 3 if self.compact else 2.75

    @property
    def stem(self):
        return 'selector' if self.compact else 'selector-4'

    def offset(self,k,q):
        return self.zones[k-1][0]+self.step*q

    def track(self,k):
        lo,hi=self.zones[k-1]
        path=[(-lo,-lo)]
        for j in range(sections(k)):
            y=-lo if j%2 else -hi
            path.extend([(-self.offset(k,j),y),(-self.offset(k,j+1),y)])
        return path+[(-self.length-3,-hi)]

    @cached_property
    def plate(self):
        l,w,h,r=self.length,self.width,self.pitch,self.rail
        z=-h+self.gap
        plate=block((-l,l),(-w,w),(z,0))
        for sign in (-1,1):
            leg=block((-l,l),(-5.5,5.5),(-2*h+.45,z+1))
            plate+=(leg+self.key().translate((0,0,-2*h))).translate((0,sign*r,0))
        plate=self.sockets(plate)
        plate+=block((-self.dy,self.dy),(-self.dx,self.dx),(-1,3.35))
        # Pentagonal openings expose the orientation of each plate.
        for sign in (-1,1):
            start=self.zones[-1][1]+5
            edge=r-5.5
            mid=(start+edge)/2
            corner=-l+6+(edge-start)/2
            path=[(l-6,start),(l-6,edge),(corner,edge),(-l+6,mid),(corner,start)]
            hole=CrossSection(path).extrude(10).translate((0,0,-9))
            plate-=hole if sign>0 else hole.mirror((0,1,0))
        dx=self.dx+self.play
        dy=self.dy+self.play
        for k in range(1,len(self.zones)+1):
            path=self.track(k)
            for (x,y),(u,v) in zip(path,path[1:]):
                plate-=block((min(x,u)-dx,max(x,u)+dx),(min(y,v)-dy,max(y,v)+dy),(z-1,z+3.75))
            for j in range(sections(k)):
                x,y=path[2*j+1]
                mid=(path[2*j+2][0]+x)/2
                plate-=block((mid-.625,mid+.625),(y-.875,y+.875),(-5,1))
        return plate

    def place_at(self,i,u):
        if not i:return self.base
        return self.plate.translate((u,0,8*i)).rotate((0,0,90*(i-1)))

    def test(self):
        checked(self.base)
        checked(self.plate)
        far=4*self.width
        # The stand holds the first two levels, then each plate
        # holds the one two levels above. Cover ALL possible overlaps.
        a=self.zones[0][0]
        for i,d in ((1,(far,0,0)),(2,(0,far,0))):
            check_sweep(self.place_at(i,a),d,self.base,'stand')
        check_sweep(self.place_at(3,a),(-far,0,0),self.place_at(1,a),'paired rails')
        for k,(lo,hi) in enumerate(self.zones,1):
            m=sections(k)
            assert m*self.step==hi-lo
            lower=lambda t:self.place_at(1,t)
            upper=lambda t:self.place_at(2,t)
            for j in range(m):
                x=self.offset(k,j)
                check_sweep(lower(lo),(hi-lo,0,0),upper(x),'lower sweep')
                required=lo if j%2 else hi
                check_sweep(upper(x),(0,self.step if j+1<m else far,0),lower(required),'rise')
                for wrong in ((lo+hi)/2,hi if j%2 else lo):
                    assert (upper(x+self.step/2)^lower(wrong)).volume()>.05
                for wall in (lo-2,hi+2):
                    assert (upper(x)^lower(wall)).volume()>.05
            print('Passed',k,m,'sections',self.step,'mm',flush=True)


def ideal_interval(k):
    """Infinite tail after the four larger tracks. Endpoints are rational."""
    assert k>=1
    if k<=4:return tuple(map(Fraction,Selector(compact=False).zones[k-1]))
    a=Fraction(-26)+Fraction(8,k-1)
    return a,a+Fraction(4,k*(k-1))


def run():
    for k in range(1,5):
        n,m=k+1,sections(k)
        assert count(n,m)==bfs(n,m)+k
        # Count distinct pre-removal switch states without assuming that
        # all combinations of station coordinates are feasible.
        pos=[0]*n
        seen={tuple(pos)}
        for i,t in solution(n,m):
            if t=='out':break
            pos[i]=t
            assert tuple(pos) not in seen
            seen.add(tuple(pos))
        assert len(seen)==count(n,m)-k
        print(n,m,len(seen),2*(m+1)**k,flush=True)
    for compact in (True,False):
        for fit,play in ((0,0),(.2,.25)):
            b=Selector(fit=fit,play=play,compact=compact)
            print(b,flush=True)
            b.test()
        b.export(b.stem)


if __name__=='__main__':
    run()
