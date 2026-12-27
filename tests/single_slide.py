"""Local, any-height check for a slide from a centred stop.

Everything except one part is in its nominal pose. Conservative rational
bounds work simultaneously for both spans and both return distances.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.cross import MarkedCross,ShortCross


def dec(x):
    return F(str(x))


def local(m):
    a,l,r=3*m,3*m+9,6*m+17
    for part in (MarkedCross(m),ShortCross(m)):
        assert (part.a,part.length,part.rail,part.fit,part.pin,part.play)==(a,l,r,.2,1.6,.4)
        assert part.return_mm in (0,3)
        assert all(x%3==0 and y%3==0 for x,y in part.path[:-1])
    motion=F(3,2)
    A=a+motion
    b=F(1,25)
    eta=b*b/2
    f,d,pin=F(1,5),F(16,5),F(8,5)
    alpha=F(15,32)
    T=F(3,5)
    rho=dec(.007)
    M=F(4,5)
    S,W=dec(6.3),dec(15.7)
    assert T+d*b+(l+A)*eta+dec(.002)<M
    assert min(l-A,l-a-M-r*b)>=S
    assert r*b<A+a and 2*l-max(2*M,A+a+M)>=W
    assert F(1,2)+(r+d)*eta<dec(1.7) and F(1,2)+(r+d)*rho<3
    Y,Z=dec(.203),dec(.233)
    sy,sz,g=map(dec,(.026,.0276,.006))
    assert f+d*eta<Y and (f*(1-alpha)+d*eta)/alpha<Z
    assert Y+d*eta<F(1,2) and Z+d*rho<F(1,2)
    assert 2*Y/W<sy and (Z+f)/W<sz and (Z+f)/(2*r+d)<g<rho
    assert (sy+eta/2)**2+(sz+eta/2)**2+(g+eta/2)**2<b*b*(1-b*b/4)
    assert A*eta+15*(sz+eta)<T

    def err(x,y,h,offset):
        excess=max(0,x-S)
        return (eta*offset+(sy+eta)*y+(sz+eta)*abs(h-15),
                Y+sy*excess+eta*y+(g+eta)*h,
                Z+sz*excess+eta*h)

    lower=err(A+pin,pin,23,pin)
    x,y,z=err(pin,a+pin,15,A+pin)
    upper=(x+sy*y+sz*z,(sy+eta)*x+y+g*z,(sz+eta)*x+(g+eta)*y+z)
    tolerance=dec(.68)
    assert max(*lower,*upper)<tolerance
    assert A+pin+tolerance<l and tolerance<F(7,2)
    radius=dec(1.53)
    assert pin*(1-eta)/(1+b)>radius
    drift=tolerance+2-radius
    assert drift==dec(1.15)<motion
    # Read the same nominal tick at the top edge on opposite ends.
    # The terms depending on +/- the half span cancel in the mean.
    assert drift+eta*a+4*(sz+eta)<dec(1.28)
    print(m,'sections, max error',round(float(max(*lower,*upper)),4),
          'mm, blocked axial shift at most',float(drift),'mm')


if __name__=='__main__':
    for m in (3,5):
        local(m)
