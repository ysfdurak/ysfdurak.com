"""ayar_kontrol.py: yük testi kap ayarı ↔ projenin compose dosyası (Pusula 9 Aralık 2026 vakası)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayar_kontrol as ak  # noqa: E402

CANLI = """name: pusula
services:
  pusula:
    image: pusula
    environment:
      NODE_OPTIONS: --max-old-space-size=768
    mem_limit: 1g
  yedek:
    image: alpine
    mem_limit: 256m
"""


class AyarKontrol(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, 'pusula-is-takip', 'deploy'))
        os.makedirs(os.path.join(self.d, 'emanet', 'kurulum'))
        open(os.path.join(self.d, 'pusula-is-takip', 'deploy', 'docker-compose.ortak.yml'), 'w').write(CANLI)
        open(os.path.join(self.d, 'emanet', 'kurulum', 'compose.yml'), 'w').write('services:\n  emanet:\n    mem_limit: "768m"\n')

    def test_pusula_eski_ayari_yakalanir(self):
        # 9 Aralık: test 512m ve NODE_OPTIONS'sız, canlı 1g + 768
        fark, _ = ak.denetle({'pusula': {'depo': 'ysfdurak/pusula-is-takip', 'kap': 'pusula', 'mem': '512m', 'env': {}}}, self.d)
        self.assertEqual(len(fark), 2, fark)
        self.assertIn('bellek', fark[0])
        self.assertIn('Node yığını', fark[1])

    def test_ayni_ayar_temiz(self):
        k = {'depo': 'ysfdurak/pusula-is-takip', 'kap': 'pusula', 'mem': '1g', 'env': {'NODE_OPTIONS': '--max-old-space-size=768'}}
        self.assertEqual(ak.denetle({'pusula': k}, self.d), ([], []))

    def test_kurum_kaydi_kurulum_dosyasina_bakar(self):
        fark, ok = ak.denetle({'emanet-kurum': {'depo': 'ysfdurak/emanet', 'kap': 'emanet', 'mem': '512m'}}, self.d)
        self.assertEqual(ok, [])
        self.assertIn('kurulum/compose.yml', fark[0])

    def test_dosya_yoksa_okunamadi_fark_degil(self):
        fark, ok = ak.denetle({'x': {'depo': 'ysfdurak/yok', 'mem': '1g'}}, self.d)
        self.assertEqual(fark, [])
        self.assertEqual(len(ok), 1)

    def test_birim_cevirme(self):
        self.assertEqual([ak.mb('1g'), ak.mb('768m'), ak.mb('2G'), ak.mb('512M')], [1024, 768, 2048, 512])


class TohumVeKapasite(unittest.TestCase):
    """20 Aralık 2026: nabiz-kurum tohumu kişi koduyla yazılıydı (K-AKOC), Zimmet demosu DEMO_MAX 5000 ile ölçüldü."""
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, 'nabiz', 'tools'))
        open(os.path.join(self.d, 'nabiz', 'tools', 'yuk-kurum-tohum.mjs'), 'w').write('// tohum\n')
        os.makedirs(os.path.join(self.d, 'zimmet'))
        open(os.path.join(self.d, 'zimmet', '.env.example'), 'w').write('DEMO_MAX=200\n# DEMO_PER_IP_HOUR=5\n')

    def test_kisi_koduyla_tohum_yakalanir(self):
        f = ak.tohum_denetle('nabiz-kurum', {'depo': 'ysfdurak/nabiz', 'kurum_tohum': 'node server/pin.js K-AKOC "$YUK_SEF_PIN"'}, self.d)
        self.assertEqual(len(f), 1)
        self.assertIn('sabit argüman', f[0])

    def test_depoda_olmayan_tohum_betigi_yakalanir(self):
        f = ak.tohum_denetle('kalkan-kurum', {'depo': 'ysfdurak/kalkan', 'kurum_tohum': 'node tools/yuk-kurum-tohum.mjs'}, self.d)
        self.assertIn('depoda yok', f[0])

    def test_ag_aksamasi_betik_yok_sayilmaz_404_sayilir(self):
        """25 Aralık 2026: dört yük testi aynı dakikada başlatıldı, ikisinde plan adımı okuyamadığı tohumu "depoda yok" saydı."""
        import io
        import urllib.error
        from unittest import mock
        k = {'depo': 'ysfdurak/kalkan', 'kurum_tohum': 'node tools/yuk-kurum-tohum.mjs'}
        with mock.patch.object(ak.urllib.request, 'urlopen', side_effect=urllib.error.URLError('zaman aşımı')), mock.patch.object(ak.time, 'sleep'), \
                mock.patch('sys.stdout', new_callable=io.StringIO) as cikti:
            self.assertEqual(ak.tohum_denetle('kalkan-kurum', k, None), [], 'ağ aksaması fark değil')
        self.assertIn('okunamadı', cikti.getvalue())
        yok = urllib.error.HTTPError('u', 404, 'Not Found', {}, None)
        with mock.patch.object(ak.urllib.request, 'urlopen', side_effect=yok), mock.patch.object(ak.time, 'sleep'):
            self.assertIn('depoda yok', ak.tohum_denetle('kalkan-kurum', k, None)[0])

    def test_proje_betigi_ve_degisken_argumani_temiz(self):
        k = {'depo': 'ysfdurak/nabiz', 'kurum_tohum': 'node tools/yuk-kurum-tohum.mjs "$YUK_SEF_PIN"'}
        self.assertEqual(ak.tohum_denetle('nabiz-kurum', k, self.d), [])

    def test_gerekcesiz_kapasite_farki_durdurur_gerekceli_not_olur(self):
        k = {'depo': 'ysfdurak/zimmet', 'env': {'DEMO_MAX': '5000', 'DEMO_PER_IP_HOUR': '100', 'MOD': 'demo'}}
        fark, notlar = ak.kapasite_denetle('zimmet', k, self.d)
        self.assertEqual(len(fark), 2, fark)
        self.assertIn('DEMO_MAX test 5000', fark[0])
        k['ayar_farki'] = {'DEMO_MAX': 'demo alanı', 'DEMO_PER_IP_HOUR': 'tek IP'}
        fark, notlar = ak.kapasite_denetle('zimmet', k, self.d)
        self.assertEqual((len(fark), len(notlar)), (0, 2))

    def test_kisi_araligi_sanal_kullanicidan_kucukse_durdurur(self):
        """26 Aralık 2026: zimmet-kurum 600 sicille 1000 sanal kullanıcı; aynı teslim iki kez iade edildi (409/403)."""
        f = ak.kisi_denetle('zimmet-kurum', {'kisi': 'sicil=20001-20600'}, 1000)
        self.assertEqual(len(f), 1)
        self.assertIn('600 kişi', f[0])
        self.assertEqual(ak.kisi_denetle('zimmet-kurum', {'kisi': 'sicil=20001-21000'}, 1000), [])
        self.assertIn('biçiminde değil', ak.kisi_denetle('x', {'kisi': 'sicil=21000-20001'}, 10)[0])
        self.assertEqual(ak.kisi_denetle('x', {}, 1000), [])

    def test_kayitli_projelerde_kisi_araligi_yetiyor(self):
        proj = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeler.json')))['projeler']
        self.assertEqual([f for a, k in proj.items() for f in ak.kisi_denetle(a, k, 1000)], [])

    def test_calistir_kisi_araligini_tohuma_verir(self):
        metin = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calistir.sh'), encoding='utf-8').read()
        self.assertIn('"YUK_KISI": p["kisi"]', metin)

    def test_kayitli_projelerde_kisi_kodlu_tohum_yok(self):
        proj = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeler.json')))['projeler']
        kotu = [a for a, k in proj.items() if k.get('kurum_tohum') and not ak.TOHUM_BICIMI.match(k['kurum_tohum'])]
        self.assertEqual(kotu, [])


if __name__ == '__main__':
    unittest.main()


class McpKatmani(unittest.TestCase):
    """MCP turu, 19 Aralık 2026: gece yük testi hiçbir projede MCP ucuna istek atmıyordu."""
    def test_mcpli_her_demo_projesinde_mcp_yuku_ya_da_gerekceli_muafiyet(self):
        kok = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
        env = json.load(open(os.path.join(kok, 'araclar/portfoy/envanter.json')))['depolar']
        proj = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeler.json')))['projeler']
        eksik = [k for k, v in proj.items() if not k.endswith('-kurum') and 'MCP' in env.get(v['depo'].split('/')[1], {}).get('surumler', [])
                 and not v.get('mcp') and not v.get('mcp_muaf')]
        self.assertEqual(eksik, [], 'MCP sürümü olan projeye projeler.json\'da "mcp" (araçlar) ya da gerekçeli "mcp_muaf" yaz')
        for k, v in proj.items():
            if v.get('mcp'):
                self.assertTrue(v['mcp'].get('araclar'), k)


class McpHataOrani(unittest.TestCase):
    """Termin, 20 Aralık 2026: araç listesi geçersizdi, çağrıların %48'i hata döndü, iş yeşil bitti."""

    def ozet(self, oran):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, "termin"))
            json.dump({"metrics": {"mcp_hata": {"value": oran}, "http_reqs": {"count": 100}}}, open(os.path.join(t, "termin", "mcp.json"), "w"))
            burasi = os.path.dirname(os.path.abspath(__file__))
            ort = {**os.environ, "SONUC": t, "BURASI": burasi, "KIP": "tek", "HEDEF": "termin", "ACIK": "termin", "YUKLU": "termin", "ONEK": "yuk-"}
            subprocess.run([sys.executable, os.path.join(burasi, "ozet.py")], env=ort, check=True, capture_output=True)
            return os.path.exists(os.path.join(t, "gecersiz-termin-mcp.txt")), open(os.path.join(t, "ozet.md"), encoding="utf-8").read()

    def test_yuksek_hata_olcumu_gecersiz_sayar(self):
        isaret, metin = self.ozet(0.4773)
        self.assertTrue(isaret)
        self.assertIn("GEÇERSİZ ÖLÇÜM · termin MCP", metin)

    def test_az_hata_gecer(self):
        self.assertFalse(self.ozet(0.01)[0])


