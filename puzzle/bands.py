"""One plate with two or three distinct serpentine tracks.

Theoretical continuation uses a pointed follower. This finite version
sweeps a rectangular pin to leave a conventional printable channel.
"""
from functools import cached_property
from fractions import Fraction
from dataclasses import dataclass
from manifold3d import CrossSection
from .solid import block,checked
from .check import check_sweep
from .scale import OpenPlate


def arity(i):
    """Number of end changes + 1 at interface i, starting at i=1."""
    assert i>=1
    return 2**(2*i-1)+1


def repeat(n):
    r=[0,1]
    for i in range(1,n):
        m=arity(i)
        r.append(m+(m-1)*r[-1])
    return r


def count(n):
    return sum(repeat(n))+n-1


def end(i):
    """Station at the positive end of moving plate i (one based)."""
    return 1 if i==1 else arity(i-1)


def moves(n):
    loc=[0]*(n+1)
    def advance(i,goal):
        if loc[i]==goal:return
        if i==1:
            loc[1]=goal
            yield 1,goal
            return
        sign=1 if goal>loc[i] else -1
        while loc[i]!=goal:
            j=min(loc[i],loc[i]+sign)
            yield from advance(i-1,0 if j%2 else end(i-1))
            loc[i]+=sign
            yield i,loc[i]
    for i,t in advance(n,end(n)):
        yield i,('out' if i==n and t==end(n) else t)
    for i in reversed(range(1,n)):
        yield i,'out'


def bfs(n):
    from collections import deque
    # Search all single-body runs, without assuming when returns happen.
    initial=(0,)*n
    queue=deque([(initial,0)])
    seen={initial}
    while queue:
        v,cost=queue.popleft()
        if v[-1]==end(n):
            return cost+n-1
        for i,p in enumerate(v):
            if i+1<n and v[i+1]==end(i+2):continue
            for sign in (-1,1):
                q=p
                while 0<=q+sign<=end(i+1):
                    j=min(q,q+sign)
                    if i and v[i-1]!=(0 if j%2 else end(i)):break
                    q+=sign
                    t=v[:i]+(q,)+v[i+1:]
                    if t not in seen:
                        seen.add(t)
                        queue.append((t,cost+1))
    raise RuntimeError('exit missing')


BIG=((-40,-28),(-22,-10),(-4,32),(-49.5,49.5))
SMALL=((-18,-6),(0,12),(-18,18))


def interval(i):
    if i<=4:return BIG[i-1]
    # The infinite continuation uses half-size bands with a gap between.
    unit=Fraction(1,2**(i-5))
    return (-53+2*unit,-53+3*unit)


@dataclass(frozen=True)
class Bands(OpenPlate):
    short:bool=False
    play:float=.25

    @property
    def zones(self):
        return SMALL if self.short else BIG

    @property
    def length(self):
        return 25 if self.short else 56

    @property
    def rail(self):
        return 51 if self.short else 117

    @property
    def dx(self):
        return 1.15 if self.short else .75

    @property
    def dy(self):
        return 1.5

    def offset(self,i,q):
        a,b=self.zones[i-1]
        return a+q*(b-a)/end(i)

    def path_for(self,i):
        # Coordinates in the upper plate are (-upper,-lower).
        a,b=self.zones[i-1]
        v=lambda j:-self.offset(i+1,j)
        points=[(v(0),-a)]
        for j in range(arity(i)):
            y=-a if j%2 else -b
            points.extend([(v(j),y),(v(j+1),y)])
        return points+[(-self.length-3,-b)]

    @cached_property
    def plate(self):
        l,w,h,r=self.length,self.width,self.pitch,self.rail
        z=-h+self.gap
        plate=block((-l,l),(-w,w),(z,0))
        for sign in (-1,1):
            leg=block((-l,l),(-5.5,5.5),(-2*h+.45,z+1))
            plate+=(leg+self.key().translate((0,0,-2*h))).translate((0,sign*r,0))
        plate=self.sockets(plate)
        # Lower-plate X projects onto upper-plate Y after the quarter turn.
        plate+=block((-self.dy,self.dy),(-self.dx,self.dx),(-1,3.35))
        for sign in (-1,1):
            limit=self.zones[:-1]
            start=max(-sign*q for pair in limit for q in pair)+5
            edge=r-5.5
            mid=(start+edge)/2
            corner=-l+6+(edge-start)/2
            path=[(l-6,start),(l-6,edge),(corner,edge),(-l+6,mid),(corner,start)]
            hole=CrossSection(path).extrude(10).translate((0,0,-9))
            plate-=hole if sign>0 else hole.mirror((0,1,0))
        dx=self.dx+self.play
        dy=self.dy+self.play
        for i in range(1,len(self.zones)):
            path=self.path_for(i)
            for (x,y),(u,v) in zip(path,path[1:]):
                plate-=block((min(x,u)-dx,max(x,u)+dx),(min(y,v)-dy,max(y,v)+dy),(z-1,z+3.75))
            # Inspect the alternating stops through the roof.
            for j in range(arity(i)):
                x,y=path[2*j+1]
                mid=(path[2*j+2][0]+x)/2
                plate-=block((mid-.75,mid+.75),(y-1.25,y+1.25),(-5,1))
        return plate

    def place_at(self,i,u):
        if not i:return self.base
        return self.plate.translate((u,0,8*i)).rotate((0,0,90*(i-1)))

    def place(self,i,q):
        return self.base if not i else self.place_at(i,self.offset(i,q))

    def test(self):
        checked(self.base)
        checked(self.plate)
        far=4*self.width
        # Both sets of feet, any stroke and exit, over the moving
        # two-level guide or the fixed stand.
        for i,d in ((1,(far,0,0)),(2,(0,far,0))):
            check_sweep(self.place_at(i,-self.length+1),d,self.base,'stand')
        check_sweep(self.place_at(3,-self.length+1),(-far,0,0),
                    self.place_at(1,-self.length+1),'paired rails')
        for i in range(1,len(self.zones)):
            a,b=self.zones[i-1]
            c,e=self.zones[i]
            m=arity(i)
            spacing=(e-c)/m
            for j in range(m):
                x=c+j*spacing
                lower=lambda u:self.place_at(1,u)
                upper=lambda v:self.place_at(2,v)
                check_sweep(lower(a),(b-a,0,0),upper(x),'lower sweep')
                required=a if j%2 else b
                check_sweep(upper(x),(0,spacing if j<m-1 else far,0),lower(required),'rise')
                for wrong in ((a+b)/2,a if required==b else b):
                    assert (upper(x+spacing/2)^lower(wrong)).volume()>.05
                # A pin cannot cut through a gap to another zone.
                assert (upper(x)^lower(a-2.5)).volume()>.05
            print('Passed',i,m,'sections',spacing,'mm',flush=True)


def run():
    for n in range(2,6):
        d=bfs(n)
        assert count(n)==d==len(list(moves(n)))
        print(n,d,flush=True)
    for short in (True,False):
        for fit,play in ((0,0),(.2,.25)):
            b=Bands(fit=fit,play=play,short=short)
            print(b,flush=True)
            b.test()
        b.export('bands-small' if short else 'bands')


if __name__=='__main__':
    run()
