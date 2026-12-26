"""One type for every role. The 42 mm offset selects the starter dovetail."""
from dataclasses import dataclass
from functools import cached_property
from manifold3d import CrossSection
from .solid import block,profile_yz,write,checked
from .check import check_sweep
from .selector import Selector,sections


@dataclass(frozen=True)
class Identical(Selector):
    pitch:float=9
    anchor:float=42
    half_bar:float=18

    def __post_init__(self):
        super().__post_init__()
        assert self.compact

    @property
    def length(self):
        return 42

    @property
    def rail(self):
        return 92

    @property
    def stem(self):
        return 'identical'

    def bar(self,slot=False):
        c=self.fit if slot else 0
        l=self.length+1 if slot else self.half_bar
        # The positive key lies across the plate. In the next plate's
        # frame its long dimension is along travel.
        return profile_yz([(-2-c,-1),(2+c,-1),(2+c,.5),
                           (4+2*c,2.5+c),(-4-2*c,2.5+c),(-2-c,.5)],(-l,l))

    @cached_property
    def plate(self):
        l,w,h,r=self.length,self.width,self.pitch,self.rail
        z=-h+self.gap
        plate=block((-l,l),(-w,w),(z,0))
        for sign in (-1,1):
            leg=block((-l,l),(-5.5,5.5),(-2*h+.45,z+1))
            plate+=(leg+self.key().translate((0,0,-2*h))).translate((0,sign*r,0))
        plate=self.sockets(plate)
        # A crossbar carrying the active pin clears the flat recess.
        plate+=self.bar().rotate((0,0,90))
        plate+=block((-self.dy,self.dy),(-self.dx,self.dx),(2,5.5))
        plate-=block((-l-1,l+1),(-35,35),(-h-1,-h+2.75))
        # An offset copy captures the bar, with a second cut for the pin.
        plate-=self.bar(True).translate((0,-self.anchor,-h))
        plate-=block((-l-1,l+1),(-self.anchor-1.6,-self.anchor+1.6),(-h+2,-h+5.9))
        # Asymmetric windows leave room for the starter socket.
        for sign in (-1,1):
            start=49 if sign<0 else 37
            edge=r-5.5
            mid=(start+edge)/2
            corner=-l+6+(edge-start)/2
            path=[(l-6,start),(l-6,edge),(corner,edge),(-l+6,mid),(corner,start)]
            hole=CrossSection(path).extrude(12).translate((0,0,-10))
            plate-=hole if sign>0 else hole.mirror((0,1,0))
        dx=self.dx+self.play
        dy=self.dy+self.play
        for k in range(1,len(self.zones)+1):
            path=self.track(k)
            for (x,y),(u,v) in zip(path,path[1:]):
                plate-=block((min(x,u)-dx,max(x,u)+dx),(min(y,v)-dy,max(y,v)+dy),(-h+2,-h+5.9))
            for j in range(sections(k)):
                x,y=path[2*j+1]
                mid=(path[2*j+2][0]+x)/2
                plate-=block((mid-.625,mid+.625),(y-.875,y+.875),(-4,1))
        return plate

    @cached_property
    def base(self):
        return self.plate.translate((self.anchor,0,0))

    def place_at(self,i,u):
        if not i:return self.base
        return self.plate.translate((u,0,self.pitch*i)).rotate((0,0,90*i))

    def samples(self):
        # Excerpts at their true dimensions. The slab under the key is
        # simplified to a constant thickness for the small test.
        key=(self.plate^block((-7,7),(-20,20),(0,6)))+block((-7,7),(-20,20),(-3,0))
        socket=self.plate^block((-22,22),(-49,-35),(-9,0))
        return key,socket

    def test(self):
        checked(self.plate)
        far=4*self.width
        a=self.zones[0][0]
        check_sweep(self.place_at(1,a),(0,far,0),self.base,'starter')
        check_sweep(self.place_at(2,a),(-far,0,0),self.base,'starter outer rails')
        check_sweep(self.place_at(3,a),(0,-far,0),self.place_at(1,a),'paired rails')
        # Challenge side shift and lift across the starter before exit.
        for v in (a,0,-a):
            for d in ((1,0,0),(-1,0,0),(0,0,1),(0,0,-1)):
                assert (self.place_at(1,v).translate(d)^self.base).volume()>.05
        for k,(lo,hi) in enumerate(self.zones,1):
            m=sections(k)
            assert m*self.step==hi-lo
            lower=lambda t:self.place_at(1,t)
            upper=lambda t:self.place_at(2,t)
            for j in range(m):
                x=self.offset(k,j)
                check_sweep(lower(lo),(0,hi-lo,0),upper(x),'lower sweep')
                required=lo if j%2 else hi
                check_sweep(upper(x),(-self.step if j+1<m else -far,0,0),lower(required),'rise')
                for wrong in ((lo+hi)/2,hi if j%2 else lo):
                    assert (upper(x+self.step/2)^lower(wrong)).volume()>.05
                for wall in (lo-2,hi+2):
                    assert (upper(x)^lower(wall)).volume()>.05
            print('Passed',k,m,'sections',self.step,'mm',flush=True)
        key,socket=self.samples()
        checked(key)
        checked(socket)
        check_sweep(socket.translate((-45,0,9)),(90,0,0),
                    key.rotate((0,0,90)).translate((0,-42,0)),'sample')


def run():
    for fit,play in ((0,0),(.2,.25)):
        b=Identical(fit=fit,play=play)
        print(b,flush=True)
        b.test()
    write(b.plate,b.stem,(0,90,0))
    key,socket=b.samples()
    write(key,'sample-bar',(0,90,0))
    write(socket,'sample-socket',(0,90,0))


if __name__=='__main__':
    run()