class YukteHata(unittest.TestCase):
    """Emanet kurum, 21 Aralık 2026: isteklerin %11'i hata verdi, gece işi yeşil bitti."""

    def isaretler(self, oran, kullanici=1000, proje="termin", agir=0, p95=2, uclar=None, hedef="termin", kip="komsu", ajan="rapor", io_full=None):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, proje))
            if io_full is not None:
                open(os.path.join(t, "baski.csv"), "w").write("zaman,cpu_some10,mem_some10,mem_full10,io_some10,io_full10,dirty_mb,writeback_mb,file_mb,anon_mb\n"
                                                             f"1,0.1,0,0,1.0,1.0,0,0,50,200\n2,0.2,0,0,{io_full},{io_full},20,0,120,317\n")
            os.mkdir(os.path.join(t, "ajan"))
            json.dump({"kullanici": kullanici, "istek": 1000, "p50_ms": 1, "p95_ms": p95, "p99_ms": p95 + 1, "hata": int(oran * 1000), "hata_orani": oran, "uclar": uclar or {}},
                      open(os.path.join(t, proje, "oynat.json"), "w"))
            if ajan == "rapor":
                json.dump({"bulgu": agir, "agir": agir, "gecen": 1, "bulgular": []}, open(os.path.join(t, "ajan", "rapor.json"), "w"))
            elif ajan == "cokmus":   # ajan başladı (ajan.txt var) ama rapor yazmadan düştü
                open(os.path.join(t, "ajan.txt"), "w").write("geçti   (x) y\nTimeoutError: page.waitForSelector: Timeout 45000ms exceeded.\n")
            burasi = os.path.dirname(os.path.abspath(__file__))
            ort = {**os.environ, "SONUC": t, "BURASI": burasi, "KIP": kip, "HEDEF": hedef, "ACIK": proje, "YUKLU": proje, "ONEK": "yuk-"}
            subprocess.run([sys.executable, os.path.join(burasi, "ozet.py")], env=ort, check=True, capture_output=True)
            return sorted(f for f in os.listdir(t) if f.startswith("hatali-"))

    def test_hedefte_yuzde_birden_cok_hata_kirmizi(self):
        self.assertEqual(self.isaretler(0.111), ["hatali-termin.txt"])
        self.assertEqual(self.isaretler(0.0035), [])

    def test_komsu_ve_zorlama_denemesi_sayilmaz(self):
        self.assertEqual(self.isaretler(0.111, proje="nabiz"), [])
        self.assertEqual(self.isaretler(0.111, kullanici=3000), [])

    def test_ajanin_agir_bulgusu_kirmizi(self):
        self.assertEqual(self.isaretler(0, agir=1), ["hatali-termin-ajan.txt"])

    def test_ajan_rapor_yazmadan_coktuyse_kirmizi(self):
        """Pusula, 24 Aralık 2026: ajan telefon personasında çöktü, gece işi "özet yok" satırıyla yeşil bitti."""
        self.assertEqual(self.isaretler(0, ajan="cokmus"), ["hatali-termin-ajan.txt"])
        self.assertEqual(self.isaretler(0, ajan="yok"), [], "ajan hiç istenmediyse (ajan.txt yok) işaret yok")

    def test_p95_esigi_asilinca_kirmizi(self):
        """Emanet komşu, 22-23 Aralık 2026: p95 3-5 sn sürdü, hata 0 olduğu için gece işi yeşil bitti."""
        self.assertEqual(self.isaretler(0, p95=3089), ["hatali-termin.txt"])
        self.assertEqual(self.isaretler(0, p95=800), [])
        self.assertEqual(self.isaretler(0, p95=3089, proje="nabiz"), [], "komşunun yavaşlığı hedefin işini kırmızı yapmaz")

    def test_alan_siniri_testte_buyuk_projenin_komsu_yavasligi_not_olur(self):
        """Sabah kontrolünün K2 kuralı: demo alanı/ziyaretçi sınırı canlıdan büyük tutulan projenin komşu kipindeki yavaşlık
        canlıda olmayan yüktür (Emanet demo komşu, 24 Aralık 2026: 5 sn; tek 72 ms, kurum komşu 96 ms). Tek kip ve kurum kaydı
        yine kırmızı yapar."""
        yavas = dict(p95=5077)
        self.assertEqual(self.isaretler(0, proje="emanet", hedef="emanet", **yavas), [])
        self.assertEqual(self.isaretler(0, proje="emanet", hedef="emanet", kip="tek", **yavas), ["hatali-emanet.txt"])
        self.assertEqual(self.isaretler(0, proje="emanet-kurum", hedef="emanet-kurum", **yavas), ["hatali-emanet-kurum.txt"])

    def test_alan_siniri_testte_buyuk_projenin_komsu_asiri_yuk_hatasi_not_olur(self):
        """Zimmet demo komşu, 27 Aralık 2026: kiosk 130 ({"0"}), iade 72 ({"0": 21, "409": 51}), teslim 63 ({"0"}); aynı gece tek kip
        12 ms 0 hata, kurum temiz. Canlıda DEMO_MAX 200 = bellekteki alan sayısı. Başka kod, sistematik hata, tek kip ve kurum
        kaydı kırmızı kalır."""
        asiri = {"GET /api/kiosk": {"n": 9000, "p50_ms": 1, "p95_ms": 2, "hata": {"0": 130}, "ret": 0},
                 "POST /api/iade": {"n": 4000, "p50_ms": 1, "p95_ms": 2, "hata": {"0": 21, "409": 51}, "ret": 0}}
        self.assertEqual(self.isaretler(0.001, proje="zimmet", hedef="zimmet", uclar=asiri), [])
        self.assertEqual(self.isaretler(0.001, proje="zimmet", hedef="zimmet", uclar=asiri, kip="tek"), ["hatali-zimmet.txt"])
        self.assertEqual(self.isaretler(0.001, proje="zimmet-kurum", hedef="zimmet-kurum", uclar=asiri), ["hatali-zimmet-kurum.txt"])
        bes = {"POST /api/iade": {"n": 4000, "p50_ms": 1, "p95_ms": 2, "hata": {"500": 80}, "ret": 0}}
        self.assertEqual(self.isaretler(0.001, proje="zimmet", hedef="zimmet", uclar=bes), ["hatali-zimmet.txt"], "5xx test ayarıyla açıklanmaz")
        yari = {"GET /api/kiosk": {"n": 9000, "p50_ms": 1, "p95_ms": 2, "hata": {"0": 600}, "ret": 0}}
        self.assertEqual(self.isaretler(0.001, proje="zimmet", hedef="zimmet", uclar=yari), ["hatali-zimmet.txt"], "sistematik hata kırmızı kalır")
        self.assertEqual(self.isaretler(0.001, proje="termin", hedef="termin", uclar=asiri), ["hatali-termin.txt"], "alan sınırı farkı olmayan proje")

    def test_tek_kipte_disk_beklemesi_kirmizi(self):
        """Zimmet, 25 Aralık 2026: aynı kod bir koşuda p95 24 ms (io_full 6), ötekinde 700 ms (24). Kalkan tek kip 24 Aralık:
        io_full 28, p95 232 ms, iş yeşildi. Sağlıklı tek kip koşularında en çok 6-8."""
        self.assertEqual(self.isaretler(0, kip="tek", io_full=23.8), ["hatali-termin.txt"])
        self.assertEqual(self.isaretler(0, kip="tek", io_full=17.7), ["hatali-termin.txt"], "p95 eşik altında ama sınırda (Zimmet, olay döngüsü 0,9 sn)")
        self.assertEqual(self.isaretler(0, kip="tek", io_full=8.1), [], "sağlıklı koşu (Kalkan düzeltmeden sonra 6-8) kırmızı değil")
        self.assertEqual(self.isaretler(0, kip="tek"), [], "baskı kaydı yoksa (eski koşu) işaret yok")
        self.assertEqual(self.isaretler(0, io_full=31.5), [], "komşu kipinde disk paylaşılır: not olur, kırmızı değil")

    def test_esik_alti_sistematik_hata_kirmizi(self):
        """Nabız kurum, 17-23 Aralık 2026: açılışta 1000/1000 kullanıcıya 401 (%0,6), yedi gece eşik altında kaldı."""
        uc = {"GET /v1/baslangic": {"n": 1000, "p50_ms": 1, "p95_ms": 2, "hata": {"401": 1000}, "ret": 0}}
        self.assertEqual(self.isaretler(0.006, uclar=uc), ["hatali-termin.txt"])
        daginik = {"POST /api/kaydet": {"n": 900, "p50_ms": 1, "p95_ms": 2, "hata": {"400": 31}, "ret": 0}}
        self.assertEqual(self.isaretler(0.0003, uclar=daginik), [], "birkaç kullanıcıya düşen rastgele hata sistematik değildir")

    def test_kullanicilarin_yuzde_besine_dusen_hata_kirmizi(self):
        """Diyalog, 24 Aralık 2026: ilk soruda 223/1000 kullanıcıya 404 (%0,13). "Yarısından çoğu" eşiğinin altında kalıyordu."""
        uc = {"POST /api/oturum/soru": {"n": 21000, "p50_ms": 1, "p95_ms": 2, "hata": {"404": 223}, "ret": 0}}
        self.assertEqual(self.isaretler(0.0013, uclar=uc), ["hatali-termin.txt"])
        az = {"POST /api/oturum/devam": {"n": 900, "p50_ms": 1, "p95_ms": 2, "hata": {"404": 9}, "ret": 0}}
        self.assertEqual(self.isaretler(0.0001, uclar=az), [], "on kullanıcıdan azına düşen hata gürültü sayılır")

    def test_calistir_isareti_okuyup_kirmizi_biter(self):
        kaynak = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calistir.sh"), encoding="utf-8").read()
        self.assertIn('if [ -n "$GECERSIZ$HATALI" ]; then exit 1; fi', kaynak)


