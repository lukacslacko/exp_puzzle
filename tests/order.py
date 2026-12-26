"""Both wall profiles, all 30 short stacks, sampled 3D poses and the ZIP."""
import csv
import io
import os
from pathlib import Path
import sys
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
from scipy.spatial import cKDTree
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.order import models,positions,program,roles,words,exponent
from puzzle.stride_pack import poses
from math import ceil

base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')


def packs():
    files=Path('docs/files')
    with ZipFile(files/'order.zip') as archive:
        def data(name):return archive.read('order/'+name)
        assert not archive.testzip() and len(archive.namelist())==73
        assert data('LICENSE')==Path('LICENSE').read_bytes()
        assert data('START.md')==Path('ORDER-PRINT.md').read_bytes()
        for name in archive.namelist():
            if name.endswith('.stl'):
                assert archive.read(name)==(files/Path(name).name).read_bytes()
        rows=csv.reader(io.StringIO(data('parts.csv').decode()))
        next(rows)
        for word,row in zip(words(),rows,strict=True):
            slides=['order-'+s+'.stl' for s in roles(word)]
            assert row[0]==word and [item for item in row[1:6] if item]==slides
            stops=list(map(float,positions(word,True)))
            plan=list(poses(len(word),True,stops))
            assert int(row[-1])==len(plan)
            for back in (False,True):
                label='assemble' if back else 'disassemble'
                reader=csv.reader(io.StringIO(data(f'moves/{word}-{label}.csv').decode()))
                next(reader)
                for i,(step,who,what,x,y) in enumerate(reader):
                    name,a,b=plan[-i-1 if back else i]
                    if back:a,b=b,a
                    assert (str(i+1),name,'insert' if a is None else 'out' if b is None else 'slide')==(step,who,what)
                    if b is None:assert x==y==''
                    else:assert abs(float(x)-b[0])+abs(float(y)-b[1])<1e-7
                assert i+1==len(plan)


def simulator(p):
    for printed,key in ((False,'ideal'),(True,'stl')):
        for name,(part,_) in models(printed).items():
            pts=p.evaluate('([a,b])=>models[a][b].pts',[key,name])
            tree=cKDTree(pts)
            assert max(tree.query(part.to_mesh64().vert_properties[:,:3])[0])<1e-5,(key,name)
    for k in range(1,19):
        p.evaluate("k=>{$('power-count').value=k;powerComparison()}",k)
        assert p.locator('#word').inner_text()==program(k)
        assert p.locator('#double-e').inner_text()==f'{2**k-1:,}'
    for offset in (3,4):
        p.locator('#basis').select_option(str(offset))
        for k in range(9,19):
            p.evaluate("k=>{$('power-count').value=k;powerComparison()}",k)
            assert p.locator('#word').inner_text()==program(k,offset)
            assert p.locator('#square-e').inner_text()==str((k+offset)**2)
    p.locator('#basis').select_option('0')
    for word in words():
        for printed in (False,True):
            goal=list(map(float,positions(word,printed)))
            got=p.evaluate("""([w,stl])=>{
                const q=plan(w.length,stl,w);
                if(q.end>50000) {
                  for(const i of [1,q.begin,q.begin+1,q.begin+2,q.free-10,q.free,q.end]){
                    const a=pose(q,i-1).shifts,b=pose(q,i).shifts;
                    const changes=Object.keys(a).filter(s=>!b[s]||a[s].some((x,j)=>x!==b[s][j]));
                    if(changes.length!==1)throw Error('Incorrect movers at '+i);
                  }
                }
                return [q.stops,q.end,exponents(w).at(-1)];
            }""",[word,printed])
            assert all(abs(q-z)<1e-10 for q,z in zip(got[0],goal,strict=True))
            assert got[1]==2*ceil(96/(goal[-1]+(.6 if printed else 0)))+2*len(word)+4
            assert got[2]==exponent(word)
            if printed:
                moves=p.evaluate("""w=>{
                  const q=plan(w.length,true,w),rows=[];
                  let a=pose(q,0).shifts;
                  for(let i=1;i<=q.end;i++){
                    const b=pose(q,i).shifts,keys=Object.keys(a).filter(s=>!b[s]||a[s].some((x,j)=>x!==b[s][j]));
                    if(keys.length!==1)throw Error('Incorrect movers at '+i);
                    rows.push([keys[0],b[keys[0]]?.slice(0,2)||null]);
                    a=b;
                  }
                  return rows;
                }""",word)
                for (id1,q),(id2,_,r) in zip(moves,poses(len(word),True,goal),strict=True):
                    assert id1==id2 and (q is r is None or sum(abs(a-b) for a,b in zip(q,r))<1e-7),(word,id1,id2,q,r)


def play(p,w):
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
    p.goto(base+'order.html?order=PL#motion')
    p.wait_for_function('typeof models!=="undefined"&&!!models.stl',timeout=20000)
    assert p.evaluate('[order,P.d,P.end]')==['PL',.75,264]
    if w==1200:simulator(p)
    p.locator('#swap').click()
    assert p.evaluate('[order,P.d,P.end]')==['LP',.09375,2056]
    p.locator('#k').select_option('4')
    assert p.evaluate('[order,P.end]')==['LLPL',1048588]
    p.locator('#letters button').nth(1).click()
    assert p.evaluate('order')=='LPPL'
    p.locator('#preset').click()
    assert p.evaluate('order')=='LLPL'
    p.locator('#fit').select_option('stl')
    assert p.evaluate('P.end')==218
    p.locator('#speed').select_option('40')
    p.locator('#release').click()
    p.locator('#play').click()
    p.wait_for_function('t===P.end')
    p.locator('#direction').select_option('-1')
    p.locator('#play').click()
    p.wait_for_function('t===0')
    p.locator('#advance').click()
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
    for name in ('motion','powers'):
        p.locator('#'+name).screenshot(path=f'work/order-{name}-{w}.png')
    assert not errors,errors
    print(w,'browser checks and schedules passed',flush=True)


if __name__=='__main__':
    packs()
    with sync_playwright() as runtime:
        browser=runtime.chromium.launch()
        for w in (1200,375,320):
            page=browser.new_page(viewport=dict(width=w,height=870))
            play(page,w)
            page.close()
        browser.close()
