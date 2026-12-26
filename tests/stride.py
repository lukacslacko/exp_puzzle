"""Model, mesh, motion and browser checks for stride.html."""
import os
from pathlib import Path
import sys
import csv
import io
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle.stride import Stride,swap,cam,limit
from puzzle.stride_pack import poses
base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')


def packs():
    for k in range(1,11):
        assert abs(cam(limit(k-1))/limit(k)-1)<1e-12
    files=Path('docs/files')
    with ZipFile(files/'stride.zip') as archive:
        def data(name): return archive.read('stride/'+name)
        assert not archive.testzip() and len(archive.namelist())==24
        assert data('LICENSE')==Path('LICENSE').read_bytes()
        assert data('START.md')==Path('STRIDE-PRINT.md').read_bytes()
        for src in files.glob('stride-*.stl'):
            assert data(src.name)==src.read_bytes()
        for k in range(1,5):
            for printed in (False,True):
                plan=list(poses(k,printed))
                for back in (False,True):
                    sub='STL' if printed else 'ideal'
                    label='assemble' if back else 'disassemble'
                    rows=csv.reader(io.StringIO(data(f'{sub}/k{k}-{label}.csv').decode()))
                    next(rows)
                    for i,(step,letter,act,x,y) in enumerate(rows):
                        name,a,b=plan[-i-1 if back else i]
                        if back:a,b=b,a
                        assert [str(i+1),name,'insert' if a is None else 'out' if b is None else 'slide']==[step,letter,act]
                        if b is None:assert x==y==''
                        else:assert np.allclose([float(x),float(y)],b)
                    assert i+1==len(plan)


def meshes(page):
    for fit,s in [('ideal',Stride()),('stl',Stride(.2,.3))]:
        for id,solid in dict(A=s.A,B=s.B,H=s.H,head=s.head,X=s.ordinary,Y=swap(s.ordinary)).items():
            vertices=page.evaluate('([a,b])=>models[a][b].pts',[fit,id])
            bounds=np.array([np.min(vertices,axis=0),np.max(vertices,axis=0)]).flatten()
            assert np.max(abs(bounds-solid.bounding_box()))<1e-5,(fit,id,bounds)
            # All CAD vertices are present, including asymmetric registration details.
            from scipy.spatial import cKDTree
            tree=cKDTree(vertices)
            assert max(tree.query(solid.to_mesh64().vert_properties[:,:3])[0])<1e-5,(fit,id)


def paths(page):
    for k in range(1,5):
        for printed in (False,True):
            got=page.evaluate("""([k,p])=>{
              const route=plan(k,p), moves=[];
              let prior=pose(route,0).shifts;
              for(let i=1;i<=route.end;i++){
                const next=pose(route,i).shifts;
                const keys=Object.keys(prior).filter(a=>!next[a]||next[a].some((x,n)=>x!==prior[a][n]));
                if(keys.length!==1)throw Error('Multiple or no movers at '+i+' '+keys);
                const id=keys[0];
                moves.push([id,next[id]?.slice(0,2)||null]);
                prior=next;
              }
              return moves;
            }""",[k,printed])
            route=list(poses(k,printed))
            assert len(got)==len(route)
            for i,((a,q),(b,_,r)) in enumerate(zip(got,route)):
                assert a==b and ((q is None and r is None) or np.allclose(q,r)),(i,a,b,q,r)
    print('All indexed poses match',flush=True)


def play(page,w):
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
    page.goto(base+'stride.html#motion')
    page.wait_for_function('typeof models!=="undefined"&&models.stl&&models.ideal',timeout=12000)
    assert page.evaluate('t===4&&P.end===56')
    assert page.locator('#freeB').inner_text()=='B can gain 4 mm'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    if w==1200:meshes(page);paths(page)
    for name in ('motion','count','cam'):
        page.locator('#'+name).screenshot(path=f'work/stride-{name}-{w}.png')
    for shape in ('ideal','print','square'):
        page.locator('#profile').select_option(shape)
        for k in range(1,7):
            exact=limit(k) if shape=='ideal' else [8.30,4.60,1.75,.55,.3,.3][k-1] if shape=='print' else 24/(2**(2**k))
            top=page.evaluate("parseFloat($('output-mm').textContent)")
            if exact>.0001:assert abs(top-exact)<1e-6,(shape,k,top,exact)
            else:assert '10' in page.locator('#output-mm').inner_text()
            if k<6:page.locator('#feed').click()
        assert page.locator('#feed').is_disabled()
    page.locator('#restart-cam').click()
    assert page.locator('#output-mm').inner_text()=='6 mm'
    page.locator('#speed').select_option('40')
    page.locator('#next').click()
    page.wait_for_function('t===5')
    assert page.locator('#freeA').inner_text()=='A can gain 4 mm'
    page.locator('#next').click()
    page.wait_for_function('t===6')
    assert page.evaluate('pose(P,t).b===4 && pose(P,t).a===4')
    page.locator('#case').uncheck()
    page.locator('#decks').check()
    page.locator('#reset').click()
    page.locator('#k').select_option('4')
    assert page.locator('#ideal-trips').inner_text()=='12,288 pairs'
    page.locator('#fit').select_option('stl')
    assert page.evaluate('P.end===180')
    page.locator('#release').click()
    page.locator('#play').click()
    page.wait_for_function('t===P.end')
    page.locator('#direction').select_option('-1')
    page.locator('#play').click()
    page.wait_for_function('t===0')
    page.locator('#k').select_option('5')
    page.locator('#fit').select_option('ideal')
    assert page.evaluate('t===P.end&&P.end===12582926')
    page.locator('#advance').click()
    page.locator('#zoom').uncheck()
    page.locator('#next').click()
    page.wait_for_function('t===6')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    print(w,'browser checks passed',flush=True)


if __name__=='__main__':
    packs()
    with sync_playwright() as runtime:
        browser=runtime.chromium.launch()
        for w in (1200,375):
            page=browser.new_page(viewport=dict(width=w,height=870))
            play(page,w)
            page.close()
        browser.close()
