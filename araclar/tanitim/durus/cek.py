"""Duruş tanıtımının ekranları: gerçek depo görüntüsünü uygulamaya taratır, her adımı çeker, sayıları ekrandan okur.
python3 cek.py <durus-ergonomi deposu> <çıktı klasörü>"""
import functools, http.server, json, re, subprocess, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

DEPO, CIKTI = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); BURASI = Path(__file__).resolve().parent
CIKTI.mkdir(parents=True, exist_ok=True)
webm = CIKTI / 'kaynak.webm'   # Playwright Chromium'u h264 açmaz
if not webm.exists(): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', str(BURASI / 'kaynak.mp4'), '-c:v', 'libvpx-vp9', '-crf', '24', '-b:v', '0', '-row-mt', '1', '-cpu-used', '4', '-an', str(webm)], check=True)

class S(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.wasm': 'application/wasm'}
    def log_message(self, *a): pass

def cek(b, kok, en):
    d = CIKTI / ('en' if en else 'tr'); d.mkdir(exist_ok=True)
    g = b.new_context(locale='en-GB' if en else 'tr-TR', viewport={'width': 1180, 'height': 860}, device_scale_factor=2, accept_downloads=True, bypass_csp=True).new_page()
    hata = []; g.on('pageerror', lambda e: hata.append(str(e)))
    g.goto(kok + ('en/' if en else '') + '#posture'); g.wait_for_function('window.__durus&&window.__durus.S')
    g.add_style_tag(content='#toast{display:none!important}header{position:static!important}.pnav{display:none!important}')
    def kirp(ad, *s, p=14, alt=None):
        k = g.evaluate("""s=>{const r=s.flatMap(x=>[...document.querySelectorAll(x)]).filter(e=>e.offsetParent).map(e=>e.getBoundingClientRect());return [Math.min(...r.map(x=>x.left)),Math.min(...r.map(x=>x.top))+scrollY,Math.max(...r.map(x=>x.right)),Math.max(...r.map(x=>x.bottom))+scrollY]}""", list(s))
        x, y = max(0, k[0] - p), max(0, k[1] - p)
        g.screenshot(path=str(d / f'{ad}.png'), full_page=True, clip={'x': x, 'y': y, 'width': k[2] + p - x, 'height': min(k[3] + p - y, alt or 9e9)})
    adim = lambda n: (g.click(f'#psteps [data-pgo="{n}"]'), g.wait_for_timeout(250))
    g.set_viewport_size({'width': 560, 'height': 900}); g.wait_for_timeout(300); kirp('is', '#works', p=10); o_is = g.evaluate("(()=>{const a=document.querySelector('#works').getBoundingClientRect(),b=document.querySelector('[data-work=lift]').getBoundingClientRect();return [(b.x-a.x+10)/(a.width+20),(b.y-a.y+10)/(a.height+20),b.width/(a.width+20),b.height/(a.height+20)]})()"); g.set_viewport_size({'width': 1180, 'height': 860}); g.wait_for_timeout(200)
    g.click('[data-work="lift"]'); g.wait_for_timeout(200)
    g.set_input_files('#fileIn', str(webm)); g.wait_for_selector('#player:not([hidden])'); g.wait_for_timeout(900)
    g.click('details.scanbox summary'); g.select_option('#scanStep', '1'); g.fill('#scanKg', '12'); g.evaluate("document.activeElement.blur()")
    if g.locator('[data-yer]:visible').count() == 0: raise SystemExit('yer alanı yok')
    g.fill('[data-yer]:visible', 'Loading bay' if en else 'Yükleme alanı')
    g.click('#scanBtn'); kare = []
    for i in range(400):
        t = g.locator('#scanProg').inner_text()
        if not kare or kare[-1][1] != t:
            kirp(f'tara{len(kare):02d}', '#player', p=10); kare.append((i, t))
        if g.locator('#scanGo').count(): break
        g.wait_for_timeout(120)
    g.wait_for_timeout(400); kirp('taraSon', '#player', p=10)
    ozet = g.locator('#scanProg').inner_text()
    # En zorlayıcı an: yerden alım
    o = {'is': o_is, 'kare': [k[1] for k in kare], 'ozet': ozet}
    g.reload(); g.wait_for_function('window.__durus&&window.__durus.S'); g.add_style_tag(content='#toast{display:none!important}header{position:static!important}.pnav{display:none!important}')
    g.click('[data-work="lift"]'); g.wait_for_timeout(200); g.click('#sampleBtn'); g.wait_for_timeout(1200); kirp('ham', '#cv', p=0)
    g.click('#autoBtn'); g.wait_for_function(r"/REBA\s*\d/.test(document.querySelector('#strip').innerText)", timeout=180000); g.wait_for_timeout(400)
    kirp('nokta', '#cv', p=0); kirp('aci', '#angTable', p=8)
    adim(4); g.fill('[data-adj="loadKg"]', '12'); g.select_option('[data-adj="coupling"]', '1'); g.locator('label[data-g="actRepeat"]').click(); g.evaluate("document.activeElement.blur()"); g.wait_for_timeout(250)
    kirp('gozlem', '.adj', p=12)
    adim(5); g.evaluate("document.querySelectorAll('details.calc').forEach(x=>x.open=true)"); g.wait_for_timeout(200); kirp('sonuc', '[data-view=posture] .result:not(:empty)', p=0); kirp('oneri', '#pTips', p=0)
    o['metin'] = g.locator('[data-view=posture] .result:visible').first.inner_text(); o['reba'] = int(re.search(r'REBA\s+(\d+)', o['metin'])[1])
    o['aci'] = {k: g.evaluate(f"document.querySelector('[data-ang={k}]').placeholder") for k in ('trunk', 'kn')}
    g.fill('[data-yer]:visible', 'Loading bay' if en else 'Yükleme alanı')
    g.evaluate("document.querySelector('#pRap').click()")
    with g.expect_download(timeout=60000) as dl: g.click('#rapPdf')
    subprocess.run(['pdftoppm', '-r', '200', '-png', '-singlefile', dl.value.path(), str(d / 'form')], check=True)
    g.wait_for_timeout(500)
    g.click('#pScen [data-scgo]')
    for k, v in (('trunk', '20'), ('kn', '10')): g.fill(f'[data-ang="{k}"]', v); g.locator(f'[data-ang="{k}"]').blur()
    g.wait_for_timeout(400); kirp('senaryo', '#pScen .scen', p=0)
    o['sonra'] = int(re.findall(r'REBA (\d+)', g.locator('#pScen').inner_text())[1])
    if hata: raise SystemExit('Sayfa hatası: ' + '; '.join(hata))
    (d / 'veri.json').write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(json.dumps(o, ensure_ascii=False)[:900])

s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(S, directory=str(DEPO))); threading.Thread(target=s.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--enable-unsafe-swiftshader'])
    for en in (False, True): cek(b, f'http://127.0.0.1:{s.server_port}/', en)
    b.close()
