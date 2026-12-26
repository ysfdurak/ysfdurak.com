"""rol_ekran.py: yönlendiricideki her ekran listede olmalı; okuma reddi kuralı (Nabız kurum, 25 Aralık 2026: PIN'siz şefin
Özet'i her açılışta 403 alıyordu, senaryo duman testi senaryonun gezmediği ekranlara ve girişe bakmadığı için görmedi)."""
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

BURASI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rol_ekran", BURASI / "rol_ekran.py")
re_ = importlib.util.module_from_spec(spec)
sahte = types.ModuleType("playwright.sync_api")   # birim testi işinde Playwright kurulu değil
sahte.sync_playwright = None
with mock.patch.dict(sys.modules, {"playwright": types.ModuleType("playwright"), "playwright.sync_api": sahte}):
    spec.loader.exec_module(re_)


class Ekranlar(unittest.TestCase):
    def test_yonlendiricideki_yeni_ekran_listede_yoksa_eksik(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "app.js").write_text("if (p[0] === 'ozet') a(); else if (p[0] === 'pin') b(); else if (p[0] === 'yeni') c();")
            ayar = {"yonlendirici": {"dosya": "app.js", "desen": r"p\[0\] === '([a-z0-9-]+)'"},
                    "ekranlar": {"ozet": "#/ozet", "pin": "atla: gerekçe"}}
            self.assertEqual(re_.eksik_ekranlar(ayar, Path(t)), ["yeni"])
            self.assertEqual(re_.eksik_ekranlar({"ekranlar": {}}, Path(t)), [], "yönlendirici verilmezse denetim yok")

    def test_okuma_reddi(self):
        self.assertTrue(re_.reddedilen(403, "GET", "/v1/ozet?gun=7", "/v1/"))
        self.assertTrue(re_.reddedilen(401, "GET", "/v1/baslangic", "/v1/"))
        self.assertTrue(re_.reddedilen(500, "POST", "/v1/etiket", "/v1/"))
        self.assertFalse(re_.reddedilen(409, "POST", "/v1/durus", "/v1/"), "yazmadaki iş kuralı reddi okuma reddi değil")
        self.assertFalse(re_.reddedilen(404, "GET", "/favicon.ico", "/v1/"), "API dışı dosya")


    def test_baska_adrese_donen_ekran(self):
        self.assertTrue(re_.yonlendirildi("http://x/#risk", "http://x/#kuyruk"), "yetkisiz ekran ana sayfaya döndü")
        self.assertFalse(re_.yonlendirildi("http://x/#/dof", "http://x/#/dof?durum=acik"))
        self.assertFalse(re_.yonlendirildi("http://x/#/", "http://x/#"))


class RolListesi(unittest.TestCase):
    AYAR = {"ekranlar": {"bildir": "#/bildir", "pano": "#/pano", "giris": "atla: gerekçe"},
            "roller": {"calisan": ["bildir"]}}

    def test_rol_yalniz_kendi_ekranlarini_dener(self):
        self.assertEqual(re_.rolun_ekranlari(self.AYAR, "calisan"), ["bildir"])
        self.assertEqual(re_.rolun_ekranlari(self.AYAR, "mudur"), ["bildir", "pano"], "yazılmayan rol hepsini dener, atla hariç")

    def test_yazim_hatasi_sessiz_gecmez(self):
        ayar = {**self.AYAR, "roller": {"calisan": ["bildr"], "calsan": ["pano"]}}
        h = re_.rol_listesi_hatalari(ayar, {"calisan": 1, "mudur": 1})
        self.assertEqual(len(h), 2, h)


    def test_menude_olup_listede_olmayan(self):
        ayar = {**self.AYAR, "ekranlar": {**self.AYAR["ekranlar"], "takip": "#/takip"}}
        self.assertEqual(re_.menude_olup_denenmeyen(ayar, "calisan", ["#/bildir", "takip", "#/takip"]), ["#/takip", "takip"])
        self.assertEqual(re_.menude_olup_denenmeyen(ayar, "calisan", ["bildir", "#/bildir"]), [], "ad da adres de olur")


if __name__ == "__main__":
    unittest.main()
