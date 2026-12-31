"""İstatistik arşivi: sayfa çözümleme, birleştirme ve organik hesap (ağsız)."""
import copy
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import urllib.error

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(KLASOR))
sys.path.insert(0, KLASOR)
import arsiv  # noqa: E402


def ornek(ad):
    with open(os.path.join(KLASOR, "ornek", ad), encoding="utf-8") as f:
        return f.read()


class SayfaCozumleme(unittest.TestCase):
    def test_paket_sayfasi_gercek_ornek(self):
        # 14 Aralık 2026'da Termin paketinin 2 indirmesi vardı, ikisi de 9 Aralık'taki iki ghcr denetim çalışması.
        p = arsiv.paket_sayfasi_coz(ornek("paket-sayfasi.html"))
        self.assertEqual(p["toplam"], 2)
        self.assertEqual(len(p["gunluk"]), 30)
        self.assertEqual(p["gunluk"]["2026-12-09"], 2)
        self.assertEqual(sum(p["gunluk"].values()), 2)

    def test_buyuk_sayi_basliktan_tam_okunur(self):
        metin = '<span class="x">Total downloads</span>\n  <h3 title="1,234">1.2k</h3>'
        self.assertEqual(arsiv.paket_sayfasi_coz(metin)["toplam"], 1234)

    def test_sayac_yoksa_bilinmiyor_sifir_degil(self):
        self.assertIsNone(arsiv.paket_sayfasi_coz("<html>değişmiş sayfa</html>")["toplam"])

    def test_paket_listesi_tekrarsiz(self):
        metin = ('<a href="/users/ysfdurak/packages/container/package/zimmet">'
                 '<a href="https://github.com/users/ysfdurak/packages/container/package/zimmet">'
                 '<a href="/users/ysfdurak/packages/container/package/aday_atolyesi">'
                 '<a href="/users/baskasi/packages/container/package/yabanci">')
        self.assertEqual(arsiv.paket_listesi_coz(metin), ["zimmet", "aday_atolyesi"])


class SahteAg:
    """GitHub'ı taklit eder; hangi uçların çağrıldığını kaydeder."""

    def __init__(self, kapali=()):
        self.kapali = set(kapali)
        self.cagrilar = []

    def _kontrol(self, yol):
        self.cagrilar.append(yol)
        for k in self.kapali:
            if k in yol:
                raise urllib.error.HTTPError(yol, 403, "yasak", {}, None)

    def api(self, yol):
        self._kontrol(yol)
        if yol.endswith("/traffic/views"):
            return {"views": [{"timestamp": "2026-12-13T00:00:00Z", "count": 10, "uniques": 3},
                              {"timestamp": "2026-12-14T00:00:00Z", "count": 4, "uniques": 2}]}
        if yol.endswith("/traffic/clones"):
            return {"clones": [{"timestamp": "2026-12-13T00:00:00Z", "count": 9, "uniques": 4},
                               {"timestamp": "2026-12-14T00:00:00Z", "count": 1, "uniques": 1}]}
        if yol.endswith("/popular/referrers"):
            return [{"referrer": "github.com", "count": 20, "uniques": 2},
                    {"referrer": "glama.ai", "count": 3, "uniques": 2}]
        if yol.endswith("/popular/paths"):
            return [{"path": "/ysfdurak/kiyas", "title": "x", "count": 5, "uniques": 2}]
        raise AssertionError(yol)

    def api_hepsi(self, yol, anahtar=None):
        self._kontrol(yol)
        if yol.startswith("/users/ysfdurak/repos"):
            return [{"name": "kiyas", "stargazers_count": 1, "forks_count": 0, "subscribers_count": 1,
                     "open_issues_count": 0},
                    {"name": "gizli", "private": True}, {"name": "catal", "fork": True}]
        if "/releases" in yol:
            return [{"tag_name": "v1", "assets": [{"name": "a.zip", "download_count": 7}]}]
        if "/actions/workflows/" in yol:
            return [{"id": 1}] if "created=2026-12-13" in yol else []
        if "/actions/runs?" in yol:
            return [{"id": 11, "head_sha": "abc"}, {"id": 12, "head_sha": "abc"}] if "created=2026-12-13" in yol else []
        if "/check-runs" in yol:
            gh = {"slug": "github-actions"}
            return [{"name": "Workers Builds: kiyas", "app": {"slug": "cloudflare-workers-and-pages"},
                     "started_at": "2026-12-13T10:00:00Z"},
                    {"name": "test", "app": gh, "started_at": "2026-12-13T10:00:00Z", "conclusion": "success"},
                    {"name": "lint", "app": gh, "started_at": "2026-12-13T10:01:00Z", "conclusion": "failure"},
                    {"name": "test", "app": gh, "started_at": "2026-12-13T11:00:00Z", "conclusion": "success"},
                    {"name": "yayin", "app": gh, "started_at": "2026-12-13T11:00:00Z", "conclusion": "success"},
                    {"name": "atlanan", "app": gh, "started_at": "2026-12-13T11:00:00Z", "conclusion": "skipped"},
                    {"name": "dunku", "app": gh, "started_at": "2026-12-12T23:00:00Z", "conclusion": "success"}]
        raise AssertionError(yol)

    def sayfa(self, yol):
        self.cagrilar.append(yol)
        if "tab=packages&page=1" in yol:
            return '<a href="/users/ysfdurak/packages/container/package/termin-olasiligi">'
        if "tab=packages" in yol:
            return '<a href="/users/ysfdurak/packages/container/package/termin-olasiligi">'
        return ornek("paket-sayfasi.html")


KENDI = {"kurallar": [{"is_akisi": "ysfdurak.com:ghcr-gorunurluk.yml", "calisma_basina": 1, "bitis": "2026-12-14"}],
         "kayitlar": [{"tarih": "2026-12-14", "tur": "release", "hedef": "kiyas/v1/a.zip", "adet": 2},
                      {"tarih": "2026-12-13", "tur": "klon", "hedef": "kiyas", "adet": 1}]}


