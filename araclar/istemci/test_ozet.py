"""ozet.py ve ayrinti.py: tahmini LCP sınıra yaklaşınca kararı gerçek kısıtlamalı ölçüm verir.

Neden (30 Aralık 2026): İvme'nin tahmini LCP'si aynı yayınla 1,9–3,9 sn arasında oynadı; ekran her seferinde aynı anda geliyordu.
Çalıştırma: python3 -m unittest araclar/istemci/test_ozet.py
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

KLASOR = pathlib.Path(__file__).parent
AYAR = {"butce": {"ms": {"lcp": 4000, "tbt": 600}, "kb": 2500, "puan": 70, "cls": 0.25},
        "siteler": [["a", "https://a.example/", "statik"], ["a-iki", "https://b.example/", "statik"]]}


def lh(lcp, puan=0.9):
    say = lambda v: {"numericValue": v}  # noqa: E731
    return {"categories": {"performance": {"score": puan}},
            "audits": {"largest-contentful-paint": say(lcp), "first-contentful-paint": say(1100), "total-blocking-time": say(10),
                       "cumulative-layout-shift": say(0), "total-byte-weight": say(400 * 1024)}}


class Ozet(unittest.TestCase):
    def kos(self, tahmin, gercek=(), puan=0.9, puan_gercek=0.9, onceki=None, borc=()):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            (t / "s/gercek").mkdir(parents=True)
            (t / "ayar.json").write_text(json.dumps(AYAR))
            (t / "durum.json").write_text(json.dumps(onceki or {"a": {"iz": "eski"}}))
            (t / "s/izler.json").write_text('{"a": "yeni"}')
            (t / "s/secilen.txt").write_text("a https://a.example/\n")
            for i, v in enumerate(tahmin, 1):
                (t / f"s/a-{i}.json").write_text(json.dumps(lh(v, puan)))
            for i, v in enumerate(gercek, 1):
                (t / f"s/gercek/a-{i}.json").write_text(json.dumps(lh(v, puan_gercek)))
            (t / "s/a-iki-1.json").write_text(json.dumps(lh(9999, 0.1)))  # adı "a-" ile başlayan öteki site karışmasın
            (t / "borc.json").write_text(json.dumps({"borclar": list(borc)}))
            subprocess.run([sys.executable, KLASOR / "ozet.py", t / "ayar.json", t / "s", t / "durum.json"], check=True, capture_output=True,
                           env={**os.environ, "TABAN_BORCU": str(t / "borc.json"), "TABAN_BUGUN": "2027-01-05"})
            yakin = subprocess.run([sys.executable, KLASOR / "ayrinti.py", t / "ayar.json", t / "s", "--yakin", "a"]).returncode == 0
            return json.loads((t / "s/ozet.json").read_text())[0], (t / "s/ozet.md").read_text(), yakin

    def test_tahmin_asar_gercek_asmazsa_bulgu_degil(self):
        k, md, yakin = self.kos([4100, 4200, 4300], [1885, 1886, 1888], puan=0.6)
        self.assertTrue(yakin)
        self.assertFalse(k["bulgu"])
        self.assertEqual(k["asim"], [])
        self.assertIn("gerçek kısıtlamada LCP 1886 ms", md)
        self.assertNotIn("sınıra yakın", md)

    def test_kaldirilan_alan_sifir_diye_yazilmaz(self):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            (t / "ayar.json").write_text(json.dumps(AYAR))
            (t / "a-1.json").write_text(json.dumps(lh(1000)))  # server-response-time alanı yok
            cikti = subprocess.run([sys.executable, KLASOR / "ayrinti.py", t / "ayar.json", t, "--hepsi"], check=True, capture_output=True, text=True).stdout
        self.assertIn("yanıt ? ms", cikti)

    def test_gercek_de_asarsa_bulgu(self):
        k, _, _ = self.kos([4100, 4200, 4300], [4500, 4600, 4700])
        self.assertTrue(k["bulgu"])

    def test_tahmin_sinirda_gercek_asarsa_bulgu(self):
        k, _, _ = self.kos([3700, 3700, 3700], [4500, 4600, 4700])
        self.assertTrue(k["bulgu"])

    def test_gercek_olcum_yoksa_tahmin_karar_verir(self):
        for gercek in ([], [1886]):
            k, _, _ = self.kos([4100, 4200, 4300], gercek)
            self.assertTrue(k["bulgu"], gercek)

    def test_hizli_site_ikinci_kez_olculmez(self):
        k, md, yakin = self.kos([1900, 2000, 2100])
        self.assertFalse(yakin)
        self.assertEqual(k["olcum"], 3)
        self.assertNotIn("gerçek kısıtlamada LCP", md)


class Borc(unittest.TestCase):
    """Sahibi ve son tarihi belli aşım bulgu sayılmaz; süresi dolunca ya da yeni ölçü de aşınca yine bulgudur."""
    def kos(self, lcp, puan=0.9, **alan):
        b = {"proje": "a", "isaret": "istemci", "desen": "^LCP$", "kural": "k", "bulgu": "b", "tarih": "2027-01-01",
             "son_tarih": "2027-01-08", "sahip": "ysfdurak/a#1", **alan}
        return Ozet().kos([lcp, lcp], puan=puan, borc=[b])[:2]

    def test_gecerli_borc_bulgu_degil(self):
        k, md = self.kos(5100)
        self.assertFalse(k["bulgu"])
        self.assertTrue(k["borc"])
        self.assertIn("BORÇ (bilinen) aşım: LCP (sahip ysfdurak/a#1, son tarih 2027-01-08)", md)
        self.assertNotIn("BULGU", md)

    def test_suresi_dolan_yeni_olcu_ya_da_baska_site_bulgu(self):
        k, md = self.kos(5100, son_tarih="2027-01-04")
        self.assertTrue(k["bulgu"])
        self.assertIn("BORÇ SÜRESİ DOLDU", md)
        self.assertTrue(self.kos(5100, puan=0.5)[0]["bulgu"])
        self.assertTrue(self.kos(5100, proje="b")[0]["bulgu"])
        self.assertTrue(self.kos(5100, isaret="yuk")[0]["bulgu"])


class Ucuncu(unittest.TestCase):
    """Gece ölçümü (1 Ocak 2027): gerçek kısıtlamayla 2 ölçüm; LCP'ler %10'dan fazla ayrışırsa ya da biri düştüyse 3. ölçüm."""
    def gerekli(self, lcpler, bozuk=0):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            (t / "ayar.json").write_text(json.dumps(AYAR))
            for i, v in enumerate(lcpler, 1):
                (t / f"a-{i}.json").write_text(json.dumps(lh(v)))
            for i in range(bozuk):
                (t / f"a-{len(lcpler) + i + 1}.json").write_text("{yarım")
            (t / "a-iki-1.json").write_text(json.dumps(lh(9999)))  # adı "a-" ile başlayan öteki site karışmasın
            return subprocess.run([sys.executable, KLASOR / "ayrinti.py", t / "ayar.json", t, "--ucuncu", "a"]).returncode == 0

    def test_kararli_iki_olcum_yeter(self):
        self.assertFalse(self.gerekli([5102, 5120]))
        self.assertFalse(self.gerekli([2000, 2200]))

    def test_ayrisan_ya_da_eksik_olcumde_ucuncu(self):
        self.assertTrue(self.gerekli([2000, 2300]))
        self.assertTrue(self.gerekli([2000]))
        self.assertTrue(self.gerekli([2000], bozuk=1))
        self.assertTrue(self.gerekli([]))

    def test_iki_olcumde_ortanca_puani_yuksek_olan(self):
        k, md, _ = Ozet().kos([5102, 5120])
        self.assertEqual(k["olcum"], 2)
        self.assertIn("gerçek kısıtlama", md)


class Olculdu(unittest.TestCase):
    """Lighthouse kurulamayınca iş hiçbir şey ölçmeden yeşil bitiyordu (1 Ocak 2027)."""
    def kod(self, dosyalar, *adlar):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            (t / "ayar.json").write_text(json.dumps(AYAR))
            for ad, icerik in dosyalar.items():
                (t / ad).write_text(icerik)
            return subprocess.run([sys.executable, KLASOR / "ayrinti.py", t / "ayar.json", t, "--olculdu", *adlar]).returncode

    def test_bos_ya_da_yarim_olcum_kirmizi(self):
        self.assertEqual(self.kod({}, "a"), 1)
        self.assertEqual(self.kod({"a-1.json": "{yarım"}, "a"), 1)
        self.assertEqual(self.kod({"a-iki-1.json": json.dumps(lh(1900))}, "a"), 1)  # başka sitenin ölçümü sayılmaz

    def test_bir_site_acilmazsa_is_surer(self):
        self.assertEqual(self.kod({"a-iki-1.json": json.dumps(lh(1900))}, "a", "a-iki"), 0)

    def test_surum_kilitli(self):
        is_akisi = (KLASOR.parents[1] / ".github/workflows/istemci-performans.yml").read_text(encoding="utf-8")
        self.assertNotIn("npx -y", is_akisi.replace("`npx", ""))
        self.assertEqual(json.loads((KLASOR / "package-lock.json").read_text())["packages"]["node_modules/lighthouse"]["version"],
                         json.loads((KLASOR / "package.json").read_text())["dependencies"]["lighthouse"])


if __name__ == "__main__":
    unittest.main()
