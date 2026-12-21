"""Köşedeki geri bildirim düğmesi telefonda alt gezinme çubuğunu örtmez (olcum.js, 15 Aralık 2026).

Bulunan hata: Kıvılcım'ın resmî demosunda telefonda köşe düğmesi alt menünün son sekmesinin üstüne biniyordu.
Aynı düzeltme kurum şablonunda (sablonlar/geri-bildirim, #323) vardı ama olcum.js'e taşınmamıştı.

Senaryolar (390x844 telefon ekranı):
  1. Düğme görünür.
  2. Sonradan çizilen sabit alt menünün üstünde kalır; menünün son sekmesine tıklanabilir.
  3. Uzun sayfada içeriğin üstünde yüzmez (Aralık 2026).
  4. data-dugme="yok" iken köşe düğmesi hiç çıkmaz (çubuk izleyicisi hata vermez).
  6. Üst çubukta yer tutucu (<span data-geri-bildirim-yer>) varsa düğme simge olarak oraya girer, açılışta kayma olmaz
     (20 Aralık 2026: düğme açılıştan sonra çubuğa girip yanındakileri kaydırıyordu).
Çalıştırma: python3 sunucu/olcum/test/tarayici_alt_cubuk_test.py
"""
import pathlib

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><html lang="tr"><head>BAS</head><body>GOVDE
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="kivilcim" AYAR></script></body></html>"""
KISI = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36'
KOK = "[...document.body.children].find(e => e.shadowRoot && (e.hasAttribute('data-olcum-dugme')))"
ALT = "(() => { const k = " + KOK + "; const d = k && k.shadowRoot.querySelector('.dugme'); return d ? Math.round(innerHeight - d.getBoundingClientRect().bottom) : null; })()"


def sayfa(b, ayar='', bas='', govde='<p>deneme</p>', baslangic=''):
    c = b.new_context(user_agent=KISI, viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });" + baslangic)

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if '/v1/' in u:
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        return r.fulfill(body=SAYFA.replace('AYAR', ayar).replace('BAS', bas).replace('GOVDE', govde), content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    hatalar = []
    s.on('pageerror', lambda e: hatalar.append(str(e)))
    s.goto('https://kivilcim.ysfdurak.com/')
    return c, s, hatalar


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        c, s, hatalar = sayfa(b)
        s.wait_for_timeout(1500)
        assert s.evaluate(ALT) is not None and s.evaluate(ALT) >= 0, 'düğme ekranda değil'
        s.evaluate("""() => { const n = document.createElement('nav'); n.id = 'alt';
          n.style.cssText = 'position:fixed;left:0;right:0;bottom:0;height:70px;display:flex';
          for (const a of ['Oyunlar', 'Seans', 'Profil']) { const d = document.createElement('button'); d.textContent = a; d.style.flex = 1; d.onclick = () => { window.son = a; }; n.append(d); }
          document.body.append(n); }""")
        s.wait_for_timeout(1200)
        assert s.evaluate(ALT) >= 70, f'düğme menünün üstünde olmalıydı: {s.evaluate(ALT)}'
        s.get_by_role('button', name='Profil').click(timeout=3000)   # Playwright örtülen öğeye tıklamaz
        assert s.evaluate('window.son') == 'Profil'
        # Uzun sayfada düğme içeriğin üstünde yüzmez, akışta durur
        s.evaluate("() => { const u = document.createElement('div'); u.style.height = '2000px'; document.body.append(u); }")
        s.wait_for_timeout(1200)
        assert s.evaluate("getComputedStyle(" + KOK + ".shadowRoot.querySelector('.dugme')).position") != 'fixed', 'düğme hâlâ yüzüyor'
        assert not hatalar, f'sayfa hatası: {hatalar}'
        c.close()

        # 5. Dolu altbilgi (tek satır, flex nowrap) telefonda düğmeyle taşmaz (Kıvılcım, 19 Aralık 2026: düğme altbilgiye
        # girdi, sayfa 390 px'ten 436 px'e genişledi). Telefonda sayfa taşınca window.innerWidth de büyür; taşma ölçüsü
        # innerWidth ile yapılınca fark hep 0 çıkıyor, düğme altbilgide kalıyordu.
        c, s, hatalar = sayfa(b, bas='<meta name="viewport" content="width=device-width,initial-scale=1">')
        s.evaluate("""() => { const u = document.createElement('div'); u.style.height = '2000px'; document.body.append(u);
          const f = document.createElement('footer'); f.style.cssText = 'display:flex;justify-content:space-between;padding:0 20px;font:12px sans-serif';
          for (const a of ['Kıvılcım', 'Sonuçlar hakkında', 'English', 'Gizlilik']) {
            const x = document.createElement('span'); x.textContent = a; x.style.cssText = 'white-space:nowrap;flex:none'; f.append(x); }
          document.body.append(f);
          // altbilgi ekranı neredeyse doldurur: içeriği 340 px'e tamamlanır (Kıvılcım'da 351 px'in 351'i doluydu)
          const bos = 340 - [...f.children].reduce((t, x) => t + x.getBoundingClientRect().width, 0);
          const d = document.createElement('i'); d.style.cssText = 'display:block;flex:none;width:' + Math.max(0, bos) + 'px'; f.append(d); }""")
        assert s.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth') <= 0, 'deneme sayfası düğmesiz de taşıyor'
        s.wait_for_timeout(2000)
        genislik = s.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
        assert genislik <= 0, f'düğme altbilgiyi taşırdı: sayfa {genislik} px geniş'
        assert s.evaluate("(() => { const k = document.querySelector('[data-olcum-dugme]'); return !!k && k.getBoundingClientRect().width > 0; })()"), 'düğme kayboldu'
        assert not hatalar, f'sayfa hatası: {hatalar}'
        c.close()

        # 6. Yer tutucu: düğme oraya girer, hiçbir şey kaymaz. Karşılaştırma: aynı sağa yaslı çubuk yer tutucusuz kayar.
        cubuk = ('<style>header{display:flex;justify-content:space-between;align-items:center;height:56px;padding:0 12px}'
                 'nav{display:flex;align-items:center;gap:8px}[data-geri-bildirim-yer]{display:inline-flex;width:40px;height:40px;flex:none}</style>'
                 '<header><b>Kıvılcım</b><nav><button id="dil">EN</button>YUVA</nav></header><main style="height:2000px">içerik</main>')
        kayma = "window.__k = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) window.__k += e.value; }).observe({type: 'layout-shift', buffered: true});"
        durum = "(() => { const k = document.querySelector('[data-olcum-dugme]'); return k && {yer: k.getAttribute('data-yer'), yuvada: !!k.closest('[data-geri-bildirim-yer]'), kayma: window.__k}; })()"
        for yuva, beklenen in (('<span data-geri-bildirim-yer></span>', 'yuva'), ('', None)):
            c, s, hatalar = sayfa(b, govde=cubuk.replace('YUVA', yuva), baslangic=kayma)
            s.wait_for_function("document.querySelector('[data-olcum-dugme]')?.getAttribute('data-yer')", timeout=5000)
            s.wait_for_timeout(300)
            d = s.evaluate(durum)
            if beklenen:
                assert d['yer'] == 'yuva' and d['yuvada'] and d['kayma'] == 0, f'yer tutucu işlemedi: {d}'
                tasma = s.evaluate("(() => { const k = document.querySelector('[data-olcum-dugme]'), a = k.parentElement.getBoundingClientRect(), b = k.getBoundingClientRect(); return Math.round(Math.max(b.right - a.right, a.left - b.left)); })()")
                assert tasma <= 0, f'düğme yer tutucudan {tasma} px taşıyor'
            else:
                # Sonradan çizilen yer tutucu: düğme oraya taşınır
                s.evaluate("document.querySelector('nav').insertAdjacentHTML('beforeend', '<span data-geri-bildirim-yer></span>')")
                s.wait_for_function("document.querySelector('[data-geri-bildirim-yer] [data-olcum-dugme]')", timeout=3000)
                s.reload()
                s.wait_for_function("document.querySelector('[data-olcum-dugme]')?.getAttribute('data-yer')", timeout=5000)
                s.wait_for_timeout(300)
                d = s.evaluate(durum)
            if not beklenen:
                assert d['yer'] != 'yuva' and d['kayma'] > 0, f'yer tutucusuz karşılaştırma kaymayı göstermedi (test kör): {d}'
            assert not hatalar, f'sayfa hatası: {hatalar}'
            c.close()

        c, s, hatalar = sayfa(b, 'data-dugme="yok"')
        s.wait_for_timeout(600)
        assert s.evaluate(ALT) is None, 'data-dugme="yok" iken köşe düğmesi çıktı'
        assert not hatalar, f'sayfa hatası: {hatalar}'
        c.close()
        b.close()
    print('olcum.js alt çubuk testi geçti: düğme görünür, alt menüyü örtmez, uzun sayfada yüzmez, yer tutucuda kayma yok.')


if __name__ == '__main__':
    main()
