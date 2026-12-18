# -*- coding: utf-8 -*-
"""Duruş'un rehberlerdeki ve proje sayfasındaki ekran görüntülerini yeniden çeker (TR ve EN).

Çalıştırma:  python3 scripts/rehber_ekranlari.py ../durus-ergonomi [--yalniz reba,niosh]
Gerekenler:  playwright (Chromium), Pillow, taze durus-ergonomi klonu

Duruş'un arayüzü değişince yeniden çalıştırılır. Her görselin yanında yazıda geçen sayı da ekrandan okunur
(BEKLENEN); tutmazsa betik durur, çünkü görsel ile yazı ayrışmış demektir. Çıktı boyutları sonda yazılır ve
rehberlerdeki width/height değerleri kendiliğinden güncellenir.
"""
import functools
import http.server
import io
import re
import sys
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parent.parent
DURUS = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SITE.parent / 'durus-ergonomi'
YALNIZ = sys.argv[sys.argv.index('--yalniz') + 1].split(',') if '--yalniz' in sys.argv else None
IMG = SITE / 'public' / 'img'
boyut = {}


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def bekle(g, desen, ne):
    """Ekranda yazıdaki sayı var mı? Yoksa dur."""
    t = re.sub(r'\s+', ' ', g.locator('main').inner_text())
    if not re.search(desen, t):
        raise SystemExit(f'YAZI İLE EKRAN TUTMUYOR · {ne}: /{desen}/ bulunamadı. Ekran: {t[:900]}')


def temiz(g):
    g.evaluate("""() => { document.activeElement && document.activeElement.blur();
      if (!document.getElementById('cekim')) { const s = document.createElement('style'); s.id = 'cekim';
        s.textContent = '#toast,.gb-ac,[class*=geri-bildirim]{display:none!important}'; document.head.append(s); } }""")
    g.wait_for_timeout(250)


def cek(g, yol, secici, bosluk=12, ust=None):
    """Seçilen öğelerin tamamını kapsayan kutuyu çeker; yapışkan üst ve alt çubuklar kareye girmez."""
    temiz(g)
    g.add_style_tag(content='header,.pnav,.fnav{position:static!important}')
    k = g.evaluate("""([s]) => { const r = s.flatMap(x => [...document.querySelectorAll(x)]).filter(e => e.offsetParent).map(e => e.getBoundingClientRect());
      return r.length ? [Math.min(...r.map(x => x.left)), Math.min(...r.map(x => x.top)) + scrollY, Math.max(...r.map(x => x.right)), Math.max(...r.map(x => x.bottom)) + scrollY] : null; }""", [secici])
    if not k:
        raise SystemExit(f'{yol}: {secici} ekranda yok')
    x, y, x2, y2 = k
    x, y = max(0, x - bosluk), max(0, y - bosluk)
    png = g.screenshot(full_page=True, clip={'x': x, 'y': y, 'width': x2 + bosluk - x, 'height': y2 + bosluk - y})
    yaz(png, yol)


def ekran(g, yol):
    temiz(g)
    g.evaluate('scrollTo(0,0)')
    yaz(g.screenshot(), yol, (1440, 900))


def yaz(png, yol, tam=None):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    en = tam[0] if tam else min(im.width, 1400)
    if im.width != en:
        im = im.resize((en, tam[1] if tam else round(im.height * en / im.width)), Image.LANCZOS)
    p = IMG / (yol + '.webp')
    im.save(p, quality=88, method=6)
    boyut['/img/' + yol + '.webp'] = im.size
    print(f'{yol}.webp  {im.width}x{im.height}')


def git(g, v):
    g.evaluate("v => { location.hash = v; dispatchEvent(new HashChangeEvent('hashchange')) }", v)
    g.wait_for_timeout(150)


def adim(g, n):
    g.click(f'#psteps [data-pgo="{n}"]')
    g.wait_for_timeout(150)