class Toplama(unittest.TestCase):
    def test_yalniz_acik_ve_kendi_depolar(self):
        a = arsiv.topla(SahteAg(), "2026-12-14", KENDI)
        self.assertEqual(list(a["depolar"]), ["kiyas"])
        self.assertEqual(list(a["paketler"]), ["termin-olasiligi"])

    def test_paralel_toplama_sirayi_ve_icerigi_korur(self):
        depolar = [{"name": ad} for ad in ("zeta", "alfa", "mu")]
        sonuc = arsiv.depolari_topla(SahteAg(), depolar, "2026-12-14", ["2026-12-13"], es_zamanli=3)
        self.assertEqual(list(sonuc), ["alfa", "mu", "zeta"])
        self.assertTrue(all(k["otomatik"]["2026-12-13"]["actions_is"] == 4 for k in sonuc.values()))

    def test_otomatik_klonlar_sayilir(self):
        k = arsiv.topla(SahteAg(), "2026-12-14", KENDI)["depolar"]["kiyas"]
        # iki çalışma × iki iş = 4; iki çalışma aynı commit'te: Workers bir kez
        self.assertEqual(k["otomatik"]["2026-12-13"], {"actions_is": 4, "workers": 1})
        self.assertEqual(k["otomatik"]["2026-12-14"], {"actions_is": 0, "workers": 0})

    def test_kapali_uc_hatasi_kaydedilir_digerleri_toplanir(self):
        k = arsiv.topla(SahteAg(kapali=["/traffic/clones"]), "2026-12-14", KENDI)["depolar"]["kiyas"]
        self.assertEqual(k["klon"], {})
        self.assertEqual(len(k["ziyaret"]), 2)
        self.assertIn("klon: HTTP 403", k["hatalar"])

    def test_denetim_kurali_bitisten_sonra_sayilmaz(self):
        kendi = copy.deepcopy(KENDI)
        kendi["kurallar"][0]["bitis"] = "2026-12-12"
        self.assertEqual(arsiv.topla(SahteAg(), "2026-12-14", kendi)["paket_denetimi"], {})


class ArsivVeOrganik(unittest.TestCase):
    def setUp(self):
        self.anlik = arsiv.topla(SahteAg(), "2026-12-14", KENDI)

    def test_birlestirme_eski_gunleri_korur_bugunu_gunceller(self):
        a = arsiv.birlestir(None, self.anlik)
        a["depolar"]["kiyas"]["ziyaret"]["2026-11-01"] = {"sayi": 99, "tekil": 9}  # 14 günü geçmiş gün
        ikinci = copy.deepcopy(self.anlik)
        ikinci["depolar"]["kiyas"]["ziyaret"]["2026-12-14"] = {"sayi": 8, "tekil": 5}
        a = arsiv.birlestir(a, ikinci)
        self.assertEqual(a["depolar"]["kiyas"]["ziyaret"]["2026-11-01"]["sayi"], 99)
        self.assertEqual(a["depolar"]["kiyas"]["ziyaret"]["2026-12-14"]["sayi"], 8)

    def test_paket_organik_denetim_cikarilir(self):
        o = arsiv.organik(arsiv.birlestir(None, self.anlik), KENDI)
        g = o["paketler"]["termin-olasiligi"]["2026-12-09"]
        self.assertEqual(g["toplam"], 2)
        # Sahte ağda denetim yalnız 13 Aralık'ta çalıştı (9 Aralık'ta çalışma yok); gerçek 9 Aralık aşağıdaki testte.
        self.assertEqual(g["organik"], 2)
        self.assertEqual(o["paketler"]["termin-olasiligi"]["2026-12-13"]["biz"], 0)

    def test_gercek_durum_iki_denetim_iki_indirme_organik_sifir(self):
        a = arsiv.birlestir(None, self.anlik)
        a["paket_denetimi"]["2026-12-09"] = 2
        g = arsiv.organik(a, KENDI)["paketler"]["termin-olasiligi"]["2026-12-09"]
        self.assertEqual((g["toplam"], g["biz"], g["organik"]), (2, 2, 0))

    def test_klon_organik_ve_sifirin_altina_inmez(self):
        o = arsiv.organik(arsiv.birlestir(None, self.anlik), KENDI)["depolar"]["kiyas"]["klon"]
        self.assertEqual(o["2026-12-13"], {"toplam": 9, "tekil": 4, "biz": 6, "organik": 3})  # 4 iş + 1 workers + 1 elle
        a = arsiv.birlestir(None, self.anlik)
        a["depolar"]["kiyas"]["otomatik"]["2026-12-14"] = {"actions_is": 5, "workers": 0}
        self.assertEqual(arsiv.organik(a, KENDI)["depolar"]["kiyas"]["klon"]["2026-12-14"]["organik"], 0)

    def test_ci_bilinmeyen_gunde_organik_uydurulmaz(self):
        a = arsiv.birlestir(None, self.anlik)
        a["depolar"]["kiyas"]["klon"]["2026-12-05"] = {"sayi": 30, "tekil": 3}
        g = arsiv.organik(a, KENDI)["depolar"]["kiyas"]["klon"]["2026-12-05"]
        self.assertIsNone(g["organik"])
        self.assertIn("+?", arsiv.rapor(a, KENDI, "2026-12-14"))

    def test_release_organik_ve_dis_yonlendiren(self):
        d = arsiv.organik(arsiv.birlestir(None, self.anlik), KENDI)["depolar"]["kiyas"]
        self.assertEqual(d["release"], {"toplam": 7, "biz": 2, "toplu": 1, "organik": 4})  # tek dosya: ilk indirme toplu
        self.assertEqual([y["referrer"] for y in d["dis_yonlendiren"]], ["glama.ai"])

    def test_github_yonlendirmesi_alan_adiyla_ayrilir(self):
        self.assertTrue(arsiv.github_mi("github.com"))
        self.assertTrue(arsiv.github_mi("gist.github.com"))
        self.assertFalse(arsiv.github_mi("github.com.ornek.net"))
        self.assertFalse(arsiv.github_mi("notgithub.com"))

    def test_rapor_sayilari_tabloyla_ayni(self):
        r = arsiv.rapor(arsiv.birlestir(None, self.anlik), KENDI, "2026-12-14")
        self.assertIn("| kiyas | 1 | 5 | 10 | 6 | **4** | **4** / 1 / 7 | glama.ai 3 |", r)
        self.assertIn("| termin-olasiligi | 2 | 0 | 0 | **2** |", r)

    def test_glama_bolumu(self):
        r = arsiv.rapor(arsiv.birlestir(None, self.anlik), KENDI, "2026-12-14")
        self.assertIn("## Glama", r)
        self.assertIn("| kiyas | 3 | 2 |", r)


