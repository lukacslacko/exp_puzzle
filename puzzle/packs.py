"""Reproducible, per-family archives of original STL files and instructions."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import csv
import io
from . import mono,moves

FAMILIES = {
    'cross': ('CROSS', ['cross-stand','cross-plate'], 'index', 'Print one cross-stand and n copies of cross-plate. Use only the 3-section instructions.'),
    'five': ('CROSS', ['five-stand','five-plate'], 'index', 'Print one five-stand and n copies of five-plate. Use only the 5-section instructions.'),
    'fan': ('FAN', ['fan-stand','fan-blade'], 'fan', 'Print one fan-stand and n copies of fan-blade. Turn the printed blades over before assembly.'),
    'mono': ('MONO',['mono'],'mono','Print n+1 copies of mono. Set aside one for the fixed base.'),
    'stair': ('STAIR',['stair-stand','stair-x','stair-y'],'stair','Print one stair-stand. Alternate X and Y, starting with X, for n moving plates.'),
}


def sheet(name,n,reverse,m=None,short=False):
    if m is None:
        m=5 if name=='five' else 3
    fan=name=='fan'
    moveset=mono.solution(n) if name=='mono' else moves.solution(n,m,short)
    position=[0]*n
    records=[]
    for i,t in moveset:
        records.append((i+1,position[i],t))
        position[i]=t
    assert position==['out']*n
    if reverse:
        records=[(i,b,a) for i,a,b in reversed(records)]
    out=io.StringIO()
    writer=csv.writer(out)
    unit='degrees' if fan else 'mm'
    writer.writerow(['step','blade' if fan else 'plate','action','from_station','to_station','from_'+unit,'to_'+unit])
    def coord(t):
        return t if t=='out' else f'{(t*2-m)*(4 if fan else 3):g}'
    for j,(i,a,b) in enumerate(records,1):
        action='insert' if a=='out' else 'remove' if b=='out' else 'rotate' if fan else 'slide'
        writer.writerow([j,i,action,a,b,coord(a),coord(b)])
    return out.getvalue()


def bundle(name):
    guide,stems,page,how=FAMILIES[name]
    parts=Path('docs/files')
    intro=f'''{how}

Start with n=2. The number in each CSV filename is n, excluding the fixed
copy or stand. Count the moving pieces from the bottom. Station 0 is home.
Positive millimetres mean travel toward the exit, measured from mid-stroke.
Positive degrees mean counterclockwise as seen from above.
Read the included assembly guide for the orientation of the first piece.

Experimental clearances. All parts have been sliced offline but not print tested.
View the solution at https://lukacslacko.github.io/exp_puzzle/{page}.html#motion
Print settings at https://github.com/lukacslacko/exp_puzzle/blob/main/PRINTING.md
'''
    if name in ('cross','five'):
        intro += '\nSee CROSS.md for the plus and dot rule. Use end-marks.pdf only for older plain plates.\n'
        if name=='five':
            intro=intro.replace('index.html#motion','index.html?m=5#motion')
    with ZipFile(parts/(name+'.zip'),'w') as archive:
        def add(key,content):
            item=ZipInfo(name+'/'+key, (2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('START.txt',intro)
        add('LICENSE',Path('LICENSE').read_bytes())
        text=Path(guide+'.md').read_text()
        text=text.replace('](docs/files/','](')
        import re
        root='https://github.com/lukacslacko/exp_puzzle/blob/main/'
        text=re.sub(r'\]\(((?:[A-Z-]+\.md|puzzle/|tests/|docs/img/)[^)]*)\)',r']('+root+r'\1)',text)
        if name in ('cross','five'):
            add('end-marks.pdf',(parts/'end-marks.pdf').read_bytes())
            lines=text.splitlines()
            text='\n'.join(x for x in lines if ('five-stand.stl' if name=='cross' else 'cross-stand.stl') not in x)
        add(guide+'.md',text)
        for stem in stems:
            add(stem+'.stl',(parts/(stem+'.stl')).read_bytes())
        for n in range(2,6):
            add(f'moves/{n}-assemble.csv',sheet(name,n,True))
            add(f'moves/{n}-disassemble.csv',sheet(name,n,False))
    with ZipFile(parts/(name+'.zip')) as archive:
        assert archive.testzip() is None
        print(name,len(archive.namelist()),'files')


def short_return(m):
    """The new moving plate takes the original stand of its size."""
    parts=Path('docs/files')
    stem=f'short-{m}'
    stand='cross-stand.stl' if m==3 else 'five-stand.stl'
    guide=Path('SHORT.md').read_text()
    root='https://github.com/lukacslacko/exp_puzzle/blob/main/'
    guide=guide.replace('](docs/img/','](https://lukacslacko.github.io/exp_puzzle/img/')
    for link in ('CROSS.md','CROSS-PLAY.md','PRINTING.md','tests/','puzzle/'):
        guide=guide.replace(']('+link,']('+root+link)
    with ZipFile(parts/(stem+'.zip'),'w') as archive:
        def add(key,content):
            info=ZipInfo(stem+'/'+key,(2026,1,1,0,0,0))
            info.external_attr=0o100644<<16
            archive.writestr(info,content,compress_type=ZIP_DEFLATED)
        add('START.txt',f"""Print one {stand} and at least two copies of {stem}-plate.stl.
