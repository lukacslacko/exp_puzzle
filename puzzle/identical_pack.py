"""One moving-part STL and a separate, optional fit test."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
from .identical import Identical
from .selector_pack import sheet


def bundle(sample):
    design=Identical()
    stem='sample-bar' if sample else 'identical'
    parts=Path('docs/files')
    root='https://github.com/lukacslacko/exp_puzzle/blob/main/'
    guide=Path('IDENTICAL.md').read_text()
    guide=guide.replace('](docs/img/','](images/')
    guide=re.sub(r'\]\(((?:[A-Z-]+\.md|puzzle/)[^)]*)\)',r']('+root+r'\1)',guide)
    with ZipFile(parts/(stem+'.zip'),'w') as archive:
        def add(key,content):
            item=ZipInfo(stem+'/'+key,(2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('LICENSE',Path('LICENSE').read_bytes())
        if sample:
            add('START.txt',"""Fit check for the straight starter socket. Print one of each sample.
Clear all brim and support. Align the bar with the opening, pin up.
The pin runs in the centre of the ceiling. Test sliding lengthwise
and gentle pull across the slot. The two samples should slide without
lifting apart. Do not force them. These are offcuts, not puzzle pieces.

Offline estimate for the pair at 0.16 mm and 15% infill is 5.7 g PLA.
These experimental files are untested in plastic.
https://lukacslacko.github.io/exp_puzzle/selector.html#single
""")
            for name in ('sample-bar.stl','sample-socket.stl'):
                add(name,(parts/name).read_bytes())
            add('joint.png',Path('docs/img/sample-bar.png').read_bytes())
        else:
            add('START.txt',"""Print three copies of identical.stl to start, or up to six for
the included lists. One copy is the base. The other copies move.
For three printed copies use the 2-plate instructions. For five copies
use the 4-plate instructions. No separate stand is needed.

Point the base east. Measure signed offsets from the midpoint of the
WEST edge of the base. Its pin is 42 mm east of the origin.
Use setting 1 for the shortest solution. Read IDENTICAL.md first.

The optional starter-joint sample is a separate download.
https://lukacslacko.github.io/exp_puzzle/files/sample-bar.zip
The rails have nominal play. No physical print has been tested.
https://lukacslacko.github.io/exp_puzzle/selector.html?span=195&k=1&n=2#motion
""")
            add('IDENTICAL.md',guide)
            add('identical.stl',(parts/'identical.stl').read_bytes())
            for name in ('identical-pair.png','identical-start.png','sample-bar.png'):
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