class DusenAdim(unittest.TestCase):
    """Nabız "etiket_ac", Aralık 2026: tarayıcı kaydında her gece düştü, yalnız ::warning:: basıldı, iş yeşil kaldı."""
    def kos(self, dusen, kip):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, "nabiz"))
            json.dump({"kullanici": 1000, "istek": 1000, "p50_ms": 1, "p95_ms": 2, "p99_ms": 3, "hata": 0, "hata_orani": 0, "uclar": {}}, open(os.path.join(t, "nabiz", "oynat.json"), "w"))
            json.dump({"kullanici": 12, "adim_sayisi": 180, "basarisiz": dusen}, open(os.path.join(t, "nabiz", "tarayici.json"), "w"))
            burasi = os.path.dirname(os.path.abspath(__file__))
            ort = {**os.environ, "SONUC": t, "BURASI": burasi, "KIP": kip, "HEDEF": "nabiz", "ACIK": "nabiz", "YUKLU": "nabiz", "ONEK": "yuk-"}
            subprocess.run([sys.executable, os.path.join(burasi, "ozet.py")], env=ort, check=True, capture_output=True)
            return os.path.exists(os.path.join(t, "hatali-nabiz.txt"))

    def test_tek_kipte_tekrarlayan_adim_kirmizi(self):
        self.assertTrue(self.kos({"etiket_ac": 2}, "tek"))
        self.assertFalse(self.kos({"etiket_ac": 1}, "tek"), "tek düşüş gürültü olabilir")
        self.assertFalse(self.kos({"etiket_ac": 5}, "komsu"), "komşu yükünde zaman aşımı olabilir; tek kip karar verir")
        self.assertFalse(self.kos({}, "tek"))


