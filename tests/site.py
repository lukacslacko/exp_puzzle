"""Run while serving docs/ on localhost:8751. Requires Playwright Chromium."""
import os
from pathlib import Path
Path("work").mkdir(exist_ok=True)
from playwright.sync_api import sync_playwright
base = os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
with sync_playwright() as p:
    browser=p.chromium.launch()
    for w,h in ((1200,850),(375,820)):
        page=browser.new_page(viewport=dict(width=w,height=h))
        errors=[]
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('console',lambda msg: errors.append(msg.text) if msg.type=='error' else None)
        page.goto(base)
        page.wait_for_function('typeof models!=="undefined" && models!==null',timeout=8000)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.screenshot(path=f'work/start{w}.png')
        page.locator('#motion').screenshot(path=f'work/motion{w}.png')
        assert page.locator('#total').inner_text()=='of 51 steps'
        page.locator('#speed').select_option('16')
        page.locator('#next').click()
        page.wait_for_function('at===1')
        page.locator('#prev').click()
        page.wait_for_function('at===0')
        page.locator('#n').select_option('3')
        page.locator('#m').select_option('5')
        page.wait_for_function('models && steps.length===54')
        page.locator('#explode').check()
        page.locator('#play').click()
        page.wait_for_function('at===53',timeout=20000)
        page.locator('#prev').click()
        page.wait_for_function('at===52')
        page.locator('#first').click()
        assert page.evaluate('at===0')
        assert not errors,errors
        page.goto(base+'fan.html')
        page.wait_for_function('models && fan')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#motion').screenshot(path=f'work/fan{w}.png')
        page.locator('#speed').select_option('16')
        page.locator('#n').select_option('2')
        page.wait_for_function('models && steps.length===8')
        page.locator('#play').click()
        page.wait_for_function('at===7')
        page.locator('#prev').click()
        page.wait_for_function('at===6')
        assert not errors,errors
        page.goto(base+'mono.html')
        page.wait_for_function('models && mono')
        page.locator('#motion').screenshot(path=f'work/mono{w}.png')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth && steps.length===46')
        page.locator('#speed').select_option('16')
        page.locator('#play').click()
        page.wait_for_function('at===45')
        assert not errors,errors
        page.goto(base+'gate.html')
        page.wait_for_function('typeof parts!=="undefined" && parts.H')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#model-section').screenshot(path=f'work/gate{w}.png')
        page.locator('#next').click()
        assert page.locator('#az').inner_text()=='A height 0.0625'
        assert page.locator('#bz').inner_text()=='B height 0.0000'
        page.locator('#case').uncheck()
        page.locator('#next').click()
        assert page.locator('#bz').inner_text()=='B height 0.0625'
        page.locator('[data-go="1284"]').click()
        assert page.locator('#az').inner_text()=='A height 40.0000'
        page.locator('#speed').select_option('32')
        page.locator('#play').click()
        page.wait_for_function('step===1289')
        page.locator('#k').select_option('7')
        assert '11 pieces' in page.locator('#lead').inner_text()
        assert not errors,errors
        page.goto(base+'stair.html')
        page.wait_for_function('models && boxes && stair')
        page.locator('#blocks').screenshot(path=f'work/blocks{w}.png')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth && steps.length===52')
        page.locator('#built').click()
        assert 'Outer stop' in page.locator('#part-name').inner_text()
        page.locator('#above').click()
        page.locator('#motion').screenshot(path=f'work/stair{w}.png')
        assert not errors,errors
        print(w, 'passed')
        page.close()
    browser.close()
