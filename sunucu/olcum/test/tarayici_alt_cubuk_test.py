"""Köşedeki geri bildirim düğmesi telefonda alt gezinme çubuğunu örtmez (olcum.js, 15 Aralık 2026).

Bulunan hata: Kıvılcım'ın resmî demosunda telefonda köşe düğmesi alt menünün son sekmesinin üstüne biniyordu.
Aynı düzeltme kurum şablonunda (sablonlar/geri-bildirim, #323) vardı ama olcum.js'e taşınmamıştı.

Senaryolar (390x844 telefon ekranı):
  1. Çubuk yokken düğme alttan 16 px'tedir.
  2. Düğme içermeyen sabit bildirim çubuk sayılmaz (düğme yerinde kalır).
  3. Sonradan çizilen, düğmeli sabit alt menü gelince düğme onun üstüne çıkar; menünün son sekmesine tıklanabilir.
  4. Menü gizlenince düğme eski yerine döner.
  5. data-dugme="yok" iken köşe düğmesi hiç çıkmaz (çubuk izleyicisi hata vermez).
Çalıştırma: python3 sunucu/olcum/test/tarayici_alt_cubuk_test.py
"""
import pathlib

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><html lang="tr"><body><p>deneme</p>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="kivilcim" AYAR></script></body></html>"""
KISI = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36'
KOK = "[...document.body.children].find(e => e.shadowRoot && e.hasAttribute('data-olcum'))"
ALT = "(() => { const k = " + KOK + "; const d = k && k.shadowRoot.querySelector('.dugme'); return d ? Math.round(innerHeight - d.getBoundingClientRect().bottom) : null; })()"


def sayfa(b, ayar=''):
    c = b.new_context(user_agent=KISI, viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });")

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if '/v1/' in u:
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        return r.fulfill(body=SAYFA.replace('AYAR', ayar), content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    hatalar = []
    s.on('pageerror', lambda e: hatalar.append(str(e)))
    s.goto('https://ysfdurak.github.io/kivilcim-zihin-oyunlari/')
    return c, s, hatalar


def bekle(s, px):
    for _ in range(30):
        if s.evaluate(ALT) == px:
            return
        s.wait_for_timeout(100)
    raise AssertionError(f'düğme altta {px} px olmalıydı, {s.evaluate(ALT)} px')


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        c, s, hatalar = sayfa(b)
        bekle(s, 16)
        s.evaluate("""() => { const t = document.createElement('div'); t.id = 'bildirim'; t.textContent = 'Kaydedildi';
          t.style.cssText = 'position:fixed;left:0;right:0;bottom:0;height:50px'; document.body.append(t); }""")
        s.wait_for_timeout(600)
        assert s.evaluate(ALT) == 16, 'düğmesiz bildirim çubuk sayıldı'
        s.evaluate("""() => { document.getElementById('bildirim').remove(); const n = document.createElement('nav'); n.id = 'alt';
          n.style.cssText = 'position:fixed;left:0;right:0;bottom:0;height:70px;display:flex';
          for (const a of ['Oyunlar', 'Seans', 'Profil']) { const d = document.createElement('button'); d.textContent = a; d.style.flex = 1; d.onclick = () => { window.son = a; }; n.append(d); }
          document.body.append(n); }""")
        bekle(s, 86)
        s.get_by_role('button', name='Profil').click(timeout=3000)   # Playwright örtülen öğeye tıklamaz
        assert s.evaluate('window.son') == 'Profil'
        s.evaluate("document.getElementById('alt').hidden = true; document.getElementById('alt').style.display = 'none'")
        bekle(s, 16)
        assert not hatalar, f'sayfa hatası: {hatalar}'
        c.close()

        c, s, hatalar = sayfa(b, 'data-dugme="yok"')
        s.wait_for_timeout(600)
        assert s.evaluate(ALT) is None, 'data-dugme="yok" iken köşe düğmesi çıktı'
        assert not hatalar, f'sayfa hatası: {hatalar}'
        c.close()
        b.close()
    print('olcum.js alt çubuk testi geçti: çubuk yokken 16 px, bildirim sayılmaz, alt menünün üstüne çıkar, menü gizlenince döner.')


if __name__ == '__main__':
    main()