class DenetimPenceresi(unittest.TestCase):
    """Hata defteri "İstatistik arşivi kendi toplu indirmelerimizi organik saydı" (19 Aralık 2026)."""

    def test_denetim_paketin_30_gunune_uygulanir(self):
        class Ag9(SahteAg):
            def api_hepsi(self, yol, anahtar=None):
                if "/actions/workflows/" in yol:
                    self._kontrol(yol)
                    return [{"id": 1}, {"id": 2}] if "created=2026-12-09" in yol else []
                return super().api_hepsi(yol, anahtar)
        ag = Ag9()
        a = arsiv.topla(ag, "2026-12-19", KENDI)
        # arşiv 18 Aralık'ta başlasa da 9 Aralık'taki iki denetim çalışması sayılır
        self.assertEqual(a["paket_denetimi"], {"2026-12-09": 2})
        self.assertTrue(any("created=2026-11-20" in y for y in ag.cagrilar))
        g = arsiv.organik(arsiv.birlestir(None, a), KENDI)["paketler"]["termin-olasiligi"]["2026-12-09"]
        self.assertEqual((g["biz"], g["organik"]), (2, 0))


class TopluIndirme(unittest.TestCase):
    def _arsiv(self, paketler):
        return {"surum": 1, "depolar": {}, "paket_denetimi": {}, "anlik": {},
                "paketler": {ad: {"gunluk": g, "toplam": {}} for ad, g in paketler.items()}}

    def test_ayni_gun_paketlerin_cogu_indirilince_toplu(self):
        # 15 Aralık 2026'nın gerçek görüntüsü: dört paket birden 2–3 indirme, biri hiç
        a = self._arsiv({"kalkan": {"2026-12-15": 3}, "nabiz": {"2026-12-15": 3}, "pusula": {"2026-12-15": 2},
                         "zimmet": {"2026-12-15": 3}, "kiyas": {"2026-12-15": 0}})
        p = arsiv.organik(a, {})["paketler"]
        self.assertEqual(p["pusula"]["2026-12-15"]["toplu"], 2)
        self.assertEqual(p["pusula"]["2026-12-15"]["organik"], 0)
        # toplu günde o günün bütün indirmesi toplu (20 Aralık 2026; eskiden en küçük sayı: kalkan'da 1 organik kalıyordu)
        self.assertEqual((p["kalkan"]["2026-12-15"]["toplu"], p["kalkan"]["2026-12-15"]["organik"]), (3, 0))
        self.assertEqual(p["kiyas"]["2026-12-15"]["toplu"], 0)

    def test_8_aralik_bir_iki_karisik_gun_tamamen_toplu(self):
        g = {f"p{i}": {"2026-12-08": (1 if i < 2 else 2)} for i in range(11)}
        g["p11"] = {"2026-12-08": 0}
        p = arsiv.organik(self._arsiv(g), {})["paketler"]
        self.assertEqual(sum(d["2026-12-08"]["organik"] for d in p.values()), 0)
        self.assertEqual(sum(d["2026-12-08"]["toplu"] for d in p.values()), 20)

    def test_tek_paketin_indirmesi_organik_kalir(self):
        a = self._arsiv({"kalkan": {"2026-12-15": 2}, "nabiz": {"2026-12-15": 0}, "pusula": {}, "zimmet": {}})
        g = arsiv.organik(a, {})["paketler"]["kalkan"]["2026-12-15"]
        self.assertEqual((g["toplu"], g["organik"]), (0, 2))

    def test_bizden_dusulen_toplu_esigine_girmez(self):
        a = self._arsiv({x: {"2026-12-09": 2} for x in ("a", "b", "c", "d")})
        a["paket_denetimi"] = {"2026-12-09": 2}
        g = arsiv.organik(a, {})["paketler"]["a"]["2026-12-09"]
        self.assertEqual((g["biz"], g["toplu"], g["organik"]), (2, 0, 0))

    def test_surumun_her_dosyasi_birer_kez_toplu(self):
        # Duruş: her sürümde kurulum, taşınabilir ve SHA256SUMS birer kez; v1.4.6'da kurulum 4
        rel = {"v1.0.0/kurulum.exe": 1, "v1.0.0/tasinabilir.exe": 1,
               "v1.4.6/kurulum.exe": 4, "v1.4.6/tasinabilir.exe": 3, "v1.4.6/SHA256SUMS.txt": 3}
        self.assertEqual(arsiv.toplu_release(rel, {}), (0, 2 + 9, 1))

    def test_inmemis_dosya_toplu_orneginin_onunu_kesmez(self):
        # Aday Atölyesi v0.25.0 (22 Aralık 2026): beş dosya birer kez, Caddyfile.ornek hiç
        rel = {"v0.25.0/Caddyfile.ornek": 0, "v0.25.0/SHA256SUMS.txt": 1, "v0.25.0/imaj.tar.gz": 1,
               "v0.25.0/kaynak.zip": 1, "v0.25.0/compose.yml": 1, "v0.25.0/env.ornek": 1}
        self.assertEqual(arsiv.toplu_release(rel, {}), (0, 5, 0))

    def test_kullanici_tek_dosya_ve_ozetini_indirirse_organik_kalir(self):
        # İki dosya inmiş (kurulum + SHA256SUMS), öbürleri sıfır: bir kullanıcının indirip doğrulaması olabilir
        rel = {"v1/kurulum.zip": 1, "v1/SHA256SUMS.txt": 1, "v1/kaynak.zip": 0, "v1/imaj.tar.gz": 0}
        self.assertEqual(arsiv.toplu_release(rel, {}), (0, 0, 2))

    def test_kit_is_akislari_dogrulama_kopyasi_yukler(self):
        # Claude oturumları yayımlanan dosyayı Release'ten değil bu kopyadan doğrular (22 Aralık 2026)
        kok = os.path.dirname(os.path.dirname(KLASOR))
        for ad in ("statik-kurulum-kiti.yml", "sunucu-kurulum-kiti.yml"):
            metin = open(os.path.join(kok, ".github", "workflows", ad), encoding="utf-8").read()
            self.assertIn("name: surum-dosyalari", metin, ad)
            self.assertIn("upload-artifact", metin, ad)

    def test_elle_kayit_once_dusulur(self):
        rel = {"v1/a.zip": 3, "v1/b.zip": 2, "v2/tek.vsix": 4}
        # a.zip'in birini biz indirdik: kalan 2 ve 2 → toplu 4; tek.vsix'in ilk indirmesi de toplu, 3'ü organik
        self.assertEqual(arsiv.toplu_release(rel, {"v1/a.zip": 1}), (1, 5, 3))


