"""Hata defterinin depolar arası denetimi (tools/hata_defteri_canli.py): ağsız, sahte depolarla."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_canli import Depo, atif_durumu, denetle, onden_doldur, duzeltme_atiflari, kapsaniyor, ci_metinleri  # noqa: E402

DEPOLAR = {'video-zaman-etudu', 'emanet', 'zimmet', 'ysfdurak.com', 'kesit-sql'}


def depo(dosyalar):
    return Depo(set(dosyalar), lambda f: dosyalar[f])


def kayit(baslik, proje, koruma, duzeltme='Yapıldı.'):
    return f'\n### {baslik}\n**Etiket:** proje={proje} · tarih=2026-12-19 · ciddiyet=orta · bulan=claude · uygulanir=hepsi\n**Düzeltme:** {duzeltme}\n**Kural:** k\n**Koruma:** {koruma}\n'


class Kapsam(unittest.TestCase):
    def test_zaman_etudu_e2e_testi_hic_kosmuyordu(self):
        # 18 Aralık 2026 öncesi: dosya var, iş akışı yalnız npm test (Web/tests/*.test.mjs) koşturuyordu
        eski = {'Web/tests/e2e_chrome.py': 'x', 'Web/package.json': json.dumps({'scripts': {'test': 'node --test tests/'}}),
                '.github/workflows/test.yml': 'steps:\n  - run: npm ci && npm test\n    working-directory: Web\n'}
        yeni = dict(eski, **{'.github/workflows/windows.yml': 'run: python3 Web/tests/e2e_chrome.py\n'})
        metin = kayit('E2E', 'video-zaman-etudu', '`Web/tests/e2e_chrome.py`, her PR\'da.')
        ayk, _, _ = denetle(metin, DEPOLAR, lambda a: [depo(eski)], lambda *a: 'birlesti')
        self.assertEqual(len(ayk), 1)
        self.assertIn('hiçbir CI işinde koşmuyor: video-zaman-etudu › Web/tests/e2e_chrome.py', ayk[0][1])
        self.assertEqual(denetle(metin, DEPOLAR, lambda a: [depo(yeni)], lambda *a: 'birlesti')[0], [])

    def test_npm_betigi_klasor_ve_yolsuz_kosucu(self):
        d = {'package.json': json.dumps({'scripts': {'test': 'npm run birim', 'birim': 'node --test tests/'}}), 'web/package.json': json.dumps({'scripts': {'test': 'vitest run'}}),
             '.github/workflows/ci.yml': 'run: npm test\n- run: npm --prefix web test\n- run: python -m pytest -q\n'}
        m = ci_metinleri(set(d) | {'tests/a.test.js'}, lambda f: d[f])
        self.assertTrue(kapsaniyor('tests/a.test.js', m))
        self.assertTrue(kapsaniyor('web/src/b.test.ts', m))
        self.assertTrue(kapsaniyor('tests/test_api.py', m))
        self.assertFalse(kapsaniyor('tools/e2e/arayuz-test.py', m))
        # ShiftFlow (Windows): seçenek değerli pytest de yolsuzdur
        self.assertTrue(kapsaniyor('tests/test_recovery.py', [('', 'python -X faulthandler -m pytest -v -p no:cacheprovider -rA --junitxml=pytest.xml | Tee-Object')]))
        self.assertFalse(kapsaniyor('tests/test_recovery.py', [('', 'python -m pytest tests/test_web.py -q')]))

    def test_ekran_json_sarmalayici_testle_kosar(self):
        d = {'tests/ekran/ekran.json': '{}', 'tests/ekran/ekran_testleri.py': '', 'tests/test_ekran.py': 'subprocess.run(["tests/ekran/ekran_testleri.py", "--ayar", "tests/ekran/ekran.json"])',
             '.github/workflows/test.yml': 'run: python -m pytest -q\n'}
        metin = kayit('Ekran', 'emanet', '`tests/ekran/ekran.json`')
        self.assertEqual(denetle(metin, DEPOLAR, lambda a: [depo(d)], lambda *a: 'birlesti')[0], [])
        d['.github/workflows/test.yml'] = 'run: node --test\n'
        self.assertIn('koşmuyor', denetle(metin, DEPOLAR, lambda a: [depo(d)], lambda *a: 'birlesti')[0][0][1])

    def test_dosya_yoksa_ve_depo_okunamazsa(self):
        metin = kayit('Yok', 'zimmet', '`zimmet/tests/api.test.js`, her PR\'da.')
        ayk, bak, _ = denetle(metin, DEPOLAR, lambda a: [depo({'.github/workflows/a.yml': ''})], lambda *a: 'birlesti')
        self.assertIn('ana dalda yok: zimmet › tests/api.test.js', ayk[0][1])
        ayk, bak, _ = denetle(metin, DEPOLAR, lambda a: [], lambda *a: 'birlesti')
        self.assertEqual((ayk, bak), ([], ['zimmet']), 'okunamayan (gizli) depo kırmızı değil, bakılamadı sayılır')


class Duzeltme(unittest.TestCase):
    def test_atiflar(self):
        a = duzeltme_atiflari('Düzeltme zimmet#33 ve PR #12 ile; ayrıca https://github.com/ysfdurak/emanet/pull/7 (kesit-sql, dal claude/x-1).', ['kesit-sql'], DEPOLAR)
        self.assertEqual(set(a), {('zimmet', 'pr', 33), ('kesit-sql', 'pr', 12), ('emanet', 'pr', 7), ('kesit-sql', 'dal', 'claude/x-1')})
        # "kesit-istatistik PR #44" kaydın projesine (kesit-excel) sayılıp o depodaki ilgisiz PR yüzünden kırmızı verdi
        b = duzeltme_atiflari('Düzeltildi (zimmet PR #40, emanet PR #95 ve #96); PR #5.', ['kesit-sql'], DEPOLAR)
        self.assertEqual(set(b), {('zimmet', 'pr', 40), ('emanet', 'pr', 95), ('emanet', 'pr', 96), ('kesit-sql', 'pr', 5)})
        # 25 Aralık 2026: "shiftflow #52" Kıyas #52, "Pusula #104" Emanet #104 sayıldı; ilgisiz açık PR'lar her PR'ı kırmızı yaptı
        D = DEPOLAR | {'kiyas', 'ShiftFlow', 'pusula-is-takip', 'ariza-defteri', 'nabiz'}
        self.assertEqual(set(duzeltme_atiflari('hizalanıyor (kiyas #35, shiftflow #52).', ['kiyas'], D)), {('kiyas', 'pr', 35), ('ShiftFlow', 'pr', 52)})
        c = duzeltme_atiflari('(Arıza Defteri #66, Nabız #91, Emanet #92); Pusula #104 ve #105 kendi sözlüğüyle. PR #7.', ['emanet'], D)
        self.assertEqual(set(c), {('ariza-defteri', 'pr', 66), ('nabiz', 'pr', 91), ('emanet', 'pr', 92), ('pusula-is-takip', 'pr', 104), ('pusula-is-takip', 'pr', 105), ('emanet', 'pr', 7)})
        self.assertEqual(duzeltme_atiflari('Yapılmadı: karar bekliyor (#40).', ['kesit-sql'], DEPOLAR), [])

    def test_birlesmemis_duzeltme_kirmizi(self):
        # Ölçü Eleği #29, Bütçe #49, Sırdaş #32: "düzeltildi" kaydı birleşmeden haftalarca kaldı
        metin = kayit('Düzeltildi denen', 'zimmet', '`tests/a.test.js`', 'zimmet#33 ile.')
        d = {'tests/a.test.js': '', '.github/workflows/t.yml': 'run: node --test'}
        # 'sirada': düzeltme projenin taslak "Sıradaki sürüm" PR'ında (sürüm düzeni); birleşmeden kapanırsa 'kapandi' kırmızı
        for durum, kirmizi in (('acik', True), ('kapandi', True), ('birlesti', False), ('pr-degil', False), ('sirada', False)):
            ayk = denetle(metin, DEPOLAR, lambda a: [depo(d)], lambda *a, _d=durum: _d)[0]
            self.assertEqual(bool(ayk), kirmizi, durum)

    def test_siradaki_surumde_bekleyen_duzeltmenin_korumasi_kirmizi_degil(self):
        # 26 Aralık 2026: düzeltme Sıradaki sürüm PR'ındayken koruyan test de oradadır; "ana dalda yok" defter PR'ını durdurdu
        metin = kayit('Sırada bekleyen', 'zimmet', '`tests/kip.test.js`', 'zimmet#80 ile.')
        bos = {'.github/workflows/t.yml': 'run: node --test'}
        self.assertEqual(denetle(metin, DEPOLAR, lambda a: [depo(bos)], lambda *a: 'sirada')[0], [])
        # Aynı kayıt, PR birleşmiş ama test ana dalda yoksa kırmızı; düzeltme başka depodaysa da (koruyan depo sırada değil) kırmızı
        self.assertIn('ana dalda yok', denetle(metin, DEPOLAR, lambda a: [depo(bos)], lambda *a: 'birlesti')[0][0][1])
        baska = kayit('Başka depo sırada', 'zimmet', '`tests/kip.test.js`', 'emanet#102 ile.')
        self.assertIn('ana dalda yok', denetle(baska, DEPOLAR, lambda a: [depo(bos)], lambda *a: 'sirada')[0][0][1])

    def test_pr_durumlari_tek_sorguda(self):
        # 23 Aralık 2026: PR başına ayrı istek deponun saatlik API sınırını doldurup CodeQL'i düşürdü
        sorgular, o = [], {}
        veri = {'a0': {'pullRequest': {'state': 'OPEN'}}, 'a1': None, 'a2': {'pullRequest': {'state': 'MERGED'}}, 'a3': {'pullRequest': None}}
        onden_doldur([('zimmet', 'pr', 33), ('emanet', 'pr', 5), ('zimmet', 'pr', 1563), ('zimmet', 'dal', 'x'), ('kesit-sql', 'pr', 2)], o,
                     lambda q: sorgular.append(q) or {'data': veri})
        self.assertEqual(len(sorgular), 1)
        self.assertEqual(o, {('emanet', 'pr', 5): 'acik', ('kesit-sql', 'pr', 2): None, ('zimmet', 'pr', 33): 'birlesti', ('zimmet', 'pr', 1563): 'pr-degil'})
        self.assertEqual(atif_durumu('zimmet', 'pr', 33, o), 'birlesti')   # ağa çıkmadan

    def test_siradaki_surum_taslagi(self):
        # 25 Aralık 2026: emanet#102 (taslak "Sıradaki sürüm") atfı ortak şablon PR'ını kırmızıya düşürdü
        o = {}
        veri = {'a0': {'pullRequest': {'state': 'OPEN', 'isDraft': True, 'title': 'Sıradaki sürüm'}},
                'a1': {'pullRequest': {'state': 'OPEN', 'isDraft': True, 'title': 'Başka taslak'}},
                'a2': {'pullRequest': {'state': 'OPEN', 'isDraft': False, 'title': 'Sıradaki sürüm'}}}
        onden_doldur([('emanet', 'pr', 102), ('emanet', 'pr', 103), ('emanet', 'pr', 104)], o, lambda q: {'data': veri})
        self.assertEqual(o, {('emanet', 'pr', 102): 'sirada', ('emanet', 'pr', 103): 'acik', ('emanet', 'pr', 104): 'acik'})

    def test_toplu_sorgu_basarisizsa_onbellek_bos(self):
        o = {}
        onden_doldur([('zimmet', 'pr', 33)], o, lambda q: None)
        self.assertEqual(o, {})


class TurdesKanitiCanli(unittest.TestCase):
    def test_olmayan_commit_kirmizi_okunamayan_depo_bakilamadi(self):
        import datetime
        from hata_defteri_canli import kanit_denetle
        metin = '# D\n\n### K\n**Etiket:** proje=nabiz · tarih=2026-12-31 · x\n**Türdeş:** zimmet@aaaaaaa: 0 · emanet@bbbbbbb: 0 · gizli@ccccccc: 0\n'
        veri = {'a0': {'object': {'__typename': 'Commit'}}, 'a1': {'object': None}, 'a2': None}
        sorgular = []
        ayk, yok, bakilan = kanit_denetle(metin, {'zimmet', 'emanet', 'gizli'}, datetime.date(2027, 1, 2), lambda q: sorgular.append(q) or {'data': veri})
        self.assertEqual([i for _, i in ayk], ['K: Türdeş satırındaki commit o depoda yok: emanet@bbbbbbb'])
        self.assertEqual((yok, bakilan, len(sorgular)), ({'gizli'}, 2, 1))
        self.assertEqual(kanit_denetle(metin, {'zimmet'}, datetime.date(2027, 3, 1), lambda q: self.fail('eski kayıt sorulmaz')), ([], set(), 0))


if __name__ == '__main__':
    unittest.main()
