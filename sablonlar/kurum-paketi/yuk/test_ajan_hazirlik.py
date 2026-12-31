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


class GecKurulanSayfa:
    """Playwright gibi: "filechooser" dinleyicisi eklenir eklenmez değil, birkaç çağrı sonra çalışmaya başlar."""
    def __init__(self, kurulus):
        self.kurulus, self.cagri, self.dinleyen = kurulus, 0, []

    def on(self, _, f):
        self.dinleyen.append(f)

    def remove_listener(self, _, f):
        self.dinleyen.remove(f)

    def ac(self, secici):
        if self.cagri >= self.kurulus:
            for f in self.dinleyen:
                f(secici)

    def evaluate(self, _):
        self.cagri += 1
        self.ac("deneme")

    def wait_for_timeout(self, _):
        pass


class Secici(unittest.TestCase):
    def test_dosya_secici_yakalama_kurulmadan_tiklamaz(self):
        """27 Aralık 2026 (ShiftFlow): expect_file_chooser yakalamanın kurulmasını beklemiyordu, yük altında 80 denemenin 23'ü düştü."""
        m = ajan_modulu()
        for kurulus in (1, 5, 40):
            s = GecKurulanSayfa(kurulus)
            self.assertEqual(m.dosya_secici(s, lambda: s.ac("kullanıcının")), "kullanıcının")
            self.assertEqual(s.dinleyen, [], "dinleyici kalırsa sonraki seçiciyi de yakalar")
        self.assertIsNone(m.dosya_secici(GecKurulanSayfa(1), lambda: None, 40), "seçici açmayan düğme")
        with self.assertRaises(m.PwError):
            m.dosya_secici(GecKurulanSayfa(10**9), lambda: self.fail("yakalama yokken tıklandı"))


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


class IsKuraliReddi(unittest.TestCase):
    """Diyalog, 23 Aralık 2026 gecesi: 1000 sanal kullanıcı açık oturum sınırını doldurdu; sunucu ajanın oturum isteğine
    doğru olarak 503 ve Türkçe ileti döndü. Ajan bunu tanımadığı için adım "tamamlanamadı" sayıldı, kapsam %75'e düştü
    ve orta bulgu çıktı. Yük katmanının ret_alani kuralı ajana --ret ile verilir. Bu testler eski ajan.py'de kırmızı."""

    def kur(self, ret="/api/oturum>@503"):
        d = Path(tempfile.mkdtemp())
        (d / "senaryo.py").write_text("ROLLER = {}\n", encoding="utf-8")
        self.m = ajan_modulu()
        return self.m.Ajan(argparse.Namespace(adres="http://127.0.0.1:1/", senaryo=str(d / "senaryo.py"), cikti=str(d / "cikti"),
                                              anahtar="", etiket="", sure=600, bekle=0, personalar="gezgin", ret=ret))

    class Sayfa:
        def __init__(self, metin="Şu an çok fazla açık oturum var. Birkaç dakika sonra tekrar dene."):
            self._ajan = {"konsol": [], "hata": [], "5xx": [], "ret": [], "4xx": []}
            self.metin = metin

        def reload(self):
            pass

        def screenshot(self, path):
            pass

        def locator(self, _):
            return types.SimpleNamespace(inner_text=lambda timeout=0: self.metin)

    class Yanit:
        def __init__(self, durum, yol="/api/oturum"):
            self.status, self.url = durum, "http://127.0.0.1:1" + yol
            self.request = types.SimpleNamespace(method="POST")

    def adim(self, a, sayfa, davranis):
        """davranis: her denemede ne olacağı ('ret' | 'zaman' | 'tamam')."""
        sira = list(davranis)

        def fn(s):
            ne = sira.pop(0)
            if ne == "ret":
                a.yanit_kaydet(s, self.Yanit(503))
            if ne != "tamam":
                raise self.m.PwError("Timeout 30000ms exceeded. waiting for locator(\"textarea\")")
        with mock.patch.object(self.m.time, "sleep", lambda s: None):
            return a.adim(sayfa, "tam_oturum", fn, rol="pratik")

    def test_kural_cozumu(self):
        a = self.kur("/api/oturum>@503, /v1/durus>=409, /api/uc>tamam")
        self.assertEqual(a.ret_kurallari, [("/api/oturum", 503), ("/v1/durus", 409)])
        self.assertEqual(self.kur("").ret_kurallari, [])

    def test_ret_yaniti_5xx_sayilmaz(self):
        a, s = self.kur(), self.Sayfa()
        a.yanit_kaydet(s, self.Yanit(503))
        a.yanit_kaydet(s, self.Yanit(503, "/api/rapor"))
        self.assertEqual(s._ajan["ret"], ["503 POST /api/oturum"])
        self.assertEqual(s._ajan["5xx"], ["503 POST /api/rapor"])   # kurala uymayan 503 yine sunucu hatası

    def test_retten_sonra_yeniden_dener_gecerse_kapsamda(self):
        a = self.kur()
        self.assertTrue(self.adim(a, self.Sayfa(), ["ret", "tamam"]))
        self.assertEqual((a.planlanan, a.tamamlanan, a.reddedilen), (1, 1, []))

    def test_iki_kez_ret_kapsamdan_dusulur_bulgu_olmaz(self):
        a = self.kur()
        self.assertFalse(self.adim(a, self.Sayfa(), ["ret", "ret"]))
        self.assertEqual((a.planlanan, a.tamamlanan), (0, 0))
        self.assertEqual(a.reddedilen, ["pratik/tam_oturum"])
        self.assertEqual(a.takilan, {})
        self.assertEqual(a.bulgular, [])

    def test_ret_olmayan_zaman_asimi_eskisi_gibi_sayilir(self):
        a = self.kur()
        self.assertFalse(self.adim(a, self.Sayfa(), ["zaman"]))
        self.assertEqual((a.planlanan, a.tamamlanan), (1, 0))
        self.assertIn("pratik/tam_oturum", a.takilan)

    def test_kural_verilmezse_503_ret_sayilmaz(self):
        a = self.kur("")
        self.assertFalse(self.adim(a, self.Sayfa(), ["ret"]))
        self.assertEqual((a.planlanan, a.tamamlanan), (1, 0))

    def test_retteki_ham_metin_bulgudur(self):
        a = self.kur()
        self.adim(a, self.Sayfa(metin="Internal Server Error"), ["ret", "ret"])
        self.assertTrue(any("ham teknik metin" in b["baslik"] for b in a.bulgular), a.bulgular)

    def test_gece_testi_ret_kuralini_ajana_verir(self):
        s = (BURASI / "ortak" / "calistir.sh").read_text(encoding="utf-8")
        self.assertRegex(s, r'ajan\.py".*\n.*\n\s*--ret "\$\(q .*ret_alani')


