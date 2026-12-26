"""One reproducible archive per selector pair with full move lists."""
import csv
import io
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from .selector import Selector,sections
from .moves import solution,count


def sheet(design,k,n,reverse):
    positions=[0]*n
    records=[]
    m=sections(k)
    for i,t in solution(n,m):
        records.append((i,positions[i],t))
        positions[i]=t
    assert positions==['out']*n and len(records)==count(n,m)
    out=io.StringIO()
    writer=csv.writer(out)
    writer.writerow(['step','plate','action','from_station','to_station','from_mm','to_mm'])
    def position(q):
        return 'out' if q=='out' else f'{design.offset(k,q):g}'
    if reverse:records=((i,b,a) for i,a,b in reversed(records))
    for j,(i,a,b) in enumerate(records,1):
        action='insert' if a=='out' else 'remove' if b=='out' else 'slide'
        writer.writerow([j,i+1,action,a,b,position(a),position(b)])
    return out.getvalue()


def bundle(compact):
    design=Selector(compact=compact)
    stem=design.stem
    span=int(2*design.width)
    parts=Path('docs/files')
    root='https://github.com/lukacslacko/exp_puzzle/blob/main/'
    guide=Path('SELECTOR.md').read_text()
    for path in ('CROSS.md','FIT.md','TRACK-PLAY.md','BANDS.md','POSITIONS.md','RELIEF.md'):
        guide=guide.replace(']('+path,']('+root+path)
    guide=guide.replace('](docs/img/','](images/')
    with ZipFile(parts/(stem+'.zip'),'w') as archive:
        def add(key,content):
            item=ZipInfo(stem+'/'+key,(2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('START.txt',f"""Use the {span} mm column in SELECTOR.md.
Print one {stem}-stand and two to five copies of {stem}-plate.
Begin with setting 1 and two plates. Use the same setting throughout
the stack. To try the next setting take it apart, change the initial
position and insert each pin in the new groove.

In moves/ choose the folder for your setting and the CSV for the number
of moving plates. Plate 1 is the lowest one. No CSV row moves the stand.
Station 0 is home. Millimetres are signed offsets from the stand centre
along each plate's own exit axis. Some far stops are negative.

Experimental clearances. Sliced offline. Untested in plastic.
https://lukacslacko.github.io/exp_puzzle/selector.html?span={span}&k=1&n=2#motion
""")
        add('LICENSE',Path('LICENSE').read_bytes())
        add('SELECTOR.md',guide)
        for tag in ('stand','plate'):
            name=f'{stem}-{tag}.stl'
            add(name,(parts/name).read_bytes())
        for name in ('selector-tracks.png','selector-four.png'):
            add('images/'+name,Path('docs/img',name).read_bytes())
        for k in range(1,len(design.zones)+1):
            for size in range(2,6):
                for reverse,name in [(True,'assemble'),(False,'disassemble')]:
                    add(f'moves/setting-{k}/{size}-{name}.csv',sheet(design,k,size,reverse))
    with ZipFile(parts/(stem+'.zip')) as archive:
        assert archive.testzip() is None
        print(stem,len(archive.namelist()),'files')


if __name__=='__main__':
    bundle(True)
    bundle(False)
