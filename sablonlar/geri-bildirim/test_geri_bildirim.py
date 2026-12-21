"""Ortak geri bildirim düğmesi (sablonlar/geri-bildirim/geri-bildirim.js) gerçek Chromium'da.

Denetlenenler:
  1. Sıkı CSP'li sayfada (style-src 'self', connect-src 'none') düğme görünür, adı sözlük kanonuyla aynı.
  2. Pencere açılır; e-posta adresi, GitHub bağlantısı ve sorular doğru; hiçbir dış adrese istek gitmez.
  3. <html lang> sonradan "en" olunca düğme İngilizceye döner; pencere İngilizce adresi verir.
  4. Kurum ayarı: data-adres kendi adresine gider, GitHub düğmesi çıkmaz; data-kapali hiçbir şey göstermez.
  5. Escape pencereyi kapatır, odak düğmeye döner.
  6. Düğme içeriğin üstünde yüzmez: geniş ekranda üst çubukta yazıyla, telefonda simgeyle, sığmazsa sayfa sonunda durur;
     sayfayı yana taşırmaz. Kaydırılmayan ekranda köşededir ve alt menünün sekmelerini örtmez.
  7. Yer tutucu (<span data-geri-bildirim-yer>) varsa düğme simge olarak oraya girer ve açılışta hiçbir öğe kaymaz
     (CLS 0). Karşılaştırma: aynı çubuk yer tutucusuz kayar; test kaymayı gerçekten görebiliyor (20 Aralık 2026).
Çalıştırma: python3 sablonlar/geri-bildirim/test_geri_bildirim.py   (Playwright Chromium ister)
"""
import json
import os
import pathlib

from playwright.sync_api import sync_playwright

BURASI = pathlib.Path(__file__).resolve().parent
KOK = BURASI.parent.parent
BETIK = (BURASI / 'geri-bildirim.js').read_text(encoding='utf-8')
KANON = next(k for k in json.load(open(KOK / 'araclar/portfoy/sozluk.json', encoding='utf-8'))['kavramlar']
             if k['kavram'] == 'Geri bildirim bağlantısı')

SAYFA = """<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'none'; img-src 'self'">
<title>Deneme</title></head><body><h1>Deneme</h1><button id="baska">Başka</button>
<script src="/geri-bildirim.js" defer data-proje="Kıyas" data-depo="ysfdurak/kiyas" data-surum="1.2.0" {ek}></script></body></html>"""

DUGME = "(()=>{const k=document.querySelector('[data-geri-bildirim-dugme]'); const b=k&&k.shadowRoot.querySelector('.dugme'); return b?[b.getAttribute('aria-label'), b.getBoundingClientRect().width>0]:null})()"
PENCERE = """(()=>{const r=document.querySelector('[data-geri-bildirim]').shadowRoot, p=r.querySelector('.perde');
  const a=s=>{const e=r.querySelector('[data-yol="'+s+'"]'); return e?(e.getAttribute('href')||e.textContent):null};
  return {acik:!p.hidden, eposta:a('eposta'), github:a('github'), baslik:(r.querySelector('h2')||{}).textContent, metin:p.innerText}})()"""


def sayfa(b, ek=''):
    ctx = b.new_context()
    istek = []
    ctx.on('request', lambda r: istek.append(r.url))
    ctx.route('http://deneme.test/', lambda r: r.fulfill(status=200, content_type='text/html', body=SAYFA.replace('{ek}', ek)))
    ctx.route('http://deneme.test/geri-bildirim.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=BETIK))
    pg = ctx.new_page()
    hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)))
    pg.on('console', lambda m: hata.append(m.text) if m.type == 'error' else None)
    pg.goto('http://deneme.test/')
    pg.wait_for_function("window.geriBildirim")
    pg.wait_for_timeout(900)   # düğme, sayfa çizildikten sonra yerine konur
    return ctx, pg, istek, hata


