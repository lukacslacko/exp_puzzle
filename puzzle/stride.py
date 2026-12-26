"""Fixed-profile gate with two horizontal shuttles. Units mm.

The print cam keeps the large knots and replaces the last sub-0.01 mm
bend by a straight segment. Ideal test solids use chords through the
requested operating points. The infinite family uses the exact function.
"""
from functools import cached_property
from dataclasses import dataclass
from math import ceil, log2, sqrt
from manifold3d import CrossSection
from .solid import block,checked,profile_yz,write
from .check import check_sweep


def limit(i):
    if i<3:
        return (12,8,4)[i]
    return 2.**(9-i*i)


def cam(x):
    if x<=-4: return -8
    if x<=0: return 2*x
    if x<=1: return x*2.**(-1-2*sqrt(9+log2(1/x)))
    if x<=4: return 1/128+(x-1)*(1-1/128)/3
    if x<=8: return 1+(x-4)*.75
    return min(8,x-4)


def swap(p):
    return p.transform([[0,1,0,0],[1,0,0,0],[0,0,1,0]])


def bar(x1,x2,y1,y2,z1,z2):
    return block((x1,x2),(y1,y2),(z1,z2))


def key(length,c=0):
    """Prismatic male. The female cutter extends below the mouth."""
    return profile_yz([(-2.5-c,-2),(2.5+c,-2),(2.5+c,0),(4+c,3+c),
                       (-4-c,3+c),(-2.5-c,0)],length)


@dataclass(frozen=True)
class Stride:
    fit:float=0
    play:float=0

    @cached_property
    def cut(self):
        c=self.play
        # The lower pin's min s and min r are u and -v.
        knots=[(-8-c,-8),(-4,-8),(0,0)]
        if not c:
            knots+=[(limit(i),limit(i+1)) for i in range(4,2,-1)]
        else:
            knots+=[(1,0)]
        knots+=[(4,1),(8,4),(12,8),(16+c,8)]
        pts=[(-v-c,u) for u,v in reversed(knots)]+[(21,-8-c),(21,16+c)]
        return CrossSection(pts).extrude(5).translate((0,0,-9))

    @cached_property
    def panel(self):
        p=bar(-20,20,-22,46,-8,0)-self.cut
        return p-key((-21,21),self.fit).translate((0,40,-8))

    @cached_property
    def ordinary(self):
        return (self.panel+bar(0,4,0,4,-1,7)
                +bar(-20,20,34.5,45.5,-1,14.4)+key((-20,20)).translate((0,40,16)))

    @cached_property
    def head(self):
        # Local travel is world Y. The short top rail mates to the case.
        p=swap(self.panel+key((-20,20)).translate((0,40,1.5)))
        for x in (-17,17):
            p+=bar(x-2,x+2,0,4,-1,18)
        p+=bar(26,30,0,4,-1,24)
        p+=bar(26,30,-4,4,21,24)
        return p

    def slide(self,j,u):
        """Depth j=0 is the head. All other depths alternate X and Y."""
        p=self.head if j==0 else self.ordinary if j%2 else swap(self.ordinary)
        return p.translate((u if j%2 else 0,0 if j%2 else u,-12-12*j))

    @cached_property
    def A(self):
        c=self.play
        # Channel opens at the back. A leads sideways, B advances first.
        pts=[(-c,-37),(25+c,-37),(4+c,-16),(4+c,-6),(-c,-6)]
        slot=CrossSection(pts).extrude(8).translate((0,0,-1))
        return bar(-36,36,-36,0,0,6)-slot

    @cached_property
    def B(self):
        p=bar(-26,26,-25,-7,8,13.4)
        return (p+key((-26,26)).translate((0,-16,15))
                +bar(0,4,-20,-16,2,9))

    @cached_property
    def H(self):
        f=self.fit
        # The outside L holds both independent slide rails.
        p=bar(34.5,46,-20,46,-10.5,-4)
        p-=swap(key((-21,33),f)).translate((40,0,-10.5))
        q=bar(-20,46,34.5,46,-8,-1)
        q-=key((-21,33),f).translate((0,40,-8))
        p+=q+bar(35,46,35,46,-6,23)
        p+=bar(-12,43,35,46,16,23)
        p+=bar(-12,-5,-49,41,17,23)
        # Recut the B socket through the bridge as well.
        p+=bar(-31,32,-26,-6,15,23)
        p+=bar(-31,-26-f,-24,-8,9,16)
        p-=key((-32,33),f).translate((0,-16,15))
        # A is held on two broad faces. The x locations miss the
        # withdrawing gate posts and the uninterrupted path of B's pin.
        for x in (-12,5):
            p+=bar(x,x+7,-51,-44-f,-4,7.5)
            p+=bar(x,x+7,-48,-11,-4,-f)
            p+=bar(x,x+7,-48,-26,6+f,7.5)
        p+=bar(-12,-5,-51,-45,6,23)
        p+=bar(-12,12,-51,-45,-4,-1)
        p+=bar(-12,-5,-33,-11,6+f,7.5)
        return p

    def start(self,k):
        return dict(H=self.H,A=self.A.translate((0,-8,0)),B=self.B,
                    **{f'Q{i}':self.slide(k-i,-6 if i==0 else -8) for i in range(k+1)})

    def export(self):
        for name,p,r in [('A',self.A,(0,0,0)),('B',self.B,(0,90,0)),
                         ('head',self.head,(90,0,0)),('X',self.ordinary,(0,-90,0)),
                         ('Y',swap(self.ordinary),(90,0,0)),('case',self.H,(0,90,0))]:
            write(p,'stride-'+name,r)


