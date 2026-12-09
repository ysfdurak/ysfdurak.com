"""Çeviri denetleyicisinin metin çıkarma kuralları (ceviri_kontrol.py)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import ceviri_kontrol as c  # noqa: E402

AYAR = {'dokunma': [], 'dokunma_desen': []}


def metinler(js):
    return [s for s in c.metinler_js(js) if c.arayuz_metni(s, AYAR)]


class Cikarma(unittest.TestCase):
    def test_turkce_harfsiz_tek_kelime(self):
        self.assertIn('Kaydet', metinler("el('button', {}, 'Kaydet')"))

    def test_sablon_yer_tutucu(self):
        self.assertIn('{0} kayıt bulundu', metinler('x = `${n} kayıt bulundu`'))

    def test_noktali_virgullu_cumle(self):
        self.assertIn('Kişi izne çıkarsa durur; yedek yetiştirilmeli.', metinler("'Kişi izne çıkarsa durur; yedek yetiştirilmeli.'"))

    def test_kod_ve_sinif_ve_sql_degil(self):
        js = "a('cip cip-acik'); b('rozet risk-{0}'); q('CREATE TABLE x (id INTEGER)'); u('/v1/pano'); 'use strict';"
        self.assertEqual(metinler(js), [])

    def test_yorum_atlanir(self):
        self.assertEqual(metinler("// Türkçe yorum burada\n/* çok satırlı açıklama */"), [])

    def test_html_metni_ve_nitelik(self):
        h = '<title>Pano</title><p title="Özet göstergeler">Canlı akış</p><script>x="Gizli dize"</script>'
        s = [x for x in c.metinler_html(h) if c.arayuz_metni(x, AYAR)]
        self.assertEqual(sorted(s), ['Canlı akış', 'Pano', 'Özet göstergeler'])


    def test_python_fstring_ve_belge_dizesi(self):
        py = 'def f(x):\n    """Belge dizesi atlanır burada."""\n    raise Hata(f"{x} kişi bulunamadı.")\n'
        s = [x for x in c.metinler_py(py) if c.arayuz_metni(x, AYAR)]
        self.assertEqual(s, ['{0} kişi bulunamadı.'])


if __name__ == '__main__':
    unittest.main()
