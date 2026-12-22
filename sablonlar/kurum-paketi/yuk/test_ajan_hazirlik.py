"""ajan.py: senaryonun hazirla() işlevi beklemeden ve tarayıcıdan önce bir kez çağrılır (Destek, 15 Aralık 2026:
yük bütün demo alanlarını doldurduğu için ajan içeri giremiyordu). Tarayıcı ve sunucu gerekmez.

    python3 -m unittest sablonlar/kurum-paketi/yuk/test_ajan_hazirlik.py
"""
import argparse
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

BURASI = Path(__file__).resolve().parent


def ajan_modulu():
    """Playwright kurulu olmasa da yüklenir: burada yalnız hazırlık sırası denenir."""
    sahte = types.ModuleType("playwright.sync_api")
    sahte.Error = type("Error", (Exception,), {})
    sahte.TimeoutError = type("TimeoutError", (sahte.Error,), {})
    sahte.sync_playwright = None
    with mock.patch.dict(sys.modules, {"playwright": types.ModuleType("playwright"), "playwright.sync_api": sahte}):
        spec = importlib.util.spec_from_file_location("ajan_deneme", BURASI / "ajan.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
    return m


class Hazirlik(unittest.TestCase):
    def kur(self, senaryo, bekle=300):
        d = Path(tempfile.mkdtemp())
        (d / "senaryo.py").write_text(senaryo, encoding="utf-8")
        self.m = ajan_modulu()
        return self.m.Ajan(argparse.Namespace(adres="http://127.0.0.1:1/", senaryo=str(d / "senaryo.py"), cikti=str(d / "cikti"),
                                              anahtar="", etiket="", sure=600, bekle=bekle, personalar="gezgin"))

    def kos(self, a):
        sira = []
        if hasattr(a.sen, "CAGRI"):
            a.sen.CAGRI = sira
        with mock.patch.object(self.m.time, "sleep", lambda s: sira.append(("bekle", s))):
            a.hazirla()
        return sira

    def test_once_hazirlik_sonra_bekleme(self):
        a = self.kur("CAGRI = []\ndef hazirla(adres):\n    CAGRI.append(('hazirla', adres))\n")
        self.assertEqual(self.kos(a), [("hazirla", "http://127.0.0.1:1/"), ("bekle", 300)])

    def test_hazirla_istege_bagli(self):
        self.assertEqual(self.kos(self.kur("ROLLER = {}\n")), [("bekle", 300)])

    def test_hazirlik_hatasi_kosuyu_durdurmaz_ama_yazilir(self):
        a = self.kur("CAGRI = []\ndef hazirla(adres):\n    raise RuntimeError('demo alanı ayrılamadı: 503')\n")
        self.assertEqual(self.kos(a), [("bekle", 300)])
        self.assertIn("503", a.bilgiler[0])

    def test_ice_al_dugmesi_dosya_dugmesi_sayilir(self):
        t = ajan_modulu().Ajan.TETIK
        for ad in ("İçe al…", "içe aktar", "Kendi dosyanı yükle", "Import"):
            self.assertTrue(t.search(ad), ad)
        self.assertFalse(t.search("Kaydet"))

    @unittest.skipUnless((BURASI.parents[2] / ".github/workflows/statik-ajan.yml").exists(), "yalnız ysfdurak.com deposunda")
    def test_kapsami_eksik_statik_deneme_kirmizi_biter(self):
        s = (BURASI.parents[2] / ".github/workflows/statik-ajan.yml").read_text(encoding="utf-8")
        self.assertRegex(s, r"if grep -q '\(kapsam\)' sonuc\.txt; then .*exit 1")

    def test_gece_testi_ajani_yukten_once_acar(self):
        s = (BURASI / "ortak" / "calistir.sh").read_text(encoding="utf-8")
        self.assertIn('--bekle "$YAYILMA"', s)
        self.assertNotIn('sleep "$YAYILMA"', s)


if __name__ == "__main__":
    unittest.main()
