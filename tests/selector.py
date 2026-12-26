"""Check 40 setups against the included lists and the clickable map."""
import csv
import os
from pathlib import Path
import sys
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.selector import Selector,sections
from puzzle.identical import Identical
from puzzle.moves import solution,count

base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
files=Path('docs/files')


def check_pack(design):
    stem=design.stem
    with ZipFile(files/(stem+'.zip')) as archive:
        def data(name):
            return archive.read(stem+'/'+name)
        assert not archive.testzip()
        assert data('LICENSE')==Path('LICENSE').read_bytes()
        names=['identical.stl'] if stem=='identical' else [f'{stem}-{tag}.stl' for tag in ('stand','plate')]
        for name in names:
            assert data(name)==(files/name).read_bytes()
        for k in range(1,len(design.zones)+1):
            m=sections(k)
            for n in range(2,6):
                expected=list(solution(n,m))
                assert len(expected)==count(n,m)
                state=['out']*n
                for direction in ('assemble','disassemble'):
                    sheet=data(f'moves/setting-{k}/{n}-{direction}.csv')
                    rows=csv.reader(sheet.decode().splitlines())
                    next(rows)
                    for i,rec in enumerate(rows):
                        step,level,action,start,stop,fr,to=rec
                        j=int(level)-1
                        assert int(step)==i+1
                        assert state[j]==start
                        move=expected[i if direction=='disassemble' else -i-1]
                        assert (j,str(move[1]))==(move[0],stop if direction=='disassemble' else start)
                        assert action==('insert' if start=='out' else 'remove' if stop=='out' else 'slide')
                        for q,d in ((start,fr),(stop,to)):
                            assert d==('out' if q=='out' else f'{design.offset(k,int(q)):g}')
                        state[j]=stop
                    assert i+1==len(expected)
                    assert state==(['0'] if direction=='assemble' else ['out'])*n


def check_page(page):
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
    with ZipFile(files/'sample-bar.zip') as archive:
        assert not archive.testzip()
        for name in ('sample-bar.stl','sample-socket.stl'):
            assert archive.read('sample-bar/'+name)==(files/name).read_bytes()
    for span in (157,195,245):
        design=Identical() if span==195 else Selector(compact=span==157)
        check_pack(design)
        page.goto(base+f'selector.html?span={span}&k=2#motion')
        page.wait_for_function('typeof models!=="undefined" && !!models',timeout=15000)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.evaluate('[n,band.span,steps.length-1]')==[3,span,53]
        if span==195:
            assert page.evaluate('models[1].pts.every(([x,y,z],i)=>{const a=models[0].pts[i];return a[0]===x+42&&a[1]===y&&a[2]===z;})')
            assert page.evaluate('models[1].pts.length')>100
            page.locator('#motion').screenshot(path='work/one-model.png')
            page.locator('#offset').screenshot(path='work/one-guide.png')
            page.evaluate("$('feed').value=85;insertFirst()")
            assert page.locator('#feed-distance').inner_text().startswith('-21 mm')
            page.locator('#offset').screenshot(path='work/one-inserted.png')
            page.locator('#single').screenshot(path='work/one-pack.png')
        for k in range(1,len(design.zones)+1):
            m=sections(k)
            page.locator('#m').select_option(str(m))
            for n in range(2,6):
                page.locator('#n').select_option(str(n))
                page.wait_for_function('!!models')
                s=count(n,m)
                assert page.evaluate('[n,m,band.k,band.span,steps.length-1]')==[n,m,k,span,s]
                assert page.evaluate('[grid.visits,grid.first.length]')==[s-n+1,2*(m+1)**(n-1)]
                assert page.evaluate('grid.indices.every((q,i)=>grid.first[q]===i)')
                assert page.evaluate('[bandOffset(0,0),bandOffset(0,m)]')==list(design.zones[k-1])
                page.locator('#top').click()
                assert page.evaluate('state(at).i===n-1')
                assert page.evaluate('at')==count(n-1,m)-(n-2)+1
                if k==2 and n==3:
                    page.locator('#positions').screenshot(path='work/selector-map.png')
                    page.locator('#grid').click(position={'x':4,'y':5})
                    assert page.evaluate('at===0')
                if k==n-1:
                    with ZipFile(files/(design.stem+'.zip')) as archive:
                        for d,mode in [('1','disassemble'),('-1','assemble')]:
                            page.locator('#direction').select_option(d)
                            with page.expect_download() as downloaded:
                                page.locator('#export').click()
                            sheet=archive.read(f'{design.stem}/moves/setting-{k}/{n}-{mode}.csv')
                            assert downloaded.value.path().read_bytes()==sheet
                    page.locator('#direction').select_option('1')
                assert not errors,errors
            print(span,k,'passed for 2–5 plates',flush=True)
    for k in range(1,19):
        page.evaluate("d=>{$('levels').value=d;growth()}",k)
        s=count(k+1,sections(k))
        assert page.locator('#required').inner_text()==f'{s:,}'
        assert page.locator('#fraction').inner_text()==f'{100*(s-k)/(2*(sections(k)+1)**k):.3f}%'
    page.set_viewport_size(dict(width=375,height=820))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#motion').screenshot(path='work/selector-mobile.png')
    page.locator('#numbers').screenshot(path='work/selector-growth.png')
    page.locator('#span').select_option('157')
    page.wait_for_function('!!models&&m===9&&band.span===157')
    page.locator('#match').click()
    page.wait_for_function('!!models&&n===4')
    assert page.locator('#time').get_attribute('max')=='1335'
    assert not errors,errors


if __name__=='__main__':
    with sync_playwright() as runtime:
        browser=runtime.chromium.launch()
        page=browser.new_page(viewport=dict(width=1200,height=860))
        check_page(page)
        browser.close()