class DalZorla(unittest.TestCase):
    """Duman testi olasılıklı dalları şansa bırakmaz (30 Aralık 2026)."""
    def test_zorlamali_turlar_dallari_belirler_secimi_bozmaz(self):
        import importlib.util
        import random
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "senaryo_duman.py")
        try:
            s = importlib.util.spec_from_file_location("senaryo_duman", yol)
            m = importlib.util.module_from_spec(s)
            s.loader.exec_module(m)
        except ModuleNotFoundError:
            self.skipTest("playwright yok")
        asil = random.random
        degerler = [d for _, d in m.ZORLAMALI]
        with m.dal_zorla(min(degerler)):
            self.assertTrue(random.random() < 0.01)
            self.assertEqual({random.choice("ab") for _ in range(60)}, {"a", "b"})
        with m.dal_zorla(max(degerler)):
            self.assertFalse(random.random() < 0.99)
        self.assertIs(random.random, asil)


class SifirAdim(unittest.TestCase):
    """Nabız kurum, 24 Aralık 2026: kayıtta senaryo hiç adım atamadı (kişi listesi boş), ölçüm yalnız açılış isteklerinden
    oluştu ve geçerli sayıldı. Eski ozet.py'de kırmızı."""
    def gecersiz(self, adim, p="nabiz"):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, p))
            har = {"log": {"entries": [{"request": {"url": "http://127.0.0.1:1/"}}, {"request": {"url": "http://127.0.0.1:1/v1/baslangic"}}]}}
            json.dump(har, open(os.path.join(t, p, "yuk-operator.har"), "w"))
            json.dump({"kullanici": 12, "adim_sayisi": adim}, open(os.path.join(t, p, "tarayici.json"), "w"))
            burasi = os.path.dirname(os.path.abspath(__file__))
            ort = {**os.environ, "SONUC": t, "BURASI": burasi, "KIP": "tek", "HEDEF": p, "ACIK": p, "YUKLU": p, "ONEK": "yuk-"}
            subprocess.run([sys.executable, os.path.join(burasi, "ozet.py")], env=ort, check=True, capture_output=True)
            return os.path.exists(os.path.join(t, f"gecersiz-{p}.txt")), open(os.path.join(t, "ozet.md"), encoding="utf-8").read()

    def test_sifir_adim_gecersiz(self):
        isaret, metin = self.gecersiz(0)
        self.assertTrue(isaret)
        self.assertIn("0 adım", metin)
        self.assertFalse(self.gecersiz(181)[0])