class TekDosyaliSurumTaramasi(unittest.TestCase):
    """25 Aralık 2026: Video Zaman Etüdü'nün dört eski sürümünün zip'i iki kayıt arasında birden indi, organik yazıldı."""

    ONCE = {"v2.7.1/uyg.zip": 3, "v2.7.2/uyg.zip": 4, "v2.7.5/uyg.zip": 2, "v2.8.0/uyg.zip": 5}
    SONRA = {"v2.7.1/uyg.zip": 4, "v2.7.2/uyg.zip": 6, "v2.7.5/uyg.zip": 3, "v2.8.0/uyg.zip": 6}  # gerçek artış: 1,2,1,1

    def test_uc_ve_fazla_surum_birden_inince_ortak_artis_toplu(self):
        self.assertEqual(arsiv.tek_dosya_taramasi([self.ONCE, self.SONRA]), {a: 1 for a in self.SONRA})
        # 19 indirmenin 4'ü sürümlerin ilk indirmesi, 4'ü tarama; v2.7.2'deki ikinci indirme organik kalır
        self.assertEqual(arsiv.toplu_release(self.SONRA, {}, [self.ONCE, self.SONRA]), (0, 8, 11))

    def test_son_surum_ve_bir_oncekini_indiren_kullanici_organik(self):
        sonra = dict(self.ONCE, **{"v2.7.5/uyg.zip": 3, "v2.8.0/uyg.zip": 7})
        self.assertEqual(arsiv.tek_dosya_taramasi([self.ONCE, sonra]), {})
        self.assertEqual(arsiv.toplu_release(sonra, {}, [self.ONCE, sonra])[1], 4)  # yalnız ilk indirmeler

    def test_cok_dosyali_surum_bu_kurala_girmez(self):
        # SHA256SUMS'lı sürümler sürüm içi kuralla sayılır; iki kural aynı indirmeyi iki kez düşmesin
        once = {f"v{i}/{d}": 0 for i in range(4) for d in ("kit.zip", "SHA256SUMS.txt")}
        sonra = {a: 1 for a in once}
        self.assertEqual(arsiv.tek_dosya_taramasi([once, sonra]), {})
        self.assertEqual(arsiv.toplu_release(sonra, {}, [once, sonra]), (0, 8, 0))

    def test_gecmissiz_cagrida_yalniz_ilk_indirme_toplu(self):
        self.assertEqual(arsiv.tek_dosya_taramasi([self.SONRA]), {})
        self.assertEqual(arsiv.toplu_release(self.SONRA, {}), (0, 4, 15))

    def test_yeni_surumun_ilk_indirmesi_toplu_ikincisi_organik(self):
        # 30 Aralık 2026: Video İş Etüdü 2.10.0 ve 2.11.0 aynı gün çıktı, ikisi de birer kez indi, "organik +2" göründü
        self.assertEqual(arsiv.toplu_release({"v2.10.0/uyg.zip": 1, "v2.11.0/uyg.zip": 1}, {}), (0, 2, 0))
        self.assertEqual(arsiv.toplu_release({"v2.10.0/uyg.zip": 0, "v2.11.0/uyg.zip": 2}, {}), (0, 1, 1))

    def test_ilk_indirme_tarama_ile_iki_kez_dusulmez(self):
        once = {f"v{i}/uyg.zip": 0 for i in range(3)}
        sonra = {a: 2 for a in once}  # üç yeni sürüm: ilk indirme + bir tarama; ikisi de toplu, fazlası düşülmez
        self.assertEqual(arsiv.toplu_release(sonra, {}, [once, sonra]), (0, 6, 0))
        sonra = {a: n + (a == "v0/uyg.zip") for a, n in {a: 1 for a in once}.items()}
        self.assertEqual(arsiv.toplu_release(sonra, {}, [once, sonra]), (0, 3, 1))

    def test_bizden_dusulen_indirme_ikinci_kez_toplu_sayilmaz(self):
        once = {a: 0 for a in self.ONCE}
        sonra = {a: 1 for a in self.ONCE}
        biz, toplu, org = arsiv.toplu_release(sonra, {"v2.8.0/uyg.zip": 1}, [once, sonra])
        self.assertEqual((biz, toplu, org), (1, 3, 0))

    def test_organik_gecmisi_arsivden_okur(self):
        a = {"surum": 1, "paketler": {}, "paket_denetimi": {}, "depolar": {"vze": {"ziyaret": {}, "klon": {}}},
             "anlik": {"2026-12-22": {"vze": {"release": self.ONCE}}, "2026-12-24": {"vze": {"release": self.SONRA}}}}
        self.assertEqual(arsiv.organik(a, {})["depolar"]["vze"]["release"],
                         {"toplam": 19, "biz": 0, "toplu": 8, "organik": 11})


