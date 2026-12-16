"""ekran_testleri.py sayı okuma testleri: iki dilin aynı sayısı eşit, farklı sayısı farklı okunmalı.

Çalıştırma: python3 -m unittest sablonlar/ekran-testleri/test_ekran_testleri.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ekran_testleri import sayilar  # noqa: E402


class Sayilar(unittest.TestCase):
    def esit(self, tr, en):
        self.assertEqual(sayilar(tr, "tr"), sayilar(en, "en"))

    def test_bicim_farki_sayi_farki_degildir(self):
        self.esit("151.935,5 TL · %85 · -%7 · 1,4×", "TL 151,935.5 · 85% · -7% · 1.4×")

    def test_isaret_ve_deger_farki_gorulur(self):
        self.assertNotEqual(sayilar("-%7", "tr"), sayilar("7%", "en"))
        self.assertNotEqual(sayilar("106.909 m", "tr"), sayilar("62,932 m", "en"))
        self.assertNotEqual(sayilar("İlk tepki 11 dk", "tr"), sayilar("First response -", "en"))

    def test_tarih_ve_saat_sayilmaz(self):
        self.esit("16.12.2026 20:39 · 3 iş", "2026-12-16 20:41 · 3 tasks")


if __name__ == "__main__":
    unittest.main()