class KosuAdi(unittest.TestCase):
    """24 Aralık 2026: koşu adı denenen dalı taşır (pr.sh yük kapısı okur) ve yalnız dalsız, tam hedefli koşu gece koşusu sayılır
    (yedek zamanlanmış koşuyu yalnız o susturur). Varsayılan hedef listesi değişip koşu adındaki kopya unutulursa her gece
    koşusu "deneme" sanılır."""
    def test_kosu_adindaki_varsayilan_hedefler_is_akisiyla_ayni(self):
        import re
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", ".github", "workflows", "ortak-yuk-testi.yml")
        if not os.path.exists(yol):
            self.skipTest("yalnız ysfdurak.com deposunda")
        s = open(yol, encoding="utf-8").read()
        varsayilan = re.search(r"hedefler:\n\s+description:[^\n]*\n\s+default: '([^']+)'", s).group(1)
        self.assertIn(f"inputs.hedefler != '{varsayilan}'", re.search(r"^run-name: .*$", s, re.M).group(0))
        self.assertIn('select(.display_title == "ortak-yuk-testi")', s, "yedeği yalnız gece koşusu susturmalı")


class Dallar(unittest.TestCase):
    """calistir.sh dal_bul: "emanet=dal" aynı depodan açılan emanet-kurum kaydına da uygulanır (21 Aralık 2026: kurum
    kaydı sessizce ana dalla ölçülmüştü)."""
    def bul(self, dallar, kayit, depo):
        import re, subprocess
        kaynak = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calistir.sh'), encoding='utf-8').read()
        fonk = re.search(r'^dal_bul\(\) \{.*?^\}', kaynak, re.S | re.M).group(0)
        return subprocess.run(['bash', '-c', fonk + '\ndal_bul "$1" "$2"', '_', kayit, depo], env={**os.environ, 'DALLAR': dallar},
                              capture_output=True, text=True, check=True).stdout.strip()

    def test_depo_adi_kurum_kaydina_da_uygulanir(self):
        self.assertEqual(self.bul('emanet=duzeltme', 'emanet-kurum', 'ysfdurak/emanet'), 'duzeltme')
        self.assertEqual(self.bul('emanet=duzeltme', 'emanet', 'ysfdurak/emanet'), 'duzeltme')

    def test_kayit_adi_onceliklidir_ve_baskasi_etkilenmez(self):
        self.assertEqual(self.bul('emanet=a,emanet-kurum=b', 'emanet-kurum', 'ysfdurak/emanet'), 'b')
        self.assertEqual(self.bul('emanet=a', 'kalkan', 'ysfdurak/kalkan'), '')
        self.assertEqual(self.bul('', 'emanet-kurum', 'ysfdurak/emanet'), '')


