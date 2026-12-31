"""olcum.js 14: açılış kaydı kaybolmasın (gerçek Chromium, 24 Aralık 2026).

Panelde "2 kişi, 1 görüntülenme" çıktı: dokunmadan başka sekmeye geçip dönen kişinin bekleyen kayıtları siliniyor,
yalnız sonraki süresi yazılıyordu. Çalıştırma: python3 sunucu/olcum/test/tarayici_acilis_test.py
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><html lang="tr"><body><p>deneme</p>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="kesit-python" data-dugme="yok"></script>
<script>olcum.ekran('ders:python-nedir')</script></body></html>"""
GORUNUM = "(g) => { Object.defineProperty(document, 'visibilityState', { configurable: true, value: g }); document.dispatchEvent(new Event('visibilitychange')); }"


def ortam(b, durum=lambda n: 200):
    """(sayfa, ulaşan olaylar): durum(n) n'inci isteğin yanıt kodu; 0 ağ kopması. 200 dışındaki istek kaydedilmez."""
    c = b.new_context(user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36')
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });")
    gelen, sayac = [], [0]

    def yol(route):
        u = route.request.url
        if u.endswith('/olcum.js'):
            return route.fulfill(body=BETIK, content_type='application/javascript')
        if u.endswith('/v1/olay'):
            sayac[0] += 1
            kod = durum(sayac[0])
            if kod == 0:
                return route.abort()
            if kod == 200:
                gelen.extend(json.loads(route.request.post_data)['e'])
            return route.fulfill(status=kod, body='{}', content_type='application/json', headers={'Access-Control-Allow-Origin': '*'})
        return route.fulfill(body=SAYFA, content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    s.goto('https://kesit.ysfdurak.com/python/')
    return s, gelen


def oku(s, sn=1.5):
    for i in range(int(sn * 5)):
        s.mouse.move(10 + i * 7, 20 + i * 3)
        s.wait_for_timeout(200)


def say(gelen, ad):
    return sum(e['a'] == ad for e in gelen)


def main():
    sorun = []

    def bekle(ad, kosul, gelen):
        print(('tamam ' if kosul else 'HATA  ') + ad + ('' if kosul else ' → ' + json.dumps(gelen, ensure_ascii=False)))
        if not kosul:
            sorun.append(ad)

    with sync_playwright() as p:
        b = p.chromium.launch()

        s, g = ortam(b)
        s.evaluate(GORUNUM, 'hidden')
        s.evaluate(GORUNUM, 'visible')
        oku(s)
        s.evaluate(GORUNUM, 'hidden')
        s.wait_for_timeout(400)
        bekle('dokunmadan gizlenip dönülen sayfada açılış, ekran ve süre birer kez gider',
              (say(g, 'oturum:basla'), say(g, 'ekran'), say(g, 'sure') >= 1) == (1, 1, True), g)

        s, g = ortam(b)
        s.evaluate(GORUNUM, 'hidden')
        s.goto('about:blank')
        s.wait_for_timeout(400)
        bekle('hiç dokunmadan çıkan ziyaret (bot) yine sayılmaz', g == [], g)

        # olcum.js 16: sayfa duran imlecin altında açılınca tarayıcının kendi ürettiği tek hareket kişi sayılmaz.
        # İmleç, sayfa açılmadan önce yerindedir (gerçekte de öyle); yoksa tarayıcının 0,0 olayı ile ilk konum "oynadı" görünür.
        s, g = ortam(b)
        s.mouse.move(120, 80)
        s.goto('about:blank')
        s.wait_for_timeout(300)
        g.clear()
        s.goto('https://kesit.ysfdurak.com/python/')
        s.mouse.move(120, 80)
        s.mouse.move(120, 80)
        s.wait_for_timeout(2600)
        bekle('yeri değişmeyen imleç etkileşim sayılmaz', g == [], g)
        s.mouse.move(160, 90)
        s.wait_for_timeout(300)
        bekle('imleç gerçekten oynayınca ekran kaydı gider', say(g, 'ekran') == 1, g)

        s, g = ortam(b)
        s.evaluate(GORUNUM, 'hidden')
        s.goto('about:blank')
        s.goto('https://kesit.ysfdurak.com/python/')
        oku(s, 1)
        s.wait_for_timeout(300)
        bekle('ardından aynı sekmede gerçekten gezilen sayfa oturumu başlatır', say(g, 'oturum:basla') == 1, g)

        for ad, kod in (('servis güncellenirken (502)', 502), ('ağ koptuğunda', 0)):
            s, g = ortam(b, lambda n, kod=kod: kod if n == 1 else 200)
            oku(s, 1.2)
            s.evaluate("olcum.ekran('ders:listeler')")   # sonraki gönderim (2 sn)
            s.wait_for_timeout(2600)
            bekle(ad + ' ilk paket kaybolmaz', (say(g, 'oturum:basla'), say(g, 'ekran')) == (1, 2), g)

        # olcum.js 15: odakta olmayan (yanda açık duran) pencerenin üstünden geçen fare süre yazdırmaz; kaydırma yazdırır.
        def sure(odak, tekerlek=False):
            s, g = ortam(b)
            s.clock.install()
            s.reload()
            s.mouse.move(20, 20)
            s.mouse.click(30, 30)
            s.evaluate('(o) => { document.hasFocus = () => o; }', odak)
            for i in range(6):
                s.clock.run_for(40000)
                if tekerlek:
                    s.mouse.wheel(0, 10)
                else:
                    s.mouse.move(40 + i * 9, 50)
            s.clock.run_for(2500)
            s.wait_for_timeout(300)
            return sum(e['t'] for e in g if e['a'] == 'sure') / 1000, g
        n, g = sure(False)
        bekle('odaksız pencerede 240 sn: yalnız ilk 60 sn sayılır (%.0f)' % n, 50 <= n <= 65, g)
        n, g = sure(True)
        bekle('odaktaki pencerede fareyle okuma sayılmaya devam eder (%.0f)' % n, n >= 150, g)
        n, g = sure(False, True)
        bekle('odaksız pencerede kaydırma kullanım sayılır (%.0f)' % n, n >= 150, g)
        b.close()
    print('açılış kaydı: ' + ('sorun var' if sorun else 'tamam'))
    sys.exit(1 if sorun else 0)


if __name__ == '__main__':
    main()
