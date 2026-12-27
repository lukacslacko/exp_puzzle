"""Cross-check release packs, move tuples, display counts and local links."""
import csv
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from zipfile import ZipFile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle import moves,mono,packs

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.ids=set()
    def handle_starttag(self,tag,attrs):
        values=dict(attrs)
        for k in ('src','href'):
            if k in values:self.links.append(values[k])
        if 'id' in values:
            assert values['id'] not in self.ids
            self.ids.add(values['id'])


def links():
    docs=Path('docs')
    parsed={}
    for path in docs.glob('*.html'):
        result=Links()
        result.feed(path.read_text())
        parsed[path]=result
    for path,result in parsed.items():
        for link in result.links:
            url=urlsplit(link)
            if url.scheme:continue
            dest=docs/url.path if url.path else path
            if dest.is_dir():dest=dest/'index.html'
            assert dest.is_file(),(path,link)
            if url.fragment:
                assert url.fragment in parsed[dest].ids,(path,link)
    for md in Path('.').glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
            url=urlsplit(link)
            if not url.scheme and url.path:
                assert Path(url.path).exists(),(md,link)


def check(name,stems):
    m=5 if name=='five' else 3
    count=mono.count if name=='mono' else lambda n:moves.count(n,m)
    row=next(x for x in Path('README.md').read_text().splitlines() if x.startswith('|') and name+'.zip' in x)
    assert [int(s.replace(',','')) for s in row.split('|')[3:6]]==[count(n) for n in (3,5,8)]
    folder=Path('docs/files')
    with ZipFile(folder/(name+'.zip')) as z:
        def get(s):
            return z.read(name+'/'+s)
        assert not z.testzip()
        assert get('LICENSE')==Path('LICENSE').read_bytes()
        if name in ('cross','five'):
            from puzzle.labels import pdf,sheet
            assert get('end-marks.pdf')==(folder/'end-marks.pdf').read_bytes()==pdf(sheet())
        for stem in stems:
            assert get(stem+'.stl')==(folder/(stem+'.stl')).read_bytes()
        for n in range(2,6):
            pos=['out']*n
            for mode in ('assemble','disassemble'):
                reader=csv.reader(get(f'moves/{n}-{mode}.csv').decode().splitlines())
                next(reader)
                for j,(step,piece,action,a,b,_,_) in enumerate(reader,1):
                    assert int(step)==j
                    i=int(piece)-1
                    assert pos[i]==a
                    pos[i]=b
                assert j==count(n)
                assert pos==(['out'] if mode=='disassemble' else ['0'])*n


if __name__=='__main__':
    links()
    for name,(_,stems,_,_) in packs.FAMILIES.items():
        check(name,stems)
        print(name,'passed')