class KayitOrtami(unittest.TestCase):
    """23-24 Aralık 2026: calistir.sh kayıt döngüsünde her projenin kayit_env'ini ana kabukta export ediyordu; değişken
    sonraki projelere taşındı. kalkan-kurum'un YUK_KURUM_PAROLA'sı komşu kalkan ve zimmet demo senaryolarını kurum yoluna
    soktu, nabiz-kurum'un YUK_SITE_SIFRESI'si nabiz demoyu (#sifre bekledi): üçü de 0 adım, GEÇERSİZ ÖLÇÜM. Eski
    calistir.sh'de kırmızı."""
    KAYNAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calistir.sh")

    def sira(self, kayitlar):
        """kayit_ortami'yi sırayla AYNI kabukta (alt kabuksuz, en kötü durum) değerlendirir; her adımdaki YUK_ ortamını döndürür."""
        import re
        kaynak = open(self.KAYNAK, encoding="utf-8").read()
        q = re.search(r"^q\(\) \{.*?\}$", kaynak, re.M).group(0)
        fonk = re.search(r"^kayit_ortami\(\) \{.*?^\}", kaynak, re.S | re.M).group(0)
        with tempfile.TemporaryDirectory() as t:
            json.dump({"projeler": {
                "kalkan": {"senaryo": "tests/yuk/senaryo.py"},
                "kalkan-kurum": {"senaryo": "tests/yuk/senaryo.py", "kayit_env": {"YUK_KURUM_PAROLA": "p a'rola", "YUK_BILDIRIM_KODU": "k"}},
                "nabiz-kurum": {"senaryo": "tests/yuk/senaryo.py", "kayit_env": {"YUK_SITE_SIFRESI": "s"}},
            }}, open(os.path.join(t, "projeler.json"), "w"))
            betik = q + "\n" + fonk + '\nfor p in "$@"; do eval "$(kayit_ortami "$p")"; echo "== $p"; env | grep "^YUK_" | sort; done'
            cikti = subprocess.run(["bash", "-c", betik, "_", *kayitlar], env={**os.environ, "BURASI": t, "YUK_KURUM_PAROLA": "disaridan"},
                                   capture_output=True, text=True, check=True).stdout
        sonuc = {}
        for parca in cikti.split("== ")[1:]:
            ad, *satirlar = parca.strip().split("\n")
            sonuc.setdefault(ad, []).append(dict(s.split("=", 1) for s in satirlar if s))
        return sonuc

    def test_kurum_degiskeni_komsu_senaryoya_gecmez(self):
        s = self.sira(["kalkan-kurum", "kalkan", "nabiz-kurum", "kalkan-kurum"])
        self.assertEqual(s["kalkan-kurum"][0], {"YUK_KURUM_PAROLA": "p a'rola", "YUK_BILDIRIM_KODU": "k"})
        self.assertEqual(s["kalkan"][0], {}, "demo senaryosu kurum değişkeni görmemeli (dışarıdan gelen de kaldırılır)")
        self.assertEqual(s["nabiz-kurum"][0], {"YUK_SITE_SIFRESI": "s"})
        self.assertEqual(s["kalkan-kurum"][1], {"YUK_KURUM_PAROLA": "p a'rola", "YUK_BILDIRIM_KODU": "k"})

    def test_calistir_kayit_env_yalniz_kayit_ortamiyla_ve_alt_kabukta_verir(self):
        import re
        kaynak = open(self.KAYNAK, encoding="utf-8").read()
        govde = re.sub(r"^kayit_ortami\(\) \{.*?^\}", "", kaynak, flags=re.S | re.M)
        export_satiri = [s for s in govde.splitlines() if "kayit_env" in s and "export" in s]
        self.assertEqual(export_satiri, [], "kayit_env yalnız kayit_ortami ile verilir")
        cagri = re.findall(r"^\s*(.*)eval \"\$\(kayit_ortami ", govde, re.M)
        self.assertGreaterEqual(len(cagri), 2, "kayıt ve ajan kayit_ortami kullanmalı")
        self.assertTrue(all(c.strip() == "(" for c in cagri), f"kayit_ortami alt kabukta açılmalı: {cagri}")


