"""gorunen_turkce.js: İngilizce ekranda kalan Türkçe kelimeyi bulur, kimlikleri saymaz (Playwright Chromium ister).

Hata defteri: "Görünen Türkçe denetimi rastgele plan kimliğini Türkçe kelime saydı" (WDL, 10 Aralık 2026).
"""
import glob, os, unittest
from playwright.sync_api import sync_playwright

JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gorunen_turkce.js'), encoding='utf-8').read()
KATALOG = {'Kayıt bekliyor': 'Awaiting record', 'Plan aç': 'Open plan', 'Sil': 'Delete', 'Gece': 'Night'}


def chromium():
    yol = sorted(glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome')))
    return yol[-1] if yol else None


class GorunenTurkce(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.tarayici = cls.pw.chromium.launch(**({'executable_path': chromium()} if chromium() else {}))

    @classmethod
    def tearDownClass(cls):
        cls.tarayici.close(); cls.pw.stop()

    def tara(self, govde, izin=()):
        s = self.tarayici.new_page()
        s.set_content('<script>window.I18N_EN = %s</script><body>%s</body>' % (__import__('json').dumps(KATALOG), govde))
        sonuc = s.evaluate(JS, {'izin': list(izin)}); s.close(); return sonuc

    def test_turkce_kelime_ve_harf_yakalanir(self):
        self.assertEqual(sorted(self.tara('<p>Open plan</p><p>gece</p><p>Kayıt</p>')), ['Kayıt', 'gece'])

    def test_kimlik_sayilmaz(self):
        # "gece" katalogda yalnız Türkçe tarafta geçen bir kelime; kimliğin içinde rastgele öbek olarak geçse de sayılmaz
        self.assertEqual(self.tara('<small>plan_mxhj1gece_1zi7</small><td>SKU-0042 gece9</td>'), [])
        self.assertEqual(self.tara('<small>gece</small>'), ['gece'])

    def test_translate_no_ve_izin_sayilmaz(self):
        self.assertEqual(self.tara('<b translate="no">Gece vardiyası</b><p>Diyalog Atölyesi</p>', izin=['Diyalog Atölyesi']), [])


if __name__ == '__main__':
    unittest.main()