def form(g, k, deger, satir=None):
    git(g, 'tasks')
    if g.is_hidden('#ftabs'):
        g.click('#fTabsT')
    if not g.is_visible(f'#ftabs [data-ftab="{k}"]'):
        g.click('#advT')
    g.click(f'#ftabs [data-ftab="{k}"]')
    if g.is_visible('#fExample'):
        g.click('#fExample')
    # Alanlar adımlara dağılmış: değer bulunduğu adımda girilir.
    adimlar = g.locator('#fSteps button:visible')
    for n in range(2, 10):   # varsayılan iki satır; fazlası için satır ekle
        if f'rows.{n}.L' in deger:
            g.locator('#fFields button:has-text("ekle"), #fFields button:has-text("Add")').first.click()
    kalan = dict(deger)
    for i in range(max(1, adimlar.count())):
        if adimlar.count():
            adimlar.nth(i).click()
        for a, v in list(kalan.items()):
            e = g.locator(f'#fFields [data-ff="{a}"]:visible, #fFields [data-rf="{a}"]:visible, #fFields label:has([data-fc="{a}"]):visible').first
            if not e.count():
                continue
            if v is True:
                e.click()
            elif e.evaluate('e => e.tagName') == 'SELECT':
                e.select_option(v)
            else:
                e.fill(v)
                e.blur()
            del kalan[a]
    if kalan:
        raise SystemExit(f'{k}: alan bulunamadı {list(kalan)}')
    if adimlar.count():
        adimlar.last.click()
    g.wait_for_timeout(200)


def kare_ve_sonuc(g, yol, son):
    """Solda kare, sağda yalnız sonuç kartı (kayıt alanları görünmez)."""
    g.add_style_tag(content='.work>div:last-child *{visibility:hidden}.work>div:last-child .result,.work>div:last-child .result *{visibility:visible!important}')
    cek(g, yol, son, 0)
    g.evaluate("[...document.querySelectorAll('style')].filter(s => s.textContent.startsWith('.work>div')).forEach(s => s.remove())")


def dokum_ac(g):
    g.evaluate("document.querySelectorAll('details.calc').forEach(d => d.open = true)")
    g.wait_for_timeout(100)


SON = ['[data-view=posture] .result:not(:empty)']