def axis(j,d):
    return (d,0,0) if j%2 else (0,d,0)


def relaxed(k,c=.3):
    """Saturate each flat/chord cam in the STL with the rails centred."""
    vals=[12.]
    for _ in range(k):
        x=vals[-1]
        y=0 if x<=1 else (x-1)/3 if x<=4 else cam(x)
        vals.append(round(y+c,10))
    return vals


def test(k,p,debug=False,quick=False,stops=None):
    c=p.play if quick else 0
    if stops is None:
        stops=relaxed(k,c) if quick else [limit(i) for i in range(k+1)]
    d=stops[-1]+2*c
    parts=p.start(k)
    for i,(name,part) in enumerate(parts.items()):
        if debug: print('start',name,flush=True)
        checked(part)
        for other in list(parts)[:i]:
            ol=(parts[other]^part).volume()
            assert abs(ol)<1.e-6,(name,other,ol)

    def travel(name,delta,obstacles=None):
        if debug:print(name,delta,flush=True)
        for other in parts if obstacles is None else obstacles:
            if other!=name:
                check_sweep(parts[name],delta,parts[other],(name,other))
        parts[name]=parts[name].translate(delta)

    # Try a few prohibited moves along with the full disassembly.
    for a,b,vec in [('B','Q'+str(k),(1,0,0)),('A','Q'+str(k),(0,1,0)),
                    ('A','B',(1,0,0)),('Q1','Q0',axis(k-1,1))]:
        assert (parts[a].translate(vec)^parts[b]).volume()>1e-4,(a,b,vec)
    for i in range(k+1):
        travel('Q'+str(i),axis(k-i,stops[i]+(6 if i==0 else 8)))
    travel('A',(c,8+stops[-1],0))
    others=[x for x in parts if x not in ('A','B')]
    for name in ('A','B'):
        for other in others:
            check_sweep(parts[name],(96,0,0),parts[other],(name,other,'whole run'))
    travel('B',(d,0,0),['A'])
    travel('A',(d,0,0),['B'])
    assert (parts['B'].translate((d+2,0,0))^parts['A']).volume()>1
    for name in ('A','B'):
        # Undo a possible extra lead of A at the last catch-up.
        parts[name]=parts[name].translate((96-d-(c if name=='A' else 0),0,0))
    travel('A',(0,300,0))
    travel('B',(300,0,0))
    for j in range(k+1):
        travel(f'Q{k-j}',axis(j,-240-200*(k-j)))
    print('Passed',k,p,'stride',d,'pairs',ceil(96/d),flush=True)


if __name__=='__main__':
    for model in (Stride(),Stride(.2,.3)):
        for k in (1,2,3,4):
            test(k,model)
    for k in range(1,7):
        test(k,Stride(.2,.3),quick=True)
    Stride(.2,.3).export()