class YeniOrganik(unittest.TestCase):
    """26 Aralık 2026: deneme için indirilen yedi kurulum dosyası kayda yazılmadı, "organik +8" göründü."""

    def _arsiv(self):
        once = {"v1/kur.exe": 1, "v1/SHA256SUMS.txt": 1, "v1/tas.exe": 1}
        sonra = dict(once, **{"v2/kur.exe": 2, "v2/SHA256SUMS.txt": 1, "v2/tas.exe": 1})  # tarayıcı + bir kurulum
        return {"surum": 1, "paketler": {}, "paket_denetimi": {},
                "depolar": {"durus": {"ziyaret": {}, "klon": {}}, "sakin": {"ziyaret": {}, "klon": {}}},
                "anlik": {"2026-12-24": {"durus": {"release": once}, "sakin": {"release": {"v1/a.zip": 3}}},
                          "2026-12-25": {"durus": {"release": sonra}, "sakin": {"release": {"v1/a.zip": 3}}}}}

    def test_organik_sayilan_dosya_adiyla_listelenir(self):
        y = arsiv.yeni_organik(self._arsiv(), {})
        self.assertEqual([(ad, n) for ad, n, _ in y], [("durus", 1)])
        self.assertEqual(y[0][2], {"v2/SHA256SUMS.txt": 1, "v2/kur.exe": 2, "v2/tas.exe": 1})
        r = arsiv.rapor(self._arsiv(), {}, "2026-12-25")
        self.assertIn("| durus | 1 | v2/SHA256SUMS.txt +1, v2/kur.exe +2, v2/tas.exe +1 |", r)
        self.assertIn("kendi-indirmeler.json", r)

    def test_kayda_yazilan_deneme_indirmesi_listeden_duser(self):
        kendi = {"kayitlar": [{"tarih": "2026-12-25", "tur": "release", "hedef": "durus/v2/kur.exe", "adet": 1,
                               "neden": "deneme"}]}
        self.assertEqual(arsiv.yeni_organik(self._arsiv(), kendi), [])
        self.assertIn("yeni Release indirmesi yok", arsiv.rapor(self._arsiv(), kendi, "2026-12-25"))

    def test_bugunku_kendi_indirmemiz_dunden_dusulmez(self):
        # 29 Aralık 2026: dosyanın eski organik indirmesi varken bizim yeni indirmemiz "+1 organik" görünüyordu
        f = "v2.9.0/program.zip"
        a = {"surum": 1, "paketler": {}, "paket_denetimi": {}, "depolar": {"video": {"ziyaret": {}, "klon": {}}},
             "anlik": {"2026-12-28": {"video": {"release": {f: 2}}}, "2026-12-29": {"video": {"release": {f: 3}}}}}
        kendi = {"kayitlar": [{"tarih": "2026-12-29", "tur": "release", "hedef": "video/" + f, "adet": 1, "neden": "deneme"}]}
        self.assertEqual(arsiv.yeni_organik(a, kendi), [])
        self.assertEqual([(ad, n) for ad, n, _ in arsiv.yeni_organik(a, {})], [("video", 1)])

    def test_tek_kayitta_karsilastirma_yok(self):
        a = self._arsiv()
        del a["anlik"]["2026-12-24"]
        self.assertEqual(arsiv.yeni_organik(a, {}), [])

    def test_deneme_indirmeleri_kayitta(self):
        # 24–25 Aralık 2026 Windows denemesinin yedi dosyası; biri silinirse o indirme yeniden kullanıcı sayılır
        with open(os.path.join(KLASOR, "kendi-indirmeler.json"), encoding="utf-8") as f:
            hedefler = {k["hedef"] for k in json.load(f)["kayitlar"]}
        for h in ("durus-ergonomi/v2.0.17/Durus-2.0.17-kurulum.exe", "durus-ergonomi/v2.0.18/Durus-2.0.18-kurulum.exe",
                  "durus-ergonomi/v2.0.19/Durus-2.0.19-kurulum.exe", "ShiftFlow/v3.16.0/ShiftFlow-windows-v3.16.0.zip",
                  "video-zaman-etudu/v2.9.0/VideoZamanEtudu_Windows_x64.zip",
                  "destek-merkezi/v1.10.0/destek-merkezi-1.10.0-windows-x64.zip",
                  "butce-sapmasi-rapor-otomasyonu/v5.12.0/butce-sapmasi-excel-makro-5.12.0.zip"):
            self.assertIn(h, hedefler)


