"""YouTube için kısa konu anlatımı: "REBA nasıl hesaplanır?" (Duruş ile, 1920x1080, müzikli, konuşmasız, TR ve EN).

Ekranlar Duruş'un kendisinden, örnek fotoğrafla her seferinde yeniden çekilir; sayılar ekrandan okunur, elle yazılmaz.
Çalıştırma: python3 araclar/tanitim/anlatim/reba.py <durus-ergonomi deposu> <çıktı klasörü> [--kare]
--kare: video yerine yalnız sahne görüntülerini yazar. Gerekenler: playwright + Chromium, ffmpeg, numpy, Inter yazı tipi.
"""
import functools, http.server, json, re, subprocess, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

DEPO, CIKTI, KARE = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), '--kare' in sys.argv
BURASI = Path(__file__).resolve().parent
GECIS = 0.5

class Sessiz(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.wasm': 'application/wasm', '.mjs': 'text/javascript'}
    def log_message(self, *a): pass

def ekranlar(b, kok, dil, d):
    """Uygulamada akışı yürütür, kırpılmış ekranları d'ye yazar, okunan sonuçları döndürür."""
    g = b.new_context(locale='tr-TR' if dil == 'tr' else 'en-GB', viewport={'width': 1440, 'height': 900}, device_scale_factor=2).new_page()
    hata = []; g.on('pageerror', lambda e: hata.append(str(e)))
    g.goto(kok + ('' if dil == 'tr' else 'en/'))
    kutu = lambda s: g.evaluate("s=>{const r=[...document.querySelectorAll(s)].find(e=>e.offsetParent).getBoundingClientRect();return [r.x+scrollX,r.y+scrollY,r.width,r.height]}", s)
    def kirp(ad, x, y, w, h): g.screenshot(path=str(d / f'{ad}.png'), clip={'x': x, 'y': y, 'width': w, 'height': h}, full_page=True)
    g.add_style_tag(content='#toast,.pnav{display:none!important}header{position:static!important}')   # yapışkan çubuk ve balon kareye girmesin
    adim = lambda n: (g.click(f'#psteps [data-pgo="{n}"]'), g.wait_for_timeout(250))
    g.evaluate("location.hash='posture'"); g.wait_for_selector('#works'); g.wait_for_timeout(300)
    g.set_viewport_size({'width': 620, 'height': 900}); g.wait_for_timeout(200); k = kutu('#works'); kirp('kaynak', k[0] - 10, k[1] - 10, k[2] + 20, k[3] + 20); g.set_viewport_size({'width': 1440, 'height': 900})
    g.click('[data-work="lift"]'); g.wait_for_timeout(250); g.click('#sampleBtn'); g.wait_for_timeout(1200); kirp('foto', *kutu('#cv'))
    g.click('#autoBtn'); g.wait_for_function("document.querySelector('[data-ang=trunk]').placeholder!=='—'", timeout=60000); g.wait_for_timeout(500)
    kirp('nokta', *kutu('#cv')); a = kutu('#angTable'); satir = g.evaluate("[...document.querySelectorAll('#angTable tr')].slice(0,3).reduce((t,r)=>t+r.getBoundingClientRect().height,0)")
    kirp('aci', a[0] - 10, a[1] - 6, a[2] + 20, satir + 10)
    aci = {k: g.evaluate(f"document.querySelector('[data-ang={k}]').placeholder") for k in ('trunk', 'ua', 'kn')}
    adim(4); g.fill('[data-adj="loadKg"]', '12'); g.select_option('[data-adj="coupling"]', '1'); g.locator('label[data-g="actRepeat"]').click()
    g.evaluate("document.activeElement.blur()"); g.wait_for_timeout(300)
    y = kutu('#fsYuk'); kirp('yuk', y[0] - 10, y[1] + 1, y[2] + 20, y[3] + 9)
    y = kutu('.gts'); kirp('akt', y[0] - 10, y[1] - 10, y[2] + 20, y[3] + 20)
    adim(5); g.evaluate("document.querySelectorAll('details.calc').forEach(d=>d.open=true)"); g.wait_for_timeout(200)
    R = '[data-view=posture] .result:not(:empty)'; sonuc = lambda: g.locator('[data-view=posture] .result:visible').first.inner_text()
    reba = lambda: int(re.search(r'REBA\s+(\d+)', sonuc()).group(1))
    m = sonuc(); kirp('sonuc', *kutu(R)); kirp('oneri', *kutu('#pTips')); once = reba()
    g.click('#pScen [data-scgo]'); g.wait_for_timeout(300)
    for k, v in (('trunk', '20'), ('kn', '10')): g.fill(f'[data-ang="{k}"]', v); g.locator(f'[data-ang="{k}"]').blur()
    g.wait_for_timeout(500); sonra = reba(); kirp('senaryo', *kutu('#pScen .scen'))
    g.context.close()
    if hata: raise SystemExit('Uygulamada hata: ' + '; '.join(hata))
    return {'aci': aci, 'metin': m, 'once': once, 'sonra': sonra}

def sahneler(dil, o):
    D = lambda t, e: t if dil == 'tr' else e
    A = re.search(r'(?:Skor A|Score A) (\d+)', o['metin']).group(1); B = re.search(r'(?:Skor B|Score B) (\d+)', o['metin']).group(1)
    C = re.search(r'(?:Tablo C|Table C) (\d+)', o['metin']).group(1)
    return [  # (süre, adım, başlık, açıklama, görsel)
        (5, '', D('REBA nasıl hesaplanır?', 'How to do a REBA assessment'), D('Tek bir fotoğraftan, adım adım. Ücretsiz ve kurulum gerektirmeyen Duruş ile.', 'From one photo, step by step, with Duruş: free and nothing to install.'), None),
        (8, '1', D('İşi ve fotoğrafı seç', 'Pick the work and a photo'), D('Yük kaldırmada REBA açılır. En iyi sonuç yandan çekilmiş, bütün vücudun göründüğü karede çıkar.', 'Lifting opens REBA. A side view with the whole body visible works best.'), 'kaynak'),
        (6, '2', D('En zorlayıcı an', 'The hardest moment'), D('Bu örnekte çalışan, yerdeki koliyi kaldırıyor. Görüntü bilgisayarından çıkmaz.', 'Here the worker lifts a box from the floor. The image never leaves your computer.'), 'foto'),
        (8, '3', D('Eklem noktalarını bul', 'Find the joints'), D('“Noktaları otomatik bul” gövdeyi, kolu ve dizi işaretler. Kayan nokta varsa sürükleyip düzelt.', 'The app marks the trunk, arm and knee automatically. Drag any point that is off.'), 'nokta'),
        (9, '4', D('Açıları kontrol et', 'Check the angles'), D(f'Gövde {o["aci"]["trunk"]} eğik. REBA’da 60° üstü gövde en yüksek temel puanı alır: 4.', f'The trunk is bent {o["aci"]["trunk"]}. In REBA, more than 60° gets the highest basic trunk score: 4.'), 'aci'),
        (8, '5', D('Yükü ve kavramayı gir', 'Enter the load and coupling'), D('Koli 12 kg: 10 kg’ın üstü +2 puan. Tutamak yok ama kavranabiliyor: +1 puan.', 'The box weighs 12 kg: over 10 kg adds 2. No handles, but it can be gripped: adds 1.'), 'yuk'),
        (7, '6', D('Tekrarı işaretle', 'Tick repetition'), D('Hareket dakikada 4’ten fazla tekrarlanıyorsa aktivite puanı 1 artar.', 'If the movement is repeated more than 4 times a minute, the activity score goes up by 1.'), 'akt'),
        (12, '7', D(f'Sonuç: REBA {o["once"]}', f'Result: REBA {o["once"]}'), D(f'Skor A {A} ile Skor B {B}, Tablo C’de {C} verir. Aktivite puanıyla {o["once"]} olur. 8–10 yüksek risktir: kısa sürede değişiklik gerekir.', f'Score A {A} and Score B {B} give {C} in Table C. The activity score makes it {o["once"]}. 8–10 is high risk: change it soon.'), 'sonuc'),
        (10, '8', D('Neyi düzeltmeli?', 'What should change?'), D('Öneriler puanı en çok artıran etkenlerden gelir. Burada ilk iş, koliyi yerden yukarı almak.', 'The suggestions come from what raises the score most. Here, first get the box off the floor.'), 'oneri'),
        (11, '9', D('Önlemi almadan önce dene', 'Test the fix first'), D(f'Palet yükselticiyle gövde 20°, diz 10° olsaydı REBA {o["once"]} yerine {o["sonra"]} olurdu. Önlem sonrası yeniden ölç.', f'With a pallet raiser, trunk 20° and knees 10°, REBA would be {o["sonra"]} instead of {o["once"]}. Measure again after the change.'), 'senaryo'),
        (8, '', D('Kendi işini puanla', 'Score your own job'), D('<b>durus.ysfdurak.com</b><br>Tablolar ve yazdırılabilir REBA formu:<br><b>ysfdurak.com/tr/rehber/reba-nasil-hesaplanir</b>', '<b>durus.ysfdurak.com/en</b><br>Tables and a printable REBA worksheet:<br><b>ysfdurak.com/en/guides/reba-assessment</b>'), None)]

CSS = """*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;overflow:hidden;font-family:Inter,sans-serif;color:#f2f7f6;background:#0c2b29;position:relative}
.sol{position:absolute;left:96px;top:0;width:640px;height:1080px;display:flex;flex-direction:column;justify-content:center}.no{width:84px;height:84px;border-radius:50%;background:#f4b942;color:#0c2b29;font-size:44px;font-weight:800;display:grid;place-items:center;margin-bottom:36px}
h1{font-size:66px;line-height:1.1;font-weight:800;letter-spacing:-.02em;margin-bottom:30px;text-wrap:balance}p{font-size:36px;line-height:1.42;color:#d3e4e1}p b{color:#f4b942}
.sag{position:absolute;left:808px;right:72px;top:90px;bottom:90px;display:grid;place-items:center}.sag img{max-width:1040px;max-height:900px;border-radius:22px;box-shadow:0 30px 80px rgba(0,0,0,.45);background:#fff}
.tam .sol{width:1500px}.tam h1{font-size:112px}.tam p{font-size:46px;line-height:1.5}.im{position:absolute;right:72px;bottom:34px;font-size:22px;color:#8fb3ae}"""

def uret(b, kok, dil):
    d = CIKTI / f'kare-{dil}'; d.mkdir(parents=True, exist_ok=True)
    o = ekranlar(b, kok, dil, d); S = sahneler(dil, o); print(dil, {k: o[k] for k in ('aci', 'once', 'sonra')})
    g = b.new_page(viewport={'width': 1920, 'height': 1080})
    for i, (_, no, h, p, im) in enumerate(S):
        src = ''
        if im:
            src = f'<div class="sag"><img src="{im}.png"></div>'
        (d / 'sahne.html').write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="{"" if im else "tam"}"><div class="sol">{f"<div class=no>{no}</div>" if no else ""}<h1>{h}</h1><p>{p}</p></div>{src}<div class="im">Duruş · ysfdurak.com</div>')
        g.goto((d / 'sahne.html').as_uri()); g.wait_for_timeout(150); g.screenshot(path=str(d / f's{i:02d}.png'))
    g.close()
    if KARE: return
    ad = CIKTI / ('reba-nasil-hesaplanir-tr.mp4' if dil == 'tr' else 'reba-assessment-en.mp4'); parcalar = []
    for i, s in enumerate(S):   # geçiş her sahnenin kendi dosyasının başında: bir önceki kareden bu kareye
        f = d / f'p{i:02d}.mp4'; gecici = d / f'p{i:02d}.gecici.mp4'; n = round(s[0] * 30); gk = round(GECIS * 30)
        gir = ['-framerate', '30', '-i', str(d / f's{i:02d}.png')] + (['-framerate', '30', '-i', str(d / f's{i-1:02d}.png')] if i else [])
        tek = f'format=yuv420p,loop=-1:1,trim=end_frame={n},setpts=N/30/TB'
        fl = f'[0]{tek},fade=t=in:st=0:d=0.5[v]' if not i else f'[0]{tek}[a];[1]format=yuv420p,loop=-1:1,trim=end_frame={gk},setpts=N/30/TB[b];[b][a]xfade=transition=fade:duration={GECIS - 1/30:.4f}:offset=0,trim=end_frame={n}[v]'
        subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', *gir, '-filter_complex', fl, '-map', '[v]', '-r', '30', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(gecici)], check=True); gecici.rename(f); parcalar.append(f)
    (d / 'liste.txt').write_text(''.join(f"file '{f}'\n" for f in parcalar)); T = sum(s[0] for s in S)
    subprocess.run([sys.executable, str(BURASI.parent / 'muzik.py'), str(d / 'muzik.wav'), str(T), json.dumps([[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]), '[]', '7'], check=True)
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(d / 'liste.txt'), '-i', str(d / 'muzik.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=0.45', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(ad)], check=True)
    zaman, t = [], 0
    for s in S:
        if s[1] or t == 0: zaman.append(f'{t // 60}:{t % 60:02d} {s[2]}')
        t += s[0]
    (CIKTI / (ad.stem + '-bolumler.txt')).write_text('\n'.join(zaman) + '\n'); (CIKTI / (ad.stem + '-kapak.png')).write_bytes((d / 's07.png').read_bytes()); print(ad, T, 'sn')

if __name__ == '__main__':
    CIKTI.mkdir(parents=True, exist_ok=True)
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=str(DEPO))); threading.Thread(target=s.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--enable-unsafe-swiftshader'])
        for dil in ('tr', 'en'): uret(b, f'http://127.0.0.1:{s.server_port}/', dil)
        b.close()
