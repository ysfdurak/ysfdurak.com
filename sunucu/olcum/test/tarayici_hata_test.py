"""olcum.js tarayıcı hatası yakalama: gerçek Chromium'da.

Ölçüm betiği otomatik tarayıcıyı tanıyıp hiçbir şey göndermez (Claude'un testleri sayılmasın diye). Bu test o yüzden
navigator.webdriver'ı ve tarayıcı kimliğini normal bir kullanıcınınki gibi gösterir; /v1/olay isteklerini yakalar.
Çalıştırma: python3 sunucu/olcum/test/tarayici_hata_test.py
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><html lang="tr"><body><p>deneme</p>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="ivme" data-dugme="yok"></script>
<script src="/app.js"></script></body></html>"""
APP = """
window.hataYap = function (n) { setTimeout(function () { null.kaydet(); }, 0); };
window.reddet = function () { Promise.reject(new TypeError("Cannot read properties of undefined (reading 'liste')")); };
window.ag = function () { Promise.reject(new TypeError('Failed to fetch')); };
window.coklu = function () { for (let i = 0; i < 6; i++) setTimeout(function () { throw new Error('hata ' + 'abcdef'[i]); }, 0); };
"""
DIS = "setTimeout(function () { undefined.x(); }, 0);"


def calistir():
    gelen = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36')
        c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });")

        def yol(route):
            u = route.request.url
            if u.endswith('/olcum.js'):
                return route.fulfill(body=BETIK, content_type='application/javascript')
            if u.endswith('/v1/olay'):
                gelen.extend(json.loads(route.request.post_data)['e'])
                return route.fulfill(body='{"ok":true}', content_type='application/json')
            if u.endswith('/app.js'):
                return route.fulfill(body=APP, content_type='application/javascript')
            if 'baska-site' in u:
                return route.fulfill(body=DIS, content_type='application/javascript')
            return route.fulfill(body=SAYFA, content_type='text/html')
        c.route('**/*', yol)
        s = c.new_page()
        s.goto('https://ivme.ysfdurak.com/')
        s.mouse.move(10, 10)  # gerçek etkileşim: olaylar ancak bundan sonra gider
        s.mouse.move(40, 40)
        s.evaluate("hataYap(); reddet(); ag();")
        # başka siteden betik (eklenti ya da reklam gibi): sayılmamalı
        s.evaluate("var e = document.createElement('script'); e.src = 'https://baska-site.example/x.js'; document.body.appendChild(e);")
        # tarayıcı eklentisinin hatası (dosya adı başka kökenden): sayılmamalı
        s.evaluate("window.dispatchEvent(new ErrorEvent('error', { message: 'Uncaught TypeError: eklenti hatasi', filename: 'chrome-extension://abc/icerik.js', lineno: 1, colno: 1 }))")
        s.wait_for_timeout(500)
        # aynı hata tekrar ve 6 farklı hata: sayfa başına en çok 5
        s.evaluate("hataYap(); coklu();")
        s.wait_for_timeout(500)
        s.evaluate("Object.defineProperty(document, 'visibilityState', { value: 'hidden' }); document.dispatchEvent(new Event('visibilitychange'))")
        s.wait_for_timeout(800)
        b.close()
    return [e for e in gelen if e.get('a') == 'hata']


def main():
    h = calistir()
    iletiler = [e['m'] for e in h]
    sorun = []
    if not any("reading 'kaydet'" in m for m in iletiler):
        sorun.append('kendi dosyasındaki hata gitmedi')
    if not any(e['f'].startswith('app.js:') for e in h):
        sorun.append('yer (dosya:satır) yok')
    if not any("reading 'liste'" in m for m in iletiler):
        sorun.append('yakalanmamış Promise reddi gitmedi')
    if any('Failed to fetch' in m for m in iletiler):
        sorun.append('ağ gürültüsü gönderildi')
    if any('x.js' in e['f'] or "reading 'x'" in e['m'] for e in h):
        sorun.append('başka sitenin betiğindeki hata gönderildi')
    if any('eklenti' in m for m in iletiler):
        sorun.append('eklenti hatası gönderildi')
    if len(h) != 5:
        sorun.append(f'sayfa başına 5 sınırı tutmadı: {len(h)}')
    if sum("reading 'kaydet'" in m for m in iletiler) != 1:
        sorun.append('aynı hata iki kez gitti')
    for x in sorun:
        print('HATA ', x)
    print('Gelen:', json.dumps(h, ensure_ascii=False))
    print('tarayıcı hata yakalama: ' + ('sorun var' if sorun else 'tamam'))
    sys.exit(1 if sorun else 0)


if __name__ == '__main__':
    main()
