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

    def test_birlestirilmis_html_parcasi(self):
        # '+' ile kurulan HTML'de etiket iki dizeye bölünür: '<input title="X" value="' + v + '">Metin'
        js = ("h = '<input type=\"number\" title=\"Ayrı kat hanesi için kod\" value=\"' + v + '\">Sütunları eşleştir' + "
              "'<button class=\"btn\" data-del=\"' + id + '\">Sil</button>' + '<div style=\"color:' + r + '\">'")
        self.assertEqual(sorted(metinler(js)), ['Ayrı kat hanesi için kod', 'Sil', 'Sütunları eşleştir'])

    def test_html_parcasi_disindaki_tirnak_ve_buyuktur_korunur(self):
        # Etiket olmayan metindeki tırnak ve > işareti metni bölmez
        self.assertIn('(başlık satırı: "{0}" sütunu)', metinler('x = `(başlık satırı: "${b}" sütunu)`'))
        self.assertIn('Genişlik > 0 olmalı', metinler("'Genişlik > 0 olmalı'"))

    def test_parca_yer_tutucusu_sifirdan(self):
        js = 'x = `<td>${a}</td><input value="${b}" aria-label="${c} kart yazma saati">`'
        bulunan = [x for x in metinler(js) if 'kart' in x]
        self.assertEqual([c.numarasiz(x) for x in bulunan], ['{0} kart yazma saati'])

    def test_turkce_harfsiz_noktalamali_metin(self):
        # Türkçe harfi olmayan ama noktalamayla ayrılmış arayüz metni de yakalanır
        js = "a('Aktif / pasif'); b('Kontrol (dk/palet)'); c('Kaydediliyor…'); d('Amaç:'); e('izinde / yok')"
        self.assertEqual(sorted(metinler(js)), ['Aktif / pasif', 'Amaç:', 'Kaydediliyor…', 'Kontrol (dk/palet)', 'izinde / yok'])

    def test_mime_cerez_ve_kisaltma_metin_degil(self):
        js = "h('text/html; charset=utf-8'); c('; Secure'); u('Intune / SCCM')"
        self.assertEqual(metinler(js), [])

    def test_tek_kelimelik_parca_girdisi_reddedilir(self):
        import json, tempfile
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'web'))
        json.dump({'sozluk': 'web/en.js', 'kaynaklar': [], 'dokunma': [], 'dokunma_desen': []}, open(os.path.join(d, 'ceviri.json'), 'w'))
        open(os.path.join(d, 'web/en.js'), 'w').write('window.CEVIRI_EN = {"@parca:satır": "rows", "@parca:Son çalıştırma: ": "Last run: "};')
        bul, bos = c.tara(d)
        self.assertEqual(len(bos), 1)
        self.assertIn('satır', bos[0])

    def test_sql_karsilastirmasi_etiket_sayilmaz(self):
        js = "db.prepare(`SELECT COUNT(*) AS n FROM g WHERE a = ? AND alis < ? AND iade > ?\n ORDER BY g.tarih DESC`)"
        self.assertEqual(metinler(js), [])

    def test_python_fstring_ve_belge_dizesi(self):
        py = 'def f(x):\n    """Belge dizesi atlanır burada."""\n    raise Hata(f"{x} kişi bulunamadı.")\n'
        s = [x for x in c.metinler_py(py) if c.arayuz_metni(x, AYAR)]
        self.assertEqual(s, ['{0} kişi bulunamadı.'])


if __name__ == '__main__':
    unittest.main()
