"""taban.py testi: kural sıkılaşınca taban taraması (kapı + borç). Ağ gerekmez.

24 Aralık 2026 gecesi iki kural PR'ı (#666, #672) eski sorunları bir gecede kırmızıya çevirdi. Bu testler kapının hangi
dosyada taban koşusu istediğini, borcun yalnız bilinen bulguyu sustup yeniyi ve süresi dolanı kırmızı bıraktığını denetler.
"""
import datetime
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import taban  # noqa: E402

GUN = datetime.date(2026, 12, 25)


def kayit(**k):
    b = {"proje": "emanet-kurum", "kip": "komsu", "isaret": "yuk", "desen": r"^p95 \d+ ms$", "kural": "p95 eşiği",
         "bulgu": "komşu yavaşlık", "tarih": "2026-12-25", "son_tarih": "2027-01-01", "sahip": "ysfdurak/emanet#102"}
    b.update(k)
    return b


class Kapi(unittest.TestCase):
    def adlar(self, *dosyalar):
        return [k["is_akisi"] for k in taban.gereken(dosyalar)]

    def test_yuk_kurali_dosyalari(self):
        for f in ("sablonlar/kurum-paketi/yuk/ortak/ozet.py", "sablonlar/kurum-paketi/yuk/senaryo_duman.py",
                  "sablonlar/kurum-paketi/yuk/ortak/ayar_kontrol.py", ".github/workflows/ortak-yuk-testi.yml", "araclar/portfoy/taban.py"):
            self.assertIn("ortak-yuk-testi.yml", self.adlar(f), f)

    def test_ajan_iki_is_akisini_ister(self):
        self.assertEqual(self.adlar("sablonlar/kurum-paketi/yuk/ajan.py"), ["ortak-yuk-testi.yml", "statik-ajan.yml"])

    def test_gorsel_ve_istemci(self):
        self.assertEqual(self.adlar("araclar/gorsel/gorsel.py", "araclar/istemci/ozet.py"), ["gorsel-fark.yml", "istemci-performans.yml"])

    def test_belge_test_ve_borc_dosyasi_kapi_istemez(self):
        self.assertEqual(self.adlar("sablonlar/kurum-paketi/yuk/ortak/test_ayar_kontrol.py", "sablonlar/kurum-paketi/yuk/README.md",
                                    "araclar/gorsel/test_gorsel.py", "araclar/portfoy/taban-borcu.json", "src/pages/index.astro"), [])

    def test_ekran_testleri_projelere_kopyalanir_kapi_yok(self):
        self.assertEqual(self.adlar("sablonlar/ekran-testleri/ekran_testleri.py"), [])

    def test_varsayilan_hedefler_is_akisindan(self):
        h = taban.varsayilan_hedefler()
        self.assertIn("emanet-kurum", h)
        self.assertGreater(len(h), 10)


class Karar(unittest.TestCase):
    H = {"a", "b"}

    def kosu(self, baslik, sonuc="success", dal="koruma/x", zaman="2026-12-25T11:00:00Z", durum="completed"):
        return {"display_title": baslik, "conclusion": sonuc, "status": durum, "head_branch": dal, "created_at": zaman, "html_url": "u"}

    def karar(self, *kosular, is_akisi="ortak-yuk-testi.yml"):
        return taban.karar(is_akisi, "koruma/x", "2026-12-25T10:00:00Z", list(kosular), self.H).split(" ")[0]

    def test_butun_hedefler_ana_dallarla_yesil(self):
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi ·  · a,b · koruma/x")), "yesil")

    def test_dalsiz_ad_varsayilan_hedeflerdir(self):
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi")), "yesil")

    def test_eksik_hedef_sayilmaz(self):
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi ·  · a · koruma/x")), "")

    def test_proje_dali_denenen_kosu_taban_degil(self):
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi · emanet=duzeltme · a,b · koruma/x")), "")

    def test_baska_dal_ve_eski_kosu_sayilmaz(self):
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi", dal="main")), "")
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi", zaman="2026-12-25T09:00:00Z")), "")

    def test_en_son_kosu_belirler(self):
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi", zaman="2026-12-25T11:00:00Z"),
                                    self.kosu("ortak-yuk-testi", "failure", zaman="2026-12-25T12:00:00Z")), "kirmizi")
        self.assertEqual(self.karar(self.kosu("ortak-yuk-testi", None, durum="in_progress")), "suruyor")

    def test_oteki_is_akislari_yalniz_dal_ve_zamana_bakar(self):
        self.assertEqual(self.karar(self.kosu("gorsel-fark"), is_akisi="gorsel-fark.yml"), "yesil")


