"""Geri bildirim düğmesi uygulamanın sonradan değiştirdiği dili izler (olcum.js, 10 Aralık 2026).

Bulunan hata: Video İş Etüdü'nde ?lang=en ile açılınca düğme "Geri bildirim" kalıyordu. Betik düğmeyi kurarken
<html lang> henüz "tr" idi; uygulama dili sonra "en" yaptı ama düğme yeniden etiketlenmedi.

Senaryolar:
  1. Sayfa lang="tr" açılır, düğme "Geri bildirim ver". Uygulama lang="en" yapınca düğme "Give feedback" olur (metin ve aria-label).
  2. data-dil="tr" ile sabitlenmiş betikte <html lang> değişse de düğme Türkçe kalır (açık ayar her zaman kazanır).
Çalıştırma: python3 sunucu/olcum/test/tarayici_dil_test.py
"""
import json, os
import pathlib
import sys

from playwright.sync_api import sync_playwright

BETIK = (pathlib.Path(__file__).parent.parent / 'public' / 'olcum.js').read_text(encoding='utf-8')
SAYFA = """<!doctype html><html lang="tr"><body><p>deneme</p>
<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="ivme" SABIT></script></body></html>"""
KISI = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'
OKU = """() => { const k = [...document.body.children].find(e => e.shadowRoot && e.shadowRoot.querySelector('.dugme'));
  const d = k && k.shadowRoot.querySelector('.dugme');
  return d ? [d.querySelector('.metin').textContent, d.getAttribute('aria-label')] : null; }"""


def dene(b, sabit):
    c = b.new_context(user_agent=KISI)
    c.add_init_script("Object.defineProperty(navigator, 'webdriver', { get: () => false });")

    def yol(r):
        u = r.request.url
        if u.endswith('/olcum.js'):
            return r.fulfill(body=BETIK, content_type='application/javascript')
        if '/v1/' in u:
            return r.fulfill(body='{"ok":true}', content_type='application/json')
        return r.fulfill(body=SAYFA.replace('SABIT', sabit), content_type='text/html')
    c.route('**/*', yol)
    s = c.new_page()
    s.goto('https://zaman-etudu.ysfdurak.com/')
    s.wait_for_function(OKU)
    once = s.evaluate(OKU)
    s.evaluate("document.documentElement.lang = 'en'")
    s.wait_for_timeout(200)
    sonra = s.evaluate(OKU)
    c.close()
    return once, sonra


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        # Düğme adı portföy sözlüğündeki kanonla aynı olmalı (Aralık 2026: köşe düğmesi "Geri bildirim" yazıyordu,
        # projelerin kendi düğmeleri "Geri bildirim ver"; aynı iş iki adla görünüyordu).
        kok = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        sozluk = json.load(open(os.path.join(kok, 'araclar', 'portfoy', 'sozluk.json'), encoding='utf-8'))
        kanon = next(k for k in sozluk['kavramlar'] if k['kavram'] == 'Geri bildirim bağlantısı')
        tr, en = kanon['kanon'], kanon['kanon_en']
        once, sonra = dene(b, '')
        assert once == [tr, tr], once
        assert sonra == [en, en], f'dil değişince düğme güncellenmedi: {sonra}'
        once, sonra = dene(b, 'data-dil="tr"')
        assert sonra == [tr, tr], f'data-dil sabitken düğme değişmemeli: {sonra}'
        b.close()
    print('olcum.js dil testi geçti: düğme sonradan değişen <html lang>\'ı izliyor; data-dil sabitse değişmiyor.')


if __name__ == '__main__':
    try:
        main()
    except AssertionError as e:
        print('BAŞARISIZ:', e)
        sys.exit(1)
