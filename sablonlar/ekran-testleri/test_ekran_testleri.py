"""ekran_testleri.py sayı okuma testleri (iki dilin aynı sayısı eşit, farklı sayısı farklı okunmalı) ve kayma bölümü
(geç dolan alanı ve geç büyük içeriği olan sayfada kırmızı, yer ayrılmış sayfada yeşil; kayma sınavı Playwright Chromium
ister, yoksa atlanır).

Çalıştırma: python3 -m unittest sablonlar/ekran-testleri/test_ekran_testleri.py
"""
import functools
import http.server
import os
import sys
import tempfile
import threading
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ekran_testleri import Kosu, dosya_secici, dosya_sorunlari, kayma_ayari, sayilar, sync_playwright  # noqa: E402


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
        for kurulus in (1, 5, 40):
            s = GecKurulanSayfa(kurulus)
            self.assertEqual(dosya_secici(s, lambda: s.ac("kullanıcının")), "kullanıcının")
            self.assertEqual(s.dinleyen, [], "dinleyici kalırsa sonraki seçiciyi de yakalar")
        self.assertIsNone(dosya_secici(GecKurulanSayfa(1), lambda: None, 40), "seçici açmayan düğme")
        with self.assertRaises(Exception):
            dosya_secici(GecKurulanSayfa(10**9), lambda: self.fail("yakalama yokken tıklandı"))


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

    def test_excelde_metin_sayi_ve_sizinti(self):
        def sorun(hucreler, **k):
            with tempfile.TemporaryDirectory() as d:
                yol = os.path.join(d, "a.xlsx")
                with zipfile.ZipFile(yol, "w") as z:
                    z.writestr("xl/worksheets/sheet1.xml", "<sheetData>" + "".join(
                        f'<c r="A{i}" t="inlineStr"><is><t>{h}</t></is></c>' if isinstance(h, str) else f'<c r="A{i}"><v>{h}</v></c>'
                        for i, h in enumerate(hucreler, 1)) + "</sheetData>")
                return dosya_sorunlari(yol, "a.xlsx", **k)
        self.assertIn("A2=0,78", sorun([12, "0,78", "Rampa"])[0])
        self.assertIn("undefined", sorun(["undefined"])[0])
        self.assertEqual(sorun([12, 0.78, "0012", "1234567890123", "3 adet"]), [], "kod ve birimli metin sayı değildir")
        self.assertEqual(sorun(["4711"], metin_kalsin=["^4711$"]), [])


# Teşvik ve İvme'deki hatanın küçük hâli: sonuç betikle 3 sn sonra gelir, yeri ayrılmadığı için alt bilgiyi iter ve
# sayfanın en büyük yazısı olduğu için LCP de o ana kayar.
KAYAN = """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Kayan</title>
<style>body{margin:0;font:16px sans-serif} #sonuc{font-size:28px;line-height:1.3}</style>
<header><h1 style="font-size:18px;margin:8px">Teşvik</h1></header><main><p>Hesaplanıyor…</p><div id=sonuc></div>
<ul>""" + "<li>Kural: SGK prim desteği, bölge ve kadın istihdamı</li>" * 12 + """</ul></main>
<footer id=alt style="padding:16px">Alt bilgi · iletişim · gizlilik</footer>
<script>setTimeout(() => { document.querySelector('#sonuc').innerHTML = '<div id=kpi>' + 'Kişi başı prim 12.400 TL, toplam teşvik 1,2 milyon TL. '.repeat(20) + '</div>' }, 3000)</script>"""
# Düzgün sayfa: ilk ekranın büyük yazısı HTML'de hazır; geç dolan kutunun yeri ayrılmış (min-height), içi küçük yazı.
DUZGUN = """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Düzgün</title>
<style>body{margin:0;font:16px sans-serif} #ozet{font-size:28px;line-height:1.3} #sonuc{min-height:120px;font-size:13px}</style>
<header><h1 style="font-size:18px;margin:8px">Teşvik</h1></header><main><div id=ozet>""" + "Kişi başı prim 12.400 TL, toplam teşvik 1,2 milyon TL. " * 8 + """</div>
<div id=sonuc></div>
<ul>""" + "<li>Kural: SGK prim desteği, bölge ve kadın istihdamı</li>" * 12 + """</ul></main><footer id=alt style="padding:16px">Alt bilgi · iletişim · gizlilik</footer>
<script>setTimeout(() => { document.querySelector('#sonuc').textContent = 'Ayrıntı: 14 kişi, 3 kural.' }, 3000)</script>"""


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class KaymaAyari(unittest.TestCase):
    def test_gevsek_sinir_gerekce_ister(self):
        self.assertIsNone(kayma_ayari({}))
        self.assertIsNone(kayma_ayari({"cls": 0.05, "lcp": 2000, "bekle": "#x"}), "sıkı sınır gerekçe istemez")
        self.assertIn("cls 0.15 > 0.1", kayma_ayari({"cls": 0.15}))
        self.assertIn("lcp 3000 > 2500", kayma_ayari({"lcp": 3000, "gerekce": " "}))
        self.assertIsNone(kayma_ayari({"cls": 0.15, "lcp": 3000, "gerekce": "harita kutusu yerini kendisi ayarlıyor"}))


