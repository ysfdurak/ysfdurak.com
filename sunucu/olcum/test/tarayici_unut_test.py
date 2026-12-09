"""Ölçüm kapalıyken (çerez başka alt alan adında yazıldı) eski kimliği kalan tarayıcı açılınca olcum.js geçmişi silmek için
/v1/unut gönderir, hiç olay göndermez; sunucu onaylayınca kimlik silinir. (9 Aralık 2026: kullanıcının Emanet ve site
ziyaretleri, kapatmadan önce oluşmuş kimlikle ölçümde kaldı.) Çalıştırma: python3 sunucu/olcum/test/tarayici_unut_test.py
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><body style="height:3000px">
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="emanet" data-dugme="yok"></script></body>"""
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'
ESKI = 'eski-kimlik-1234567890'

sorun = []
with sync_playwright() as p:
    b = p.chromium.launch()
    c = b.new_context(user_agent=UA)
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });"
                      f"if (location.hostname === 'emanet.ysfdurak.com') localStorage.setItem('olcum_z', '{ESKI}');")
    c.add_cookies([{'name': 'olcum_kapali', 'value': '1', 'domain': '.ysfdurak.com', 'path': '/'}])
    unut, olay = [], []

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if u.endswith('/v1/unut'):
            unut.append(json.loads(r.request.post_data))
            return r.fulfill(body='{"ok":true,"silinen":3}', content_type='application/json')
        if u.endswith('/v1/olay'):
            olay.append(r.request.post_data)
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        return r.fulfill(body=SAYFA, content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    s.goto('https://emanet.ysfdurak.com/')
    for i in range(4):
        s.mouse.move(10 + i * 9, 10 + i * 7)
        s.mouse.wheel(0, 200)
        s.wait_for_timeout(300)
    s.wait_for_timeout(3500)
    kalan = s.evaluate("localStorage.getItem('olcum_z')")
    b.close()

if unut != [{'p': 'emanet', 'z': ESKI}]:
    sorun.append(f'/v1/unut beklenen biçimde gitmedi: {unut}')
if olay:
    sorun.append(f'ölçüm kapalıyken olay gitti: {olay}')
if kalan is not None:
    sorun.append(f'onaydan sonra kimlik silinmedi: {kalan}')
for x in sorun:
    print('HATA ', x)
print('kapatınca geçmişi silme: ' + ('sorun var' if sorun else 'tamam'))
sys.exit(1 if sorun else 0)
