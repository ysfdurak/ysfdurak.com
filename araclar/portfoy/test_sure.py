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

    def test_kirmizi_kalan_haftalik_kosu(self):
        k = lambda yol, sonuc, gun: {"path": f".github/workflows/{yol}", "conclusion": sonuc, "created_at": f"2026-12-{gun}T03:00:00Z"}
        self.assertEqual(sure.kirmizi_kalan([k("hoyrat.yml", "failure", 27), k("hoyrat.yml", "failure", 26), k("hoyrat.yml", "success", 20),
                                             k("test.yml", "success", 27), k("test.yml", "failure", 26), k("x.yml", "cancelled", 27)]), [("hoyrat.yml", "2026-12-26", 2)])

    def test_son_yuz_kosuda_gorunmeyen_haftalik_test(self):
        k = lambda yol, sonuc: {"path": f".github/workflows/{yol}", "conclusion": sonuc, "created_at": "2026-12-26T03:00:00Z"}
        def oku(yol):
            if "/workflows/7/" in yol:
                return {"workflow_runs": [k("hoyrat.yml", "failure")]}
            if yol.endswith("/workflows?per_page=100"):
                return {"workflows": [{"id": i, "state": "active", "path": f".github/workflows/{f}"} for i, f in ((3, "test.yml"), (7, "hoyrat.yml"))]}
            self.assertNotIn("/workflows/3/", yol)   # listede görünen ayrıca sorulmaz
            return {"workflow_runs": [k("test.yml", "success")] * 100}
        self.assertEqual(sure.kirmizi_kalan(sure.ana_kosular("x", oku)), [("hoyrat.yml", "2026-12-26", 1)])

    def test_istisna(self):
        i = {'d/t.yml/test': {'sinir_dk': 40, 'gerekce': 'x', 'bitis': '2027-01-31'}}
        self.assertEqual(self.bul((25, 'success'), istisna=i), [])
        i['d/t.yml/test']['bitis'] = '2026-12-01'
        self.assertEqual(len(self.bul((25, 'success'), istisna=i)), 1)

    def test_sirada_bekleyen_sayilmaz(self):
        is_ = dict(name='a', started_at='2026-12-22T17:57:06Z', completed_at='2026-12-22T18:27:47Z', conclusion='cancelled')
        oku = lambda adim: lambda y: {'jobs': [dict(is_, steps=adim)]} if 'jobs' in y else {'workflow_runs': [{'id': 1, 'path': 'x/t.yml', 'conclusion': 'cancelled'}]}
        self.assertEqual(sure.isler('d', oku=oku([])), [])
        self.assertEqual(len(sure.isler('d', oku=oku([{}]))), 1)

    def test_kisa_is_akisinin_isleri_sorulmaz(self):
        """23 Aralık 2026: gereksiz istekler saatlik hakkı bitirip CodeQL'i düşürdü."""
        sorulan = []
        kosu = lambda i, yol, dk: {'id': i, 'path': yol, 'conclusion': 'success', 'run_started_at': '2026-12-22T10:00:00Z', 'updated_at': f'2026-12-22T10:{dk:02d}:00Z'}

        def oku(y):
            sorulan.append(y)
            return {'jobs': []} if '/jobs' in y else {'workflow_runs': [kosu(1, 'x/kisa.yml', 4), kosu(2, 'x/uzun.yml', 30), kosu(3, 'x/kisa.yml', 40)]}
        sure.isler('d', oku=oku)
        self.assertEqual([y for y in sorulan if '/jobs' in y], ['repos/ysfdurak/d/actions/runs/2/jobs?per_page=100'])

    def test_okunamayan_depo(self):
        self.assertIsNone(sure.isler('d', oku=lambda y: None))


if __name__ == '__main__':
    unittest.main()
