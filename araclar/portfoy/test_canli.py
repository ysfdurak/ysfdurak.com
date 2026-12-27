"""canli.py ve kit_geride.fark_satirlari: sahte GitHub ve yerel sahte site; canlı siteye istek atılmaz."""
import datetime
import http.server
import io
import json
import os
import sys
import tarfile
import threading
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import canli  # noqa: E402
import kit_geride  # noqa: E402

SIMDI = datetime.datetime(2026, 12, 28, 6, 0, tzinfo=datetime.timezone.utc)
SINIR = {"statik": 60, "vps": 120, "kaynak": 1440}
P = {"adres": "https://x.ornek/", "klasor": "web/", "dosyalar": ["app.js"]}
YENI, ESKI = b"const surum = 2;\n", b"const surum = 1;\n"


def commit(sha, dk_once, baslik="Düzeltme (#2)"):
    t = SIMDI - datetime.timedelta(minutes=dk_once)
    return {"sha": sha, "commit": {"message": baslik, "committer": {"date": t.strftime("%Y-%m-%dT%H:%M:%SZ")}}}


def github(yeni_dk=600, testler=("success",), derleme="success", degisen=("web/app.js",), kurallar=None):
    """Ana dal: b (yeni) ve a (eski). Dosya b'de YENI, a'da ESKI."""
    c, icerik = [commit("b", yeni_dk), commit("a", 9000, "İlk (#1)")], {"a": ESKI, "b": YENI}

    def oku(yol):
        for parca, yanit in (kurallar or {}).items():
            if parca in yol:
                return yanit
        if "/check-runs" in yol:
            b = "/b/" in yol
            isler = [("test", x) for x in (testler if b else ("success",))] + ([("Workers Builds: x", derleme if b else "success")] if derleme else [])
            return {"check_runs": [{"name": f"{ad}{i}", "conclusion": None if s == "sürüyor" else s} for i, (ad, s) in enumerate(isler)]}
        if "/git/trees/" in yol:
            v = icerik["b" if "/b?" in yol else "a"]
            return {"tree": [{"type": "blob", "path": p, "sha": canli.git_ozeti(v)} for p in {"web/app.js", *degisen}]}
        if "/contents/" in yol:
            return {"sha": canli.git_ozeti(icerik[yol[-1]])}
        if "/commits?" in yol:
            return c
        return {"files": [{"filename": f, "status": "modified"} for f in degisen]}
    return oku


