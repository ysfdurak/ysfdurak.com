"""İş süresi denetimi (sure.py): uzun, iki katına çıkan ve sınırda kesilen iş bulgudur; istisna gerekçe ve süre ister."""
import importlib.util
import os
import unittest

_s = importlib.util.spec_from_file_location('sure', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sure.py'))
sure = importlib.util.module_from_spec(_s)
_s.loader.exec_module(sure)


class Sure(unittest.TestCase):
    def bul(self, *kosular, istisna=None):
        return [b[3] for b in sure.denetle('d', [('t.yml', 'test', dk, s) for dk, s in kosular], istisna or {}, '2026-12-22')]

    def test_kisa_is_susar(self):
        self.assertEqual(self.bul((5, 'success'), (4, 'success'), (6, 'success')), [])

    def test_uzun_is(self):
        self.assertIn('25 dk sürüyor', self.bul((25, 'success'))[0])

    def test_iki_katina_cikan(self):
        self.assertIn('iki katına', self.bul((15, 'success'), (6, 'success'), (5, 'success'))[0])
        self.assertEqual(self.bul((8, 'success'), (3, 'success'), (3, 'success')), [])   # 10 dk altı önemsiz

    def test_sinirda_kesilen_takilmis_sayilir(self):
        """Destek Merkezi, 22 Aralık 2026: 120. dakikada iptal olan iş 'yavaş' sanılmıştı."""
        self.assertIn('takılıyor', self.bul((120, 'cancelled'), (5, 'success'))[0])
        self.assertEqual(self.bul((3, 'cancelled'), (5, 'success')), [])   # yeni gönderimle iptal edilen koşu

    def test_istisna(self):
        i = {'d/t.yml/test': {'sinir_dk': 40, 'gerekce': 'x', 'bitis': '2027-01-31'}}
        self.assertEqual(self.bul((25, 'success'), istisna=i), [])
        i['d/t.yml/test']['bitis'] = '2026-12-01'
        self.assertEqual(len(self.bul((25, 'success'), istisna=i)), 1)

    def test_okunamayan_depo(self):
        self.assertIsNone(sure.isler('d', oku=lambda y: None))


if __name__ == '__main__':
    unittest.main()
