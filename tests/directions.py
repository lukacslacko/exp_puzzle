"""Cross-check full browser schedules against the Python move generators."""
import csv
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from puzzle import mono, moves

base = os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
with sync_playwright() as runtime:
    browser=runtime.chromium.launch()
    page=browser.new_page(viewport=dict(width=390,height=840))
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    for name in ('index','fan','mono','stair'):
        page.goto(base+name+'.html')
        page.wait_for_function('typeof models!=="undefined" && models!==null')
        for n in range(2,9):
            for m in ((3,5) if name=='index' else (3,)):
                expected=mono.solution(n) if name=='mono' else moves.solution(n,m)
                got=page.evaluate('([n,m])=>schedule(n,m).slice(1).map(s=>[s.i,isFinite(s.t)?s.t:"out"])',[n,m])
                assert [list(p) for p in expected]==got,(name,n,m)
        page.locator('#direction').select_option('-1')
        page.locator('#speed').select_option('16')
        assert page.evaluate('at===steps.length-1')
        with page.expect_download() as info:
            page.locator('#export').click()
        with info.value.path().open() as f:
            rows=list(csv.reader(f))[1:]
        assert len(rows)==page.evaluate('steps.length-1')
        assert rows[0][1:4]==['1','insert','out']
        assert rows[-1][4]=='0'
        page.locator('#next').click()
        page.wait_for_function('at===steps.length-2')
        page.locator('#play').click()
        page.wait_for_function('at===0')
        assert page.locator('#action').inner_text()=='Assembled'
        page.locator('#prev').click()
        page.wait_for_function('at===1')
        assert not errors,errors
        print(name,'passed all schedules, CSV and reverse playback')
    browser.close()