class Surum(unittest.TestCase):
    def bak(self, veri, p=P, **k):
        self.istekler = []

        def al(adres):
            self.istekler.append(adres)
            return veri if isinstance(veri, tuple) else (200, veri)
        return canli.surum("x", p, SINIR, github(**k), al, SIMDI)

    def test_git_ozeti_git_ile_ayni(self):
        self.assertEqual(canli.git_ozeti(b"hello\n"), "ce013625030ba8dba906f756967f9e9ca394464a")   # git hash-object

    def test_guncel_canli_susar(self):
        self.assertEqual(self.bak(YENI), [])
        self.assertEqual(self.istekler, ["https://x.ornek/app.js"])

    def test_geride_ve_sinir_asildi_kirmizi(self):
        (tur, ileti), = self.bak(ESKI)
        self.assertEqual(tur, "kirmizi")
        self.assertIn("canlı geride", ileti)

    def test_yeni_birlesen_kirmizi_degil(self):
        self.assertEqual(self.bak(ESKI, yeni_dk=30), [("bekliyor", "yayın sürüyor")])
        self.assertEqual(self.bak(ESKI, yeni_dk=90, p={**P, "tur": "vps"})[0][0], "bekliyor")
        self.assertEqual(self.bak(ESKI, yeni_dk=150, p={**P, "tur": "vps"})[0][0], "kirmizi")

    def test_testi_kirmizi_commit_beklenmez(self):
        for sonuc in ("failure", "sürüyor"):   # son yeşil commit eskisi: eski sürüm de yeni sürüm de kabul
            self.assertEqual(self.bak(ESKI, testler=(sonuc,)), [])
            self.assertEqual(self.bak(YENI, testler=(sonuc,)), [])

    def test_basarisiz_derleme_kirmizi(self):
        for p in (P, {"kanit": "derleme"}):
            self.assertEqual(self.bak(YENI, p=p, derleme="failure")[0][0], "kirmizi")
        self.assertEqual(self.bak(YENI, p={"kanit": "derleme"}), [])
        self.assertEqual(self.bak(YENI, p={"kanit": "derleme"}, derleme=None)[0][0], "bulgu")

    def test_taninmayan_dosya_ve_ulasilamayan_site_kirmizi_degil(self):
        self.assertEqual(self.bak(b"baska")[0][0], "bulgu")
        self.assertEqual(self.bak((None, "HTTP 403")), [("bakilamadi", "HTTP 403")])
        self.assertEqual(self.bak((404, b""))[0][0], "bulgu")

    def test_listede_olmayan_degisen_betige_de_bakilir(self):
        self.bak(YENI, degisen=("web/js/yeni.js", "web/index.html", "tests/a.js"))
        self.assertEqual(self.istekler, ["https://x.ornek/app.js", "https://x.ornek/js/yeni.js"])

    def test_hic_html_istenmez(self):
        with open(os.path.join(canli.KOK, "araclar/portfoy/canli.json"), encoding="utf-8") as f:
            ayar = json.load(f)
        for ad, p in ayar["projeler"].items():
            for d in p.get("dosyalar", []) + p.get("altin", {}).get("cekirdek", []):
                self.assertRegex(d, canli.BETIK, ad)

    def test_butun_projeler_listede(self):
        with open(os.path.join(canli.KOK, "araclar/portfoy/canli.json"), encoding="utf-8") as f:
            ayar = json.load(f)["projeler"]
        self.assertEqual(set(ayar), set(kit_geride.depolar()))
        for ad, p in ayar.items():
            self.assertTrue(p.get("kanit") == "derleme" or p.get("neden") or p.get("dosyalar"), ad)


class Istek(unittest.TestCase):
    def test_yerelden_canliya_gidilmez(self):
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "", "CANLI_TABAN": ""}), self.assertRaises(SystemExit):
            canli.getir("https://x.ornek/app.js")

    def test_sahte_sunucu_kimlik_ve_yalniz_get(self):
        gelen = []

        class S(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                gelen.append((self.path, self.headers["User-Agent"]))
                kod = 200 if self.path.endswith("/app.js") else 404 if "yok" in self.path else 503
                self.send_response(kod)
                self.end_headers()
                self.wfile.write(YENI if kod == 200 else b"")

            def log_message(self, *_):
                pass
        s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S)
        threading.Thread(target=s.serve_forever, daemon=True).start()
        try:
            with mock.patch.dict(os.environ, {"CANLI_TABAN": f"http://127.0.0.1:{s.server_port}"}):
                self.assertEqual(canli.getir("https://x.ornek/app.js"), (200, YENI))
                self.assertEqual(canli.getir("https://x.ornek/yok.js")[0], 404)
                self.assertEqual(canli.getir("https://x.ornek/bozuk.js", bekle=0), (None, "HTTP 503"))
        finally:
            s.shutdown()
            s.server_close()
        self.assertEqual(gelen[0][0], "/x.ornek/app.js")
        self.assertTrue(all("ysfdurak-canli-surum-denetimi" in k for _, k in gelen))


