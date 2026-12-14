"""tikla.py testi (gerçek Chromium). Çalıştırma: python3 -m unittest araclar/onizleme/test_tikla.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tikla import tikla  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

DUGME = '<button id="d" onclick="this.textContent=\'kaydedildi\'">Kaydet</button>'
SAYFALAR = {
    'normal': DUGME,
    # Görünmez örtü fare olayını yutuyor (önizleme çerçevesindeki durumun benzeri): Playwright tıklaması ulaşmaz
    'ortulu': DUGME + '<div style="position:fixed;inset:0;opacity:0;z-index:9"></div>',
    'dinleyicisiz': '<button id="d">Kaydet</button>',
}


class Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = sync_playwright().start()
        cls.t = cls.p.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.t.close()
        cls.p.stop()

    def ac(self, ad):
        s = self.t.new_page()
        s.set_content(f'<!doctype html><body>{SAYFALAR[ad]}</body>')
        return s

    def test_normal_sayfada_playwright(self):
        self.assertEqual(tikla(self.ac('normal'), '#d'), 'playwright')

    def test_ortulu_sayfada_sayfa_icinden_tiklar(self):
        s = self.ac('ortulu')
        self.assertEqual(tikla(s, '#d', zaman_asimi_ms=800), 'js')
        self.assertEqual(s.inner_text('#d'), 'kaydedildi')

    def test_hic_etkisi_yoksa_soyler(self):
        self.assertEqual(tikla(self.ac('dinleyicisiz'), '#d', zaman_asimi_ms=800), 'etkisiz')


if __name__ == '__main__':
    unittest.main()
