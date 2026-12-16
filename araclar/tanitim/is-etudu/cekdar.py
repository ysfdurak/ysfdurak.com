import sys,json
from playwright.sync_api import sync_playwright
L=sys.argv[1]; DPR=int(sys.argv[2]); O=f'sh/{L}d_'; W,H=(760,1300)
PUT="""recs=>new Promise((res,rej)=>{const o=indexedDB.open('VideoZamanEtudu',1);o.onupgradeneeded=()=>{o.result.createObjectStore('studies',{keyPath:'Id'});o.result.createObjectStore('videoHandles')};o.onsuccess=()=>{const tx=o.result.transaction('studies','readwrite');recs.forEach(r=>tx.objectStore('studies').put(r));tx.oncomplete=()=>{o.result.close();res('ok')};tx.onerror=rej}})"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=DPR,service_workers='block',timezone_id='Europe/Istanbul',locale='tr-TR' if L=='tr' else 'en-US')
    c.add_init_script("window.showOpenFilePicker=undefined;try{localStorage.setItem('x','1')}catch{}"); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.on('dialog',lambda d:d.accept())
    w=g.wait_for_timeout
    js=lambda s:g.evaluate(s)
    g.goto(f'http://127.0.0.1:8765/index.html?lang={L}'); w(500); js(f"({PUT})({open(f'v_{L}.json').read()})"); g.reload(); w(700)
    if g.locator('#tour-skip').is_visible(): g.click('#tour-skip')
    def top(): js("document.activeElement&&document.activeElement.blur();window.scrollTo(0,0)"); g.mouse.move(2,H-2); w(350)
    def shot(n,**k): top(); g.screenshot(path=O+n+'.png',**k); print(n)
    def elm(sel,n): g.locator(sel).first.screenshot(path=O+n+'.png')
    def yes():
        for _ in range(2):
            w(250)
            if g.locator('#dialog-yes').is_visible(): g.click('#dialog-yes')
    def ac(code,video):
        js("document.getElementById('tab-0').click()"); w(400); g.locator('#studies tbody tr').filter(has=g.locator('td',has_text=__import__('re').compile('^'+code+'$'))).first.dblclick(); w(900); yes()
        js("document.getElementById('tab-2').click()"); w(400)
        with g.expect_file_chooser() as f: js("document.getElementById('relink').click()")
        f.value.set_files(video); yes(); w(900)
    js("document.getElementById('tab-0').click()"); w(300); shot('calismalar');elm('#purposes','yontem')
    ac('AYR-01','/home/claude/vv/kargo.mp4')
    g.locator('#steps .step-chip').nth(1).click(); js("(()=>{const t=document.getElementById('timeline');t.value=5900;t.dispatchEvent(new Event('input'))})()"); w(600); shot('olcum'); elm('#sp-rec','kayit')
    bb=[g.locator(x).bounding_box() for x in ('#video','#segments','#timeline')]; x0=min(b['x'] for b in bb)-4; y0=bb[0]['y']-4; g.screenshot(path=O+'video.png',clip={'x':x0,'y':y0,'width':max(b['x']+b['width'] for b in bb)+4-x0,'height':bb[-1]['y']+bb[-1]['height']+4-y0})
    js("document.getElementById('tab-3').click()"); w(700); shot('analiz'); elm('#summary','ozet'); elm('#charts','grafik'); shot('analiz_tam',full_page=True)
    js("document.getElementById('basis-box').open=true;document.getElementById('allowance-help').open=true"); w(300); elm('#basis-box','tolerans')
    js("document.getElementById('tab-4').click()"); w(500)
    for t,n in (('balance','yamazumi'),('work','standart'),('ideas','fikir'),('story','kartlar')):
        js(f"document.getElementById('st-{t}').click()"); w(400)
        if t=='story': js("document.getElementById('load-story').click()"); w(5000)
        shot(n); elm('#sp-'+t,n+'_e')
        if t=='balance': elm('#yamazumi-box','yama')
        if t=='work': elm('#work-box','is')
        if t=='story':
            q=[g.locator('.story-card').nth(i).bounding_box() for i in (0,1)]; g.locator('.story-card').first.scroll_into_view_if_needed(); q=[g.locator('.story-card').nth(i).bounding_box() for i in (0,1)]
            g.screenshot(path=O+'kart2.png',clip={'x':q[0]['x']-4,'y':q[0]['y']-4,'width':q[1]['x']+q[1]['width']-q[0]['x']+8,'height':max(a['height'] for a in q)+8})
    js("document.getElementById('tab-0').click();document.getElementById('observer').click()"); w(500)
    for s,cd in (('#observer-a','AYR-01 '),('#observer-b','AYR-01B')):
        v=[o for o in js(f"[...document.querySelector('{s}').options].map(o=>[o.value,o.text])") if o[1].startswith(cd)][0][0]; g.select_option(s,v)
    g.fill('#observer-tol','0.25'); g.dispatch_event('#observer-tol','change'); w(600); elm('#observer-dialog','gozlemci'); g.keyboard.press('Escape'); w(300)
    ac('ORN-01','/home/claude/vv/tekstil.mp4'); js("document.getElementById('tab-3').click()"); w(700); shot('ornek'); elm('#sampling-body','ornek_e')
    print(L,DPR,er)
