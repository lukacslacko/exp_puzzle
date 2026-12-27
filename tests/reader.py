"""Check the marked meshes, interaction at a branch, recovery and both goals."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

base=os.getenv('PUZZLE_URL','http://127.0.0.1:8751/')
Path('work').mkdir(exist_ok=True)


def check(page,w):
    errors=[]
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
    page.goto(base+'?n=4&m=3&step=12#motion')
    page.wait_for_function("typeof models!=='undefined'&&models&&models[1].ink",timeout=20000)
    assert page.evaluate("at===12&&models.every(model=>model.ink.triangles.length>0)")
    assert 'plate 3 to station 2' in page.inner_text('#action')
    assert 'Plate 1 is a detour.' in page.inner_text('#other-slides')
    assert page.evaluate('forkStops')==[12,13,26,27,33,34,40,41]
    page.click('#end-view')
    assert page.is_visible('#end-live') and not page.is_visible('#model')
    page.locator('#motion').screenshot(path=f'work/live-ends{w}.png')
    page.click('#next-fork')
    assert page.evaluate('at===13')
    page.click('#reverse-here')
    page.click('#next-fork')
    assert page.evaluate('at===12')
    page.click('#reverse-here')
    page.evaluate('go(12.5)')
    assert page.locator('#end-live svg animateTransform').count()==0
    page.locator('#end-live').screenshot(path=f'work/live-half{w}.png')
    page.click('#reset')
    assert not page.is_visible('#end-live') and page.is_visible('#model')
    page.evaluate('go(12)')
    def fit():
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    fit()
    page.locator('#marks').screenshot(path=f'work/reader-{w}.png')
    def choices():
        return page.locator('#slides button').all_text_contents()
    def state(position,opening,closing):
        assert page.text_content('#current-stops')==position
        assert [int(page.text_content('#'+tag+'-left').replace(',','')) for tag in ['open','close']]==[opening,closing]
        fit()
    state('3010',39,12)
    assert choices()==['Plate 3 to tick 2','Plate 1 to tick 0','Plate 2 to tick 1']
    assert page.locator('.move-example p b').first.inner_text()=='3, 0, 1, 0'
    assert page.locator('#why-slide tbody td').all_text_contents()==[
        'Plate 4','Large dot on plate 3','No','Plate 3','Tall plus on plate 2','Yes']
    page.locator('#slides button').nth(1).click()
    state('0010',40,13)
    # Plate 2 is already at plus. We may take the third plate's
    # step before restoring the bottom dot. Both orders cost 40.
    assert choices()==['Plate 3 to tick 2','Plate 1 to tick 3']
    page.click('#undo-slide')
    state('3010',39,12)
    page.click('#read-close')
    assert page.locator('#why-slide tbody td').all_text_contents()==[
        'Plate 3','Large dot on plate 2','No','Plate 2','Large dot on plate 1','Yes']
    assert choices()[0]=='Plate 2 to tick 1'
    page.click('#slides .primary')
    state('3110',40,11)
    page.click('#reverse-here')
    assert page.evaluate('at===12&&direction()===-1')
    assert 'plate 2 to station 1' in page.inner_text('#action')
    page.click('#read-current')
    state('3010',39,12)
    assert choices()[0]=='Plate 2 to tick 1'
    page.click('#position-entry summary')
    page.fill('#position','0310')
    page.click('#read-position button')
    assert 'plate 2' in page.text_content('#input-error')
    page.select_option('#reader-m','5')
    page.fill('#position','5,0,1,0,1,0,1,0')
    page.click('#read-position button')
    assert len(choices())==5 and choices()[0]=='Plate 5 to tick 2'
    assert page.text_content('#input-error')==''
    fit()
    page.locator('#reader').screenshot(path=f'work/branch-{w}.png')
    page.click('#read-example')
    # Follow the primary control through the first exit, loose stack,
    # combined insertion and completion. Include actual DOM events.
    page.evaluate("()=>{for(let i=0;i<39;i++)$('slides').firstElementChild.click()}")
    state('----',0,51)
    assert choices()==[]
    page.click('#read-close')
    page.evaluate("()=>{for(let i=0;i<4;i++)$('slides').firstElementChild.click()}")
    state('3332',4,47)
    page.evaluate("()=>{for(let i=0;i<47;i++)$('slides').firstElementChild.click()}")
    state('0000',51,0)
    assert page.text_content('#mark-action')=='All pluses aligned'
    page.click('#read-open')
    assert choices()==['Plate 1 to tick 3']
    page.click('#example')
    page.wait_for_function('!!models&&at===12&&direction()===1')
    page.select_option('#m','5')
    page.select_option('#n','8')
    page.wait_for_function('!!models&&m===5&&n===8')
    assert page.evaluate('models.every(model=>model.ink.triangles.length>0)')
    page.click('#read-current')
    state('00000000',58247,0)
    page.click('#last')
    page.click('#read-current')
    state('--------',0,58247)
    assert page.evaluate('forkStops.length===7272')
    page.click('#end-view')
    page.click('#next-fork')
    page.locator('#end-live').screenshot(path=f'work/ends-tall{w}.png')
    page.select_option('#n','2')
    assert not page.is_visible('#next-fork')
    page.select_option('#speed','16')
    page.click('#play')
    page.wait_for_function('at===11')
    page.click('#reverse-here')
    page.click('#play')
    page.wait_for_function('at===0')
    assert page.inner_text('#action')=='Assembled'
    page.goto(base+'?step=12&view=ends#motion')
    page.wait_for_function("typeof models!=='undefined'&&!!models")
    assert page.is_visible('#end-live') and page.evaluate('at===12')
    page.click('#example')
    page.wait_for_function('!!models')
    assert page.is_visible('#model')
    assert not errors,errors
    print(w,'end views, both goals, alternative slides, undo, manual positions, URL and 3D model OK')


with sync_playwright() as runtime:
    browser=runtime.chromium.launch()
    for width in (1220,375,320):
        page=browser.new_page(viewport={'width':width,'height':840},reduced_motion='reduce')
        check(page,width)
        page.close()
    browser.close()
