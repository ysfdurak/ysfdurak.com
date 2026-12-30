"""python3 -m unittest araclar/portfoy/test_gizli_kopya.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gizli_kopya as g  # noqa: E402

PAKET = os.path.join(g.KOK, 'sablonlar/ice-aktarma/ice-aktarma.klasik.cjs')


class GizliKopya(unittest.TestCase):
    def depo(self, dosyalar):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup)
        for ad, metin in dosyalar.items():
            yol = os.path.join(t.name, ad); os.makedirs(os.path.dirname(yol), exist_ok=True)
            with open(yol, 'w', encoding='utf-8') as f:
                f.write(metin)
        subprocess.run(['git', 'init', '-q', t.name], check=True); subprocess.run(['git', '-C', t.name, 'add', '-A'], check=True)
        return t.name

    def test_eski_kopya_bulunur_baska_guvenlik_bulgusu_yazilmaz(self):
        with open(PAKET, encoding='utf-8') as f:
            guncel = f.read()
        self.assertEqual(g.bulgular(self.depo({'src/ortak/ice-aktarma.js': guncel})), [])
        gizli = 'const a = "' + 'AKIA' + 'ABCDEFGHIJKLMNOP' + '";\n'
        B = g.bulgular(self.depo({'src/ortak/ice-aktarma.js': guncel.replace("SURUM = '", "SURUM = '0.", 1), 'src/a.js': gizli}))
        self.assertEqual([y for _, _, y in B], ['src/ortak/ice-aktarma.js'])

    def test_rapor_kodlari(self):
        self.assertEqual(g.rapor({'a': []}, [])[1], 0)
        self.assertEqual(g.rapor({'a': [('orta', 'eski', 'x.js')]}, [])[1], 1)
        self.assertEqual(g.rapor({'a': []}, [], 1)[1], 1)
        self.assertEqual(g.rapor({}, ['jeton yok'])[1], 2)

    def test_jeton_yoksa_temiz_sayilmaz(self):
        ortam = {k: v for k, v in os.environ.items() if k != 'GIZLI_DEPO_TOKEN'}
        r = subprocess.run([sys.executable, os.path.join(g.KOK, 'araclar/portfoy/gizli_kopya.py')], env=ortam, capture_output=True, text=True)
        self.assertEqual(r.returncode, 2); self.assertIn('TAMAMLANAMADI', r.stdout)

    def test_gizli_depolar_envanterden(self):
        with open(os.path.join(g.KOK, 'araclar/portfoy/envanter.json'), encoding='utf-8') as f:
            self.assertIn('sorter-studio', g.gizli_depolar(json.load(f)['depolar']))


if __name__ == '__main__':
    unittest.main()
