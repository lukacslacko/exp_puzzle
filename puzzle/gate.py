"""Finite CAD witness for THEORY.md. Units are arbitrary, fits are exact.

The parabolic profile is represented by chords. At k=2 the endpoints
1/2,1/4,1/16 are nodes. This model checks feasibility, never asymptotics.
"""
import json
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
from manifold3d import CrossSection
from .solid import arrays, block, profile_yz, checked
from .check import check_sweep


def flip(p):
    return p.transform([[0,1,0,0],[1,0,0,0],[0,0,1,0]])


def rail(extra=0):
    return profile_yz([(19,-1),(21,-1),(21,0),(21.5,1.5),
                       (18.5,1.5),(19,0)],(-10-extra,10+extra))


def groove(segments):
    knots=[(-1,-1),(-.5,-1)]+[(i/(2*segments),(i/(2*segments))**2)
            for i in range(segments+1)]+[(.75,.25)]
    path=[(-v,u) for u,v in reversed(knots)] + [(11,-1),(11,.75)]
    return CrossSection(path).extrude(3).translate((0,0,-6))


@lru_cache(None)
def slide(head,segments=16):
    p=block((-10,10),(-10,23),(-5,0))-groove(segments)-rail(1).translate((0,0,-5))
    p+=block((-10,10),(18,22),(-1,10.25))+rail().translate((0,0,11))
    if head:
        # Use world XY for the special post and lip, top of deck Z=-1.
        p=flip(p)
        p+=block((5,6),(0,.25),(-.5,19))
        p+=block((13,14),(2,2.25),(-.5,2.5))
        p+=block((13,14),(.8,2.25),(2,2.5))
    else:
        p+=block((0,.25),(0,.25),(-.5,4))
    return p


def deck(depth,u):
    p=slide(depth==0)
    if depth%2==0 and depth!=0:
        p=flip(p)
    return p.translate((u if depth%2 else 0,0 if depth%2 else u,-1-8*depth))


def carrier():
    a=block((0,12),(-4,4),(0,20))+block((11,15),(-.4,.4),(0,1))
    window=CrossSection([(5,-1),(7,-1),(7,.75),(4.5,.75),(4.5,.5),(5,0)])
    a-=window.extrude(22).translate((0,0,-1))
    triangle=CrossSection([(-1,-1),(10.5,10.5),(-1,10.5)])
    slot=triangle.extrude(2.5).rotate((90,0,0)).translate((0,-2.5,0))
    return a-slot


def vertical(extra=0):
    return CrossSection([(7.5,-7),(7.5,-8),(7,-9.5),(10,-9.5),(9.5,-8),(9.5,-7)]).extrude(15+extra)


def follower():
    return (block((7,11),(-8,-5.25),(0,15))+vertical()
            +block((9,10),(-6,-3),(10,10.5)))


def housing():
    # The two fixed beams replace two further decks. Join on the outside.
    beam=block((-10,10),(18,22),(0,4))-rail(1)
    h=beam.translate((0,0,2))+flip(beam).translate((0,0,10))
    for x,y,z in [
        ((8,22),(18,22),(4,14)), ((18,22),(8,20),(12,14)),
        ((1,3),(4,21),(19,22)), ((1,3),(18,21),(5,21)),
        ((-1,12),(4,5),(0,36)), ((-1,0),(-5,5),(0,36)),
        ((-.5,2),(-5,-4),(0,36)),((7.5,8.5),(-5,-4),(0,36)),
        ((1,2),(-5,5),(-.5,0)), ((7.5,8.5),(-5,5),(-.5,0)),
        ((-1,11),(-12,-10),(21,25)),((-1,0),(-12,-4),(21,25)),
        ((6.5,11),(-12,-8),(0,36))]:
        h+=block(x,y,z)
    return h-vertical(22).translate((0,0,-.5))


def sequence(k):
    d=Fraction(1,2)
    for _ in range(k):
        d=d*d
    return d


def start():
    return {'H': housing(), 'A': carrier(), 'B': follower(),
            'Q0': deck(2,-.75), 'Q1': deck(1,-1), 'Q2': deck(0,-1)}


def scene():
    meshes={}
    for name,p in start().items():
        v,f=arrays(p)
        meshes[name]=dict(pts=v.round(7).tolist(),triangles=f.tolist())
    Path('docs/gate.json').write_text(json.dumps(meshes,separators=(',',':'))+'\n')


def check_model():
    d=float(sequence(2))
    pieces=start()
    for name,p in pieces.items():
        print('Checking',name,round(checked(p).volume,4))
    for i,(name,p) in enumerate(pieces.items()):
        for other in list(pieces)[:i]:
            assert abs((p ^ pieces[other]).volume())<1.e-7,(name,other)

    def travel(name,delta,obstacles=None):
        for other in obstacles if obstacles is not None else pieces:
            if other!=name:
                check_sweep(pieces[name],delta,pieces[other],(name,other))
        pieces[name]=pieces[name].translate(delta)

    # Q0,Q1,Q2. Deliberately wrong motions must run into the gates.
    for a,b,vec in (('Q1','Q0',(.1,0,0)),('Q2','Q1',(0,.1,0)),
                    ('A','Q2',(.1,0,0)),('A','Q2',(0,0,.1)),('B','A',(0,0,.1))):
        assert (pieces[a].translate(vec)^pieces[b]).volume()>1e-5,(a,b)
    travel('Q0',(0,1.25,0))
    travel('Q1',(1.25,0,0))
    travel('Q2',(0,1+d,0))
    travel('A',(d,0,0))
    # Non-pair obstacles are stationary. Check their entire vertical paths
    # once. Relative motion within the pair repeats exactly every d units.
    for key in ('A','B'):
        for other in ('H','Q2','Q1','Q0'):
            check_sweep(pieces[key],(0,0,40),pieces[other],(key,other))
    travel('A',(0,0,d),['B'])
    travel('B',(0,0,d),['A'])
    for key in ('A','B'):
        pieces[key]=pieces[key].translate((0,0,40-d))
    travel('A',(50,0,0))
    travel('B',(0,0,50))
    travel('Q2',(0,-50,0))
    travel('Q1',(-50,0,0))
    travel('Q0',(0,-110,0))
    print('All witness segments and blocked tests passed.')


if __name__=='__main__':
    check_model()
    scene()
