"""Rational certificates for the marked plates, including guide rotation.

See CROSS-PLAY.md. No optimisation or numerical collision sampling is
needed to check the inequalities. Only the printed report uses floats.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.cross import MarkedCross, ShortCross
from puzzle.moves import count


# Entries are E in hundredths of a mm, b in thousandths, T in hundredths
# of a mm. A top plate gets a different E since its pin has no roof.
NORMAL = {
    3: [(84,20,30),(118,20,30),(150,34,75),(212,36,80),(259,40,140)],
    5: [(80,16,25),(114,16,25),(147,33,70),(204,36,75),(258,40,135)],
}
TOP = {
    3: [(90,20,30),(131,33,75),(186,36,80),(253,40,140),(358,47,155)],
    5: [(100,16,25),(158,33,70),(226,36,75),(318,42,140),(446,52,160)],
}


@dataclass
class Joint:
    A: F             # provisional absolute axial limit
    T: F             # provisional relative X error at the test origin
    b: F             # relative rotation bound
    angle: F         # accumulated rotation bound
    R: np.ndarray    # global rotation, entrywise absolute bound
    U: np.ndarray    # relative rotation, entrywise absolute bound
    S: F             # half length sampled on both rails
    Y: F             # allowance at the floor
    Z: F             # greatest rise

    @property
    def diag(self):
        return self.angle**2/2


def check(m,n,short=False):
    design=(ShortCross if short else MarkedCross)(m)
    inset=design.return_mm
    assert (design.fit,design.play,design.gap,design.pin,design.pitch,design.depth)==(.2,.4,.5,1.6,8,.6)
    a,l,r=map(F,(design.a,design.length,design.rail))
    assert (a,l,r)==(3*m,3*m+9,6*m+17)
    f,d,alpha=F(1,5),F(16,5),F(15,32)
    beta=f*(1-alpha)
    pin=F(8,5)
    rho=F(7,1000)
    identity=np.eye(3,dtype=object)
    zero=F(0)
    joints=[Joint(zero,zero,zero,zero,identity,identity,zero,zero,zero)]
    params=NORMAL[m][:n-1]+[TOP[m][n-2]]
    for i,(E,angle,dx) in enumerate(params,1):
        parent=joints[max(0,i-2)]
        A,b,T=a+F(E,100),F(angle,1000),F(dx,100)
        eta=b*b/2
        trim=T+d*b+(l+A)*eta+F(1,500)
        S=min(l-A,l-parent.A-trim-r*b)
        W=2*l-max(2*trim,A+parent.A+trim)
        assert S>0 and W>0 and r*b<A+parent.A
        # Corner probes at x=0 start inside both walls even at the
        # provisional limits. There is 1.7 mm beyond the male corner.
        assert F(1,2)+eta*(r+d)<F(17,10)
        assert F(1,2)+rho*(r+d)<3
        Y=f+d*eta
        Z=(beta+d*eta)/alpha
        gamma=(Z+f)/(2*r+d)
        assert Y+d*eta<F(1,2) and f<Z and Z+d*rho<F(1,2) and gamma<rho
        sy,sz=2*Y/W,(Z+f)/W
        diameter2=max(4*Y**2,Y**2+(Z+f)**2)
        sine2=diameter2/W**2+eta*(sy+sz)+eta**2/2+(gamma+eta/2)**2
        assert 0<b<1 and sine2<b**2*(1-b*b/4)
        U=np.array([[1,sy+eta,sz+eta],[sy,1,gamma+eta],[sz,gamma,1]],dtype=object)
        R=parent.R@U
        g=Joint(A,T,b,parent.angle+b,R,U,S,Y,Z)
        assert g.angle<1
        dx=A*g.diag+15*R[0,2]+parent.A*parent.diag+parent.R[0,2]
        dx+=parent.R[0,1]*Y+parent.R[0,2]*Z
        assert dx<T*(1-parent.diag)
        joints.append(g)

    def displacement(i,X,Y,height,offset):
        # Axis bounds for the displacement of a nominal world point
        # in the i-th reference frame. offset bounds |x-u_i|.
        v=np.array([zero,zero,zero],dtype=object)
        j=i
        while j:
            g=joints[j]
            eta=g.b**2/2
            h=abs(height+19+8*(i-j))
            e=max(0,X-g.S)
            gamma=g.U[2,1]
            roll=min(max(0,h-alpha*r)*gamma,eta*r+max(0,h-2*alpha*r)*gamma)
            relative=[g.T+eta*X+g.U[0,1]*Y+g.U[0,2]*h,
                      g.Y+g.U[1,0]*e+eta*(Y+h)+roll,
                      g.Z+g.U[2,0]*e+eta*h]
            assert Y<r
            j=max(0,j-2)
            v+=joints[j].R@relative
        g=joints[i]
        v[0]=g.diag*offset+g.R[0,1]*Y+g.R[0,2]*abs(height+4)
        return v

    def error(i,half):
        lo,hi=joints[i:i+2]
        lower=displacement(i,lo.A+half,half,4,half)
        upper=displacement(i+1,half,lo.A+half,-4,hi.A+half)
        return lower,hi.R.T@(upper+lower[[1,0,2]])

    tolerance=[None]
    slack=[]
    for i in range(1,n):
        lo,hi=joints[i:i+2]
        lower,(x,y,z)=error(i,zero)
        _,(all_x,all_y,all_z)=error(i,pin)
        assert all_z<F(7,2) and lo.A+pin+all_y<r-F(11,2)
        # The top need only be bounded up to u_n=a. The closed side
        # is a persistent barrier even if a loose estimate passes it.
        assert (a if i==n-1 else hi.A)+pin+all_x<l
        t=lo.angle+hi.angle
        assert t<1
        eps=2-pin*(1-t*t/2)/(1+t)
        assert 0<eps<3 and y+eps<lo.A-a<a-inset
        if i==n-1:
            assert x+eps<hi.A-a
        G=(lower[1]+hi.R[0,2]*lower[2]+hi.R[1,0]*eps)/(1-hi.diag)
        assert eps+G<3
        tolerance.append((x+eps,y+eps))
        slack.append((F(7,2)-all_z,3-eps-G))

    B=[None]+[t[1] for t in tolerance[1:]]+[zero]
    # In a short return the low end is 3 mm closer to station 1.
    # The very top starts at the actual home end in either design.
    reaches=[6-tolerance[i][0]-B[i+1]-(inset if i+1<n else 0) for i in range(1,n)]
    assert min(reaches)>0
    report=(min(x for x,y in slack),min(y for x,y in slack),min(reaches))
    assert all(isinstance(v,F) for v in report)
    return report


if __name__=='__main__':
    print('sections plates steps   depth     sweep     reach   (slack in mm)')
    for m in (3,5):
        for n in range(2,7):
            margins=check(m,n)
            print(f'{m:5} {n:7} {count(n,m):7}',*(f'{float(t):8.4f}' for t in margins))

    print('Short returns')
    for m in (3,5):
        for n in range(2,5):
            margins=check(m,n,short=True)
            print(f'{m:5} {n:7} {count(n,m):7}',*(f'{float(t):8.4f}' for t in margins))
