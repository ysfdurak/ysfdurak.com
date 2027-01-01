"""Ders okuma listesi gerçek Chromium'da: arama, kapılar, telefon genişliği, JavaScript'siz sayfa.

Kullanım: python3 sablonlar/ders-listesi/test_ders_listesi.py [<kesit deposu klasörü>…]
Depo verilmezse küçük bir örnek liste kullanılır (CI). Verilirse o deponun gerçek ders/index.html'i denenir; kapıların açtığı ekranın
başlığı da yazılır (uygulamada adı değişen ekran burada görülür).
"""
import functools
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading

from playwright.sync_api import sync_playwright

BURASI = os.path.dirname(os.path.abspath(__file__))
ORNEK = ('<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>x</title></head>'
         '<body class="st"><main class="st-m"><h1>Python dersleri</h1><p class="st-l">5 ücretsiz Türkçe ders. Metni burada oku, alıştırmaları uygulamada çöz.</p>'
         '<div class="st-c"><a class="st-p" href="../">Uygulamayı aç</a></div><div class="st-d"><h2>Temel</h2><h3>Başlangıç</h3><ul><li><a href="ilk/">İlk kodun</a></li></ul>'
         '<h3>Akış kontrolü</h3><ul><li><a href="donguler/">Döngüler: for ve while</a></li><li><a href="ic/">İÇ İÇE döngü</a></li></ul>'
         '<h2>İleri</h2><h3>Işık</h3><ul><li><a href="isik/">Iğdır verisi</a></li><li><a href="sinif/">Sınıflar</a></li></ul></div></main></body></html>')


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def dene(tarayici, kok, proje, gercek):
    sunucu = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=kok))
    threading.Thread(target=sunucu.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{sunucu.server_port}/ders/'
    try:
        b = tarayici.new_context(viewport={'width': 360, 'height': 700}, is_mobile=True, has_touch=True, service_workers='block')
        b.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        s = b.new_page()
        hatalar = []
        s.on('pageerror', lambda e: hatalar.append(str(e)))
        s.goto(adres)
        gorunen = lambda: s.locator('.st-d li:visible').count()  # noqa: E731
        toplam = gorunen()
        assert toplam > 0
        assert s.evaluate('document.documentElement.scrollWidth') <= 360, 'yatay taşma'
        kutu = s.locator('#dl-ara')
        assert kutu.is_visible()
        for i in range(3):
            k = s.locator('.dl-k a').nth(i).bounding_box()
            assert k['y'] + k['height'] < 700, 'üç giriş ilk ekranda görünmeli'
            assert k['height'] >= 44, 'dokunma alanı'
        ilk = s.locator('.st-d li a').first
        ad = ilk.inner_text()
        for q in (ad, ad.lower(), ad.split(' ')[0]):
            kutu.fill(q)
            assert ilk.is_visible(), f'"{q}" ilk dersi bulmalı'
        kutu.fill('zzqqxx')
        assert gorunen() == 0 and s.locator('.st-d h2:visible, .st-d h3:visible').count() == 0
        assert 'ders yok' in s.locator('#dl-sonuc').inner_text()
        for garip in ('<img src=x onerror=alert(1)>', '((((', 'a' * 5000, '   ', '🙂'):
            kutu.fill(garip)
        kutu.fill('')
        assert gorunen() == toplam and s.locator('#dl-sonuc').inner_text() == ''
        if not gercek:
            for q, n in (('dongu', 2), ('DÖNGÜ', 2), ('döngü for', 1), ('ic ice', 1), ('ığdır', 1), ('sinif', 1), ('akış', 2)):
                kutu.fill(q)
                assert gorunen() == n, f'{q}: {gorunen()} ders, beklenen {n}'
            kutu.fill('dongu')
            s.wait_for_timeout(1200)
            kutu.fill('zzz')
            s.wait_for_timeout(1200)
            assert s.evaluate('window.olcumKuyruk') == [['olay', 'ders-ara'], ['olay', 'ders-ara:yok']], 'aranan kelime gitmez, olay bir kez'
        else:
            for q in kutu.get_attribute('placeholder').split(': ', 1)[1].split(', '):
                kutu.fill(q)
                assert gorunen() > 0, f'örnek arama sonuçsuz: {q}'
        # Enter ilk sonucu açar
        kutu.fill(ad)
        beklenen = s.evaluate('[...document.querySelectorAll(".st-d li")].find((l) => !l.hidden).querySelector("a").href')
        kutu.press('Enter')
        s.wait_for_url(beklenen)
        if gercek:
            for i in range(3):
                s.goto(adres)
                s.locator('.dl-k a').nth(i).click()
                s.wait_for_timeout(2500)
                baslik = s.evaluate("[...document.querySelectorAll('h1,h2')].filter((e) => e.offsetParent).map((e) => e.textContent.trim())[0]")
                print(f'  {proje} kapı {i + 1}: {s.evaluate("location.hash")} → {baslik}')
                assert baslik != 'Nereden başlayalım?', 'adres tanınmadı, uygulama karşılama ekranına düştü'
        assert not hatalar, hatalar
        b.close()
        # JavaScript yoksa: kutu gizli, kapılar ve liste yerinde
        b = tarayici.new_context(java_script_enabled=False, viewport={'width': 360, 'height': 700})
        s = b.new_page()
        s.goto(adres)
        assert not s.locator('#dl-ara').is_visible() and s.locator('.dl-k a:visible').count() == 3 and s.locator('.st-d li:visible').count() == toplam
        b.close()
        print(f'{proje}: {toplam} ders, tamam')
    finally:
        sunucu.shutdown()


def main():
    with sync_playwright() as p:
        yol = next((y for y in ('/usr/bin/google-chrome',) if os.path.exists(y)), None)
        try:
            t = p.chromium.launch()
        except Exception:  # noqa: BLE001
            t = p.chromium.launch(executable_path=yol)
        for d in sys.argv[1:]:
            dene(t, os.path.abspath(d), os.path.basename(os.path.abspath(d)), True)
        if not sys.argv[1:]:
            with tempfile.TemporaryDirectory() as g:
                os.makedirs(os.path.join(g, 'ders'))
                betik = os.path.join(BURASI, 'ders-listesi.js')
                html = subprocess.run(['node', '-e', f'require({json.dumps(betik)});process.stdout.write(DERS_LISTESI.uygula({json.dumps(ORNEK)},"kesit-python"))'],
                                      capture_output=True, text=True, check=True).stdout
                with open(os.path.join(g, 'ders', 'index.html'), 'w', encoding='utf-8') as f:
                    f.write(html)
                shutil.copy(betik, os.path.join(g, 'ders'))
                dene(t, g, 'örnek', False)
        t.close()


if __name__ == '__main__':
    main()
