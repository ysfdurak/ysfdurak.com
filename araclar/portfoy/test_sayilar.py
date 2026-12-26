"""sayilar.surumler: kurulu programlara giden sürüm listesi deponun sürümünden geri kalınca bulgu olur."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sayilar  # noqa: E402


class SurumListesi(unittest.TestCase):
    def dene(self, liste_surumu, depo_surumu, adres_surumu=None):
        with tempfile.TemporaryDirectory() as t:
            if depo_surumu:
                os.makedirs(os.path.join(t, 'destek-merkezi'))
                with open(os.path.join(t, 'destek-merkezi/package.json'), 'w', encoding='utf-8') as f:
                    json.dump({'version': depo_surumu}, f)
            adres = f'https://github.com/ysfdurak/destek-merkezi/releases/tag/v{adres_surumu or liste_surumu}'
            return sayilar.surumler(t, {'_aciklama': 'x', 'destek': {'surum': liste_surumu, 'adres': adres}})

    def test_geride_kalan_liste_bulgu(self):   # 24 Aralık 2026: 1.10.0 çıktı, liste 1.9.0'daydı
        fark, okunamayan = self.dene('1.9.0', '1.10.0')
        self.assertEqual((fark[0][1], fark[0][2], okunamayan), ('1.9.0', '1.10.0', []))

    def test_guncel_liste_temiz(self):
        self.assertEqual(self.dene('1.10.0', '1.10.0'), ([], []))

    def test_adres_baska_surume_gidiyorsa_bulgu(self):
        self.assertEqual(len(self.dene('1.10.0', '1.10.0', '1.9.0')[0]), 1)

    def test_depo_okunamazsa_temiz_sayilmaz(self):
        self.assertEqual(len(self.dene('1.9.0', None)[1]), 1)


if __name__ == '__main__':
    unittest.main()