class KipAcikcaYazilir(unittest.TestCase):
    """26 Aralık 2026: beş sunucu projesi kip ayarı yazılmayınca demo açılıyordu; varsayılan kaldırıldı, uygulama kipsiz
    başlamıyor. Yük testi kabı ortamını bu dosyadan alır: kipi yazmayan kayıt gece testini "kap açılmadı" diye düşürür."""
    def test_demo_anahtari_olan_her_projenin_her_yuk_kaydi_kipi_yazar(self):
        kok = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
        sys.path.insert(0, os.path.join(kok, 'araclar', 'kurulum'))
        import sunucu_kit_uret as kit
        proj = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeler.json')))['projeler']
        eksik = [f"{ad}: env içinde {kit.DEMO_ANAHTARI[k['depo'].split('/')[-1]]} yok" for ad, k in proj.items()
                 if k['depo'].split('/')[-1] in kit.DEMO_ANAHTARI and kit.DEMO_ANAHTARI[k['depo'].split('/')[-1]] not in k.get('env', {})]
        self.assertEqual(eksik, [])
        # Bağımlı olarak açılan kap da kendi kaydının ortamıyla açılır (Nabız → Arıza Defteri): ayrıca bakmak gerekmez.
        kurum = {ad: k['env'][kit.DEMO_ANAHTARI[k['depo'].split('/')[-1]]] for ad, k in proj.items()
                 if ad.endswith('-kurum') and k['depo'].split('/')[-1] in kit.DEMO_ANAHTARI}
        for ad, deger in kurum.items():
            self.assertEqual(deger, kit.KURUM[kit.DEMO_ANAHTARI[proj[ad]['depo'].split('/')[-1]]], f'{ad}: kurum kaydı kurum kipinde değil')