class Kaynak(unittest.TestCase):
    def bak(self, kaynak, ana, kip="derlenir", dosya="app/a.js", agac=None):
        def oku(yol):
            if "/git/trees/" in yol:
                return {"tree": [{"type": "blob", "path": p, "sha": s} for p, s in agac["kaynak" if "/kaynak?" in yol else "main"].items()]}
            if "sha=kaynak" in yol:
                return kaynak
            return ana if "sha=main" in yol else {"files": [{"filename": dosya}]}
        return canli.kaynak_farki("k", kip, 1440, oku, SIMDI)

    def test_yayimlanmamis_kaynak_bulgudur(self):
        (tur, ileti), = self.bak([commit("k", 3000, "Yeni soru (kaynak) (#12)")], [commit("m", 5000, "Eski (#9)")])
        self.assertEqual(tur, "bulgu")
        self.assertIn("#12", ileti)

    def test_yayimlanan_susar(self):
        k = [commit("k", 3000, "Yeni soru (kaynak) (#12)")]
        self.assertEqual(self.bak(k, [commit("m", 3010, "Yeni soru (yayın) (#13)")]), [])          # aynı başlık, main önce girmiş
        self.assertEqual(self.bak(k, [commit("m", 3010, "Yayın kopyası (#11, #12) (#13)")]), [])   # numarası yazılı
        self.assertEqual(self.bak(k, [commit("m", 100, "Başka iş (#20)")]), [])                    # sonraki tam kopya
        self.assertEqual(self.bak([commit("k", 60, "Yeni soru (#12)")], [commit("m", 5000)]), [])  # bir günden yeni
        self.assertEqual(self.bak(k, [commit("m", 5000)], dosya="tests/a.js"), [])                 # site değişmedi

    def test_ayni_dosyali_depoda_icerige_bakilir(self):
        k, m = [commit("k", 3000, "Lehçe (#12)")], [commit("m", 100, "Başka iş (#20)")]
        self.assertEqual(self.bak(k, m, "ayni", "a.js", {"kaynak": {"a.js": "1"}, "main": {"a.js": "1"}}), [])
        self.assertEqual(self.bak(k, m, "ayni", "a.js", {"kaynak": {"a.js": "2"}, "main": {"a.js": "1"}})[0][0], "bulgu")


class Soru(unittest.TestCase):
    ALTIN = {"klasor": "tests/altin", "cekirdek": ["core.js"]}

    def bak(self, canli_kod, altin=True):
        dosya = {"web/core.js": "export const topla = (a, b) => a + b;", "package.json": '{"type":"module"}'}
        if altin:
            dosya |= {"tests/altin/altin.json": json.dumps({"sorular": [{"id": f"g{i}", "kume": "gundelik", "girdi": [i, 2], "beklenen": {"t": i + 2}} for i in range(8)]}),
                      "tests/altin/bilinen.json": '{"acik":[{"soru":"g0"}]}',
                      "tests/altin/uyarlayici.mjs": "export const yukle = (k) => import(`file://${k}/web/core.js`);\nexport const kostur = async (s, q) => ({ gorunum: { h: { t: s.topla(...q.girdi) } } });",
                      "tests/altin/yaris.mjs": "export function denetle(b, c) { if (c.hata) return { dogru: false, yanlis: [{ alan: 'hata', beklenen: 'sonuç', gelen: c.hata }] }; "
                                               "const g = c.gorunum.h.t; return { dogru: g === b.t, yanlis: g === b.t ? [] : [{ alan: 't', beklenen: b.t, gelen: g }] }; }"}
        tampon = io.BytesIO()
        with tarfile.open(fileobj=tampon, mode="w:gz") as t:
            for ad, v in dosya.items():
                b = tarfile.TarInfo("kok/" + ad)
                b.size = len(v.encode())
                t.addfile(b, io.BytesIO(v.encode()))
        return canli.sorular("x", {**P, "altin": self.ALTIN}, lambda _: tampon.getvalue(), lambda _: (200, canli_kod.encode()), SIMDI)

    def test_dogru_canli_cekirdek(self):
        self.assertEqual(self.bak("export const topla = (a, b) => a + b;"), ([], 5))

    def test_yanlis_canli_cekirdek_kirmizi(self):
        s, n = self.bak("export const topla = (a, b) => a - b;")
        self.assertEqual((s[0][0], n), ("kirmizi", 5))
        self.assertIn("beklenen", s[0][1])

    def test_bozuk_cekirdek_kirmizi_ya_da_bulgu(self):
        self.assertEqual(self.bak("export const topla = () => { throw new Error('x'); };")[0][0][0], "kirmizi")
        self.assertEqual(self.bak("export const = ")[0][0][0], "bulgu")

    def test_altin_sorusu_olmayan_proje_susar(self):
        self.assertEqual(self.bak("", altin=False), ([], 0))


