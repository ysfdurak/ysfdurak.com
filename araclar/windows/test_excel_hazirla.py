"""excel_hazirla.py testleri. Çalıştırma: python3 -m unittest araclar/windows/test_excel_hazirla.py"""
import os
import sys
import tempfile
import unittest

from openpyxl import Workbook, load_workbook

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import excel_hazirla  # noqa: E402


class ExcelHazirla(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        wb = Workbook()
        ws = wb.active
        ws.title = 'Yorum İnceleme'
        ws['G13'], ws['H13'], ws['G14'] = 'eski', 'komşu', 'alt satır'
        self.kaynak = os.path.join(self.d, 'k.xlsx')
        wb.save(self.kaynak)
        self.cikti = os.path.join(self.d, 'c.xlsx')

    def test_yalniz_hedef_degisir(self):
        excel_hazirla.hazirla(self.kaynak, {'Yorum İnceleme!G13': 'Türkçe ğüşıöç\nikinci satır'}, self.cikti)
        ws = load_workbook(self.cikti)['Yorum İnceleme']
        self.assertEqual(ws['G13'].value, 'Türkçe ğüşıöç\nikinci satır')
        self.assertEqual((ws['H13'].value, ws['G14'].value), ('komşu', 'alt satır'))

    def test_olmayan_sayfa_durur(self):
        with self.assertRaises(SystemExit):
            excel_hazirla.hazirla(self.kaynak, {'Yok!A1': 'x'}, self.cikti)

    def test_komsu_bozulursa_yakalar(self):
        """Karşılaştırmanın gerçekten çalıştığını görmek için kaydetme adımını bozup komşu hücreyi de değiştiriyoruz."""
        asil = excel_hazirla.load_workbook

        def bozuk(yol, **k):
            wb = asil(yol, **k)
            if yol == self.cikti:
                wb['Yorum İnceleme']['H13'] = 'ezildi'
            return wb
        excel_hazirla.load_workbook = bozuk
        try:
            with self.assertRaises(SystemExit):
                excel_hazirla.hazirla(self.kaynak, {'Yorum İnceleme!G13': 'yeni'}, self.cikti)
        finally:
            excel_hazirla.load_workbook = asil


if __name__ == '__main__':
    unittest.main()
