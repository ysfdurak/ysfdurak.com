"""Ölçüm sağlığı testi, tarayıcı tarafı (olcum.js 10): ?olcum=sentetik&c=<no> ile açılan sayfa, otomatik tarayıcıda bile
/v1/sentetik'e proje, çalışma no ve ekran adını gönderir; ama ölçüm akışına dokunmaz: olay gitmez, tarayıcıya kimlik
yazılmaz. Geçersiz numarayla hiçbir şey gitmez. Çalıştırma: python3 sunucu/olcum/test/tarayici_sentetik_test.py
"""
import json
import re
import pathlib
import sys

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
# Sürüm betikten okunur: her sürüm artışında test elle güncellenmesin (20 Aralık 2026, 11 → 12'de kırmızıydı).
SURUM = re.search(r'^\s+surum: (\d+),', BETIK, re.M).group(1)
SAYFA = """<!doctype html><body style="height:3000px"><script>(window.olcumKuyruk = window.olcumKuyruk || []).push(["ekran", "ana"]);</script>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="site" data-dugme="yok"></script></body>"""
NO = 'a1' * 16


def ac(p, sorgu):
    sentetik, olay = [], []
    b = p.chromium.launch()  # başsız Chromium: navigator.webdriver true, kimlikte HeadlessChrome; iş akışındaki gibi
    c = b.new_context()

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if u.endswith('/v1/sentetik'):
            sentetik.append(json.loads(r.request.post_data))
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        if '/v1/' in u:
            olay.append(u)
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        return r.fulfill(body=SAYFA, content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    s.goto('https://ysfdurak.com/' + sorgu)
    s.mouse.wheel(0, 300)
    s.wait_for_timeout(2500)
    depo = s.evaluate('JSON.stringify(Object.keys(localStorage))')
    b.close()
    return sentetik, olay, json.loads(depo)


sorun = []
with sync_playwright() as p:
    s, o, d = ac(p, f'?olcum=sentetik&c={NO}')
    if s != [{'p': 'site', 'c': NO, 's': 'ana', 'v': SURUM}]:
        sorun.append(f'sentetik kayıt beklenen gibi değil: {s}')
    if o:
        sorun.append(f'sentetik modda ölçüm akışına istek gitti: {o}')
    if any(k.startswith('olcum_z') for k in d):
        sorun.append(f'tarayıcıya kimlik yazıldı: {d}')
    s2, o2, _ = ac(p, '?olcum=sentetik&c=gecersiz')
    if s2 or o2:
        sorun.append(f'geçersiz numarayla istek gitti: {s2} {o2}')
    s3, _, _ = ac(p, '')
    if s3:
        sorun.append(f'işaretsiz sayfa sentetik kayıt gönderdi: {s3}')
for x in sorun:
    print('HATA ', x)
print('ölçüm sağlığı (tarayıcı): ' + ('sorun var' if sorun else 'tamam'))
sys.exit(1 if sorun else 0)
