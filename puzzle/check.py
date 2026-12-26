"""Numerical solid sweeps on continuous segments, using triangle prisms.

A swept solid is the union of the initial solid with sweeps of the forward
faces. Testing each separately avoids a large union of coplanar faces.
"""
import numpy as np
from .solid import arrays, M, checked
from .cross import Cross


def check_sweep(mover, delta, fixed, name=''):
    delta = np.asarray(delta, dtype=float)
    def clear(part):
        overlap = (part ^ fixed).volume()
        assert abs(overlap) < 1e-6, (name, delta, overlap)
    clear(mover)
    v, f = arrays(mover)
    for tri in v[f]:
        if np.cross(tri[1]-tri[0], tri[2]-tri[0]) @ delta > 1e-8:
            clear(M.hull_points(np.vstack([tri, tri+delta])))


def cross_check(p):
    for piece in (p.base, p.plate):
        checked(piece)
    m = p.m
    # The base supplies the first and second guides, without a pin.
    # After 2 levels only the two closest neighbours can matter.
    far = 4*p.width
    for i, d in ((1,(far,0,0)),(2,(0,far,0))):
        check_sweep(p.place(i,0), d, p.base, 'stand')
    # Third slides toward -X. Both pieces can visit opposite extremes.
    check_sweep(p.place(3,0), (-far,0,0), p.place(1,0), 'rails')
    # Adjacent pair. All horizontal and vertical legs, plus an open exit.
    for j in range(m):
        check_sweep(p.place(1,0),(2*p.a,0,0),p.place(2,j),'crossbar')
        q = m if j%2 == 0 else 0
        check_sweep(p.place(2,j),(0,6 if j+1 < m else far,0),p.place(1,q),'riser')
        for wrong in (m-q, m/2):
            assert (p.place(2,j+.5) ^ p.place(1,wrong)).volume() > 1
    print('Passed sweep and blocked gates', p)


if __name__ == '__main__':
    for m in (3,5):
        for fit, play in ((0,0),(.20,.40)):
            cross_check(Cross(m, fit, play))
