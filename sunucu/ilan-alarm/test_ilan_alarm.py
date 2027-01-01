"""İlan alarmı testleri: kurgusal ilanlar ve sahte HTTP ile (Upwork'e ve ntfy'a bağlanmaz).
İlanlar Aralık 2026'da elle değerlendirilen gerçek ilanların kalıbında yazıldı; beklenen kararlar o değerlendirmelerle aynı.
  python3 -m unittest sunucu/ilan-alarm/test_ilan_alarm.py
"""
import datetime as dt
import importlib.util
import json
import os
import tempfile
import unittest

_yol = os.path.join(os.path.dirname(__file__), 'ilan_alarm.py')
_spec = importlib.util.spec_from_file_location('ilan_alarm', _yol)
ia = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ia)

AN = dt.datetime(2027, 1, 1, 12, 0, tzinfo=dt.timezone.utc)


def ilan(iid='1', baslik='', aciklama='', saat_once=1, teklif=5, seviye='INTERMEDIATE', calisma='Less than 30 hrs/week',
         saatlik=None, sabit=None, dogrulama='VERIFIED', harcama=5000, alim=10):
    return {
        'id': iid, 'title': baslik, 'description': aciklama, 'ciphertext': f'~02{iid}',
        'publishedDateTime': (AN - dt.timedelta(hours=saat_once)).isoformat().replace('+00:00', 'Z'),
        'totalApplicants': teklif, 'experienceLevel': seviye, 'engagement': calisma,
        'hourlyBudgetMin': {'rawValue': str(saatlik[0])} if saatlik else None,
        'hourlyBudgetMax': {'rawValue': str(saatlik[1])} if saatlik else None,
        'amount': {'rawValue': str(sabit)} if sabit is not None else None,
        'client': {'verificationStatus': dogrulama, 'totalSpent': {'rawValue': str(harcama)}, 'totalHires': alim},
    }


UYGUN = ilan('u1', 'Power BI dashboard for warehouse inventory KPIs',
             'We need a Power BI dashboard from our Excel inventory exports. Power Query cleaning, stock level KPIs.', saatlik=(20, 35))


class Degerlendirme(unittest.TestCase):
    def karar(self, i):
        return ia.degerlendir(i, AN)

    def test_uygun_ilan_bildirilir(self):
        uy, puan, neden = self.karar(UYGUN)
        self.assertTrue(uy, neden)
        self.assertGreaterEqual(puan, ia.YUKSEK_ONCELIK)

    def test_kalabalik_ilan(self):  # "Data Analyst Needed for Power BI Dashboards" (20-50 teklif, 1 saatte)
        self.assertEqual(self.karar(ilan('k', 'Power BI dashboards and data cleaning', teklif=35, sabit=250))[2], '35 teklif')

    def test_eski_ilan(self):
        self.assertEqual(self.karar(ilan('e', 'Power BI dashboard', saat_once=30, saatlik=(20, 30)))[2], 'eski')

    def test_dusuk_saatlik(self):  # "Import logistics analyst" ($5-10/sa)
        self.assertIn('saatlik', self.karar(ilan('s', 'Import logistics analyst', 'warehouse shipments', saatlik=(5, 10)))[2])

    def test_dusuk_sabit(self):  # 126 sayfa belge işi, 50 $ altı
        self.assertIn('sabit', self.karar(ilan('b', 'Excel report fix', 'excel dashboard', sabit=20))[2])

    def test_expert_ve_tam_zaman(self):
        self.assertEqual(self.karar(ilan('x', 'Power BI expert', seviye='EXPERT', saatlik=(90, 150)))[2], 'Expert seviye')
        self.assertIn('30', self.karar(ilan('t', 'Warehouse Excel analyst', calisma='More than 30 hrs/week', saatlik=(20, 30)))[2])

    def test_dogrulanmamis_odeme(self):
        self.assertEqual(self.karar(ilan('d', 'Excel VBA automation', dogrulama='UNVERIFIED', saatlik=(20, 30)))[2], 'ödeme doğrulanmamış')

    def test_ise_alim_basina_harcama(self):
        self.assertIn('harcama', self.karar(ilan('h', 'Excel dashboard', harcama=300, alim=10, saatlik=(20, 30)))[2])

    def test_yasak_metinler(self):
        ornek = {
            'video call': 'Power BI dashboard. You will join a weekly Zoom call with our team.',
            'data entry': 'Data entry in Excel, 900 entries.',
            'no ai': 'Excel dashboard. No AI please, proposals written by ChatGPT will be rejected.',
            'koordinatör': 'Logistics coordinator for warehouse shipments in Excel.',
        }
        for ad, metin in ornek.items():
            with self.subTest(ad):
                self.assertFalse(self.karar(ilan(ad, 'Excel job', metin, saatlik=(20, 30)))[0])

    def test_alan_disi_dusuk_puan(self):  # "Lodging feasibility", "Churn modeling"
        uy, puan, neden = self.karar(ilan('f', 'Hotel feasibility consultant', 'lender-grade market study', saatlik=(90, 150)))
        self.assertFalse(uy)
        self.assertLess(puan, ia.BILDIRIM_ESIGI)

    def test_eksik_alanlar_elemez(self):  # API bazı alanları null döndürebiliyor
        i = dict(UYGUN, totalApplicants=None, client=None, amount=None, hourlyBudgetMax=None, publishedDateTime=None)
        self.assertTrue(self.karar(i)[0])