class PortfoyTaramasi(unittest.TestCase):
    """22 Aralık 2026: on depoda aynı gün birer web.zip fazladan indi, on ayrı kullanıcı sanıldı."""

    def _arsiv(self, depo_sayisi, fazla=1):
        once = {"v1/x-1-web.zip": 1, "v1/x-1-kaynak.zip": 1, "v1/SHA256SUMS.txt": 1}
        sonra = dict(once, **{"v2/x-2-web.zip": 1 + fazla, "v2/x-2-kaynak.zip": 1, "v2/SHA256SUMS.txt": 1})
        adlar = [f"d{i}" for i in range(depo_sayisi)]
        return {"surum": 1, "paketler": {}, "paket_denetimi": {},
                "depolar": {a: {"ziyaret": {}, "klon": {}} for a in adlar},
                "anlik": {"2026-12-21": {a: {"release": dict(once)} for a in adlar},
                          "2026-12-22": {a: {"release": dict(sonra)} for a in adlar}}}

    def test_gece_ozeti(self):
        a = {"surum": 1, "paket_denetimi": {}, "paketler": {"p": {"gunluk": {"2026-12-29": 1, "2026-11-01": 5}}},
             "depolar": {"video": {"ziyaret": {}, "klon": {}}},
             "anlik": {"2026-12-28": {"video": {"release": {"v1/a.zip": 2}}},
                       "2026-12-29": {"video": {"release": {"v1/a.zip": 4}}}}}
        k = {"kayitlar": [{"tarih": "2026-12-29", "tur": "release", "hedef": "video/v1/a.zip", "adet": 1, "neden": "deneme"}]}
        self.assertEqual(arsiv.ozet(a, k, "2026-12-29").splitlines(),
                         ["Organik indirme: 2 (+1)", "29.12.2026 kaydı.", "Yeni: video +1", "Sunucu paketi (son 30 gün): 1"])
        k["kayitlar"][0]["adet"] = 2
        self.assertIn("Organik indirme: 1 (+0)\n", arsiv.ozet(a, k, "2026-12-29"))
        self.assertIn("Yeni organik indirme yok.", arsiv.ozet(a, k, "2026-12-29"))
        self.assertIn("2 depo tam okunamadı", arsiv.ozet(a, k, "2026-12-29", eksik=2))
        del a["anlik"]["2026-12-28"]
        self.assertTrue(arsiv.ozet(a, k, "2026-12-29").startswith("Organik indirme: 1\n"))

    def test_baska_gunun_kendi_kaydi_taramayi_gizlemez(self):
        kendi = {"kayitlar": [{"tarih": "2026-12-10", "tur": "release", "hedef": "d0/v2/x-2-web.zip", "adet": 1,
                               "neden": "deneme"}]}
        elle = arsiv.kendi_sayilari(kendi)
        self.assertEqual(len(arsiv.portfoy_taramasi(self._arsiv(5), elle)), 5)
        kendi["kayitlar"][0]["tarih"] = "2026-12-22"
        self.assertEqual(arsiv.portfoy_taramasi(self._arsiv(5), arsiv.kendi_sayilari(kendi)), {})

    def _organik(self, a, kendi=None):
        return [d["release"]["organik"] for d in arsiv.organik(a, kendi or {})["depolar"].values()]

    def test_bes_depoda_ayni_tur_dosya_toplu_sayilir(self):
        self.assertEqual(self._organik(self._arsiv(5)), [0] * 5)

    def test_dort_depoda_organik_kalir(self):
        self.assertEqual(self._organik(self._arsiv(4)), [1] * 4)

    def test_ortak_olandan_fazlasi_organik_kalir(self):
        a = self._arsiv(5)
        a["anlik"]["2026-12-22"]["d0"]["release"]["v2/x-2-web.zip"] += 2
        self.assertEqual(self._organik(a), [2, 0, 0, 0, 0])

    def test_bizden_dusulen_ikinci_kez_dusulmez(self):
        kendi = {"kayitlar": [{"tarih": "2026-12-22", "tur": "release", "hedef": "d0/v2/x-2-web.zip", "adet": 1,
                               "neden": "deneme"}]}
        r = arsiv.organik(self._arsiv(6), kendi)["depolar"]["d0"]["release"]
        self.assertEqual((r["biz"], r["toplu"], r["organik"], r["toplam"]), (1, 6, 0, 7))

    def test_ilk_kez_gorulen_depo_ve_ilk_kayit_karsilastirilmaz(self):
        a = self._arsiv(5)
        a["anlik"]["2026-12-21"] = {}
        self.assertEqual(self._organik(a), [1] * 5)

    def test_kasim_aralik_denemeleri_kayitta(self):
        # 27 Aralık 2026'da sohbet kayıtlarından çıkarıldı; silinirse bizim indirmelerimiz yeniden kullanıcı sayılır
        with open(os.path.join(KLASOR, "kendi-indirmeler.json"), encoding="utf-8") as f:
            hedefler = {k["hedef"] for k in json.load(f)["kayitlar"]}
        for h in ("ivme-oneri-kaizen/v1.0.2/ivme-1.0.2-kurulum-kiti.zip", "zimmet/v0.3.2/zimmet-0.3.2-kurulum-kiti.zip",
                  "kalkan/v0.3.2/kalkan-0.3.2-kaynak.zip", "emanet/v2026.12.17/emanet-2026.12.17-kurulum-kiti.zip",
                  "video-zaman-etudu/v2.2.3/VideoZamanEtudu_Windows_x64.zip",
                  "durus-ergonomi/v2.0.12/Durus-2.0.12-kurulum.exe",
                  "destek-merkezi/v1.9.0/destek-merkezi-1.9.0-windows-x64.zip",
                  "sorgu-haritasi/v0.7.3/sorgu-haritasi-0.7.3.vsix"):
            self.assertIn(h, hedefler)


class ZiyaretTurleri(unittest.TestCase):
    """28 Aralık 2026: site deposunun 56 ziyareti dış ilgi sanıldı; açılan sayfalar PR, dal ve issue'ydu."""

    def test_sayfa_turu(self):
        for yol, tur in (("/y/kiyas", "ana"), ("/y/kiyas/", "ana"), ("/y/kiyas/pull/3", "is"), ("/y/kiyas/branches/all", "is"),
                         ("/y/kiyas/actions/workflows/a.yml", "is"), ("/y/kiyas/releases/new", "is"),
                         ("/y/kiyas/releases/tag/v1", "surum"), ("/y/kiyas/releases", "surum"),
                         ("/y/kiyas/tree/main/docs", "diger"), ("/y/pulls", "ana")):
            self.assertEqual(arsiv.sayfa_turu(yol), tur, yol)

    def test_rapor_site_deposunu_dis_ilgiye_katmaz(self):
        s = lambda yol, n: {"yol": yol, "tekil": n, "sayi": n}
        a = {"surum": 1, "paketler": {}, "paket_denetimi": {}, "depolar": {},
             "anlik": {"2026-12-27": {
                 "kiyas": {"sayfalar": [s("/y/kiyas", 3), s("/y/kiyas/pull/1", 2)],
                           "yonlendiren": [{"referrer": "Google", "count": 4, "uniques": 1}]},
                 "ysfdurak.com": {"sayfalar": [s("/y/ysfdurak.com", 9)], "yonlendiren": []},
                 "sessiz": {}}}}
        r = arsiv.rapor(a, {}, "2026-12-27")
        self.assertIn("| kiyas | 3 | 0 | 0 | 2 | 1 |", r)
        self.assertIn("| **Toplam** | **3** | **0** | **0** | **2** | **1** |", r)
        self.assertNotIn("| ysfdurak.com |", r)
        self.assertNotIn("| sessiz |", r)

    def test_kayit_yoksa_bos(self):
        self.assertEqual(arsiv.ziyaret_turleri({"anlik": {}}), [])


