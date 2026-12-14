"""eski_karar.py testi: sitede (ysfdurak.com) her karar projects.ts'de aranır, depolar listesinde site olmasa da.
Çalıştırma: python3 -m unittest araclar/guvenlik/test_eski_karar.py"""
import os, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eski_karar


class Test(unittest.TestCase):
    def depo(self, ad, dosyalar):
        d = os.path.join(tempfile.mkdtemp(), ad)
        os.makedirs(d)
        for f, icerik in dosyalar.items():
            os.makedirs(os.path.dirname(os.path.join(d, f)) or d, exist_ok=True)
            open(os.path.join(d, f), 'w', encoding='utf-8').write(icerik)
        subprocess.run(['git', 'init', '-q'], cwd=d, check=True)
        subprocess.run(['git', 'add', '-A'], cwd=d, check=True)
        return d

    def setUp(self):
        self.eski = eski_karar.KARARLAR
        eski_karar.KARARLAR = [{'depolar': ['uygulama'], 'ifade': 'sabit aralık', 'yeni': 'yeni kural'}]

    def tearDown(self):
        eski_karar.KARARLAR = self.eski

    def test_site_proje_metni_her_kararla_taranir(self):
        d = self.depo('ysfdurak.com', {'src/data/projects.ts': "x: 'sabit aralık burada'\n", 'docs/a.md': 'sabit aralık\n'})
        b = eski_karar.denetle(d)
        self.assertEqual([x[0] for x in b], ['src/data/projects.ts'])  # yalnız proje metni; başka belge değil

    def test_baska_depo_kapsam_disi(self):
        d = self.depo('baska', {'README.md': 'sabit aralık\n'})
        self.assertEqual(eski_karar.denetle(d), [])

    def test_kendi_deposunda_bulunur(self):
        d = self.depo('uygulama', {'README.md': 'sabit aralık\n', 'CHANGELOG.md': 'sabit aralık\n'})
        self.assertEqual([x[0] for x in eski_karar.denetle(d)], ['README.md'])

    def test_rum_iddiasi_gercek_listeyle_yakalanir(self):
        """Hata defteri "Cloudflare RUM panelde açık göründü ama hiç ölçmedi": iddia belgeye dönerse bulgu."""
        eski_karar.KARARLAR = self.eski
        d = self.depo('ysfdurak.com', {
            'docs/NASIL-CALISIR.md': 'Cloudflare Web Analytics koda bir şey eklemeden çalışır.\n',
            'docs/gecmis.md': 'Belgede "koda bir şey eklemeden çalışır" yazıyordu.\n'})
        self.assertEqual([x[0] for x in eski_karar.denetle(d)], ['docs/NASIL-CALISIR.md'])


if __name__ == '__main__':
    unittest.main()
