import sys
from playwright.sync_api import sync_playwright
L=sys.argv[1]; O=f'sh/r{L}_'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_context(viewport={'width':1180,'height':900},device_scale_factor=2,service_workers='block',locale='tr-TR' if L=='tr' else 'en-US').new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    js=g.evaluate; w=g.wait_for_timeout
    g.goto(f'http://127.0.0.1:8765/index.html?lang={L}'); w(600)
    if g.locator('#tour-skip').is_visible(): g.click('#tour-skip')
    js("(document.getElementById('start-demo')||document.getElementById('demo')).click()"); w(2500)
    if g.locator('#tour-skip').is_visible(): g.click('#tour-skip')
    js("document.getElementById('tab-1').click();document.getElementById('setup-more')&&(document.getElementById('setup-more').open=true)"); w(300)
    js("[...document.querySelectorAll('#modules input')].forEach(x=>{if(!x.checked)x.click()})"); w(300)
    js("document.getElementById('tab-4').click()"); w(300); js("document.getElementById('st-balance').click()"); w(200); g.fill('#balance-takt','6'); g.dispatch_event('#balance-takt','change'); w(300)
    js("document.getElementById('tab-3').click()"); w(400); g.mouse.move(2,890)
    def el(s,n): g.locator(s).first.screenshot(path=O+n+'.png')
    el('#sp-sum','ozet'); js("document.getElementById('st-steps').click()"); w(300); el('#sp-steps','adim')
    js("document.getElementById('tab-4').click()"); w(300); js("document.getElementById('st-balance').click()"); w(200); js("document.getElementById('auto-balance').click()"); w(500); g.mouse.move(2,890); w(200)
    if g.locator('#dialog-yes').is_visible(): g.click('#dialog-yes')
    el('#sp-balance','yama'); js("document.getElementById('st-work').click()"); w(400); el('#sp-work','is'); print(js("document.getElementById('balance-summary').innerText"),er)
