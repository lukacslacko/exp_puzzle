"""Printed routes for every short order of the two cam profiles."""
import csv
from io import StringIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from .order import positions,roles,words
from .stride_pack import poses,sheet


def bundle():
    folder=Path('docs/files')
    with ZipFile(folder/'order.zip','w') as archive:
        def add(key,content):
            item=ZipInfo('order/'+key,(2026,1,1,0,0,0))
            item.external_attr=0o100644<<16
            archive.writestr(item,content,compress_type=ZIP_DEFLATED)
        add('LICENSE',Path('LICENSE').read_bytes())
        add('START.md',Path('ORDER-PRINT.md').read_bytes())
        add('shuttle-guide.md',Path('STRIDE-PRINT.md').read_bytes())
        for tag in ('A','B','case'):
            path=folder/f'stride-{tag}.stl'
            add(path.name,path.read_bytes())
        for path in sorted(folder.glob('order-*.stl')):
            add(path.name,path.read_bytes())
        raw=StringIO()
        out=csv.writer(raw)
        out.writerow(['order','Q0','Q1','Q2','Q3','Q4','set_points_mm_from_Q0','steps'])
        for word in words():
            p=list(map(float,positions(word,True)))
            route=list(poses(len(word),True,p))
            roles_used=['order-'+s+'.stl' for s in roles(word)]
            out.writerow([word,*roles_used,*['']*(5-len(p)),' / '.join(f'{v:.10g}' for v in p),len(route)])
            for back in (False,True):
                label='assemble' if back else 'disassemble'
                add(f'moves/{word}-{label}.csv',sheet(route,back))
        add('parts.csv',raw.getvalue())
    with ZipFile(folder/'order.zip') as archive:
        assert archive.testzip() is None and len(archive.namelist())==73
        print(len(archive.namelist()),'files')


if __name__=='__main__':
    bundle()