class Borc(unittest.TestCase):
    def test_gercek_borc_dosyasinin_bicimi(self):
        self.assertEqual(taban.denetle(taban.borc_oku(taban.BORC_DOSYASI)), [])

    def test_bicim_hatalari(self):
        h = taban.denetle([kayit(son_tarih="2027-01-10"), kayit(sahip="Yusuf"), kayit(desen="("), kayit(isaret="ekran"), {"proje": "x"}])
        self.assertEqual(len(h), 5, h)
        self.assertIn("en çok 7 gün", h[0])

    def test_ayir_borc_dolan_yeni(self):
        borc, dolan, yeni = taban.ayir("emanet-kurum", "yuk", "komsu", ["p95 3869 ms", "GET /x tekrarlı 300 hata"], [kayit()], GUN)
        self.assertEqual([p for p, _ in borc], ["p95 3869 ms"])
        self.assertEqual(yeni, ["GET /x tekrarlı 300 hata"])
        _, dolan, _ = taban.ayir("emanet-kurum", "yuk", "komsu", ["p95 3869 ms"], [kayit()], datetime.date(2027, 1, 2))
        self.assertEqual(len(dolan), 1)

    def test_kip_ve_proje_ayri(self):
        self.assertEqual(taban.ayir("emanet-kurum", "yuk", "tek", ["p95 900 ms"], [kayit()], GUN)[2], ["p95 900 ms"])
        self.assertEqual(taban.ayir("emanet", "yuk", "komsu", ["p95 900 ms"], [kayit()], GUN)[2], ["p95 900 ms"])


class YukIsaretleri(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.S = Path(self.t.name)
        (self.S / "ozet.md").write_text("**YÜKTE YAVAŞLIK · emanet-kurum:** p95 3869 ms (sınır 800 ms).\n")

    def tearDown(self):
        self.t.cleanup()

    def test_bilinen_borc_kirmiziyi_kaldirir_satirlar_yerinde(self):
        (self.S / "hatali-emanet-kurum.txt").write_text("p95 3869 ms\n")
        taban.yuk(self.S, "komsu", "emanet-kurum", [kayit()], GUN)
        self.assertFalse((self.S / "hatali-emanet-kurum.txt").exists())
        self.assertTrue((self.S / "borc-emanet-kurum.txt").exists())
        md = (self.S / "ozet.md").read_text()
        self.assertTrue(md.startswith("**YÜKTE YAVAŞLIK · emanet-kurum:**"))   # sabah raporunun okuduğu satır bozulmaz
        self.assertIn("**BORÇ (bilinen) · emanet-kurum:** p95 3869 ms", md)

    def test_yeni_parca_varsa_kirmizi_kalir(self):
        (self.S / "hatali-emanet-kurum.txt").write_text("p95 3869 ms, GET /api/x tekrarlı 120 hata\n")
        taban.yuk(self.S, "komsu", "emanet-kurum", [kayit()], GUN)
        self.assertTrue((self.S / "hatali-emanet-kurum.txt").exists())
        self.assertIn("yeni bulgu da var", (self.S / "ozet.md").read_text())

    def test_suresi_dolan_borc_kirmizi(self):
        (self.S / "hatali-emanet-kurum.txt").write_text("p95 3869 ms\n")
        taban.yuk(self.S, "komsu", "emanet-kurum", [kayit()], datetime.date(2027, 1, 2))
        self.assertTrue((self.S / "hatali-emanet-kurum.txt").exists())
        self.assertIn("BORÇ SÜRESİ DOLDU · emanet-kurum", (self.S / "ozet.md").read_text())

    def test_gecersiz_mcp_ve_ajan_isaretleri(self):
        (self.S / "gecersiz-nabiz.txt").write_text("0 adım: senaryo girişte takıldı\n")
        (self.S / "gecersiz-termin-mcp.txt").write_text("MCP hata oranı 0.4\n")
        (self.S / "hatali-nabiz-kurum-ajan.txt").write_text("1 kritik/yüksek bulgu\n")
        (self.S / "ajan").mkdir()
        (self.S / "ajan" / "rapor.json").write_text(json.dumps({"bulgular": [
            {"seviye": "yüksek", "persona": "okuyucu", "baslik": "Özet 403", "ekran": "ozet"},
            {"seviye": "orta", "persona": "telefon", "baslik": "küçük"}]}))
        borclar = [kayit(proje="nabiz", kip="hepsi", isaret="gecersiz", desen="0 adım"),
                   kayit(proje="nabiz-kurum", kip="hepsi", isaret="ajan", desen="Özet 403")]
        taban.yuk(self.S, "komsu", "nabiz-kurum", borclar, GUN)
        self.assertTrue((self.S / "borc-nabiz.txt").exists())
        self.assertTrue((self.S / "borc-nabiz-kurum-ajan.txt").exists())
        self.assertTrue((self.S / "gecersiz-termin-mcp.txt").exists())   # borçsuz: kırmızı kalır

    def test_borc_yoksa_ozet_degismez(self):
        (self.S / "hatali-zimmet.txt").write_text("%2.0 hata\n")
        once = (self.S / "ozet.md").read_text()
        self.assertEqual(taban.yuk(self.S, "tek", "zimmet", [kayit()], GUN), [])
        self.assertEqual((self.S / "ozet.md").read_text(), once)


class Gorsel(unittest.TestCase):
    def test_gorsel_borcu(self):
        b = [kayit(proje="Kıyas", kip="hepsi", isaret="gorsel", desen="konsol hatası: .*favicon")]
        yeni, borc = taban.gorsel_ayir(["Kıyas (telefon): konsol hatası: favicon 404", "Kıyas (telefon): yatay taşma 420 px > 390 px"], b, GUN)
        self.assertEqual(yeni, ["Kıyas (telefon): yatay taşma 420 px > 390 px"])
        self.assertEqual(len(borc), 1)
        yeni, _ = taban.gorsel_ayir(["Kıyas (telefon): konsol hatası: favicon 404"], b, datetime.date(2027, 1, 5))
        self.assertIn("BORÇ SÜRESİ DOLDU", yeni[0])


if __name__ == "__main__":
    unittest.main()
