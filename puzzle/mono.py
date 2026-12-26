"""One shape including the base. One shortened crossbar gives Fibonacci growth."""
from dataclasses import dataclass
from functools import cached_property
from collections import deque
from .solid import block, profile_yz, write, checked
from .cross import Cross
from .check import check_sweep

GATE=(3,0,2)


def solution(n):
    pos=[0]*n
    def move(i,t):
        if pos[i]==t:
            return
        if not i:
            pos[i]=t
            yield (i,t)
            return
        d=1 if t>pos[i] else -1
        while pos[i]!=t:
            gate=GATE[min(pos[i],pos[i]+d)]
            yield from move(i-1,gate)
            pos[i]+=d
            yield i,pos[i]
    for top in reversed(range(n)):
        for i,t in move(top,3):
            yield i,('out' if i==top and t==3 else t)


def count(n):
    a,b,c=1,0,0
    total=0
    for _ in range(n-1):
        total+=3*a+2*b+c
        a,b,c=1+a+b,a+c,1
    return total+a+b+c


def neighbours(p):
    for i,q in enumerate(p):
        for d in (-1,1):
            t=q
            while 0<=t+d<=3:
                if i and p[i-1]!=GATE[min(t,t+d)]:
                    break
                if i+1<len(p) and max(t,t+d)>(3,3,2,0)[p[i+1]]:
                    break
                t+=d
                if t==3 and i+1==len(p):
                    yield p[:i]
                else:
                    yield p[:i]+(t,)+p[i+1:]


def bfs(n):
    start=(0,)*n
    queue=deque([(start,0)])
    seen={start}
    while queue:
        p,d=queue.popleft()
        if not p:
            return d
        for s in neighbours(p):
            if s not in seen:
                queue.append((s,d+1))
                seen.add(s)


@dataclass(frozen=True)
class Mono(Cross):
    fit: float=.18
    offset: float=19
    @property
    def length(self):
        return 22
    @property
    def rail(self):
        return 49

    def button(self,track):
        # The guide is a straight, inverted dovetail in the underside.
        c=self.fit if track else 0
        l=self.length+1 if track else 1.8
        return profile_yz([(-1.7-c,-1),(1.7+c,-1),(1.7+c,.5),
                           (3.7+1.5*c,4.5+c),(-3.7-1.5*c,4.5+c),(-1.7-c,.5)],(-l,l))

    @cached_property
    def plate(self):
        l,w,h,r=self.length,self.width,self.pitch,self.rail
        z=-h+self.gap
        p=block((-l,l),(-w,w),(z,0))
        for s in (-1,1):
            leg=block((-l,l),(-5.5,5.5),(-2*h+.45,z+1))
            p+=(leg+self.key().translate((0,0,-2*h))).translate((0,s*r,0))
        p=self.sockets(p)
        p-=self.button(True).translate((0,-self.offset,-h))
        p+=self.button(False).rotate((0,0,90))
        # Bounding rectangle at the broadest height of the inverted key.
        dx,dy=1.8+self.play,3.7+self.play
        path=[(9,9),(9,-9),(3,-9),(3,9),(-3,9),(-3,-3),(-l-1,-3)]
        for (x,y),(u,v) in zip(path,path[1:]):
            p-=block((min(x,u)-dx,max(x,u)+dx),(min(y,v)-dy,max(y,v)+dy),
                     (z-1,z+4.65))
        return p

    def place(self,i,q):
        if i==0:return self.plate.translate((self.offset,0,0))
        return self.plate.translate((6*q-9,0,i*self.pitch)).rotate((0,0,90*i))

    def export(self):
        write(self.plate,'mono',(0,90,0))


def sweeps(p):
    checked(p.plate)
    # First piece rides on the button, second on the shifted base rails.
    for i,d in ((1,(0,200,0)),(2,(-200,0,0))):
        check_sweep(p.place(i,0),d,p.place(0,0),'shifted base')
    check_sweep(p.place(3,0),(0,-200,0),p.place(1,0),'parallel guides')
    for j,g in enumerate(GATE):
        check_sweep(p.place(1,0),(0,(18,18,12)[j],0),p.place(2,j),'crossbar')
        check_sweep(p.place(2,j),(-6 if j<2 else -200,0,0),p.place(1,g),'riser')
        for wrong in set(range(4))-{g}:
            assert (p.place(2,j+.5)^p.place(1,wrong)).volume()>1e-4,(j,g,wrong)
    print('Sweeps passed',p)


if __name__=='__main__':
    for n in range(1,11):
        p=(0,)*n
        moves=list(solution(n))
        for i,t in moves:
            s=p[:i] if t=='out' else p[:i]+(t,)+p[i+1:]
            assert s in neighbours(p)
            p=s
        d=bfs(n)
        assert not p and len(moves)==count(n)==d
        print(n,d)
    sweeps(Mono(fit=0,play=0))
    sweeps(Mono())
    Mono().export()
