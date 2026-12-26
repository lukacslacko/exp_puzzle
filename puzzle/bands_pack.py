"""STL pairs and assembly lists for the finite prefixes of the relief construction."""
import csv
import io
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from .bands import Bands, moves, count


def sheet(design,n,reverse):
    positions=[0]*(n+1)
    records=[]
    for i,t in moves(n):
        records.append((i,positions[i],t))
        positions[i]=t
    assert positions[1:]==['out']*n and len(records)==count(n)
    if reverse:
        records=[(i,b,a) for i,a,b in reversed(records)]
    out=io.StringIO()
    writer=csv.writer(out)
    writer.writerow(['step','plate','action','from_station','to_station','from_mm','to_mm'])
    for j,(i,a,b) in enumerate(records,1):
        action='insert' if a=='out' else 'remove' if b=='out' else 'slide'
        def position(q):
            return 'out' if q=='out' else f'{design.offset(i,q):g}'
        writer.writerow([j,i,action,a,b,position(a),position(b)])
    return out.getvalue()


def bundle(short):
    design=Bands(short=short)
    stem='bands-small' if short else 'bands'
    span=int(2*design.width)
    n=len(design.zones)
    parts=Path('docs/files')
    root='https://github.com/lukacslacko/exp_puzzle/blob/main/'
    guide=Path('BANDS.md').read_text()
    for path in ('RELIEF.md','CROSS.md','docs/img/'):
        guide=guide.replace(']('+path,']('+root+path)
    with ZipFile(parts/(stem+'.zip'),'w') as archive:
        def add(key,content):
            item=ZipInfo(stem+'/'+key,(2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('START.txt',f"""Use the {span} mm column in BANDS.md.
Print one {stem}-stand and {n} identical copies of {stem}-plate.
You can try just two moving plates first. Use the CSV for the number of
plates you printed. The stand is excluded. Count upwards from plate 1.

Station 0 is home. Millimetres are signed offsets from the stand centre
along each plate's exit axis. Some far stops are negative. The last
insertion continues straight to the station before the far stop.
The first removal is its exact reverse.

Experimental clearances. Sliced offline. Untested in plastic.
https://lukacslacko.github.io/exp_puzzle/bands.html?span={span}&n={n}#motion
""")
        add('LICENSE',Path('LICENSE').read_bytes())
        add('BANDS.md',guide)
        for tag in ('stand','plate'):
            name=f'{stem}-{tag}.stl'
            add(name,(parts/name).read_bytes())
        for size in range(2,n+1):
            for reverse,name in [(True,'assemble'),(False,'disassemble')]:
                add(f'moves/{size}-{name}.csv',sheet(design,size,reverse))
    with ZipFile(parts/(stem+'.zip')) as archive:
        assert archive.testzip() is None
        print(stem,len(archive.namelist()),'files')


if __name__=='__main__':
    bundle(True)
    bundle(False)
