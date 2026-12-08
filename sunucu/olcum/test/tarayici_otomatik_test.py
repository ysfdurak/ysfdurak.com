"""Adında "bot" geçmeyen otomatik araç (Google-InspectionTool) gerçek Chromium'da sayfayı açıp etkileşse bile olcum.js
hiçbir olay göndermez; aynı sayfayı normal Chrome kimliğiyle açan kişi sayılır. (8 Aralık 2026: Search Console denetimi
26 sahte ziyaret yazdı.) Çalıştırma: python3 sunucu/olcum/test/tarayici_otomatik_test.py
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><body style="height:3000px"><script>(window.olcumKuyruk = window.olcumKuyruk || []).push(["ekran", "ana"]);</script>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="site" data-dugme="yok"></script></body>"""
KIMLIK = {
    'google': 'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.7390.122 Mobile Safari/537.36 (compatible; Google-InspectionTool/1.0;)',
    'kisi': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
}


def ac(p, ua):
    gelen = []
    b = p.chromium.launch()
    c = b.new_context(user_agent=ua)
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });")

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if u.endswith('/v1/olay'):
            gelen.extend(json.loads(r.request.post_data)['e'])
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        return r.fulfill(body=SAYFA, content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    s.goto('https://ysfdurak.com/')
    for i in range(4):
        s.mouse.move(10 + i * 9, 10 + i * 7)
        s.mouse.wheel(0, 200)
        s.wait_for_timeout(300)
    s.wait_for_timeout(800)
    b.close()
    return gelen


with sync_playwright() as p:
    g, k = ac(p, KIMLIK['google']), ac(p, KIMLIK['kisi'])
sorun = []
if g:
    sorun.append(f'Google-InspectionTool sayıldı: {g}')
if not any(e['a'] == 'oturum:basla' for e in k):
    sorun.append('gerçek kişi sayılmadı')
for x in sorun:
    print('HATA ', x)
print('otomatik araç süzgeci: ' + ('sorun var' if sorun else 'tamam'))
sys.exit(1 if sorun else 0)