# Sağa yaslı çubuk (justify-content: space-between): düğme sonradan girerse soldaki dil düğmesi kayar.
YUVA_SAYFA = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Deneme</title>
<style>header{display:flex;justify-content:space-between;align-items:center;height:56px;padding:0 12px}
nav{display:flex;align-items:center;gap:8px}[data-geri-bildirim-yer]{display:inline-flex;width:40px;height:40px;flex:none}</style>
</head><body><header><b>Uygulama</b><nav><button id="dil">English</button>{yuva}</nav></header><main style="height:2000px">İçerik</main>
<script src="/geri-bildirim.js" defer data-proje="Kıyas"></script></body></html>"""
KAYMA = "(() => { window.__k = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) window.__k += e.value; }).observe({type: 'layout-shift', buffered: true}); })()"


def yuva_denemesi(b, yuva):
    ctx = b.new_context(viewport={'width': 1280, 'height': 800})
    ctx.add_init_script(KAYMA)
    ctx.route('http://deneme.test/', lambda r: r.fulfill(status=200, content_type='text/html', body=YUVA_SAYFA.replace('{yuva}', yuva)))
    ctx.route('http://deneme.test/geri-bildirim.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=BETIK))
    pg = ctx.new_page()
    pg.goto('http://deneme.test/')
    pg.wait_for_function("document.querySelector('[data-geri-bildirim-dugme]')?.getAttribute('data-yer')", timeout=5000)
    pg.wait_for_timeout(300)
    sonuc = pg.evaluate("""(() => { const k = document.querySelector('[data-geri-bildirim-dugme]'), d = k.shadowRoot.querySelector('.dugme');
      return {yer: k.getAttribute('data-yer'), yuvada: !!k.closest('[data-geri-bildirim-yer]'), gorunur: d.getBoundingClientRect().width > 0,
              ad: d.getAttribute('aria-label'), kayma: window.__k, tasma: (() => { const y = k.closest('[data-geri-bildirim-yer]');
                if (!y) return null; const a = y.getBoundingClientRect(), b = k.getBoundingClientRect();
                return Math.round(Math.max(b.right - a.right, a.left - b.left, b.bottom - a.bottom, a.top - b.top)); })()}; })()""")
    ctx.close()
    return sonuc


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()

        y = yuva_denemesi(b, '<span data-geri-bildirim-yer></span>')
        assert y['yer'] == 'yuva' and y['yuvada'] and y['gorunur'], f'düğme yer tutucuya girmedi: {y}'
        assert y['ad'] == KANON['kanon'], f'yer tutucudaki simgenin adı yok: {y}'
        assert y['kayma'] == 0, f'yer tutucuyla açılışta kayma oldu: {y["kayma"]}'
        assert y['tasma'] <= 0, f'düğme yer tutucudan {y["tasma"]} px taşıyor (20 Aralık 2026: :host boşluğu 6 px taşırıyordu)'
        y = yuva_denemesi(b, '')
        assert y['yer'] in ('cubuk', 'simge') and y['kayma'] > 0, f'yer tutucusuz karşılaştırma kaymayı göstermedi (test kör): {y}'
        # Yer tutucu sonradan çizilirse (girişten sonra gelen çubuk, kabuğu yeniden yazan uygulama) düğme oraya taşınır.
        ctx = b.new_context(viewport={'width': 1280, 'height': 800})
        ctx.route('http://deneme.test/', lambda r: r.fulfill(status=200, content_type='text/html', body=YUVA_SAYFA.replace('{yuva}', '')))
        ctx.route('http://deneme.test/geri-bildirim.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=BETIK))
        pg = ctx.new_page()
        pg.goto('http://deneme.test/')
        pg.wait_for_function("document.querySelector('[data-geri-bildirim-dugme]')?.getAttribute('data-yer')", timeout=5000)
        for _ in range(2):   # ikinci tur: çubuk yeniden çizildi (eski yer tutucu düğmeyle birlikte silindi)
            pg.evaluate("document.querySelector('nav').innerHTML = '<button id=\"dil\">English</button><span data-geri-bildirim-yer></span>'")
            try:
                pg.wait_for_function("document.querySelector('[data-geri-bildirim-yer] [data-geri-bildirim-dugme]')", timeout=3000)
            except Exception:
                raise AssertionError('sonradan çizilen yer tutucuya düğme taşınmadı')
        assert pg.evaluate("document.querySelectorAll('[data-geri-bildirim-dugme]').length") == 1, 'düğme iki kez çıktı'
        ctx.close()

        ctx, pg, istek, hata = sayfa(b)
        d = pg.evaluate(DUGME)
        assert d == [KANON['kanon'], True], f'düğme görünür ve kanon adlı değil: {d}'
        assert pg.evaluate("getComputedStyle(document.querySelector('[data-geri-bildirim-dugme]').shadowRoot.querySelector('.dugme')).borderTopLeftRadius") == '999px', 'stil CSP altında uygulanmadı'
        pg.locator('[data-geri-bildirim-dugme] .dugme').click()   # gerçek tıklama (gölge DOM'u deler)
        w = pg.evaluate(PENCERE)
        assert w['acik'] and w['baslik'] == KANON['kanon'], w
        assert w['eposta'].startswith('mailto:iletisim@ysfdurak.com?subject=K%C4%B1yas%20geri%20bildirimi'), w['eposta']
        assert 'S%C3%BCr%C3%BCm%201.2.0' in w['eposta'], 'sürüm e-posta gövdesinde yok'
        assert w['github'].startswith('https://github.com/ysfdurak/kiyas/issues/new?title='), w['github']
        assert 'Kayıtların gönderilmez' in w['metin'], 'gizlilik notu yok'
        pg.keyboard.press('Escape')
        assert not pg.evaluate(PENCERE)['acik'], 'Escape kapatmadı'
        # Odak, pencere kapandıktan sonra (close olayıyla) döner: anında değil, koşul beklenir (14 Aralık'ta aralıklı kırmızıydı)
        try:
            pg.wait_for_function("document.activeElement && document.activeElement.hasAttribute('data-geri-bildirim-dugme')", timeout=3000)
        except Exception:
            raise AssertionError('odak düğmeye dönmedi')
        pg.evaluate("document.documentElement.lang='en'")
        pg.wait_for_function("(() => { const r = document.querySelector('[data-geri-bildirim-dugme]').shadowRoot; return r && r.textContent.includes(%s); })()" % json.dumps(KANON['kanon_en']), timeout=3000)
        assert pg.evaluate(DUGME)[0] == KANON['kanon_en'], pg.evaluate(DUGME)
        pg.evaluate("window.geriBildirim.ac()")
        w = pg.evaluate(PENCERE)
        assert w['eposta'].startswith('mailto:contact@ysfdurak.com?subject=K%C4%B1yas%20feedback'), w['eposta']
        disari = [u for u in istek if not u.startswith('http://deneme.test/')]
        assert not disari, f'dış adrese istek gitti: {disari}'
        assert not hata, f'sayfa hatası: {hata}'
        ctx.close()

        ctx, pg, istek, hata = sayfa(b, 'data-adres="kalite@firma.example"')
        pg.evaluate("window.geriBildirim.ac()")
        w = pg.evaluate(PENCERE)
        assert w['eposta'].startswith('mailto:kalite@firma.example?'), w['eposta']
        assert w['github'] is None, 'kurum adresinde GitHub düğmesi çıkmamalı'
        assert 'ysfdurak' not in w['metin'], 'kurum kurulumunda geliştirici adresi görünmemeli'
        ctx.close()

        ctx, pg, istek, hata = sayfa(b)
        pg.evaluate("window.geriBildirim.ayarla({adres: 'bt@firma.example'})")
        pg.evaluate("window.geriBildirim.ac()")
        w = pg.evaluate(PENCERE)
        assert w['eposta'].startswith('mailto:bt@firma.example?') and w['github'] is None, 'ayarla() kurum adresini uygulamadı'
        pg.keyboard.press('Escape')
        pg.evaluate("window.geriBildirim.ayarla({kapali: true}); window.geriBildirim.ac()")
        assert not pg.evaluate(PENCERE)['acik'] and pg.evaluate(DUGME) == [KANON['kanon'], False], 'ayarla({kapali}) düğmeyi gizlemedi'
        ctx.close()

        ctx, pg, istek, hata = sayfa(b, 'data-kapali')
        assert pg.evaluate("document.querySelector('[data-geri-bildirim]')") is None, 'kapalıyken düğme çıktı'
        assert pg.evaluate("window.geriBildirim.kapali") is True
        ctx.close()

        # Tek dosyaya gömülen betik: ayar <meta name="geri-bildirim"> etiketinden okunur
        global SAYFA
        eski = SAYFA
        SAYFA = SAYFA.replace('<title>', '<meta name="geri-bildirim" data-proje="WDL" data-adres="depo@firma.example"><title>').replace(' data-proje="Kıyas" data-depo="ysfdurak/kiyas" data-surum="1.2.0"', '')
        ctx, pg, istek, hata = sayfa(b)
        pg.evaluate("window.geriBildirim.ac()")
        w = pg.evaluate(PENCERE)
        assert w['eposta'].startswith('mailto:depo@firma.example?subject=WDL%20geri%20bildirimi'), w['eposta']
        ctx.close()
        SAYFA = eski

        ctx, pg, istek, hata = sayfa(b, 'data-dugme="yok"')
        assert pg.evaluate(DUGME) is None, 'data-dugme="yok" iken köşe düğmesi çıktı'
        pg.evaluate("window.geriBildirim.ac()")
        assert pg.evaluate(PENCERE)['acik'], 'uygulamanın kendi düğmesinden açılmadı'
        ctx.close()

        # Yer (Aralık 2026): düğme içeriğin üstünde yüzmez; çubukta yer varsa oraya, yoksa sayfa sonuna konur
        yer = "document.querySelector('[data-geri-bildirim-dugme]').getAttribute('data-yer')"

        def bekle(deger):
            for _ in range(40):
                if pg.evaluate(yer) == deger:
                    return
                pg.wait_for_timeout(100)
            raise AssertionError(f'düğme {deger} yerinde olmalıydı: {pg.evaluate(yer)}')

        CUBUK = """(dar) => { document.querySelector('header')?.remove(); const h = document.createElement('header');
          h.style.cssText = 'display:flex;gap:8px;align-items:center;height:56px';
          h.innerHTML = '<b id="ad">Uygulama</b><button id="dil">English</button>'; h.querySelector('#ad').style.flex = dar ? '0 0 270px' : '1';
          h.querySelector('#dil').style.flex = '0 0 auto'; document.body.prepend(h);
          const u = document.createElement('div'); u.style.height = '2000px'; document.body.append(u); }"""
        for gen, dar, beklenen in ((1350, False, 'cubuk'), (390, False, 'simge'), (390, True, 'son')):
            ctx, pg, istek, hata = sayfa(b)
            pg.set_viewport_size({'width': gen, 'height': 844})
            pg.evaluate(CUBUK, dar)
            bekle(beklenen)
            assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth"), f'{gen}: düğme sayfayı yana taşırdı'
            assert not hata, f'sayfa hatası: {hata}'
            ctx.close()

        # Yer tutucu (20 Aralık 2026): proje üst çubukta yer ayırırsa düğme ölçüm beklemeden oraya girer, hiçbir şey kaymaz
        eski = SAYFA
        SAYFA = SAYFA.replace('<body>', '<body><header><b>Uygulama</b><button id="dil">English</button><span data-geri-bildirim-yer></span></header>')
        ctx, pg, istek, hata = sayfa(b)
        pg.set_viewport_size({'width': 390, 'height': 844})
        bekle('yuva')
        assert pg.evaluate("document.querySelector('[data-geri-bildirim-yer]').contains(document.querySelector('[data-geri-bildirim-dugme]'))")
        assert pg.evaluate("window.geriBildirim.surum") >= 4
        assert pg.evaluate("document.querySelector('#dil').getBoundingClientRect().width > 0")
        assert not hata, f'sayfa hatası: {hata}'
        ctx.close()
        SAYFA = eski

        # Kaydırılmayan ekranda köşede durur ve alt menünün son sekmesini örtmez (15 Aralık 2026, İngilizce Atölyesi)
        ctx, pg, istek, hata = sayfa(b)
        pg.set_viewport_size({'width': 390, 'height': 844})
        pg.evaluate("""() => { const n = document.createElement('nav'); n.id = 'alt';
          n.style.cssText = 'position:fixed;left:0;right:0;bottom:0;height:70px;display:flex';
          for (const a of ['Bugün', 'Keşfet', 'Profil']) { const d = document.createElement('button'); d.textContent = a; d.style.flex = 1; d.onclick = () => { window.son = a; }; n.append(d); }
          document.body.append(n); }""")
        pg.wait_for_timeout(1200)
        assert pg.evaluate(yer) in ('kose', 'son'), pg.evaluate(yer)
        pg.get_by_role('button', name='Profil').click(timeout=3000)   # Playwright örtülen öğeye tıklamaz
        assert pg.evaluate("window.son") == 'Profil'
        assert not hata, f'sayfa hatası: {hata}'
        ctx.close()
        b.close()
    print('geri-bildirim.js testi geçti: CSP altında görünür, kanon ad, dış istek yok, iki dil, kurum adresi ve kapatma, alt menü örtülmez, yer tutucuda kayma yok.')


if __name__ == '__main__':
    main()
