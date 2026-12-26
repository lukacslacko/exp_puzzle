"""Start the docs server as in README.md before this test."""
import csv
import io
import os
from pathlib import Path
import sys
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.moves import count,solution

base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
files=Path('docs/files')


def check_pack(k):
    n,m=k+1,2**k+1
    stem=f'scale-{k}'
    with ZipFile(files/(stem+'.zip')) as archive:
        def data(name):
            return archive.read(stem+'/'+name)
        assert not archive.testzip()
        assert data('LICENSE')==Path('LICENSE').read_bytes()
        for tag in ('stand','plate'):
            name=f'{stem}-{tag}.stl'
            assert data(name)==(files/name).read_bytes()
        expected=list(solution(n,m))
        assert len(expected)==count(n,m)
        state=['out']*n
        for direction in ('assemble','disassemble'):
            rows=csv.reader(io.StringIO(data(direction+'.csv').decode()))
            next(rows)
            for i,rec in enumerate(rows):
                step,level,action,start,end,fr,to=rec
                j=int(level)-1
                assert int(step)==i+1
                assert state[j]==start
                expected_step=expected[i if direction=='disassemble' else -i-1]
                assert (j,str(expected_step[1]))==(expected_step[0],end if direction=='disassemble' else start)
                for q,d in ((start,fr),(end,to)):
                    assert d==('out' if q=='out' else str(6*int(q)-3*m))
                state[j]=end
            assert i+1==len(expected)
            assert state==(['0'] if direction=='assemble' else ['out'])*n


def check_page(page):
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg: errors.append(msg.text) if msg.type=='error' else None)
    for k in (3,1,2,4):
        n,m=k+1,2**k+1
        check_pack(k)
        page.goto(base+f'scale.html?k={k}#motion')
        page.wait_for_function('typeof models!=="undefined" && models!==null',timeout=12000)
        assert page.evaluate('n')==n
        assert page.evaluate('steps.length-1')==count(n,m)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        if k==3: page.locator('#motion').screenshot(path='work/scale-desktop.png')
        # Compare every indexed position with the recursive browser
        # enumerator, and every move with the independent Python solution.
        if os.getenv('PUZZLE_URL') is None:
            got=page.evaluate("""() => {
              const all=schedule(n,m),rows=[];
              for(let i=1;i<steps.length;i++){
                const v=state(i);
                if(v.i!==all[i].i||v.t!==all[i].t||v.p.some((x,j)=>x!==all[i].p[j]))throw Error(i);
                rows.push([v.i,isFinite(v.t)?v.t:'out']);
              }
              return rows;
            }""")
            assert got==[list(t) for t in solution(n,m)]
        page.locator('#top').click()
        assert page.evaluate('state(at).i===n-1')
        page.locator('#jump').fill(str(count(n,m)-1))
        page.locator('#jump').press('Enter')
        assert page.evaluate('at===steps.length-2')
        page.locator('#direction').select_option('-1')
        page.locator('#top').click()
        assert page.evaluate('state(at+1).i===n-1')
        page.locator('#speed').select_option('64')
        page.locator('#next').click()
        page.wait_for_function('!sign')
        for d in (1,12):
            page.evaluate("d=>{$('levels').value=d;growth()}",d)
            assert page.locator('#required').inner_text()==f'{count(d+1,2**d+1):,}'
        assert not errors,errors
        print(k,'passed', flush=True)
    with page.expect_download() as downloaded:
        page.locator('#export').click()
    with ZipFile(files/'scale-4.zip') as archive:
        assert downloaded.value.path().read_bytes()==archive.read('scale-4/assemble.csv')
    page.set_viewport_size(dict(width=375,height=820))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#motion').screenshot(path='work/scale-mobile.png')
    page.locator('#numbers').screenshot(path='work/scale-growth.png')
    assert not errors,errors


if __name__=='__main__':
    with sync_playwright() as runtime:
        browser=runtime.chromium.launch()
        page=browser.new_page(viewport=dict(width=1200,height=860))
        check_page(page)
        browser.close()
