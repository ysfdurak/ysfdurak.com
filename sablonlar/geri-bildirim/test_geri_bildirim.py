"""Ortak geri bildirim düğmesi (sablonlar/geri-bildirim/geri-bildirim.js) gerçek Chromium'da.

Denetlenenler:
  1. Sıkı CSP'li sayfada (style-src 'self', connect-src 'none') düğme görünür, adı sözlük kanonuyla aynı.
  2. Pencere açılır; e-posta adresi, GitHub bağlantısı ve sorular doğru; hiçbir dış adrese istek gitmez.
  3. <html lang> sonradan "en" olunca düğme İngilizceye döner; pencere İngilizce adresi verir.
  4. Kurum ayarı: data-adres kendi adresine gider, GitHub düğmesi çıkmaz; data-kapali hiçbir şey göstermez.
  5. Escape pencereyi kapatır, odak düğmeye döner.
  6. Telefonda alta sabitlenmiş gezinme çubuğunun sekmeleri düğmenin altında kalmaz (sonradan çizilen çubuk dahil);
     çubuk gizlenince düğme yerine döner, çubuk olmayan sayfada ve düz bildirimde yeri değişmez.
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

DUGME = "(()=>{const k=document.querySelector('[data-geri-bildirim]'); const b=k&&k.shadowRoot.querySelector('.dugme'); return b?[b.getAttribute('aria-label'), b.getBoundingClientRect().width>0]:null})()"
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
    pg.wait_for_timeout(100)
    return ctx, pg, istek, hata


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()

        ctx, pg, istek, hata = sayfa(b)
        d = pg.evaluate(DUGME)
        assert d == [KANON['kanon'], True], f'düğme görünür ve kanon adlı değil: {d}'
        assert pg.evaluate("getComputedStyle(document.querySelector('[data-geri-bildirim]').shadowRoot.querySelector('.dugme')).position") == 'fixed', 'stil CSP altında uygulanmadı'
        pg.locator('[data-geri-bildirim] .dugme').click()   # gerçek tıklama (gölge DOM'u deler)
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
            pg.wait_for_function("document.activeElement && document.activeElement.hasAttribute('data-geri-bildirim')", timeout=3000)
        except Exception:
            raise AssertionError('odak düğmeye dönmedi')
        pg.evaluate("document.documentElement.lang='en'")
        pg.wait_for_function("(() => { const r = document.querySelector('[data-geri-bildirim]').shadowRoot; return r && r.textContent.includes(%s); })()" % json.dumps(KANON['kanon_en']), timeout=3000)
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

        # Alt gezinme çubuğu (15 Aralık 2026, İngilizce Atölyesi: düğme "Profil" sekmesini örtüyordu)
        alt = "innerHeight - document.querySelector('[data-geri-bildirim]').shadowRoot.querySelector('.dugme').getBoundingClientRect().bottom"

        def bekle(px):   # sıkı CSP'de wait_for_function dize değerlendiremez: Python'dan yoklanır
            for _ in range(30):
                if pg.evaluate(alt) == px:
                    return
                pg.wait_for_timeout(100)
            raise AssertionError(f'düğme altta {px} px olmalıydı, {pg.evaluate(alt)} px')

        ctx, pg, istek, hata = sayfa(b)
        pg.set_viewport_size({'width': 390, 'height': 844})
        pg.wait_for_timeout(600)
        assert pg.evaluate(alt) == 16, 'çubuk yokken düğmenin yeri değişmemeli'
        pg.evaluate("""() => { const t = document.createElement('div'); t.id = 'bildirim'; t.textContent = 'Kaydedildi';
          t.style.cssText = 'position:fixed;left:0;right:0;bottom:0;height:50px'; document.body.append(t); }""")
        pg.wait_for_timeout(600)
        assert pg.evaluate(alt) == 16, 'düğmesiz bildirim çubuk sayıldı'
        pg.evaluate("""() => { document.getElementById('bildirim').remove(); const n = document.createElement('nav'); n.id = 'alt';
          n.style.cssText = 'position:fixed;left:0;right:0;bottom:0;height:70px;display:flex';
          for (const a of ['Bugün', 'Keşfet', 'Profil']) { const d = document.createElement('button'); d.textContent = a; d.style.flex = 1; d.onclick = () => { window.son = a; }; n.append(d); }
          document.body.append(n); }""")
        bekle(86)
        pg.get_by_role('button', name='Profil').click(timeout=3000)   # Playwright örtülen öğeye tıklamaz
        assert pg.evaluate("window.son") == 'Profil'
        pg.evaluate("document.getElementById('alt').hidden = true; document.getElementById('alt').style.display = 'none'")
        bekle(16)
        assert not hata, f'sayfa hatası: {hata}'
        ctx.close()
        b.close()
    print('geri-bildirim.js testi geçti: CSP altında görünür, kanon ad, dış istek yok, iki dil, kurum adresi ve kapatma, alt menü örtülmez.')


if __name__ == '__main__':
    main()
