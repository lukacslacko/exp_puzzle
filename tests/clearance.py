"""Check the illustration against the separation and move bounds."""
import math
import os
from itertools import combinations
from pathlib import Path
from playwright.sync_api import sync_playwright
base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
Path('work').mkdir(exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    for w in [1200,375]:
        page=browser.new_page(viewport=dict(width=w,height=835))
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(base+'clearance.html')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        for n in range(2,19):
            gap=page.evaluate("n=>{$('n').value=n;count();return $('min').textContent}",n)
            x=float(gap.split()[0])/(1000 if 'μ' in gap else 1)
            assert 48/(2**n-1)<=x+1e-10<=48/(2**n-1)*1.002
        data=page.evaluate('frames')
        for i,rec in enumerate(data):
            points=rec['p']
            assert points[0]==data[0]['p'][0]
            assert min(math.dist(a,b) for a,b in combinations(points,2))>=24+4-1e-6
            if i:
                diff=[math.dist(a,b) for a,b in zip(points,data[i-1]['p'])]
                assert sum(d>1e-9 for d in diff)==1 and 0<diff[rec['i']]<=2.00001
        assert page.locator('#groups').inner_text()=='3 groups'
        page.locator('#join').click()
        assert page.locator('#groups').inner_text()=='2 groups'
        for part in ('clusters','poses'):
            page.locator('#'+part).screenshot(path=f'work/{part}-{w}.png')
        page.locator('#join').click()
        assert page.locator('#groups').inner_text()=='1 group'
        page.locator('#prev').click()
        page.locator('#play').click()
        page.wait_for_function('!playing&&current===frames.length-1')
        page.locator('#first').click()
        assert page.evaluate('current===0')
        assert not errors,errors
        print(w,len(data)-1,'one-piece steps checked')
        page.close()
    browser.close()
