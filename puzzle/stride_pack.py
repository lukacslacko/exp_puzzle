"""Generate verified coordinate lists for the demonstration. Units mm."""
import csv
from io import StringIO
import json
from math import ceil
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from .solid import arrays
from .stride import Stride,swap,limit,relaxed,axis


def poses(k,printed,stops=None):
    c=.3 if printed else 0
    if stops is None:
        stops=relaxed(k) if printed else [limit(i) for i in range(k+1)]
    d=stops[-1]+2*c
    xy=lambda i,u:axis(k-i,u)[:2]
    position={'A':(0,-8),'B':(0,0)}
    position.update({f'Q{i}':xy(i,-8 if i else -6) for i in range(k+1)})
    def move(piece,goal):
        before=position[piece]
        assert before!=goal
        position[piece]=goal
        return (piece,before,goal)
    for i,t in enumerate(stops):
        yield move(f'Q{i}',xy(i,t))
    yield move('A',(c,stops[-1]))
    pairs=ceil(96/d)
    for i in range(1,pairs+1):
        b=min(96,i*d)
        yield move('B',(b,0))
        assert -c-1e-8<=b-position['A'][0]<=stops[-1]+c+1e-8
        yield move('A',(min(96,b+c),stops[-1]) if i<pairs else None)
    yield move('B',None)
    for i in range(k,-1,-1):
        yield move(f'Q{i}',None)
    assert all(v is None for v in position.values())


def sheet(moves,backward):
    raw=StringIO()
    out=csv.writer(raw)
    out.writerow(['step','piece','action','final_X_mm','final_Y_mm'])
    for j,(p,start,end) in enumerate(reversed(moves) if backward else moves,1):
        if backward:
            start,end=end,start
        out.writerow([j,p,'insert' if start is None else 'out' if end is None else 'slide',
                      *(['',''] if end is None else [f'{t:.10g}' for t in end])])
    return raw.getvalue()


def bundle():
    folder=Path('docs/files')
    with ZipFile(folder/'stride.zip','w') as archive:
        def add(key,content):
            item=ZipInfo('stride/'+key,(2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('LICENSE',Path('LICENSE').read_bytes())
        add('START.md',Path('STRIDE-PRINT.md').read_bytes())
        for path in sorted(folder.glob('stride-*.stl')):
            add(path.name,path.read_bytes())
        for k in range(1,5):
            for printed in (False,True):
                route=list(poses(k,printed))
                print(k,printed,len(route))
                for back in (False,True):
                    sub='STL' if printed else 'ideal'
                    label='assemble' if back else 'disassemble'
                    add(f'{sub}/k{k}-{label}.csv',sheet(route,back))
    with ZipFile(folder/'stride.zip') as archive:
        assert archive.testzip() is None and len(archive.namelist())==24


def scene():
    p=Stride()
    meshes={}
    for name,part in dict(H=p.H,A=p.A,B=p.B,head=p.head,X=p.ordinary,Y=swap(p.ordinary)).items():
        v,f=arrays(part)
        meshes[name]=dict(pts=v.round(8).tolist(),triangles=f.tolist())
    Path('docs/stride.json').write_text(json.dumps(meshes,separators=(',',':'))+'\n')


if __name__=='__main__':
    scene()
    bundle()
