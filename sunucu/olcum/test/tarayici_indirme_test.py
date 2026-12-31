"""olcum.js indirme tıklaması (olcum.js 11): gerçek Chromium'da.

Sürüm sayfasına ve kurulum dosyasına tıklama "indir:<depo>" olarak gider; kaynak koduna, başka bir kullanıcının
deposuna ve sıradan bağlantıya tıklama gitmez. Sayfa hemen GitHub'a geçse de olay kaybolmaz.
Çalıştırma: python3 sunucu/olcum/test/tarayici_indirme_test.py
"""
import json
import pathlib
import sys
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><html lang="tr"><body>
<a id="surum" href="https://github.com/ysfdurak/durus-ergonomi/releases/latest">Windows sürümünü indir</a>
<a id="dosya" href="https://github.com/ysfdurak/sorgu-haritasi/releases/download/v0.8.1/sorgu-haritasi-0.8.1.vsix">vsix</a><!-- istatistik: ağa çıkmaz (bütün istekler aşağıda yerelde karşılanır) -->
<a id="kod" href="https://github.com/ysfdurak/durus-ergonomi">Kaynak kodu</a>
<a id="yabanci" href="https://github.com/baskasi/proje/releases">Başkasının sürümü</a>
<a id="yerel" href="/indir/kurulum.exe">Kurulum</a>
<a id="niteligi" href="/rapor" download>Rapor</a>
<a id="sayfa" href="/hakkinda">Hakkında</a>
<a id="gecis" href="https://github.com/ysfdurak/ivme-oneri-kaizen/releases/tag/v2.1.0">İvme (aynı sekmede)</a>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="durus" data-dugme="yok"></script>
</body></html>"""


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
            if urlparse(u).hostname == 'durus.ysfdurak.com':
                return route.fulfill(body=SAYFA, content_type='text/html')
            return route.fulfill(body='<html><body>dış</body></html>', content_type='text/html')

        c.route('**/*', yol)
        s = c.new_page()
        s.goto('https://durus.ysfdurak.com/')
        # Yeni sekme açmadan tıklamalar: bağlantı gezinmesini durdur, yalnız tıklama olayı kalsın.
        s.evaluate("document.querySelectorAll('a:not(#gecis)').forEach(a => a.addEventListener('click', e => e.preventDefault()))")
        for kimlik in ['surum', 'dosya', 'kod', 'yabanci', 'yerel', 'niteligi', 'sayfa']:
            s.click('#' + kimlik)
        s.wait_for_timeout(300)
        # Uygulama kurulumu (olcum.js 16): tarayıcının appinstalled olayı bir kez sayılır.
        s.evaluate("for (let i = 0; i < 2; i++) window.dispatchEvent(new Event('appinstalled'))")
        # Son tıklama sayfayı GitHub'a götürür: olay sayfadan çıkmadan gitmeli.
        s.click('#gecis')
        s.wait_for_load_state()
        s.wait_for_timeout(500)
        b.close()
    return [e['a'] for e in gelen if e['a'].startswith(('indir:', 'pwa:'))]


if __name__ == '__main__':
    indir = calistir()
    beklenen = ['indir:durus-ergonomi', 'indir:sorgu-haritasi', 'indir:durus', 'indir:durus', 'indir:ivme-oneri-kaizen', 'pwa:kuruldu']
    hata = []
    if sorted(indir) != sorted(beklenen):
        hata.append(f'indirme olayları {indir}, beklenen {beklenen}')
    print('\n'.join(hata) or f'tamam: {indir}')
    sys.exit(1 if hata else 0)
