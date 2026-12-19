"""kayit_denetim.py testi: yalnız statik dosya içeren tarayıcı kaydı yakalanıyor mu (Emanet kurum, 19 Aralık 2026)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kayit_denetim import olasi_ret, statik_mi, uygulama_istekleri  # noqa: E402


def har(yol: Path, urller: list[str]) -> Path:
    yol.write_text(json.dumps({"log": {"entries": [{"request": {"method": "GET", "url": u}} for u in urller]}}))
    return yol


class KayitDenetim(unittest.TestCase):
    def test_statik_ayrimi(self):
        for u in ["http://h/", "http://h/app.js", "http://h/stil.css?v=3", "http://h/i18n.js", "http://h/manifest.webmanifest",
                  "http://h/icons/a.svg"]:
            self.assertTrue(statik_mi(u), u)
        for u in ["http://h/api/oturum", "http://h/v1/baslangic", "http://h/api/cihaz/RT-02", "http://h/healthz",
                  "http://h/api/risk.csv?x=1"]:
            self.assertFalse(statik_mi(u), u)

    def test_yalniz_statik_kayit(self):
        # 19 Aralık gecesinin Emanet kurum kaydı: giriş ekranında kalan tarayıcı yalnız sayfayı ve dosyalarını aldı
        with tempfile.TemporaryDirectory() as d:
            h = har(Path(d) / "yuk-acan.har", ["http://127.0.0.1:19001/", "http://127.0.0.1:19001/app.js",
                                                "http://127.0.0.1:19001/stil.css", "http://127.0.0.1:19001/i18n.js"])
            self.assertEqual(uygulama_istekleri([h]), (0, 4))

    def test_uygulamaya_ulasan_kayit(self):
        with tempfile.TemporaryDirectory() as d:
            a = har(Path(d) / "a.har", ["http://h/", "http://h/app.js", "http://h/api/oturum", "http://h/api/cagri",
                                       "https://fonts.example/x.woff2"])
            b = har(Path(d) / "b.har", [])
            self.assertEqual(uygulama_istekleri([a, b, Path(d) / "yok.har"]), (2, 4))

    def test_yalniz_409_olan_yazilmamis_uc_isaretlenir(self):
        # 19 Aralık gecesi Nabız: POST /v1/kontrol 5.888 kez 409 (aynı kişi aynı anda iki kontrol), ret_alani'nda yoktu
        uclar = {"POST /v1/kontrol": {"hata": {"409": 5888}}, "POST /v1/durus": {"hata": {"409": 12}},
                 "GET /v1/baslangic": {"hata": {"401": 1000}}, "POST /v1/etiket": {"hata": {"409": 3, "500": 1}},
                 "GET /v1/ozet": {"hata": {}}}
        self.assertEqual(olasi_ret(uclar, "/v1/durus>=409"), [("POST /v1/kontrol", 5888)])
        self.assertEqual(olasi_ret(uclar, "/v1/durus>=409,/v1/kontrol>=409"), [])


if __name__ == "__main__":
    unittest.main()