class Rapor(unittest.TestCase):
    def topla(self, n, veri, paket=()):
        ayar = {"sinir_dk": SINIR, "projeler": {**{f"p{i}": P for i in range(n)}, "z": {"kanit": "yok", "neden": "derlenir"}}}
        return canli.topla(ayar, list(paket), github(), lambda _: (200, veri), SIMDI)

    def test_sorunsuz_tek_satir(self):
        r = self.topla(3, YENI)
        self.assertEqual((r["kirmizi"], r["satirlar"]), (False, []))
        self.assertEqual(r["ozet"], "canlı: 4 projenin 3 tanesi ana dalla aynı, 1 proje karşılaştırılamıyor")

    def test_en_cok_on_satir(self):
        r = self.topla(14, ESKI, [{"depo": "paket", "not": "x"}])
        self.assertTrue(r["kirmizi"])
        self.assertEqual(len(r["satirlar"]), 10)
        self.assertIn("6 satır daha", r["satirlar"][-1]["not"])

    def test_yalniz_paket_farki_kirmizi_degil(self):
        r = self.topla(1, YENI, [{"depo": "paket", "not": "x"}])
        self.assertEqual((r["kirmizi"], len(r["satirlar"])), (False, 1))

    def test_cikis_kodu(self):
        for kirmizi, kod in ((True, 1), (False, 0)):
            sonuc = {"kirmizi": kirmizi, "ozet": "", "satirlar": [], "tumu": [], "bekliyor": [], "bakilamadi": []}
            with mock.patch.object(canli, "topla", return_value=sonuc), mock.patch.object(kit_geride, "fark_satirlari", return_value=[]), \
                    mock.patch.object(sys, "argv", ["canli.py"]), mock.patch.dict(os.environ, {"GITHUB_STEP_SUMMARY": ""}), mock.patch("builtins.print"):
                self.assertEqual(canli.main(), kod)

    def test_altin_soru_yalniz_canli_guncelken_sorulur(self):
        ayar = {"sinir_dk": SINIR, "projeler": {"p": {**P, "altin": {"klasor": "x"}}}}
        for veri, beklenen in ((YENI, "canlı soru yanlış"), (ESKI, "canlı geride")):
            with mock.patch.object(canli, "sorular", return_value=([("kirmizi", "canlı soru yanlış: g1")], 5)):
                r = canli.topla(ayar, [], github(), lambda _, v=veri: (200, v), SIMDI)
            self.assertEqual(len(r["satirlar"]), 1)
            self.assertIn(beklenen, r["satirlar"][0]["not"])

    def test_ulasilamayan_site_yazilir(self):
        ayar = {"sinir_dk": SINIR, "projeler": {"p": P}}
        r = canli.topla(ayar, [], github(), lambda _: (None, "HTTP 403"), SIMDI)
        self.assertFalse(r["kirmizi"])
        self.assertIn("p (HTTP 403)", r["satirlar"][0]["not"])


class Paket(unittest.TestCase):
    def bak(self, *commitler, defter=(), dosya="src/a.js"):
        def oku(yol):
            if "/releases" in yol:
                return [{"tag_name": "v1.0.0"}]
            return {"commits": list(commitler), "files": [{"filename": dosya}]} if "/compare/" in yol else {"files": [{"filename": dosya}]}
        return [s["not"] for s in kit_geride.fark_satirlari(oku, set(defter), ["d"])]

    def test_defterdeki_ve_basligi_soyleyen_ayrilir(self):
        s = self.bak(commit("1", 9, "Renk (#5)"), commit("2", 9, "Toplam yanlış çıkıyordu (#6)"), commit("3", 9, "Tarih (#7)"), defter=[("d", 7)])
        self.assertIn("d v1.0.0 (#7, #6)", s[0])
        self.assertIn("belirsiz", s[1])
        self.assertIn("d 1", s[1])

    def test_belge_ve_surum_sayilmaz(self):
        self.assertEqual(self.bak(commit("1", 9, "Sürüm 1.1.0 (#5)")), [])
        self.assertEqual(self.bak(commit("1", 9, "Toplam yanlış (#5)"), dosya="docs/PROJE.md"), [])

    def test_okunamayan_soylenir(self):
        self.assertIn("okunamadı: d", kit_geride.fark_satirlari(lambda _: None, set(), ["d"])[0]["not"])

    def test_gercek_defter_okunur(self):
        self.assertGreater(len(kit_geride.defter_prlari()), 50)


if __name__ == "__main__":
    unittest.main()