Keep the plates with triangle marks together. Read SHORT.md for the rule.
This size has {m} sections. The triangle is station 0.5, the plus is 0,
and the large dot is {m}. Number the plates from the bottom, starting at 1.
All dimensions in mm. Sliced offline. No physical test yet.
https://lukacslacko.github.io/exp_puzzle/short.html?m={m}#motion
""")
        add('LICENSE',Path('LICENSE').read_bytes())
        add('SHORT.md',guide)
        for file in (stand,stem+'-plate.stl'):
            add(file,(parts/file).read_bytes())
        for reverse,way in enumerate(('disassemble','assemble')):
            for n in range(2,6):
                add(f'moves/{n}-{way}.csv',sheet(stem,n,reverse,m,True))


def open_frames(k):
    parts=Path('docs/files')
    stem=f'scale-{k}'
    guide=Path('SCALE.md').read_text()
    root='https://github.com/lukacslacko/exp_puzzle/'
    guide=guide.replace('](docs/img/','](https://lukacslacko.github.io/exp_puzzle/img/')
    guide=guide.replace('](CROSS.md)',']('+root+'blob/main/CROSS.md)')
    guide=guide.replace('](tests/slice.py)',']('+root+'blob/main/tests/slice.py)')
    m=2**k+1
    with ZipFile(parts/(stem+'.zip'),'w') as archive:
        def add(key,content):
            item=ZipInfo(stem+'/'+key, (2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('START.txt',f"""Print one {stem}-stand and {k+1} copies of {stem}-plate.
This is the k={k} row in SCALE.md. Read the guide before printing.
Station 0 is home. Station {m} is {3*m} mm past the middle toward the exit.
The list counts pieces starting at 1 on the bottom.
The last insertion into the stack continues directly to station {m-1}.
View the solution at https://lukacslacko.github.io/exp_puzzle/scale.html?k={k}#motion
""")
        add('LICENSE',Path('LICENSE').read_bytes())
        add('SCALE.md',guide)
        for tag in ('stand','plate'):
            name=f'{stem}-{tag}.stl'
            add(name,(parts/name).read_bytes())
        for reverse,name in [(True,'assemble'),(False,'disassemble')]:
            add(name+'.csv',sheet(stem,k+1,reverse,m))
    with ZipFile(parts/(stem+'.zip')) as archive:
        assert archive.testzip() is None
        print(stem,len(archive.namelist()),'files')


if __name__=='__main__':
    for name in FAMILIES:
        bundle(name)
    for m in (3,5):
        short_return(m)
    for k in range(1,5):
        open_frames(k)
