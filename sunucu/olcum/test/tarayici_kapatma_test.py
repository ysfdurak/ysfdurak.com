"""Ölçümü kapatan tarayıcı hiçbir ysfdurak.com projesinde sayılmaz (olcum.js 8, 9 Aralık 2026).

Bulunan hata: 30 Kasım 2026'dan önce ?olcum=kapat yalnız o alt alan adının localStorage'ına yazılıyordu. Ortak çerez
olmadığı için site sahibinin ziyaretleri diğer projelerde sayılmaya devam etti. Ayrıca Chrome çerez ömrünü 400 günle
sınırladığından 5 yıllık çerez sessizce düşebilirdi.

Senaryolar:
  1. Eski ayar: yalnız ivme.ysfdurak.com localStorage'ında bayrak var, çerez yok → betik çerezi yazar,
     ardından diyalog.ysfdurak.com'da hiçbir olay gitmez ve durum() 'kapali' der.
  2. Tazeleme: kapalı tarayıcıda her ziyarette çerezin süresi yenilenir.
  3. Açık tarayıcı sayılır, durum() 'acik' der (süzgeç gerçek kişiyi kesmiyor).
Çalıştırma: python3 sunucu/olcum/test/tarayici_kapatma_test.py
"""
import json
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><body style="height:3000px"><script>(window.olcumKuyruk = window.olcumKuyruk || []).push(["ekran", "ana"]);</script>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="PROJE" data-dugme="yok"></script></body>"""
KISI = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'


def baglam(b, gelen):
    c = b.new_context(user_agent=KISI)
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });")

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if u.endswith('/v1/olay'):
            gelen.extend(json.loads(r.request.post_data)['e'])
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        proje = 'diyalog' if 'diyalog.' in u else 'ivme'
        return r.fulfill(body=SAYFA.replace('PROJE', proje), content_type='text/html')
    c.route('**/*', yol)
    return c


def gez(c, adres):
    s = c.new_page()
    s.goto(adres)
    for i in range(4):
        s.mouse.move(10 + i * 9, 10 + i * 7)
        s.mouse.wheel(0, 200)
        s.wait_for_timeout(250)
    s.wait_for_timeout(3500)  # ilk gönderim 3 sn sonra
    d = s.evaluate('window.olcum && window.olcum.durum && window.olcum.durum()')
    s.close()
    return d


def cerez(c):
    return next((x for x in c.cookies('https://ysfdurak.com') if x['name'] == 'olcum_kapali'), None)


sorun = []
with sync_playwright() as p:
    b = p.chromium.launch()

    # 1. Eski ayar (yalnız localStorage) ortak çereze taşınır
    gelen = []
    c = baglam(b, gelen)
    s = c.new_page()
    s.goto('https://ivme.ysfdurak.com/')
    s.evaluate("localStorage.setItem('olcum_kapali', '1'); document.cookie = 'olcum_kapali=; max-age=0; path=/; domain=ysfdurak.com'")
    s.close()
    gelen.clear()
    gez(c, 'https://ivme.ysfdurak.com/')
    k = cerez(c)
    if not k or k.get('value') != '1' or k.get('domain') not in ('.ysfdurak.com', 'ysfdurak.com'):
        sorun.append(f'eski localStorage ayarı ortak çereze taşınmadı: {k}')
    d = gez(c, 'https://diyalog.ysfdurak.com/')
    if gelen:
        sorun.append(f'kapalı tarayıcı başka projede sayıldı: {gelen[:3]}')
    if d != 'kapali':
        sorun.append(f"durum() 'kapali' olmalıydı: {d}")

    # 2. Tazeleme: kısa ömürlü çerez her ziyarette uzar
    c.add_cookies([{'name': 'olcum_kapali', 'value': '1', 'domain': '.ysfdurak.com', 'path': '/', 'expires': time.time() + 3600, 'secure': True, 'sameSite': 'Lax'}])
    gez(c, 'https://diyalog.ysfdurak.com/')
    k = cerez(c)
    if not k or k.get('expires', 0) < time.time() + 300 * 86400:
        sorun.append(f'çerez tazelenmedi: {k}')
    c.close()

    # 3. Açık tarayıcı sayılır
    gelen = []
    c = baglam(b, gelen)
    d = gez(c, 'https://diyalog.ysfdurak.com/')
    if not any(e['a'] == 'oturum:basla' for e in gelen):
        sorun.append('açık tarayıcı sayılmadı')
    if d != 'acik':
        sorun.append(f"durum() 'acik' olmalıydı: {d}")
    if cerez(c):
        sorun.append('açık tarayıcıda kapatma çerezi oluştu')
    c.close()
    b.close()

for x in sorun:
    print('HATA ', x)
print('ölçüm kapatma kalıcılığı: ' + ('sorun var' if sorun else 'tamam'))
sys.exit(1 if sorun else 0)
