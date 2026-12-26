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


def sheet(name,n,reverse):
    m=5 if name=='five' else 3
    fan=name=='fan'
    moveset=mono.solution(n) if name=='mono' else moves.solution(n,m)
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
        return t if t=='out' else (t*2-m)*(4 if fan else 3)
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
        text=re.sub(r'\]\(((?:[A-Z]+\.md|puzzle/|docs/img/)[^)]*)\)',r']('+root+r'\1)',text)
        if name in ('cross','five'):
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


if __name__=='__main__':
    for name in FAMILIES:
        bundle(name)