def calistir(b, kok, en):
    s, d = ('-en', 'en-GB') if en else ('', 'tr-TR')
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, locale=d, device_scale_factor=2, bypass_csp=True, reduced_motion='reduce')
    g = ctx.new_page()
    hata = []
    g.on('pageerror', lambda e: hata.append(str(e)))
    g.goto(kok + ('en/' if en else '') + '#home')
    g.wait_for_function('window.__durus && window.__durus.S')
    var = lambda k: not YALNIZ or k in YALNIZ
    nk = (lambda t: t.replace(',', '.')) if en else (lambda t: t)

    if var('genel'):
        ekran(g, f'durus/baslangic{s}')
        git(g, 'guide')
        ekran(g, f'durus/rehber{s}')
    if var('niosh'):
        form(g, 'niosh', {'kg': '12', 'H': '40', 'V': '15', 'D': '60', 'A': '30', 'F': '4', 'dur': '1', 'cp': '1'})
        dokum_ac(g)
        bekle(g, nk('1,84') .replace('.', r'\.') + '.*' + nk('6,52').replace('.', r'\.'), 'NIOSH rehberi')
        cek(g, f'rehber/niosh/durus-niosh-sonuc{s}', ['#fResult'])
        g.click('#fScen [data-scgo]')
        for a, v in {'H': '30', 'V': '72', 'D': '25', 'A': '0'}.items():
            g.fill(f'#fFields [data-ff="{a}"]', v)
            g.locator(f'#fFields [data-ff="{a}"]').blur()
        g.wait_for_timeout(300)
        bekle(g, nk('0,92').replace('.', r'\.'), 'NIOSH senaryosu')
        cek(g, f'rehber/niosh/durus-niosh-senaryo{s}', ['#fScen .scen'], 0)
        g.reload(); g.wait_for_function('window.__durus && window.__durus.S')
    if var('genel'):
        form(g, 'niosh', {})
        g.click('#fSteps [data-fgo="1"]')
        ekran(g, f'durus/formlar-niosh{s}')

    if var('reba'):
        git(g, 'posture')
        g.click('[data-work="lift"]')
        g.wait_for_timeout(200)
        g.click('#sampleBtn')
        g.wait_for_timeout(1500)
        g.click('#autoBtn')
        g.wait_for_function(r"/REBA\s*\d/.test(document.querySelector('#strip').innerText)", timeout=180000)
        adim(g, 4)
        g.fill('[data-adj="loadKg"]', '12')
        g.select_option('[data-adj="coupling"]', '1')
        g.locator('label[data-g="actRepeat"]').click()
        adim(g, 3)
        bekle(g, 'REBA 10', 'REBA rehberi, örnek kare')
        ekran(g, f'durus/durus-analizi{s}')
        if en:
            ekran(g, 'durus/analiz-en')
        # Paylaşım görseli (1200×630): adım çubuğu ve kare
        g.set_viewport_size({'width': 1600, 'height': 840})
        temiz(g)
        alt = g.add_style_tag(content='.pnav{display:none!important}')
        g.evaluate("scrollTo(0, 0)")
        Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1200, 630), Image.LANCZOS).save(IMG / 'durus' / f'og{s}.jpg', quality=88)
        alt.evaluate('e => e.remove()')
        g.set_viewport_size({'width': 1440, 'height': 900})
        adim(g, 5)
        dokum_ac(g)
        kare_ve_sonuc(g, f'rehber/reba/durus-poz-analizi{s}', ['#cv', *SON])
        cek(g, f'rehber/reba/durus-reba-puan{s}', SON, 0)
        if not en:
            g.click('#pScen [data-scgo]')
            for a, v in (('trunk', '20'), ('kn', '10')):
                g.fill(f'[data-ang="{a}"]', v)
                g.locator(f'[data-ang="{a}"]').blur()
            g.wait_for_timeout(300)
            bekle(g, 'REBA 10 .*REBA 6 ', 'REBA senaryosu (eğitmen sayfası da aynı sayıları kullanır)')
            cek(g, 'rehber/reba/durus-senaryo', ['#pScen .scen'], 0)
            g.click('#pScen button:has-text("Senaryodan çık")')
            g.wait_for_timeout(200)
        # Aynı kare, iş türü değişince RULA ve OWAS
        adim(g, 1); g.click('[data-work="fixed"]'); adim(g, 5); dokum_ac(g)
        bekle(g, r'RULA 7\b', 'RULA rehberi')
        cek(g, f'rehber/rula-reba/durus-rula-puan{s}', SON, 0)
        adim(g, 1); g.click('[data-work="many"]'); adim(g, 5); dokum_ac(g)
        bekle(g, '(?i)2-1-4-2.*' + ('category 3' if en else 'kategorisi 3'), 'OWAS rehberi')
        kare_ve_sonuc(g, f'rehber/owas/durus-owas-kod{s}', ['#cv', *SON])

    if var('isi'):
        form(g, 'heat', {'tnw': '26', 'tg': '38', 'M': '415'})
        dokum_ac(g)
        bekle(g, nk('29,6').replace('.', r'\.') + '.*' + nk('26,6').replace('.', r'\.'), 'WBGT rehberi')
        cek(g, f'rehber/isi-stresi/durus-wbgt{s}', ['#fResult'])
    if var('gurultu'):
        # Rehberdeki örnek: NIOSH HHE 2021-0111-3391 ölçümleri, varsayımlı süreler
        form(g, 'noise', {'rows.0.L': '83.9', 'rows.0.T': '6', 'rows.1.L': '88', 'rows.1.T': '0.5', 'rows.2.L': '99.7', 'rows.2.T': '0.25', 'rows.3.L': '72.2', 'rows.3.T': '1.25'})
        dokum_ac(g)
        bekle(g, nk('87,1'), 'gürültü rehberi')
        cek(g, f'rehber/gurultu/durus-gurultu{s}', ['#fResult'])
    if var('rosa'):
        # Rehberdeki planlama uzmanı örneği ("Önce" sütunu)
        form(g, 'rosa', {'sh': '3', 'shNa': True, 'ar': '2b', 'bk': '2c', 'chD': '1', 'mo': '2', 'moDoc': True, 'moD': '1', 'ph': '1', 'phNk': True,
                         'phD': '0', 'ms': '2', 'msDf': True, 'msD': '1', 'kb': '2', 'kbHi': True, 'kbD': '1'})
        dokum_ac(g)
        bekle(g, r'(?i)chair 5.*6' if en else 'sandalye 5, çevre birimleri 6', 'ROSA rehberi')
        cek(g, f'rehber/ofis-ergonomisi/durus-rosa{s}', ['#fResult'])
    for k, yol, sayi, kart, desen in (
            ('kim19', 'kim-kaldirma', {'n': '300', 'kg': '12'}, {'hd': '0', 'pw': '7', 'tw': '1', 'hc': '2', 'org': '2'}, r'80\b.*96\b'),
            ('kimpp', 'kim-itme-cekme', {'kg': '600', 'dist': '1800'}, {'tm': 'dist', 'veh': 'drw', 'way': '0', 'slope': '0', 'turn': '1', 'pos': '5', 'org': '0'}, nk(r'42\b.*54,6'))):
        if var('kim'):
            git(g, 'tasks')
            if g.is_hidden('#ftabs'):
                g.click('#fTabsT')
            if not g.is_visible(f'#ftabs [data-ftab="{k}"]'):
                g.click('#advT')
            g.click(f'#ftabs [data-ftab="{k}"]')
            kalan = {**{f'[data-ff="{a}"]': v for a, v in sayi.items()}, **{f'[data-kv="{a}"][data-v="{v}"], [data-kl="{a}|{v}"]': None for a, v in kart.items()}}
            adimlar = g.locator('#fSteps button:visible')
            for i in range(max(1, adimlar.count())):
                if adimlar.count():
                    adimlar.nth(i).click()
                for j in range(g.locator('#fFields [data-fzero]:visible, #fFields [data-kyok]:visible').count()):   # önce "yok", sonra uyanlar
                    g.locator('#fFields [data-fzero]:visible, #fFields [data-kyok]:visible').nth(j).click()
                for sec, v in [*kalan.items(), *kalan.items()]:   # ikinci geçiş: bir seçimin açtığı alanlar
                    if sec not in kalan:
                        continue
                    e = g.locator('#fFields').locator(sec).locator('visible=true').first
                    if not e.count():
                        continue
                    (e.click() if v is None else (e.fill(v), e.blur()))
                    del kalan[sec]
            if kalan:
                raise SystemExit(f'{k}: alan bulunamadı {list(kalan)}')
            if adimlar.count():
                adimlar.last.click()
            g.wait_for_timeout(200)
            dokum_ac(g)
            bekle(g, desen, k + ' rehberi')
            g.evaluate("document.querySelectorAll('#fResult details.calc *').forEach(e=>{if(!e.children.length||e.querySelector('br'))e.innerHTML=e.innerHTML.replace(/<br>(Toplu seçildi|Selected in bulk|Bulk)[^<]*$/,'')})")
            (IMG / 'rehber/kim').mkdir(exist_ok=True)
            cek(g, f'rehber/kim/durus-{yol}{s}', ['#fResult'])
    if hata:
        raise SystemExit('Sayfa hatası: ' + '; '.join(hata))
    ctx.close()


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=str(DURUS)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch()
    for en in (False, True):
        calistir(b, f'http://127.0.0.1:{srv.server_port}/', en)
    b.close()
srv.shutdown()
for f in [*SITE.glob('src/pages/tr/rehber/*.md'), *SITE.glob('src/pages/en/guides/*.md')]:
    t = y = f.read_text(encoding='utf-8')
    for yol, (w, h) in boyut.items():
        y = re.sub(r'(<img src="' + re.escape(yol) + r'") width="\d+" height="\d+"', rf'\1 width="{w}" height="{h}"', y)
    if y != t:
        f.write_text(y, encoding='utf-8')
        print('boyut güncellendi:', f.name)
