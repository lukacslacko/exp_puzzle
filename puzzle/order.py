"""Linear and parabolic cams. A k-letter word leaves 12/2^(k²) mm.

Use exponents or rational arithmetic to avoid underflow. The printable
cam uses quarter-millimetre chords and the original shuttle clearances.
"""
from functools import cached_property
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from manifold3d import CrossSection
from .stride import Stride,swap,test
from .solid import write,arrays


def exponent(word):
    e=0
    for ch in word:
        assert ch in ('P','L')
        e=2*e+1 if ch=='P' else e+3
    return e


def program(k,extra=0):
    """Minimum P count for e=(k+extra)². Extra 3 counts movers, 4 counts all."""
    assert isinstance(k,int) and k>0
    if extra not in (0,3,4) or (extra and k<9):
        raise ValueError("The shifted orders require k >= 9 and extra = 3 or 4")
    for s in range(k+1):
        p=1<<s
        a,rem=divmod((k+extra)**2+1-p,3)
        if rem or a<k-s:continue
        if a//p+(a%p).bit_count()>k-s:continue
        # coins[j] counts Ls with j Ps still to come.
        coins=[(a>>j)&1 for j in range(s)]+[a//p]
        splits=k-s-sum(coins)
        for j in range(s,0,-1):
            split=min(splits,coins[j])
            coins[j]-=split
            coins[j-1]+=2*split
            splits-=split
        word='P'.join('L'*c for c in reversed(coins))
        assert not splits and len(word)==k and exponent(word)==(k+extra)**2
        return word
    raise AssertionError(k)


def words():
    for k in range(1,5):
        for letters in product('LP',repeat=k):
            yield ''.join(letters)


def face(letter,x,printed=False):
    """Positive branch. Return exact Fraction even for a chord."""
    assert letter in 'PL' and 0<=x<=12
    x=F(x)
    if letter=='L':return x/8
    if not printed:return x*x/24
    j=int(4*x)
    t=4*x-j
    return (j*j+(2*j+1)*t)/384


def positions(word,printed=False):
    values=[F(12)]
    for ch in word:
        values.append(face(ch,values[-1],printed)+(F(3,10) if printed else 0))
    if not printed:
        assert values[-1]==F(12,2**exponent(word))
    return values


def roles(word):
    """From Q0 to the head, with the unused input cam standardized to L."""
    k=len(word)
    return [('head' if i==k else 'X' if (k-i)%2 else 'Y')+'-'+ch
            for i,ch in enumerate('L'+word)]


@dataclass(frozen=True)
class Cam(Stride):
    letter:str='P'

    @cached_property
    def cut(self):
        c=self.play
        knots=[(-8-c,-8),(-4,-8),(0,0)]
        if self.letter=='P':
            knots.extend((j/4,j*j/384) for j in range(1,49))
        else:
            assert self.letter=='L'
            knots.append((12,1.5))
        knots.append((16+c,knots[-1][1]))
        pts=[(-v-c,u) for u,v in reversed(knots)]+[(21,-8-c),(21,16+c)]
        return CrossSection(pts).extrude(5).translate((0,0,-9))


@dataclass(frozen=True)
class Stack(Stride):
    order:str='PL'

    @cached_property
    def cams(self):
        return {ch:Cam(self.fit,self.play,ch) for ch in 'LP'}

    def slide(self,j,u):
        return self.cams[('L'+self.order)[len(self.order)-j]].slide(j,u)


def models(printed):
    data={}
    for ch in 'LP':
        a=Cam(.2 if printed else 0,.3 if printed else 0,ch)
        data['head-'+ch]=(a.head,(90,0,0))
        data['X-'+ch]=(a.ordinary,(0,-90,0))
        data['Y-'+ch]=(swap(a.ordinary),(90,0,0))
    return data


def run():
    for k in range(1,1001):
        word=program(k)
        assert len(word)==k and exponent(word)==k*k
        if k>=9:
            for extra in (3,4):
                shifted=program(k,extra)
                assert len(shifted)==k and exponent(shifted)==(k+extra)**2
        if k<21:print(k,word,exponent(word),flush=True)
    for k in range(1,15):
        possible=[s for letters in product('LP',repeat=k) if exponent(letters)==k*k
                  for s in [letters.count('P')]]
        assert program(k).count('P')==min(possible)
    for printed in (False,True):
        for word in words():
            p=Stack(.2 if printed else 0,.3 if printed else 0,word)
            test(len(word),p,quick=printed,stops=list(map(float,positions(word,printed))))
    for name,(part,rot) in models(True).items():
        write(part,'order-'+name,rot)
    meshes={}
    for name,(part,_) in models(False).items():
        v,f=arrays(part)
        meshes[name]=dict(pts=v.round(10).tolist(),triangles=f.tolist())
    Path('docs/order.json').write_text(json.dumps(meshes,separators=(',',':'))+'\n')


if __name__=='__main__':
    run()
