"""pr_tara.py: PR yalnız kendi eklediği orta/YÜKSEK bulguda durur; tabandaki eski bulgu durdurmaz."""
import os
import subprocess
import sys
import tempfile
import unittest

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)
import pr_tara  # noqa: E402


class YeniBulgu(unittest.TestCase):
    def test_tabanda_olan_durdurmaz_sayi_degisse_de(self):
        taban = [('orta', 'soru-denetimi', 'en az 20 soru var', '')]
        pr = [('orta', 'soru-denetimi', 'en az 25 soru var', '')]
        self.assertEqual(pr_tara.yeni_bulgular(pr, taban), [])

    def test_yeni_orta_durdurur_dusuk_durdurmaz(self):
        pr = [('orta', 'csv-formul', 'CSV formül koruması yok', 'web/app.js'), ('düşük', 'dependabot', 'yok', '')]
        self.assertEqual(pr_tara.yeni_bulgular(pr, []), pr[:1])

    def test_ayni_kural_baska_dosyada_yenidir(self):
        taban = [('orta', 'csv-formul', 'CSV formül koruması yok', 'web/app.js')]
        pr = taban + [('orta', 'csv-formul', 'CSV formül koruması yok', 'web/rapor.js')]
        self.assertEqual(pr_tara.yeni_bulgular(pr, taban), pr[1:])


class Uctan(unittest.TestCase):
    """Gerçek git deposu: tabanda temiz, PR'da .env içermeyen .gitignore'lu package.json eklenir (gitignore-env kuralı)."""
    def test_pr_kendi_bulgusunda_kirmizi(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, 'deneme-deposu')
            os.mkdir(d)
            g = lambda *a: subprocess.run(['git', *a], cwd=d, check=True, capture_output=True)
            g('init', '-q', '-b', 'main')
            g('config', 'user.email', 'a@b'); g('config', 'user.name', 'a')
            open(os.path.join(d, 'README.md'), 'w').write('x\n')
            open(os.path.join(d, '.gitignore'), 'w').write('.env\n')
            g('add', '.'); g('commit', '-qm', 'taban')
            taban = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=d, capture_output=True, text=True).stdout.strip()
            open(os.path.join(d, '.gitignore'), 'w').write('node_modules\n')
            open(os.path.join(d, 'package.json'), 'w').write('{}\n')
            g('add', '.'); g('commit', '-qm', 'pr')
            r = subprocess.run([sys.executable, os.path.join(BURASI, 'pr_tara.py'), d, taban], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn('gitignore-env', r.stdout)
            r = subprocess.run([sys.executable, os.path.join(BURASI, 'pr_tara.py'), d, 'HEAD'], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, 'taban PR\'ın kendisiyse yeni bulgu yok')


if __name__ == '__main__':
    unittest.main()