@unittest.skipIf(sync_playwright is None, "Playwright yok")
class Kayma(unittest.TestCase):
    def kos(self, icerik, ayar, ekler=None):
        with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(icerik)
            for ad, metin in (ekler or {}).items():
                with open(os.path.join(d, ad), "w", encoding="utf-8") as f:
                    f.write(metin)
            s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=d))
            threading.Thread(target=s.serve_forever, daemon=True).start()
            t = p.chromium.launch()
            k = Kosu(t, f"http://127.0.0.1:{s.server_port}/", ayar)
            k.kos("kayma")
            t.close()
            s.shutdown()
            s.server_close()
            return k

    def test_gec_dolan_alan_ve_gec_lcp_kirmizi(self):
        k = self.kos(KAYAN, {"diller": {"tr": ""}, "kayma": {"bekle": "#kpi"}})
        b = "\n".join(k.bulgu)
        self.assertIn("[kayma] açılış (tr, 412 px): CLS", b)
        self.assertRegex(b, r"en büyük kayma [\d.]+: (ul|li|footer#alt) y \d+→\d+", "kayan öğe ve önce→sonra konumu yazılmalı")
        self.assertRegex(b, r"açılış \(tr, 412 px\): LCP \d+ ms > 2500 ms; LCP öğesi div#kpi \"Kişi başı prim")
        self.assertIn("(tr, 1280 px): CLS", b, "masaüstünde de kayma ölçülür")
        self.assertEqual(len(k.olcum), 2)

    def test_ayar_yoksa_varsayilan_sinirla_olcer_yer_ayrilmissa_yesil(self):
        k = self.kos(DUZGUN, {"diller": {"tr": "", "en": ""}})   # geçiş kuralı: "kayma" ayarı yok, yine de ölçülür
        self.assertEqual(k.bulgu, [])
        self.assertEqual([o.split(":")[0] for o in k.olcum], ["açılış (tr, 412 px)", "açılış (en, 412 px)", "açılış (tr, 1280 px)"])

    def test_yok_ile_kapatilir_gerekcesiz_gevsek_sinir_kirmizi(self):
        self.assertEqual(self.kos(KAYAN, {"yok": {"kayma": "harita uygulaması, açılış ölçümü kendi testinde"}}).olcum, [])
        k = self.kos(DUZGUN, {"kayma": {"cls": 0.3}})
        self.assertEqual(k.olcum, [])
        self.assertIn("[kayma] ayar: varsayılandan gevşek sınır gerekçesiz", k.bulgu[0])

    def test_geri_bildirim_dugmesi_yer_tutucusuz_cubuga_girerse_kirmizi(self):
        gb = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "geri-bildirim", "geri-bildirim.js")
        if not os.path.isfile(gb):
            self.skipTest("şablon kopyası: geri-bildirim.js yalnız ysfdurak.com'da")
        with open(gb, encoding="utf-8") as f:
            ekler = {"geri-bildirim.js": f.read()}
        sayfa = CUBUKLU.replace("{yuva}", "")
        b = "\n".join(self.kos(sayfa, {"diller": {"tr": ""}}, ekler).bulgu)
        self.assertIn("geri bildirim düğmesi açılıştan sonra üst çubuğa giriyor", b)
        self.assertIn("(tr, 1280 px)", b)
        k = self.kos(CUBUKLU.replace("{yuva}", "<span data-geri-bildirim-yer></span>"), {"diller": {"tr": ""}}, ekler)
        self.assertEqual(k.bulgu, [], "yer tutucu varken bulgu çıkmamalı")


@unittest.skipIf(sync_playwright is None, "Playwright yok")
class SayfaHatasi(unittest.TestCase):
    """Açılışta JS hatası veren sayfa: her bölümün açtığı sayfada "[sayfa-hatasi]" bulgusu (Kıvılcım, 25 Aralık 2026)."""
    def kos(self, icerik, ayar):
        with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(icerik)
            s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=d))
            threading.Thread(target=s.serve_forever, daemon=True).start()
            t = p.chromium.launch()
            k = Kosu(t, f"http://127.0.0.1:{s.server_port}/", {"diller": {"tr": ""}, "yok": {"kayma": "deneme"}, "bekle_ms": 200, **ayar})
            k.ac()
            k.kos("kayma")
            t.close()
            s.shutdown()
            s.server_close()
            return k

    def test_acilista_hata_bulgu_yoksay_ile_gecilir(self):
        hatali = "<!doctype html><title>Hata</title><h1>Bugün</h1><script>const havuz = []; havuz[3].id</script>"
        b = "\n".join(self.kos(hatali, {}).bulgu)
        self.assertIn("[sayfa-hatasi] /", b)
        self.assertIn("reading 'id'", b)
        self.assertEqual(self.kos(hatali, {"sayfa_hatasi_yoksay": ["reading 'id'"]}).bulgu, [])
        self.assertEqual(self.kos("<!doctype html><title>Temiz</title><h1>Bugün</h1>", {}).bulgu, [])


# Sağa yaslı üst çubuk: düğme sonradan girerse soldaki dil düğmesi kayar.
CUBUKLU = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Çubuk</title><style>body{margin:0;font:16px sans-serif}header{display:flex;justify-content:space-between;align-items:center;height:56px;padding:0 12px}
nav{display:flex;align-items:center;gap:8px}[data-geri-bildirim-yer]{display:inline-flex;width:40px;height:40px;flex:none}</style></head>
<body><header><b>Uygulama</b><nav><button>English</button>{yuva}</nav></header><main><h1>Başlık</h1><p>İçerik</p></main>
<script src="geri-bildirim.js" defer data-proje="Deneme"></script></body></html>"""


if __name__ == "__main__":
    unittest.main()