class ZiyaretKesinligi(unittest.TestCase):
    """25 Aralık 2026: 23–24 Aralık her depoda 0 ziyaret göründü; GitHub veriyi henüz vermemişti."""

    def _arsiv(self, toplama, ziyaret):
        return {"surum": 1, "paketler": {}, "paket_denetimi": {}, "toplama": toplama,
                "anlik": {t: {} for t in toplama}, "depolar": {"kiyas": {"ziyaret": ziyaret, "klon": {}}}}

    def test_ertesi_gece_kosusu_gunu_kesinlestirir(self):
        a = self._arsiv({"2026-12-23": "2026-12-23T21:43:00Z", "2026-12-24": "2026-12-24T21:43:00Z"}, {})
        self.assertTrue(arsiv.ziyaret_kesin_mi(a, "2026-12-23"))
        self.assertFalse(arsiv.ziyaret_kesin_mi(a, "2026-12-24"))

    def test_ertesi_gun_ogleden_sonra_alinan_kayit_yetmez(self):
        a = self._arsiv({"2026-12-24": "2026-12-24T14:16:00Z"}, {})
        self.assertFalse(arsiv.ziyaret_kesin_mi(a, "2026-12-23"))

    def test_saati_kayitli_olmayan_eski_kayit_en_erken_saatiyle_sayilir(self):
        a = {"anlik": {"2026-12-24": {}}, "depolar": {}}
        self.assertFalse(arsiv.ziyaret_kesin_mi(a, "2026-12-23"))
        self.assertTrue(arsiv.ziyaret_kesin_mi(a, "2026-12-22"))

    def test_kesinlesmemis_gunde_kayit_yoksa_sifir_yazilmaz(self):
        a = self._arsiv({"2026-12-24": "2026-12-24T14:16:00Z"},
                        {"2026-12-22": {"sayi": 3, "tekil": 2}, "2026-12-23": {"sayi": 0, "tekil": 0}})
        g = {x[0]: x[1:] for x in arsiv.ziyaret_gunleri(a, "2026-12-24")}
        self.assertEqual(g["2026-12-22"], (2, 3, "kesin"))
        self.assertEqual(g["2026-12-23"], (None, None, "veri bekleniyor"))  # sıfır kaydı var ama gün kesinleşmedi
        self.assertEqual(g["2026-12-24"], (None, None, "veri bekleniyor"))
        r = arsiv.rapor(a, {}, "2026-12-24")
        self.assertIn("| 2026-12-23 | – | – | veri bekleniyor |", r)
        self.assertIn("| 2026-12-22 | 2 | 3 | kesin |", r)

    def test_kesinlesmis_gunde_ziyaret_yoksa_sifir_yazilir(self):
        a = self._arsiv({"2026-12-24": "2026-12-24T21:43:00Z"}, {})
        g = {x[0]: x[1:] for x in arsiv.ziyaret_gunleri(a, "2026-12-24")}
        self.assertEqual(g["2026-12-23"], (0, 0, "kesin"))

    def test_gelmeye_baslamis_sayi_artabilir_diye_gosterilir(self):
        a = self._arsiv({"2026-12-24": "2026-12-24T21:43:00Z"}, {"2026-12-24": {"sayi": 4, "tekil": 1}})
        self.assertEqual(arsiv.ziyaret_gunleri(a, "2026-12-24")[-1], ("2026-12-24", 1, 4, "artabilir"))

    def test_toplama_saati_kayda_ve_arsive_yazilir(self):
        anlik = arsiv.topla(SahteAg(), "2026-12-14", KENDI)
        self.assertRegex(anlik["toplandi"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertEqual(arsiv.birlestir(None, anlik)["toplama"], {"2026-12-14": anlik["toplandi"]})


class IstekSayisi(unittest.TestCase):
    """22 Aralık 2026: koşu başına "işler" çağrısı yoğun CI gününde saatlik 5.000 isteği tüketti, arşiv iki kez düştü."""

    def test_yogun_ci_gununde_istek_kosu_sayisiyla_buyumez(self):
        class Yogun(SahteAg):
            def api_hepsi(self, yol, anahtar=None):
                if "/actions/runs?" in yol:
                    self._kontrol(yol)
                    return [{"id": i, "head_sha": f"s{i % 5}"} for i in range(200)]  # 200 koşu, 5 commit
                return super().api_hepsi(yol, anahtar)
        ag = Yogun()
        arsiv.depo_topla(ag, {"name": "kiyas"}, "2026-12-14", ["2026-12-14", "2026-12-13"])
        self.assertFalse([c for c in ag.cagrilar if "/jobs" in c], "koşu başına istek atılmamalı")
        kontrol = [c for c in ag.cagrilar if "/check-runs" in c]
        self.assertEqual(len(kontrol), 5, "aynı commit iki gün için bir kez sorulur")
        self.assertTrue(all("filter=all" in c for c in kontrol), "yeniden koşulan işler de sayılmalı")
        self.assertLessEqual(len(ag.cagrilar), 12)

    def test_portfoy_olceginde_saatlik_sinirin_cok_altinda(self):
        # 33 depo × 2 gün × 300 koşu / 30 commit: eski yol ~20.000 istek atardı.
        class Portfoy(SahteAg):
            def api_hepsi(self, yol, anahtar=None):
                if "/actions/runs?" in yol:
                    self._kontrol(yol)
                    return [{"id": i, "head_sha": f"s{i % 30}"} for i in range(300)]
                return super().api_hepsi(yol, anahtar)
        ag = Portfoy()
        for n in range(33):
            arsiv.depo_topla(ag, {"name": f"d{n}"}, "2026-12-14", ["2026-12-14", "2026-12-13"])
        self.assertLess(len(ag.cagrilar), 2500)


class ApiSiniri(unittest.TestCase):
    def test_sinir_sifirlanana_dek_beklenir_is_suresine_sigar(self):
        ag = arsiv.Ag("x")
        self.assertGreaterEqual(ag.en_cok_bekle, 20 * 60)  # 22 Aralık: kota 20+ dk sonra açılıyordu, 15 dk yetmedi
        self.assertLessEqual(ag.en_cok_bekle, 30 * 60)  # bekleme + toplama 45 dk'lık iş süresine sığmalı

    def test_saatlik_sinir_bekleme_suresi(self):
        self.assertEqual(arsiv.sinir_beklemesi(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1100"}, 1000), 102)
        self.assertEqual(arsiv.sinir_beklemesi(429, {"Retry-After": "30"}, 0), 30)

    def test_izin_hatasi_beklenmez(self):
        self.assertIsNone(arsiv.sinir_beklemesi(403, {"X-RateLimit-Remaining": "4999"}, 0))
        self.assertIsNone(arsiv.sinir_beklemesi(404, {"Retry-After": "5"}, 0))


class Komut(unittest.TestCase):
    def test_jetonsuz_acik_hata(self):
        with tempfile.TemporaryDirectory() as d:
            ortam = {k: v for k, v in os.environ.items() if k != "GH_TRAFIK"}
            r = subprocess.run([sys.executable, os.path.join(KLASOR, "arsiv.py"), "--veri", d, "--kendi",
                                os.path.join(KLASOR, "kendi-indirmeler.json"), "--rapor", os.path.join(d, "R.md")],
                               env=ortam, capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("GH_TRAFIK", r.stderr)


class KendiIndirmeKaydi(unittest.TestCase):
    def test_kayitlar_gecerli(self):
        with open(os.path.join(KLASOR, "kendi-indirmeler.json"), encoding="utf-8") as f:
            k = json.load(f)
        for x in k["kayitlar"]:
            self.assertIn(x["tur"], ("paket", "release", "klon"))
            self.assertRegex(x["tarih"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertGreater(x["adet"], 0)
            self.assertTrue(x.get("neden"), x)
        for x in k["kurallar"]:
            self.assertRegex(x["is_akisi"], r"^[\w.-]+:[\w.-]+\.ya?ml$")
            self.assertTrue(x.get("neden"))


class SayaciSisirenOtomasyonYok(unittest.TestCase):
    """Koruma (hata defteri: "Kendi denetimimiz paket indirme sayacını şişirdi"): iş akışları ve sunucu betikleri
    bizim ghcr imajımızın manifestini GET etmez, imajı çekmez, Release dosyamızı indirmez. Gerekiyorsa
    kendi-indirmeler.json'a kural yazılır ve satıra 'istatistik: kendi-indirmeler.json' notu konur. İsteği yerelde
    karşılanan (ağa çıkmayan) test sayfasındaki bağlantı 'istatistik: ağa çıkmaz' notuyla geçer (tarayici_indirme_test.py)."""

    DESEN = re.compile(r"ghcr\.io/v2/ysfdurak/[^\s\"']*/manifests/|docker\s+(?:compose\s+)?pull\s+ghcr\.io/ysfdurak/|"
                       r"gh\s+release\s+download\b[^\n]*ysfdurak/|github\.com/ysfdurak/[\w.-]+/releases/(?:latest/)?download/")

    def test_tarama(self):
        bulgular = []
        for kok in (".github/workflows", "sablonlar", "sunucu", "araclar"):
            for d, _, dosyalar in os.walk(os.path.join(KOK, kok)):
                for ad in dosyalar:
                    if not ad.endswith((".yml", ".yaml", ".sh", ".py", ".mjs", ".ps1")) or ad.startswith("test_"):
                        continue
                    yol = os.path.join(d, ad)
                    with open(yol, encoding="utf-8", errors="ignore") as f:
                        for no, satir in enumerate(f, 1):
                            if self.DESEN.search(satir) and "istatistik: kendi-indirmeler.json" not in satir \
                                    and "istatistik: ağa çıkmaz" not in satir \
                                    and not satir.lstrip().startswith(("#", "echo", "//")):
                                bulgular.append(f"{os.path.relpath(yol, KOK)}:{no}: {satir.strip()[:120]}")
        self.assertEqual(bulgular, [], "Organik sayıyı bozan otomatik indirme:\n" + "\n".join(bulgular))

    def test_desen_yakalar(self):
        for ornek_satir in ('curl "https://ghcr.io/v2/ysfdurak/kiyas/manifests/latest"',
                            "docker pull ghcr.io/ysfdurak/pusula-is-takip:latest",
                            "gh release download v1 --repo ysfdurak/kiyas",
                            "curl -LO https://github.com/ysfdurak/kiyas/releases/latest/download/a.zip"):
            self.assertTrue(self.DESEN.search(ornek_satir), ornek_satir)
        self.assertFalse(self.DESEN.search('curl "https://ghcr.io/v2/ysfdurak/kiyas/tags/list"'))


if __name__ == "__main__":
    unittest.main()


class HataMesajiTesti(unittest.TestCase):
    def test_403_govdesindeki_ileti_eklenir(self):
        import io
        import urllib.error
        govde = io.BytesIO(b'{"message": "Resource not accessible by personal access token"}')
        e = urllib.error.HTTPError("u", 403, "yasak", {}, govde)
        self.assertEqual(arsiv.hata_mesaji(e), " (Resource not accessible by personal access token)")

    def test_govde_yoksa_bos(self):
        import urllib.error
        self.assertEqual(arsiv.hata_mesaji(urllib.error.HTTPError("u", 403, "yasak", {}, None)), "")


class KapananGun(unittest.TestCase):
    """21 Aralık 2026: GitHub 20 Aralık'ın gece koşusunu 21 Aralık 00:41 UTC'de başlattı; anlık kayıt '21' adıyla yazıldı."""

    def test_zamaninda_kosu_o_utc_gununu_kapatir(self):
        self.assertEqual(arsiv.kapanan_gun(dt.datetime(2026, 12, 20, 21, 43, tzinfo=dt.timezone.utc)), "2026-12-20")

    def test_gece_yarisini_gecen_gecikme_gunu_kaydirmaz(self):
        self.assertEqual(arsiv.kapanan_gun(dt.datetime(2026, 12, 21, 0, 41, tzinfo=dt.timezone.utc)), "2026-12-20")

    def test_on_dort_saatlik_gecikme_de_ayni_gune_yazar(self):
        self.assertEqual(arsiv.kapanan_gun(dt.datetime(2026, 12, 21, 11, 43, tzinfo=dt.timezone.utc)), "2026-12-20")

    def test_yedek_kosu_gunun_kaydi_varsa_atlar(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "anlik"))
            open(os.path.join(d, "anlik", "2026-12-20.json"), "w").close()
            kod = arsiv.main(["--veri", d, "--kendi", "yok.json", "--rapor", os.path.join(d, "r.md"),
                              "--bugun", "2026-12-20", "--varsa-atla"])
            self.assertEqual(kod, 4)
            self.assertFalse(os.path.exists(os.path.join(d, "r.md")))
