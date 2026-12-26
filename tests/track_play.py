"""Cross-check the quantitative margins in TRACK-PLAY.md and POSITIONS.md."""
import math
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.bands import Bands,arity
from puzzle.selector import Selector,sections,ideal_interval

h=F(1,10)
floor=F(32,10)
half=F(34,10)
allow=F(1,5)
s_low=-allow-h
s_high=3+h-(floor-h-F(19,10))*F(32,15)
side=half-floor+h
assert (side,s_low,s_high)==(F(3,10),-F(3,10),F(54,100))
assert floor+F(7,10)+h<F(55,10)
D=3*s_high-2*s_low
assert D==F(222,100)
for d in (-D,D):
    p=max(F(2,10),min(F(315,100),2-d))
    assert F(7,10)<=p+d<=F(405,100)
assert F(7,10)-h>F(5,10) and F(405,100)+h<F(425,100)
for model in (Bands(),Bands(short=True),Selector(),Selector(compact=False)):
    nested=isinstance(model,Bands)
    assert model.fit==.2 and model.play==.25
    assert 2*side<model.dx<=1.15 and 1<=model.dy<=1.5
    transverse=model.zones[:-1] if nested else model.zones
    maxu=max(abs(x) for pair in model.zones for x in pair)
    assert model.length-maxu>=6
    assert 2*(model.length-maxu-2)>=8
    for (_,a),(b,_) in zip(transverse,transverse[1:]):
        assert b-a>=2*(model.dy+model.play)+1
    assert math.sqrt((model.length+1)**2+(model.width+1)**2+25**2)<200
    if nested:
        pitches=[(hi-lo)/arity(i) for i,(lo,hi) in enumerate(model.zones[1:],1)]
    else:
        pitches=[(hi-lo)/sections(i) for i,(lo,hi) in enumerate(model.zones,1)]
    assert min(pitches)>=2.75
    assert min(pitches)/2>max(model.dx+model.play+.1,1.25)
    print(model,'midpoint margins',min(pitches)/2-(model.dx+.35),min(pitches)/2-1.25)
for k in range(5,101):
    lo,hi=ideal_interval(k)
    next_hi=ideal_interval(k+1)[1]
    assert -26<lo<hi<-23
    delta=(hi-lo)/sections(k)
    assert delta==F(4,k*(k-1)*(2**k+1))
    assert lo-next_hi>delta
print('100 settings checked')

from puzzle.identical import Identical
one=Identical()
assert one.pitch==9 and one.half_bar==18 and one.anchor==42
assert one.length-30+one.half_bar==30
assert 2*one.length-one.anchor-30-2>=8
assert one.rail-5.5>one.anchor+one.length
assert one.dx==.75 and one.dy==1.25 and one.step==3
sideways=[0,F(1,2)]
z=[(0,0),(-F(4,10),F(3,10))]
for i in range(2,6):
    sideways.append(sideways[-2]+side)
    a,b=z[i-2]
    z.append((a+s_low,b+s_high))
assert max(sideways)==F(11,10) and max(sideways[:-1])==F(8,10)
assert max(max(b-c,d-a) for (a,b),(c,d) in zip(z,z[1:]))==F(208,100)
for d in (-F(208,100),F(208,100)):
    p=max(F(265,100),min(F(535,100),4-d))
    assert F(295,100)<=p+d<=F(57,10)
assert 30+2+max(sideways)+one.dy+h<35
assert max(sideways)+h+one.play<one.step/2
assert one.dx+one.play+h+max(sideways[:-1])-one.dx<one.step/2
for k in range(4,101):
    lo=-20+F(6,k-1)
    hi=lo+F(3,k*(k-1))
    nxt=-20+F(6,k)+F(3,k*(k+1))
    assert -21<nxt<lo<hi<-16.5
print('Starter joint and one-shape margins passed')
