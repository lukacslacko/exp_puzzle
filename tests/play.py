"""Numerical margins in PLAY.md, using the released CAD parameters."""
from fractions import Fraction as F
import math
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.scale import design
from puzzle.moves import count

for k,answer in enumerate((7,53,1335,149129),1):
    p=design(k)
    n,m=k+1,p.m
    assert count(n,m)==answer
    assert p.fit==.2 and p.pin==1.6 and p.play==.4
    h=F(1,5)  # two rotation errors
    lo=-F(1,5)-h
    hi=(F(34,10)-(F(32,10)-h))*F(32,15)
    assert lo==-F(2,5) and hi==F(64,75)
    across=F(34,10)+h-F(32,10)
    assert p.length==p.a+6
    assert 2*p.length-2*(p.a+3)>=6
    assert F(32,10)+F(7,10)+h<F(55,10)
    # A pin section with margin exists between the sockets' floors
    # at either extreme of the possible relative height.
    for j in range(1,n):
        links=((j+1)//2,(j+2)//2)
        diff=max(r*hi-s*lo for r,s in (links,links[::-1]))
        assert diff<=F(336,100)
        for delta in (-diff,diff):
            assert max(0,F(8,10)-delta)<min(F(45,10),F(485,100)-delta)
    drift=across*((n+1)//2)
    assert drift<=F(12,10)<F(16,10)
    assert 3+drift+1+h<6
    assert 2+drift-1+h<3
    assert 3-h>2
    rho=math.sqrt(p.length**2+p.width**2+20**2)
    print(n,'plates',answer,'steps, sufficient angle',
          round(math.degrees(2*math.asin(.05/rho)),5),'degrees')
