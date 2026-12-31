"""Şablon kopyası yayma ve gecikme kuralı (29 Aralık 2026)."""
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BURASI, os.path.join(BURASI, '..', 'guvenlik')]
import kopya_yay  # noqa: E402
import pr_tara  # noqa: E402
import tara  # noqa: E402

GUN = 86400


class Kopya(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.kok, self.proje = os.path.join(self.t.name, 'site'), os.path.join(self.t.name, 'proje')
        os.makedirs(os.path.join(self.kok, 'sablonlar/p'))
        os.makedirs(os.path.join(self.proje, 'tests'))
        self.git('init', '-q')
        subprocess.run(['git', '-C', self.proje, 'init', '-q'], check=True)
        p = mock.patch.object(tara, 'KOK', self.kok)
        p.start()
        self.addCleanup(p.stop)

    def git(self, *a, gun=0):
        zaman = f'{int(tara.time.time()) - gun * GUN} +0000'
        subprocess.run(['git', '-C', self.kok, '-c', 'user.name=t', '-c', 'user.email=t@t', *a], check=True, capture_output=True,
                       env={**os.environ, 'GIT_COMMITTER_DATE': zaman, 'GIT_AUTHOR_DATE': zaman})

    def sablon(self, govde, gun):
        metin = f'// Kaynak: ysfdurak.com/sablonlar/p/a.js\nconst VARSAYILAN_AD = "sablon";\n{govde}\n'
        self.yaz(self.kok, 'sablonlar/p/a.js', metin)
        self.git('add', '-A')
        self.git('commit', '-qm', govde, gun=gun)
        return metin

    @staticmethod
    def yaz(kok, yol, metin):
        with open(os.path.join(kok, yol), 'w', encoding='utf-8') as g:
            g.write(metin)

    def kurallar(self):   # tara yalnız git'in bildiği dosyalara bakar
        subprocess.run(['git', '-C', self.proje, 'add', '-A'], check=True)
        return {(s, k) for s, k, _, y in tara.tara(self.proje)[1] if k.startswith('kopya-')}

    def test_bir_haftadan_eski_urun_kopyasi_yuksek_test_kopyasi_orta(self):
        eski = self.sablon('a(1);', 30)
        self.sablon('a(2);', 9)
        self.sablon('a(3);', 1)   # sık değişen şablon süreyi sıfırlamaz: kopya 9 gündür eski
        self.yaz(self.proje, 'a.js', eski)
        self.assertEqual(self.kurallar(), {('YÜKSEK', 'kopya-gecikti')})
        os.rename(os.path.join(self.proje, 'a.js'), os.path.join(self.proje, 'tests/a.js'))
        self.assertEqual(self.kurallar(), {('orta', 'kopya-gecikti')})

    def test_yeni_degisen_ya_da_elle_degismis_kopya_yalniz_sapma(self):
        eski = self.sablon('a(1);', 30)
        self.sablon('a(2);', 2)
        self.yaz(self.proje, 'a.js', eski)
        self.assertEqual(self.kurallar(), {('orta', 'kopya-sapma')})
        self.yaz(self.proje, 'a.js', eski + 'elle();\n')
        self.assertEqual(self.kurallar(), {('orta', 'kopya-sapma')})

    def test_yayinca_guncel_ve_projeye_ozgu_satir_korunur(self):
        eski = self.sablon('a(1);', 30)
        self.sablon('a(2);', 9)
        self.yaz(self.proje, 'a.js', eski.replace('"sablon"', '"proje"'))
        self.assertEqual(self.kurallar(), {('YÜKSEK', 'kopya-gecikti')})
        with mock.patch.object(sys, 'argv', ['x', self.proje, '--yaz']), self.assertRaises(SystemExit) as c, mock.patch('builtins.print'):
            kopya_yay.main()
        self.assertEqual(c.exception.code, 0)
        with open(os.path.join(self.proje, 'a.js'), encoding='utf-8') as g:
            metin = g.read()
        self.assertIn('"proje"', metin)
        self.assertIn('a(2);', metin)
        self.assertEqual(self.kurallar(), set())

    def test_gecikmis_kopya_tabanda_olsa_da_pr_i_durdurur(self):
        gecikti, sapma = ('orta', 'kopya-gecikti', 'x 9 gün', 'a.js'), ('orta', 'kopya-sapma', 'x', 'b.js')
        self.assertEqual(pr_tara.yeni_bulgular([gecikti, sapma], [gecikti, sapma]), [gecikti])


if __name__ == '__main__':
    unittest.main()
