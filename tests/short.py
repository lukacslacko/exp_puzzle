"""Walk the entire half-tick graph and verify every change of plate."""
import csv
import os
from pathlib import Path
import sys
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.moves import count,solution
from puzzle.cross import ShortCross
from puzzle.packs import sheet
from tests.marks import schedules

base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')


def walk(n,m):
    # Work in units of 3 mm. The doubled plate coordinates below include
    # every corner and the midpoint of each ordinary 6 mm interval.
    last=2*m
    pairs=ShortCross(m,0,0).path
    spans=[((3*m-x)//3,(3*m-y)//3) for x,y in pairs]
    def on_track(lower,upper):
        return any(min(x,u)<=upper<=max(x,u) and min(y,v)<=lower<=max(y,v)
                   for (x,y),(u,v) in zip(spans,spans[1:]))
    values=range(last+1)
    inside=[[on_track(i,j) for j in values] for i in values]
    # Independent count of all legal tuples, including disconnected ones.
    levels=[1]*len(values)
    for _ in range(n-1):
        levels=[sum(levels[i] for i in values if inside[i][j]) for j in values]
    size=sum(levels)
    p=[0]*n
    position=1
    previous=(-1,0)
    strokes=[]
    while True:
        possible=[]
        for i,v in enumerate(p):
            for d in (-1,1):
                u=v+d
                if u<0 or u>last:continue
                if i and not inside[p[i-1]][u]:continue
                if i+1<n and not inside[u][p[i+1]]:continue
                possible.append((i,d))
        if previous[0]>=0:
            possible.remove(previous)
        if p[-1]==last:
            assert p==[last]*n and not possible
            break
        assert len(possible)==1,(m,n,p,possible)
        i,d=possible[0]
        p[i]+=d
        position+=1
        assert position<=size
        if i==previous[0]:
            strokes.pop()
        strokes.append((i,p[i]/2))
        previous=(i,-d)
    assert position==size
    assert strokes[-1]==(n-1,m)
    strokes.pop()
    strokes.extend((i,'out') for i in range(n-1,-1,-1))
    assert strokes==list(solution(n,m,short=True))
    assert len(strokes)==count(n,m)
    return size


def packs(m):
    folder=Path('docs/files')
    stem=f'short-{m}'
    with ZipFile(folder/(stem+'.zip')) as z:
        assert not z.testzip()
        for f in (stem+'-plate.stl',('cross' if m==3 else 'five')+'-stand.stl'):
            assert z.read(stem+'/'+f)==(folder/f).read_bytes()
        assert z.read(stem+'/LICENSE')==Path('LICENSE').read_bytes()
        for n in range(2,6):
            for reverse,direction in enumerate(('disassemble','assemble')):
                assert z.read(f'{stem}/moves/{n}-{direction}.csv')==sheet(stem,n,reverse,m,True).encode()


def interactive(page,w):
    errors=[]
    page.on('pageerror',lambda exc:errors.append(str(exc)))
    page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
    page.goto(base+'short.html?step=12&view=ends#motion')
    page.wait_for_function('typeof models!=="undefined"&&!!models',timeout=25000)
    assert page.evaluate('shortPlate&&forkStops.length===0')
    assert page.evaluate('state(at).p')==[3,.5,1,0]
    assert page.locator('#slides button').all_text_contents()==['Plate 3 to tick 2','Plate 2 to tick 1']
    assert page.locator('.move-example p b').first.inner_text()=='3, T, 1, 0'
    assert page.locator('#why-slide tbody td').all_text_contents()==[
        'Plate 4','Large dot on plate 3','No','Plate 3','Triangle on plate 2','Yes']
    assert page.text_content('#current-stops')=='3T10'
    assert 'Plate 2 goes back.'==page.text_content('#other-slides')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    for id in ('motion','marks','print'):
        page.locator('#'+id).screenshot(path=f'work/short-{id}-{w}.png')
    page.click('#read-close')
    assert page.locator('#why-slide tbody td').all_text_contents()==[
        'Plate 3','Large dot on plate 2','No','Plate 2','Large dot on plate 1','Yes']
    assert page.text_content('#mark-action')=='Slide plate 2 to tick 1'
    page.click('#position-entry summary')
    page.fill('#position','3010')
    page.click('#read-position button')
    assert 'triangle' in page.inner_text('#input-error')
    page.fill('#position','3t10')
    page.click('#read-position button')
    assert page.text_content('#current-stops')=='3T10'
    page.click('#read-open')
    page.evaluate("()=>{for(let i=0;i<39;i++)$('slides').firstElementChild.click()}")
    assert page.text_content('#current-stops')=='----'
    page.click('#read-close')
    page.evaluate("()=>{for(let i=0;i<51;i++)$('slides').firstElementChild.click()}")
    assert page.text_content('#current-stops')=='0000'
    page.click('#reverse-here')
    page.click('#compare-plate')
    page.wait_for_function("typeof models!=='undefined'&&!!models&&!shortPlate")
    assert page.evaluate('direction()===-1&&at===12')
    assert page.evaluate('state(at).p')==[3,0,1,0]
    page.click('#compare-plate')
    page.wait_for_function("typeof models!=='undefined'&&!!models&&shortPlate")
    assert page.evaluate('at===12&&direction()===-1')
    page.click('#end-view')
    page.select_option('#m','5')
    page.wait_for_function('!!models&&m===5')
    with page.expect_download() as info:
        page.click('#export')
    rows=list(csv.reader(info.value.path().read_text().splitlines()))
    assert rows==list(csv.reader(sheet('short',4,True,5,True).splitlines()))
    assert not errors,errors
    print(w,'short return and plate comparison OK',flush=True)


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        page=browser.new_page()
        page.evaluate("document.body.dataset.puzzle='short'")
        page.add_script_tag(path='docs/marks.js')
        total=0
        for m in (3,5):
            for n in range(2,9):
                size=walk(n,m)
                total+=size
                length,_=schedules(page,n,m,True)
                print(m,n,length,'strokes',size,'half-tick states, no branches',flush=True)
        print(total,'states total',flush=True)
        page.close()
        for w in (1220,375,320):
            page=browser.new_page(viewport={'width':w,'height':840})
            interactive(page,w)
            page.close()
        for m in (3,5):packs(m)
        browser.close()
