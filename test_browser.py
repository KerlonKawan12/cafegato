from pathlib import Path
from playwright.sync_api import sync_playwright

HTML = (Path(__file__).parent / 'index.html').read_text(encoding='utf-8')
URL = 'https://cafe-gato.test/'
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    errors = []
    page = browser.new_page(viewport={'width':1440,'height':900})
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('console', lambda message: errors.append(message.text) if message.type == 'error' else None)
    page.set_content(HTML)
    page.wait_for_timeout(850)
    assert page.locator('#stage').get_attribute('data-state') == 'PREPARING_COFFEE'
    page.screenshot(path='/mnt/data/cafe-gato-desktop.png')
    page.locator('#cat').click()
    assert page.locator('#stage').get_attribute('data-state') == 'REACTING'
    page.wait_for_timeout(350)
    assert page.locator('#stage').get_attribute('data-state') == 'SHOWING_DIALOGUE'
    assert page.locator('#dialogue').inner_text() == 'Ei, não me atrapalhe, se não vou te arranhar! 😾'
    assert 'visible' in page.locator('#dialogue').get_attribute('class')
    page.locator('#cat').dispatch_event('click')
    page.wait_for_timeout(250)
    page.screenshot(path='/mnt/data/cafe-gato-reacao.png')
    page.wait_for_timeout(4150)
    assert page.locator('#stage').get_attribute('data-state') == 'PREPARING_COFFEE'
    page.locator('#cat').focus(); page.keyboard.press('Enter'); page.wait_for_timeout(350)
    assert page.locator('#stage').get_attribute('data-state') == 'SHOWING_DIALOGUE'
    for width,height in [(1440,900),(1280,720),(768,1024),(390,844),(320,568),(844,390)]:
        page.close(); page = browser.new_page(viewport={'width':width,'height':height}); page.on('pageerror', lambda error: errors.append(str(error))); page.on('console', lambda message: errors.append(message.text) if message.type == 'error' else None); page.set_content(HTML); page.wait_for_timeout(850)
        sizes=page.evaluate('''() => ({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight,vw:innerWidth,vh:innerHeight})''')
        assert sizes['w'] <= width and sizes['h'] <= height, sizes
        print(f'{width}x{height}: scroll={sizes["h"]-height}px')
        if width==390: page.screenshot(path='/mnt/data/cafe-gato-mobile.png')
    page.close(); page = browser.new_page(reduced_motion='reduce'); page.on('pageerror', lambda error: errors.append(str(error))); page.set_content(HTML)
    assert page.locator('.tail').evaluate('(e)=>getComputedStyle(e).animationName') == 'none'
    assert not errors, errors
    print('PASS: desktop, mobile, keyboard, dialogue, repeated clicks, recovery, reduced motion, console')
    browser.close()
