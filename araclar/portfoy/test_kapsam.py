"""kapsam.py testleri: eksik kapsamı yakalıyor mu, muafiyeti doğru uyguluyor mu?

Çalıştırma: python3 -m unittest araclar/portfoy/test_kapsam.py
"""
import ast
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kapsam  # noqa: E402

ENV = json.load(open(os.path.join(kapsam.KOK, 'araclar/portfoy/envanter.json'), encoding='utf-8'))['depolar']


class Kapsam(unittest.TestCase):
    def test_gercek_envanter_listelerle_uyumlu(self):
        # Depo içi bakılmadan (listeler ve envanter) tam kapsam beklenir: yeni bir liste kaydı silinirse kırmızı olur.
        self.assertEqual(kapsam.denetle(ENV, bugun='2026-12-08'), [])

    def test_hesaptaki_yeni_depo_bulgu(self):
        b = kapsam.denetle(ENV, hesap=list(ENV) + ['yeni-proje'], bugun='2026-12-08')
        self.assertIn(('yeni-proje', 'envanter'), {(d, t) for d, t, _ in b})

    def test_listede_olmayan_statik_bulgu(self):
        env = {'deneme': {'tur': ['statik'], 'istemci': 'yok-boyle', 'ajan': 'yok-boyle'}}
        tarama = {t for _, t, _ in kapsam.denetle(env, bugun='2026-12-08', tum_envanter=False)}
        self.assertTrue({'guvenlik', 'olcum', 'istemci', 'ajan'} <= tarama)

    def test_vps_veri_yedek(self):
        env = {'deneme': {'tur': ['vps'], 'istemci': 'kalkan', 'ajan': 'depo', 'yuk': ['kalkan'], 'veri': True, 'yedek_adi': 'yok'}}
        self.assertIn('yedek', {t for _, t, _ in kapsam.denetle(env, bugun='2026-12-08', tum_envanter=False)})

    def test_muafiyet_ve_suresi(self):
        env = {'deneme': {'tur': ['masaustu'], 'muaf': {'guvenlik': {'gerekce': 'x', 'bitis': '2027-01-01'}, 'olcum': {'gerekce': 'x'}}}}
        self.assertEqual(kapsam.denetle(env, bugun='2026-12-08', tum_envanter=False), [])
        b = kapsam.denetle(env, bugun='2027-02-01', tum_envanter=False)
        self.assertTrue(any('süresi' in n for _, _, n in b))
        self.assertIn('guvenlik', {t for _, t, _ in b})

    def test_gerekcesiz_muafiyet(self):
        env = {'deneme': {'tur': ['masaustu'], 'muaf': {'guvenlik': {}, 'olcum': {'gerekce': 'x'}}}}
        self.assertTrue(any('gerekçe' in n for _, _, n in kapsam.denetle(env, bugun='2026-12-08', tum_envanter=False)))

    def test_depo_ici(self):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'deneme'))
        env = {'deneme': {'tur': ['masaustu'], 'muaf': {'guvenlik': {'gerekce': 'x'}, 'olcum': {'gerekce': 'x'}}}}
        t = {t for _, t, _ in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-08', tum_envanter=False)}
        self.assertEqual(t, {'security', 'durum', 'dependabot', 'kurallar'})

    def test_ekran_testi_olmayan_listelenir(self):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'var', 'tests', 'ekran'))
        os.makedirs(os.path.join(d, 'yok'))
        open(os.path.join(d, 'var', 'tests', 'ekran', 'ekran.json'), 'w').close()
        env = {'var': {'tur': ['vps']}, 'yok': {'tur': ['statik']}, 'masa': {'tur': ['masaustu']}}
        self.assertEqual(kapsam.ekran_testsiz(env, d), ['yok'])
        os.makedirs(os.path.join(d, 'var', '.github', 'workflows'))
        open(os.path.join(d, 'var', '.github', 'workflows', 'hoyrat.yml'), 'w').close()
        self.assertEqual(kapsam.hoyratsiz(env, d), ['yok'])
        # Alt projeli depo (Web/tests/ekran) ve test/ klasörü de sayılır; arayüzlü depoda yokluk denetimde bulgudur.
        os.makedirs(os.path.join(d, 'alt', 'Web', 'tests', 'ekran'))
        open(os.path.join(d, 'alt', 'Web', 'tests', 'ekran', 'ekran.json'), 'w').close()
        os.makedirs(os.path.join(d, 'tek', 'test', 'ekran'))
        open(os.path.join(d, 'tek', 'test', 'ekran', 'ekran.json'), 'w').close()
        env.update({'alt': {'tur': ['statik']}, 'tek': {'tur': ['statik']}, 'muaf': {'tur': ['vps'], 'muaf': {'ekran': {'gerekce': 'arayüzü yok'}}}})
        os.makedirs(os.path.join(d, 'muaf'))
        self.assertEqual(kapsam.ekran_testsiz(env, d), ['yok'])
        b = kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-20', tum_envanter=False)
        self.assertEqual(sorted(x for x, t, _ in b if t == 'ekran'), ['yok'])
        self.assertEqual(sorted(x for x, t, _ in b if t == 'hoyrat'), ['alt', 'tek', 'yok'])

    def _arayuzlu(self, ad, dosya=None, muaf=None):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, ad))
        for f in ('SECURITY.md', 'DURUM.md', '.github/dependabot.yml', '.github/workflows/hoyrat.yml'):
            os.makedirs(os.path.dirname(os.path.join(d, ad, f)), exist_ok=True)
            open(os.path.join(d, ad, f), 'w').close()
        open(os.path.join(d, ad, '.github/workflows/portfoy-kurallari.yml'), 'w').write(
            'jobs: { kurallar: { uses: ysfdurak/ysfdurak.com/.github/workflows/portfoy-kurallari.yml@main } }\n')
        if dosya:
            os.makedirs(os.path.dirname(os.path.join(d, ad, dosya)), exist_ok=True)
            open(os.path.join(d, ad, dosya), 'w').close()
        m = {'guvenlik': {'gerekce': 'x'}, 'olcum': {'gerekce': 'x'}, 'istemci': {'gerekce': 'x'}, 'ajan': {'gerekce': 'x'}}
        m.update(muaf or {})
        return d, {ad: {'tur': ['statik'], 'muaf': m}}

    def test_ekran_testsiz_arayuzlu_depo_bulgu(self):
        # 21 Aralık 2026: "ekran testi ayarı yok" 14 projede yalnız listelenip kaldı; artık çıkış 1.
        d, env = self._arayuzlu('deneme')
        b = kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-21', tum_envanter=False)
        self.assertEqual({t for _, t, _ in b}, {'ekran'})

    def test_pr_kurallari_olmayan_depo_bulgu(self):
        # 24 Aralık 2026: ortak kurallar yalnız haftalık, birleştikten sonra koşuyordu.
        d, env = self._arayuzlu('deneme', 'tests/ekran/ekran.json')
        self.assertEqual(kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-24', tum_envanter=False), [])
        os.remove(os.path.join(d, 'deneme', '.github/workflows/portfoy-kurallari.yml'))
        self.assertEqual({t for _, t, _ in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-24', tum_envanter=False)}, {'kurallar'})

    def test_bozma_testi_listesi_ve_haftalik_isi_birlikte_ister(self):
        d, env = self._arayuzlu('deneme')
        os.makedirs(os.path.join(d, 'deneme', 'tests'))
        self.assertEqual(kapsam.bozmasiz(env, d), ['deneme'])
        open(os.path.join(d, 'deneme', 'tests', 'bozma.json'), 'w').close()
        self.assertEqual(kapsam.bozmasiz(env, d), ['deneme'], 'listesi var, haftalık koşusu yok: hiç koşmaz')
        open(os.path.join(d, 'deneme', '.github', 'workflows', 'bozma.yml'), 'w').close()
        self.assertEqual(kapsam.bozmasiz(env, d), [])
        env['belge'] = {'tur': ['belge']}
        os.makedirs(os.path.join(d, 'belge'))
        self.assertEqual(kapsam.bozmasiz(env, d), [])

    def test_hoyratsiz_depo_bulgu(self):
        # 22 Aralık 2026: haftalık hoyrat testi olmayan 19 depo yalnız listeleniyordu.
        d, env = self._arayuzlu('deneme', 'tests/ekran/ekran.json')
        os.remove(os.path.join(d, 'deneme', '.github/workflows/hoyrat.yml'))
        self.assertEqual({t for _, t, _ in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-22', tum_envanter=False)}, {'hoyrat'})
        env['deneme']['muaf']['hoyrat'] = {'gerekce': 'ekranı tek düğme'}
        self.assertEqual(kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-22', tum_envanter=False), [])

    def test_ekran_muafiyeti_gerekceli_suresi_gecmemis(self):
        d, env = self._arayuzlu('deneme', muaf={'ekran': {'gerekce': 'arayüz yeniden yazılıyor', 'bitis': '2027-01-31'}})
        self.assertEqual(kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-21', tum_envanter=False), [])
        # Süre dolunca hem muafiyet hem eksik test bulgu olur.
        b = kapsam.denetle(env, depo_klasoru=d, bugun='2027-02-01', tum_envanter=False)
        self.assertEqual([t for _, t, _ in b], ['ekran', 'ekran'])
        d, env = self._arayuzlu('deneme', muaf={'ekran': {'bitis': '2027-01-31'}})
        self.assertTrue(any('gerekçe' in n for _, _, n in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-21', tum_envanter=False)))

    def test_ekran_alt_klasor_yollari_taninir(self):
        for yol in ('tests/ekran/ekran.json', 'test/ekran/ekran.json', 'testler/ekran/ekran.json',
                    'Web/tests/ekran/ekran.json', 'python/tests/ekran/ekran.json'):
            d, env = self._arayuzlu('deneme', yol)
            self.assertEqual(kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-21', tum_envanter=False), [], yol)
            self.assertEqual(kapsam.ekran_yolu(os.path.join(d, 'deneme')), yol)
        # node_modules içindeki bir paketin ekran.json'u sayılmaz.
        d, env = self._arayuzlu('deneme', 'node_modules/ekran/ekran.json')
        self.assertIn('ekran', {t for _, t, _ in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-21', tum_envanter=False)})

    def test_senaryo_duman_testi_olmayan_listelenir(self):
        d = tempfile.mkdtemp()
        for ad, dosyalar in {'tam': ['senaryo.py', 'senaryo_duman.py'], 'eksik': ['senaryo.py'], 'senaryosuz': []}.items():
            os.makedirs(os.path.join(d, ad, 'tests', 'yuk'))
            for f in dosyalar:
                open(os.path.join(d, ad, 'tests', 'yuk', f), 'w').close()
        env = {'tam': {'tur': ['vps']}, 'eksik': {'tur': ['vps']}, 'senaryosuz': {'tur': ['statik']}, 'klonsuz': {'tur': ['vps']}}
        self.assertEqual(kapsam.senaryo_dumansiz(env, d), ['eksik'])

    def test_sorgu_butcesi_testi_olmayan_sunucu_projesi_listelenir(self):
        d = tempfile.mkdtemp()
        yer = {'node': 'tests/sorgu-butcesi.test.js', 'mjs': 'tests/sorgu-butcesi.test.mjs', 'py': 'tests/test_sorgu_butcesi.py',
               'cjs': 'tests/sorgu-butcesi.integration.cjs', 'alt': 'sunucu/olcum/test/sorgu-butcesi.test.js', 'eksik': 'tests/api.test.js',
               'kopya': 'tests/sorgu-butcesi.mjs', 'modul': 'node_modules/x/tests/sorgu-butcesi.test.js', 'muaf': 'tests/api.test.js'}
        for ad, yol in yer.items():
            os.makedirs(os.path.dirname(os.path.join(d, ad, yol)), exist_ok=True)
            open(os.path.join(d, ad, yol), 'w').close()
        env = {ad: {'tur': ['vps']} for ad in yer}
        env['muaf'] = {'tur': ['vps'], 'muaf': {'sorgu-butcesi': {'gerekce': 'SQL yok'}}}
        env['statik'] = {'tur': ['statik']}
        env['klonsuz'] = {'tur': ['vps']}
        # Yalnız şablon kopyası (testsiz) ya da node_modules içindeki dosya sayılmaz
        self.assertEqual(kapsam.sorgu_butcesiz(env, d), ['eksik', 'kopya', 'modul'])

    def test_rol_ekran_testi_olmayan_cok_rollu_senaryo_listelenir(self):
        d = tempfile.mkdtemp()
        senaryo = {'tam': 'ROLLER = {"operator": 8, "sef": 1}\n', 'eksik': 'ROLLER = {"operator": 8, "sef": 1}\n', 'tek': 'ROLLER = {"ziyaretci": 12}\n'}
        for ad, metin in senaryo.items():
            os.makedirs(os.path.join(d, ad, 'tests', 'yuk'))
            open(os.path.join(d, ad, 'tests', 'yuk', 'senaryo.py'), 'w').write(metin)
        open(os.path.join(d, 'tam', 'tests', 'yuk', 'rol_ekran.py'), 'w').close()
        env = {'tam': {'tur': ['vps']}, 'eksik': {'tur': ['vps']}, 'tek': {'tur': ['vps']}, 'klonsuz': {'tur': ['vps']}}
        self.assertEqual(kapsam.rol_ekransiz(env, d), ['eksik'])

    def test_kurum_kipi_pr_da_denenmeyen_listelenir(self):
        # 25 Aralık 2026: Kalkan ve Zimmet gecede kurum kipinde koşuyordu, PR yalnız demoyu deniyordu.
        d = tempfile.mkdtemp()
        senaryo = {'tam': 'P = os.environ.get("YUK_KURUM_PAROLA")\n', 'akissiz': 'P = os.environ.get("YUK_PIN")\n',
                   'bilmeyen': 'ROLLER = {"a": 1}\n', 'demo': 'P = os.environ.get("YUK_X")\n'}
        for ad, metin in senaryo.items():
            os.makedirs(os.path.join(d, ad, 'tests', 'yuk'))
            open(os.path.join(d, ad, 'tests', 'yuk', 'senaryo.py'), 'w').write(metin)
            os.makedirs(os.path.join(d, ad, '.github', 'workflows'))
        open(os.path.join(d, 'tam', '.github', 'workflows', 'test.yml'), 'w').write('export YUK_KURUM_PAROLA=x\n')
        open(os.path.join(d, 'akissiz', '.github', 'workflows', 'test.yml'), 'w').write('run: python3 tests/yuk/senaryo_duman.py\n')
        hazir = {'tur': ['vps'], 'kurum': {'durum': 'hazir'}}
        env = {'tam': hazir, 'akissiz': hazir, 'bilmeyen': hazir, 'demo': {'tur': ['statik'], 'kurum': {'durum': 'hazir'}}, 'klonsuz': hazir}
        self.assertEqual([x for x, _ in kapsam.kurum_kipi_prsiz(env, d)], ['akissiz', 'bilmeyen'])

    def test_zaman_matrisi_olmayan_listelenir(self):
        d = tempfile.mkdtemp()
        ayar = {'tam': {}, 'eksik': {}, 'muaf': {'yok': {'zaman': 'saate bağlı mantık yok'}}, 'sirdas': {}}
        for ad, a in ayar.items():
            k = os.path.join(d, ad, 'test' if ad == 'sirdas' else 'tests', 'ekran')
            os.makedirs(k)
            json.dump(a, open(os.path.join(k, 'ekran.json'), 'w'))
        open(os.path.join(d, 'tam', 'tests', 'ekran', 'zaman_matrisi.py'), 'w').close()
        open(os.path.join(d, 'sirdas', 'test', 'ekran', 'zaman_matrisi.py'), 'w').close()
        os.makedirs(os.path.join(d, 'ekransiz'))
        env = {ad: {'tur': ['statik']} for ad in ('tam', 'eksik', 'muaf', 'sirdas', 'ekransiz', 'klonsuz')}
        self.assertEqual(kapsam.zamansiz(env, d), ['eksik'])

    def test_gercek_veri_kaydi_olmayan_listelenir(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, 'tam.md'), 'w').close()
        env = {'tam': {'tur': ['statik']}, 'eksik': {'tur': ['vps']}, 'kapali': {'tur': ['gizli']}, 'ysfdurak.com': {'tur': ['statik']}}
        self.assertEqual(kapsam.gercek_verisiz(env, d), ['eksik'])

    def test_kurulum_belgesi_docs_klasorunde(self):
        # Sorgu Haritası rehberi docs/KURULUM.md'de tutuyordu; yalnız kök ve kurulum/ aranınca yanlış bulgu çıkıyordu.
        d = tempfile.mkdtemp()
        env = {'deneme': {'tur': ['masaustu'], 'kurum': {'durum': 'hazir'},
                          'muaf': {'guvenlik': {'gerekce': 'x'}, 'olcum': {'gerekce': 'x'}}}}
        os.makedirs(os.path.join(d, 'deneme'))
        t = {t for _, t, _ in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-08', tum_envanter=False)}
        self.assertIn('kurum', t)
        os.makedirs(os.path.join(d, 'deneme', 'docs'))
        open(os.path.join(d, 'deneme', 'docs', 'KURULUM.md'), 'w').close()
        t = {t for _, t, _ in kapsam.denetle(env, depo_klasoru=d, bugun='2026-12-08', tum_envanter=False)}
        self.assertNotIn('kurum', t)


if __name__ == '__main__':
    unittest.main()


class Sayilar(unittest.TestCase):
    def test_fark_ve_tutarli(self):
        import sayilar
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'k'))
        with open(os.path.join(d, 'k', 'm.json'), 'w') as f:
            json.dump({'a': {'ders': 159}}, f)
        idd = [{'ad': 'x', 'site': 'K: ([0-9.]+) ders', 'depo': 'k', 'kaynak': {'dosya': 'm.json', 'json': 'a.ders'}}]
        fark, ok = sayilar.denetle(d, 'K: 158 ders', idd)
        self.assertEqual(fark[0][1:3], (158, 159))
        fark, ok = sayilar.denetle(d, 'K: 159 ders', idd)
        self.assertEqual((fark, ok), ([], []))
        fark, ok = sayilar.denetle(d, 'metin değişti', idd)
        self.assertTrue(ok)


class Betikler(unittest.TestCase):
    def test_her_python_dosyasi_derlenir(self):
        # Ayda bir koşan tur.py sözdizimi hatasıyla iki hafta ana dalda durdu; hiçbir test onu içe aktarmıyordu.
        dosyalar = subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files', '*.py'], cwd=kapsam.KOK, check=True,
                                  capture_output=True, text=True).stdout.splitlines()
        self.assertGreater(len(dosyalar), 20)
        bozuk = []
        for d in dosyalar:
            yol = os.path.join(kapsam.KOK, d)
            if not os.path.exists(yol):
                continue
            with open(yol, encoding='utf-8') as f:
                try:
                    ast.parse(f.read(), d)
                except SyntaxError as e:
                    bozuk.append(f'{d}:{e.lineno} {e.msg}')
        self.assertEqual(bozuk, [])

    def test_aylik_tur_raporu_uretilir(self):
        import tur
        metin, n = tur.rapor([{'title': 'Deneme', 'labels': [{'name': 'guvenlik'}], 'html_url': 'u',
                               'created_at': '2026-12-21T00:00:00Z'}], 'kapsam tamam', '2027-01-01')
        self.assertIn('**K1** Güvenlik/kapsam taraması: [Deneme](u)', metin)
        self.assertIn(f'Toplam karar: {n}', metin)
