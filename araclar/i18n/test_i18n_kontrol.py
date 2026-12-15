"""Anahtar tabanlı çeviri denetleyicisi (i18n_kontrol.py): geçici bir projede uçtan uca."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ARAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n_kontrol.py')


def yaz(yol, metin):
    with open(yol, 'w', encoding='utf-8') as f:
        f.write(metin)


def calistir(kod, katalog, html=None, *ek):
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, 'web'))
        yaz(os.path.join(d, 'web', 'app.js'), kod)
        yaz(os.path.join(d, 'web', 'i18n-en.js'), 'window.I18N_EN = ' + json.dumps(katalog, ensure_ascii=False) + ';\n')
        ayar = {'kaynaklar': ['web/app.js'], 'katalog': 'web/i18n-en.js', 'dokunma': ['SKU'], 'dokunma_desen': []}
        if html is not None:
            yaz(os.path.join(d, 'web', 'index.html'), html)
            ayar['html'] = ['web/index.html']
        yaz(os.path.join(d, 'i18n.json'), json.dumps(ayar))
        r = subprocess.run([sys.executable, ARAC, *ek], cwd=d, capture_output=True, text=True)
        with open(os.path.join(d, 'web', 'i18n-en.js'), encoding='utf-8') as f:
            son = f.read()
        return r.returncode, r.stdout + r.stderr, son


class HariciAlan(unittest.TestCase):
    def test_tireli_sektor_adi_eksikse_yakalanir(self):
        # "E-ticaret" CSS sınıfına benziyor; harici_json_alanlar ile işaretli alanda yine de çeviri istenir (Diyalog, Aralık 2026)
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'web')); os.makedirs(os.path.join(d, 'senaryolar'))
            yaz(os.path.join(d, 'web', 'app.js'), "x = __('Kaydet');")
            yaz(os.path.join(d, 'senaryolar', 'a.json'), json.dumps({'sektor': 'E-ticaret', 'baslik': 'Gizli-kalsin'}))
            ayar = {'kaynaklar': ['web/app.js'], 'katalog': 'web/i18n-en.js', 'dokunma': [], 'dokunma_desen': [],
                    'harici_json': ['senaryolar/*.json'], 'harici_json_alanlar': ['sektor']}
            yaz(os.path.join(d, 'i18n.json'), json.dumps(ayar))
            yaz(os.path.join(d, 'web', 'i18n-en.js'), 'window.I18N_EN = {"Kaydet": "Save"};\n')
            r = subprocess.run([sys.executable, ARAC], cwd=d, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout); self.assertIn('E-ticaret', r.stdout + r.stderr)
            self.assertNotIn('Gizli-kalsin', r.stdout + r.stderr)   # işaretsiz alan sayılmaz
            yaz(os.path.join(d, 'web', 'i18n-en.js'), 'window.I18N_EN = {"Kaydet": "Save", "E-ticaret": "E-commerce"};\n')
            r = subprocess.run([sys.executable, ARAC], cwd=d, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class Denetim(unittest.TestCase):
    def test_temiz(self):
        kod, cikti, _ = calistir("el.innerHTML = '<b>' + __('{0} raf', [n]) + '</b>';", {'{0} raf': '{0, plural, one {# rack} other {# racks}}'})
        self.assertEqual(kod, 0, cikti)

    def test_eksik_ileti(self):
        kod, cikti, _ = calistir("x = __('Kaydet');", {})
        self.assertEqual(kod, 1); self.assertIn('Kaydet', cikti)

    def test_sarili_tek_kelime_eksik(self):
        # Zimmet (10 Aralık 2026): __('Yok.') katalogda yoktu, denetim "tam" dedi; tarih değişince ekranda çıktı
        kod, cikti, _ = calistir("x = __('Yok.'); y = __('{0}', [n]); z = __('SKU');", {'Yok': 'None'})
        self.assertEqual(kod, 1); self.assertIn('Yok.', cikti); self.assertNotIn("'{0}'", cikti)

    def test_yer_tutucu_uyusmaz(self):
        kod, cikti, _ = calistir("x = __('{0} ile {1}', [a, b]);", {'{0} ile {1}': '{0} and'})
        self.assertEqual(kod, 1); self.assertIn('Yer tutucu', cikti)

    def test_ingilizcede_turkce_harf(self):
        kod, cikti, _ = calistir("x = __('Kaydet');", {'Kaydet': 'Kaydet ı'})
        self.assertEqual(kod, 1); self.assertIn('Türkçe harf', cikti)

    def test_cagri_disinda_metin(self):
        kod, cikti, _ = calistir("x = '<p>Plan kaydedilemedi, tekrar deneyin.</p>';", {})
        self.assertEqual(kod, 1); self.assertIn('Plan kaydedilemedi', cikti)

    def test_etiket_arasi_tek_kelime_metindir_kisaltma_ve_birim_degil(self):
        kod, cikti, _ = calistir("x = '<tr><th>Ad</th><th>SKU</th><th>kg</th><th>wdl.html</th></tr>';", {})
        self.assertEqual(kod, 1); self.assertIn(': Ad', cikti)
        for d in ('SKU', ': kg', 'wdl.html'):
            self.assertNotIn(d, cikti)

    def test_vurguyla_bolunmus_cumle(self):
        js = "x = __('Önce') + ' <b>' + __('Kaydet') + '</b> ' + __('düğmesine basın.');"
        kod, cikti, _ = calistir(js, {'Önce': 'First', 'Kaydet': 'Save', 'düğmesine basın.': 'press.'})
        self.assertEqual(kod, 1); self.assertIn('bölünmüş', cikti)

    def test_statik_html_isaretsiz(self):
        kod, cikti, _ = calistir("", {'Ekranlar': 'Screens'}, '<nav><span data-i18n>Ekranlar</span><button title="Menüyü aç">☰</button></nav>')
        self.assertEqual(kod, 1); self.assertIn('Menüyü aç', cikti)

    def test_temizle_kullanilmayani_siler(self):
        _, _, son = calistir("x = __('Kaydet');", {'Kaydet': 'Save', 'Eski': 'Old'}, None, '--temizle')
        self.assertIn('Save', son); self.assertNotIn('Old', son)


if __name__ == '__main__':
    unittest.main()
