"""sec.py yayın izi testi: yerel sunucuda yönlendiren giriş sayfası, sabit sayfa, döngü ve dış kökene yönlendirme.

Neden (25 Aralık 2026): kesit-excel'in giriş sayfası (`/excel/`) uygulamayı `docs/`'a yönlendiren sabit bir sayfa.
İz yalnız onu okuyordu; uygulama yayınlanınca iz değişmedi, görsel fark testi gerçek yayını iki gün üst üste
"yayın değişmeden ilk ekran değişti" diye bulgu saydı.
Çalıştırma: python3 -m unittest araclar/istemci/test_sec.py
"""
import http.server
import pathlib
import sys
import threading
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import sec  # noqa: E402

# kesit-excel/index.html'in yapısı: JS ile ve noscript içindeki meta ile docs/'a yönlendirir
GIRIS = ('<!doctype html><html lang="tr"><head><script src="tasima.js"></script><title>Kesit Excel</title>'
         '<script src="yonlendir.js"></script><noscript><meta http-equiv="refresh" content="0;url=docs/"></noscript>'
         '</head><body><a href="docs/">Uygulamaya git</a></body></html>')
DOSYALAR = {
    '/excel/': GIRIS,
    '/excel/tasima.js': '/* taşıma */',
    '/excel/yonlendir.js': "location.replace('docs/')",
    '/excel/docs/': '<!doctype html><html><head><script src="app.js"></script><link rel="stylesheet" href="stil.css"></head><body>Uygulama</body></html>',
    '/excel/docs/app.js': 'console.log(1)',
    '/excel/docs/stil.css': 'body{}',
    '/sabit/': '<!doctype html><html><head><script src="a.js"></script></head><body>Sabit</body></html>',
    '/sabit/a.js': '1',
    '/dongu/a': '<meta http-equiv="refresh" content="0; url=/dongu/b">',
    '/dongu/b': '<meta http-equiv="refresh" content="0; url=/dongu/a">',
    '/dis/': '<meta http-equiv="refresh" content="0;url=https://baska.example/">',
}


class Isleyici(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        govde = DOSYALAR.get(self.path.split('?')[0])
        if govde is None:
            self.send_response(404)
            self.end_headers()
            return
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(govde.encode())

    def log_message(self, *a):
        pass


class TestYayinIzi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sunucu = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Isleyici)
        cls.kok = f'http://127.0.0.1:{cls.sunucu.server_address[1]}'
        threading.Thread(target=cls.sunucu.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.sunucu.shutdown()

    def setUp(self):
        self.yedek = dict(DOSYALAR)

    def tearDown(self):
        DOSYALAR.clear()
        DOSYALAR.update(self.yedek)

    def test_yonlendirilen_uygulama_degisince_iz_degisir(self):
        once = sec.iz(self.kok + '/excel/')
        DOSYALAR['/excel/docs/app.js'] = 'console.log(2)'
        self.assertNotEqual(once, sec.iz(self.kok + '/excel/'), 'docs/ altındaki uygulama değişti, iz aynı kaldı')

    def test_yonlendirilen_sayfanin_html_i_de_izde(self):
        once = sec.iz(self.kok + '/excel/')
        DOSYALAR['/excel/docs/'] = DOSYALAR['/excel/docs/'].replace('Uygulama', 'Uygulama 0.10.0')
        self.assertNotEqual(once, sec.iz(self.kok + '/excel/'))

    def test_degismeyen_site_ayni_iz(self):
        self.assertEqual(sec.iz(self.kok + '/excel/'), sec.iz(self.kok + '/excel/'))
        self.assertEqual(sec.iz(self.kok + '/sabit/'), sec.iz(self.kok + '/sabit/'))

    def test_yonlendirmesiz_sayfada_iz_eskisiyle_ayni(self):
        """Yönlendirmesiz sitelerin izi değişmemeli: yoksa düzeltme bütün siteleri bir kez "yeni yayın" sayar."""
        import hashlib
        h = hashlib.sha256(DOSYALAR['/sabit/'].encode())
        h.update(DOSYALAR['/sabit/a.js'].encode())
        self.assertEqual(sec.iz(self.kok + '/sabit/'), h.hexdigest()[:16])

    def test_dongu_sonlanir(self):
        self.assertEqual(len(sec.iz(self.kok + '/dongu/a')), 16)

    def test_dis_kokene_gidilmez(self):
        self.assertEqual(len(sec.iz(self.kok + '/dis/')), 16)  # baska.example'a istek atılsaydı hata verirdi


class SinirYakin(unittest.TestCase):
    """Duruş 29 Aralık 2026'da 3806 ms ile "tamam" yazıldı, ertesi gün 4268 ms ile bütçeyi aştı."""
    def durum(self, lcp):
        import json
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t)
            (d / "s.json").write_text(json.dumps({"butce": {"ms": {"lcp": 4000, "tbt": 600}, "kb": 2500, "puan": 70, "cls": 0.25}, "siteler": [["x", "https://x/", "statik"]]}))
            (d / "sonuc").mkdir()
            olcu = {"largest-contentful-paint": lcp, "total-blocking-time": 0, "cumulative-layout-shift": 0, "total-byte-weight": 1024}
            (d / "sonuc" / "x-1.json").write_text(json.dumps({"categories": {"performance": {"score": 0.9}}, "audits": {k: {"numericValue": v} for k, v in olcu.items()}}))
            return subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "ozet.py"), str(d / "s.json"), str(d / "sonuc")], check=True, capture_output=True, text=True).stdout

    def test_butcenin_yuzde_doksani_yazilir_ama_bulgu_degildir(self):
        self.assertIn("tamam · sınıra yakın: LCP", self.durum(3806))
        self.assertNotIn("BULGU", self.durum(3806))
        self.assertNotIn("sınıra yakın", self.durum(3322))


if __name__ == '__main__':
    unittest.main()
