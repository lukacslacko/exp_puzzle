"""Conservative rotation sweeps of the faceted print model.

At each midpoint, measured clearance g covers both sides up to angle g/R
in radians, since every point travels at most R times the angle.
"""
import numpy as np
from .fan import Fan, moves


def cover(pair,start,end,radius=77.,step=.4):
    n=int(np.ceil(abs(end-start)/step))
    bound=radius*np.deg2rad(abs(end-start)/n/2)
    least=1.
    for a in np.linspace(start,end,n,endpoint=False)+(end-start)/n/2:
        x,y=pair(a)
        gap=x.min_gap(y,1)
        if gap<1e-6:
            raise AssertionError((a,gap))
        least=min(least,gap)
    assert least>bound+1e-5, (start,end,least,bound)
    print(f'{start:>4} to {end:>4}°    {n:>4} checks    min {least:.4f} mm    movement ≤ {bound:.4f} mm')


def verify():
    p=Fan()
    for (u,v),(x,y) in zip(moves(),moves()[1:]):
        if x!=u:
            cover(lambda a:(p.place(1,a),p.place(2,v)),u,x)
        else:
            cover(lambda a:(p.place(1,u),p.place(2,a)),v,y)
    cover(lambda a:(p.place(1,12),p.place(2,a)),22,130)
    for v in (-8,0,8):
        for u in (0,-12 if v else 12):
            assert (p.place(1,u)^p.place(2,v)).volume()>1
    # Initial two guides. The blade never reaches the opposite hub,
    # and the connecting bar is lower than every foot.
    for i in [1,2]:
        cover(lambda a:(p.place(i,a),p.base),-12,130,step=.18)
    # Pairs two apart are concentric. Stroke difference ranges ±24°
    # and at exit it goes to 130−12°. Their meshes repeat up to rotation.
    cover(lambda a:(p.place(1,0),p.place(3,a)),-24,118,step=.18)
    print('All angular intervals clear. Bad gates blocked.')


if __name__=='__main__':
    verify()