class OkumaReddi(unittest.TestCase):
    """Nabız kurum (24 Aralık 2026): oturumsuz açılış her gece 1000 kez 401 aldı, rolüne kapalı özete 403 gitti. Ajan yalnız
    5xx'e bakıyordu ve "Failed to load resource" konsol iletilerini eliyordu; 14 Aralık kaydı bunu yazmıştı ama kapanmamıştı.
    Bu testler eski ajan.py'de kırmızı."""

    def kur(self, ret=""):
        d = Path(tempfile.mkdtemp())
        (d / "senaryo.py").write_text("ROLLER = {}\n", encoding="utf-8")
        self.m = ajan_modulu()
        return self.m.Ajan(argparse.Namespace(adres="http://127.0.0.1:1/", senaryo=str(d / "senaryo.py"), cikti=str(d / "cikti"),
                                              anahtar="", etiket="", sure=600, bekle=0, personalar="gezgin", ret=ret))

    def yanit(self, durum, yol, yontem="GET", kok="http://127.0.0.1:1"):
        return types.SimpleNamespace(status=durum, url=kok + yol, request=types.SimpleNamespace(method=yontem))

    def test_ekran_okumasindaki_4xx_gezginde_bulgu(self):
        a, s = self.kur(), IsKuraliReddi.Sayfa(metin="Giriş")
        for y in (self.yanit(401, "/v1/baslangic"), self.yanit(403, "/v1/ozet?gun=7"), self.yanit(404, "/favicon.ico"),
                  self.yanit(409, "/api/teslim", "POST"), self.yanit(401, "/api/x", kok="https://baska.site")):
            a.yanit_kaydet(s, y)
        self.assertEqual(s._ajan["4xx"], ["401 GET /v1/baslangic", "403 GET /v1/ozet"], "yalnız aynı kökün uygulama uçlarındaki GET'leri")
        a.ekran_denetle("gezgin", s, "giris", dort_yuz=True)
        self.assertEqual([b["seviye"] for b in a.bulgular], ["orta"])
        self.assertIn("401 GET /v1/baslangic", a.bulgular[0]["baslik"])
        self.assertEqual(s._ajan["4xx"], [], "denetimden sonra liste boşalır")

    def test_oteki_personalar_4xx_bulgusu_yazmaz(self):
        a, s = self.kur(), IsKuraliReddi.Sayfa(metin="Form")
        a.yanit_kaydet(s, self.yanit(422, "/api/kayit"))
        a.ekran_denetle("form", s, "uc-deger")
        self.assertEqual(a.bulgular, [])

    def test_is_kurali_reddi_4xx_sayilmaz(self):
        a, s = self.kur("/api/durum>=409"), IsKuraliReddi.Sayfa(metin="Liste")
        a.yanit_kaydet(s, self.yanit(409, "/api/durum"))
        self.assertEqual((s._ajan["4xx"], s._ajan["ret"]), ([], ["409 GET /api/durum"]))


if __name__ == "__main__":
    unittest.main()
