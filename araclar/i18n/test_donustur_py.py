"""Python geçiş aracı (donustur_py.py): geçici bir pakette uçtan uca."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ARAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'donustur_py.py')

KOD = '''"""Belge dizesi kalır."""
DURUMLAR = ["Kayıt yedeksiz kaldı"]


def neden(n, ad, durum):
    sira = {"güvenli": 0, "yedeksiz": 1}
    if durum == "yedeksiz":
        pass
    x = f"Son {n} günde {ad} çözüyor"
    y = "Kayıt bulunamadı."
    z = "Toplam " + str(n) + " kayıt"
    sablonlar = ["{yer} yazıcısı çevrimdışı", "{yer} konveyörü durdu"]
    sablon = sablonlar[0].format(yer=ad)
    d = dict(durum="güvenli")
    sql = " AND lokasyon_id=?"
    return x, y, z, sablon, d, sql, sira
'''


class Donustur(unittest.TestCase):
    def test_uc_uca(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'pk'))
            with open(os.path.join(d, 'pk', 'a.py'), 'w', encoding='utf-8') as f:
                f.write(KOD)
            with open(os.path.join(d, 'i18n.json'), 'w') as f:
                json.dump({'py_kaynaklar': ['pk/*.py'], 'kaynaklar': [], 'dokunma': [], 'dokunma_desen': []}, f)
            r = subprocess.run([sys.executable, ARAC, d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            k = open(os.path.join(d, 'pk', 'a.py'), encoding='utf-8').read()
            veri = json.load(open(os.path.join(d, '.i18n-veri.json'), encoding='utf-8'))
        self.assertIn("__('Son {0} günde {1} çözüyor', [n, ad])", k)
        self.assertIn("__('Kayıt bulunamadı.')", k)
        self.assertIn("__('Toplam {0} kayıt', [str(n)])", k)
        self.assertIn('"Belge dizesi kalır."', k)                    # belge dizesi
        self.assertIn('["{yer} yazıcısı çevrimdışı", "{yer} konveyörü durdu"]', k)   # sonradan doldurulan şablon veridir
        self.assertIn('dict(durum="güvenli")', k)                       # kimlik: sözlükte anahtar
        self.assertIn('" AND lokasyon_id=?"', k)                        # SQL parçası
        self.assertIn('from .i18n import __', k)
        self.assertIn('Kayıt yedeksiz kaldı', veri)                     # modül düzeyi: veri değeri
        self.assertIn('güvenli', veri)


if __name__ == '__main__':
    unittest.main()
