"""Cross-check both finite model files, station sequences and pin diagrams."""
import csv
import io
import os
from pathlib import Path
import sys
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.bands import Bands,moves,count,end,interval

base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
files=Path('docs/files')


def check_pack(design,n):
    stem='bands-small' if design.short else 'bands'
    with ZipFile(files/(stem+'.zip')) as archive:
        def data(name):
            return archive.read(stem+'/'+name)
        assert not archive.testzip()
        assert data('LICENSE')==Path('LICENSE').read_bytes()
        for tag in ('stand','plate'):
            name=f'{stem}-{tag}.stl'
            assert data(name)==(files/name).read_bytes()
        expected=list(moves(n))
        assert len(expected)==count(n)
        state=['out']*(n+1)
        for direction in ('assemble','disassemble'):
            rows=csv.reader(io.StringIO(data(f'moves/{n}-{direction}.csv').decode()))
            next(rows)
            for i,rec in enumerate(rows):
                step,level,action,start,stop,fr,to=rec
                j=int(level)
                assert int(step)==i+1
                assert state[j]==start
                move=expected[i if direction=='disassemble' else -i-1]
                assert (j,str(move[1]))==(move[0],stop if direction=='disassemble' else start)
                for q,d in ((start,fr),(stop,to)):
                    assert d==('out' if q=='out' else f'{design.offset(j,int(q)):g}')
                state[j]=stop
            assert i+1==len(expected)
            assert state[1:]==(['0'] if direction=='assemble' else ['out'])*n
        return [data(f'moves/{n}-{mode}.csv') for mode in ('disassemble','assemble')]


def check_page(page):
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
    for span,n in ((113,3),(113,2),(245,2),(245,3),(245,4)):
        design=Bands(short=span==113)
        sheets=check_pack(design,n)
        page.goto(base+f'bands.html?span={span}&n={n}#motion')
        page.wait_for_function('typeof models!=="undefined" && !!models',timeout=12000)
        assert page.evaluate('[n,band.span,steps.length-1]')==[n,span,count(n)]
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.locator('#tracks circle').count()==n-1
        if n==4:page.locator('#motion').screenshot(path='work/bands-desktop.png')
        all_states=page.evaluate("""steps.slice(1).map(s=>[s.i+1,isFinite(s.t)?s.t:'out',s.p.map((q,i)=>isFinite(q)?bandOffset(i,q):null)])""")
        pos=[d[0] for d in design.zones[:n]]
        for (i,t,where),(j,u) in zip(all_states,moves(n),strict=True):
            assert (i,t)==(j,u)
            pos[i-1]=None if t=='out' else design.offset(i,t)
            assert where==pos
        page.locator('#which').select_option(str(n-1))
        assert page.locator('#tracks circle').count()==1
        page.locator('#which').select_option('0')
        page.locator('#top').click()
        assert page.evaluate('state(at).i===n-1')
        page.locator('#jump').fill(str(count(n)-1))
        page.locator('#jump').press('Enter')
        assert page.evaluate('at===steps.length-2')
        assert page.locator('#tracks circle').count()==0
        for direction,sheet in zip(('1','-1'),sheets):
            page.locator('#direction').select_option(direction)
            with page.expect_download() as downloaded:
                page.locator('#export').click()
            assert downloaded.value.path().read_bytes()==sheet
        page.locator('#top').click()
        assert page.evaluate('state(at+1).i===n-1')
        page.locator('#speed').select_option('64')
        page.locator('#next').click()
        page.wait_for_function('!sign')
        assert not errors,errors
        print(span,n,'passed', flush=True)
    for k in range(1,13):
        page.evaluate("d=>{$('levels').value=d;growth()}",k)
        assert page.locator('#required').inner_text()==f'{count(k+1):,}'
        assert page.locator('#bottom').inner_text()==f'{2**(k*k):,}'
        a,b=interval(k+1)
        assert page.evaluate('finePitch('+str(k)+')')==float((b-a)/end(k+1))
    page.locator('#ridge').select_option('1')
    page.evaluate("$('across').value=50;sectionDrawing()")
    assert page.locator('#contact').inner_text()=='2 mm overlap at tip'
    page.locator('#centre').click()
    assert page.locator('#contact').inner_text()=='Tip just fits'
    page.set_viewport_size(dict(width=375,height=820))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#motion').screenshot(path='work/bands-mobile.png')
    page.locator('#numbers').screenshot(path='work/bands-growth.png')
    page.locator('#m').select_option('113')
    page.wait_for_function('!!models&&n===3&&band.span===113')
    assert page.locator('#time').get_attribute('max')=='57'
    assert not errors,errors


if __name__=='__main__':
    with sync_playwright() as runtime:
        browser=runtime.chromium.launch()
        page=browser.new_page(viewport=dict(width=1200,height=860))
        check_page(page)
        browser.close()