class Ozet(unittest.TestCase):
    def test_ozet_ve_adres(self):
        s = ia.ozet(UYGUN, 80, AN)
        self.assertIn('5 teklif', s)
        self.assertIn('$20–35/sa', s)
        self.assertIn('60 dk', s.replace('1 sa önce', '60 dk'))
        self.assertEqual(ia.ilan_adresi(UYGUN), 'https://www.upwork.com/jobs/~02u1')

    def test_ozette_ilan_metni_yok(self):  # Upwork API şartı: içerik üçüncü tarafa aktarılmaz
        self.assertNotIn('Power Query cleaning', ia.ozet(UYGUN, 80, AN))


class Kod(unittest.TestCase):
    def test_kod_ayikla(self):
        self.assertEqual(ia.kod_ayikla('https://ilan-alarm.ysfdurak.com/callback?code=abc123&state=x'), 'abc123')
        self.assertEqual(ia.kod_ayikla('  abc123 \n'), 'abc123')
        self.assertEqual(ia.kod_ayikla('https://ilan-alarm.ysfdurak.com/callback?error=denied'), '')


class Calisma(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        ia.KOK = self.tmp.name
        os.environ.update({'ILAN_CLIENT_ID': 'id', 'ILAN_CLIENT_SECRET': 'gizli', 'ILAN_REDIRECT_URI': 'https://x/callback',
                           'ILAN_NTFY_URL': 'https://ntfy.sh/ysf-ilan-deneme', 'ILAN_ARAMALAR': 'power bi|warehouse'})
        self.giden = []
        self.istekler = []

    def tearDown(self):
        self.tmp.cleanup()

    def sahte(self, ilanlar, token_hatasi=False, graphql_hatasi=False):
        def istek(url, veri=None, basliklar=None, form=False):
            self.istekler.append((url, veri, basliklar))
            if url == ia.TOKEN_URL:
                if token_hatasi:
                    raise RuntimeError('HTTP 400 token: invalid_grant')
                return {'access_token': 'yeni', 'refresh_token': 'r2', 'expires_in': 86400}
            if graphql_hatasi:
                return {'errors': [{'message': 'The client or authentication token doesn\'t have enough oauth2 permissions'}]}
            return {'data': {'marketplaceJobPostingsSearch': {'edges': [{'node': i} for i in ilanlar]}}}
        return istek

    def gonder(self, url, veri):
        self.giden.append((url, veri))

    def token(self, bitis_saat=5):
        ia.yaz_json('token.json', {'access_token': 'eski', 'refresh_token': 'r1',
                                   'bitis': (AN + dt.timedelta(hours=bitis_saat)).isoformat(), 'yenileme': AN.isoformat()})

    def test_uygun_ilan_bir_kez_bildirilir(self):
        self.token()
        kalabalik = ilan('k', 'Power BI dashboard', teklif=40, saatlik=(20, 30))
        istek = self.sahte([UYGUN, kalabalik])
        self.assertEqual(ia.calis(istek, self.gonder, an=AN), 0)
        self.assertEqual(len(self.giden), 1)
        url, veri = self.giden[0]
        self.assertEqual(url, 'https://ntfy.sh')
        self.assertEqual(veri['topic'], 'ysf-ilan-deneme')
        self.assertTrue(veri['title'].startswith('%'))
        self.assertEqual(veri['click'], 'https://www.upwork.com/jobs/~02u1')
        self.assertEqual(veri['priority'], 5)
        # İki aramada da aynı ilan gelse de tek bildirim; ikinci çalışmada hiç bildirim yok.
        ia.calis(istek, self.gonder, an=AN + dt.timedelta(minutes=10))
        self.assertEqual(len(self.giden), 1)

    def test_bearer_ve_arama_degiskenleri(self):
        self.token()
        ia.calis(self.sahte([]), self.gonder, an=AN)
        url, veri, basliklar = self.istekler[0]
        self.assertEqual(url, ia.GRAPHQL_URL)
        self.assertEqual(basliklar['Authorization'], 'Bearer eski')
        self.assertEqual(veri['variables']['filtre']['searchExpression_eq'], 'power bi')
        self.assertEqual(veri['variables']['sira'], [{'field': 'RECENCY'}])

    def test_suresi_dolan_token_yenilenir(self):
        self.token(bitis_saat=-1)
        ia.calis(self.sahte([]), self.gonder, an=AN)
        self.assertEqual(self.istekler[0][0], ia.TOKEN_URL)
        self.assertEqual(self.istekler[0][1]['grant_type'], 'refresh_token')
        self.assertEqual(ia.oku_json('token.json', {})['access_token'], 'yeni')
        self.assertEqual(self.istekler[1][2]['Authorization'], 'Bearer yeni')

    def test_yetki_bitince_gunde_bir_uyari(self):
        self.token(bitis_saat=-1)
        istek = self.sahte([], token_hatasi=True)
        self.assertEqual(ia.calis(istek, self.gonder, an=AN), 2)
        ia.calis(istek, self.gonder, an=AN + dt.timedelta(minutes=10))
        self.assertEqual(len(self.giden), 1)
        self.assertIn('izni', self.giden[0][1]['title'])
        ia.calis(istek, self.gonder, an=AN + dt.timedelta(hours=25))
        self.assertEqual(len(self.giden), 2)

    def test_butun_aramalar_hata_verirse_uyari(self):
        self.token()
        self.assertEqual(ia.calis(self.sahte([], graphql_hatasi=True), self.gonder, an=AN), 1)
        self.assertEqual(len(self.giden), 1)
        self.assertIn('arama', self.giden[0][1]['title'])

    def test_kismi_graphql_hatasi_veriyi_kullanir(self):
        self.token()
        def istek(url, veri=None, basliklar=None, form=False):
            return {'data': {'marketplaceJobPostingsSearch': {'edges': [{'node': UYGUN}]}},
                    'errors': [{'message': "field amount declared non null"}]}
        ia.calis(istek, self.gonder, an=AN)
        self.assertEqual(len(self.giden), 1)

    def test_gorulenler_14_gun_sonra_unutulur(self):
        self.token(bitis_saat=24 * 30)
        ia.calis(self.sahte([UYGUN]), self.gonder, an=AN)
        ia.calis(self.sahte([]), self.gonder, an=AN + dt.timedelta(days=15))
        self.assertNotIn('u1', ia.oku_json('gorulen.json', {}))

    def test_dosyalar_yalniz_sahibine_acik(self):
        self.token()
        self.assertEqual(os.stat(os.path.join(ia.KOK, 'token.json')).st_mode & 0o077, 0)

    def test_token_al(self):
        t = ia.token_al('kod1', self.sahte([]))
        self.assertEqual(t['access_token'], 'yeni')
        _, veri, _ = self.istekler[0]
        self.assertEqual(veri['grant_type'], 'authorization_code')
        self.assertEqual(veri['redirect_uri'], 'https://x/callback')

    def test_buyuk_yuk(self):  # 8 arama x 50 ilan, çoğu tekrar; bir çalışma hızlı bitmeli, tekrarlar tek bildirim
        import time
        self.token()
        havuz = [ilan(f'g{n}', f'Power BI warehouse dashboard {n}' if n % 7 == 0 else f'Logo design {n}', saatlik=(20, 30))
                 for n in range(300)]
        sayac = iter(range(10 ** 6))
        def istek(url, veri=None, basliklar=None, form=False):
            b = next(sayac) * 37 % 250
            return {'data': {'marketplaceJobPostingsSearch': {'edges': [{'node': i} for i in havuz[b:b + 50]]}}}
        os.environ['ILAN_ARAMALAR'] = '|'.join(f'k{n}' for n in range(8))
        t = time.perf_counter()
        ia.calis(istek, self.gonder, an=AN)
        self.assertLess(time.perf_counter() - t, 2)
        basliklar = [v['title'] for _, v in self.giden]
        self.assertEqual(len(basliklar), len(set(basliklar)))
        self.assertTrue(all('warehouse' in b for b in basliklar))

    def test_yetki_adresi(self):
        self.assertIn('client_id=id', ia.yetki_adresi())
        self.assertIn('response_type=code', ia.yetki_adresi())


if __name__ == '__main__':
    unittest.main()
