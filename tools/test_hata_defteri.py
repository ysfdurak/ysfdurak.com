"""Hata defteri etiket denetimi ve dizin üretimi (tools/hata_defteri_etiket.py, tools/hata-defteri-kontrol.py)."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

KLASOR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KLASOR)
import hata_defteri_etiket as etiket  # noqa: E402
from hata_defteri_etiket import coz, denetle_etiket, uret, yaz  # noqa: E402

_s = importlib.util.spec_from_file_location('kontrol', os.path.join(KLASOR, 'hata-defteri-kontrol.py'))
kontrol = importlib.util.module_from_spec(_s)
_s.loader.exec_module(kontrol)

PROJE = {'pusula-is-takip', 'zimmet', 'ortak', 'claude-ortami'}
IYI = '**Etiket:** proje=pusula-is-takip · tarih=2026-12-18 · ciddiyet=kritik · bulan=kor-test-saha · uygulanir=vps, mcp'


def kayit(etiket=IYI, baslik='Örnek hata'):
    return (f'{baslik}\n{etiket}\n**Nerede:** Pusula\n**Ne oldu:** x\n**Kök neden:** y\n**Nasıl yakalandı:** Kör test.\n'
            f'**Düzeltme:** z\n**Kural:** k\n**Koruma:** `tests/a.test.js`\n**Anahtar:** a, b\n')


class EtiketDenetimi(unittest.TestCase):
    def test_gecerli_etiket(self):
        self.assertEqual(denetle_etiket('Örnek', kayit(), PROJE), [])

    def test_cakisma_isareti(self):
        self.assertTrue(any('çakışma' in h for h in kontrol.denetle('# D\n\n<<<<<<< HEAD\n### ' + kayit(), PROJE)))

    def test_etiket_yoksa(self):
        h = denetle_etiket('Örnek', kayit(etiket=''), PROJE)
        self.assertTrue(h and 'Etiket' in h[0])

    def test_etiket_basliktan_hemen_sonra_olmali(self):
        metin = kayit().replace(IYI + '\n', '') .replace('**Anahtar:** a, b\n', '**Anahtar:** a, b\n' + IYI + '\n')
        self.assertTrue(denetle_etiket('Örnek', metin, PROJE))

    def test_sabit_liste_disi_degerler(self):
        for alan, kotu in [('ciddiyet=kritik', 'ciddiyet=acil'), ('bulan=kor-test-saha', 'bulan=Kör test'),
                           ('uygulanir=vps, mcp', 'uygulanir=sunucu'), ('proje=pusula-is-takip', 'proje=Pusula'),
                           ('tarih=2026-12-18', 'tarih=18 Aralık 2026')]:
            with self.subTest(kotu=kotu):
                self.assertTrue(denetle_etiket('Örnek', kayit(etiket=IYI.replace(alan, kotu)), PROJE))

    def test_eksik_ve_fazla_alan(self):
        self.assertTrue(denetle_etiket('Ö', kayit(etiket=IYI.replace(' · uygulanir=vps, mcp', '')), PROJE))
        self.assertTrue(denetle_etiket('Ö', kayit(etiket=IYI + ' · not=x'), PROJE))

    def test_belirsiz_tarih_kabul(self):
        self.assertEqual(denetle_etiket('Ö', kayit(etiket=IYI.replace('2026-12-18', 'belirsiz')), PROJE), [])

    def test_yaz_coz_gidis_donus(self):
        e = coz(IYI.split('**Etiket:** ')[1])
        self.assertEqual(e['proje'], ['pusula-is-takip'])
        self.assertEqual(e['uygulanir'], ['vps', 'mcp'])
        self.assertEqual(yaz(e), IYI)


class KontrolVeDizin(unittest.TestCase):
    def test_kontrol_etiketsiz_kaydi_reddeder(self):
        metin = '# Hata defteri\n\n## Arayüz\n\n### ' + kayit(etiket='')
        self.assertTrue(any('Etiket' in h for h in kontrol.denetle(metin, PROJE)))

    def test_dizin_alanlari_ve_kararliligi(self):
        metin = '# Hata defteri\n\n## Arayüz\n\n### ' + kayit() + '\n### ' + kayit(baslik='İkinci (tekrar)')
        d = json.loads(uret(metin))['kayitlar']
        self.assertEqual([k['sira'] for k in d], [1, 2])
        self.assertEqual(d[0]['ciddiyet'], 'kritik')
        self.assertEqual(d[0]['bolum'], 'Arayüz')
        self.assertEqual(d[0]['anahtar'], ['a', 'b'])
        self.assertTrue(d[1]['tekrar'])
        self.assertEqual(uret(metin), uret(metin))


class TurdesSatiri(unittest.TestCase):
    """19 Aralık 2026: yeni kayıt, aynı türdeki projelerde aranıp aranmadığını yazmadan girmez."""
    YENI = IYI.replace('2026-12-18', '2026-12-21')

    def hatalar(self, metin):
        return [h for h in kontrol.denetle('# D\n\n### ' + metin, PROJE) if 'Türdeş' in h]

    def test_yeni_kayitta_turdes_yoksa_hata(self):
        self.assertTrue(self.hatalar(kayit(self.YENI)))

    def test_yeni_kayitta_turdes_varsa_temiz(self):
        self.assertFalse(self.hatalar(kayit(self.YENI) + '**Türdeş:** zimmet, kalkan arandı; kalkan\'da vardı (kalkan #45)\n'))
        self.assertFalse(self.hatalar(kayit(self.YENI) + '**Türdeş:** yok: yalnız Pusula\'nın tekrar takvimine özgü\n'))

    def test_eski_kayit_etkilenmez(self):
        self.assertFalse(self.hatalar(kayit(IYI)))


class AcikTurdes(unittest.TestCase):
    """30 Aralık 2026: "bakılmadı" yazan Türdeş satırı denetimden geçiyordu; 558 kaydın 116'sı böyleydi."""
    YENI = IYI.replace('2026-12-18', '2026-12-31')

    def hatalar(self, turdes, etiket=None):
        return [h for h in kontrol.denetle('# D\n\n### ' + kayit(etiket or self.YENI) + f'**Türdeş:** {turdes}\n', PROJE) if 'açık bırakıyor' in h]

    def test_bakilmayan_proje_varsa_girmez(self):
        for t in ("Zimmet ve Nabız'a bakıldı, sorun yok. Kalkan'a bakılmadı.", 'Öteki depolar taranmadı.', 'Diğer projelerde aranacak.',
                  'Kalkan henüz denenmedi.', 'Kesit SQL ayrıca bakılacak.', 'Zimmet: açık iş #45.', 'Kalkan taranmadığı için bilinmiyor.',
                  'Aynı hata var, düzeltilmedi.', 'Nabız düzeltilecek.', 'yok: ama öteki depolara bakılmadı'):
            with self.subTest(t=t):
                self.assertTrue(self.hatalar(t))

    def test_hepsine_bakildiysa_girer(self):
        for t in ("zimmet, nabiz, kalkan `grep -rn indexedDB` ile arandı; kalkan'da vardı, düzeltildi (kalkan #45)",
                  'Bütün depolar tarandı, başka yerde bulunmadı.', "yok: yalnız Pusula'nın tekrar takvimine özgü"):
            with self.subTest(t=t):
                self.assertFalse(self.hatalar(t))

    def test_eski_kayit_etkilenmez(self):
        self.assertFalse(self.hatalar('Öteki depolara bakılmadı.', IYI.replace('2026-12-18', '2026-12-30')))

    def test_bos_kural_ve_koruma(self):
        for ad, dolu in (('Kural', 'k'), ('Koruma', '`tests/a.test.js`')):
            bos = kayit(self.YENI).replace(f'**{ad}:** {dolu}', f'**{ad}:** ') + '**Türdeş:** yok: deneme\n'
            with self.subTest(ad=ad):
                self.assertTrue(any(f'**{ad}:** satırı boş' in h for h in kontrol.denetle('# D\n\n### ' + bos, PROJE)))
                self.assertFalse(any('satırı boş' in h for h in kontrol.denetle('# D\n\n### ' + bos.replace('2026-12-31', '2026-12-30'), PROJE)))


class TurdesSayimi(unittest.TestCase):
    """30 Aralık 2026: "Zimmet ve Nabız'a bakıldı" yazıp Kalkan'ı hiç anmayan satır geçiyordu. Beklenen liste envanterden."""
    VPS = IYI.replace('2026-12-18', '2026-12-31').replace('uygulanir=vps, mcp', 'uygulanir=vps')

    def eksik(self, turdes, etiket=None):
        h = [x for x in kontrol.denetle('# D\n\n### ' + kayit(etiket or self.VPS) + f'**Türdeş:** {turdes}\n', PROJE) if 'sayımı eksik' in x]
        return h[0] if h else ''

    def test_anilmayan_depo_adiyla_cikar(self):
        beklenen = etiket.turdes_listesi(['vps'], ['pusula-is-takip'])
        self.assertIn('kalkan', beklenen)
        self.assertNotIn('pusula-is-takip', beklenen)
        tam = ' · '.join(f'{d}: temiz' for d in beklenen)
        self.assertEqual(self.eksik(tam), '')
        h = self.eksik(tam.replace('kalkan: temiz', ''))
        self.assertIn('(1): kalkan', h)

    def test_soru_isareti_sayilmaz(self):
        tam = ' · '.join(f'{d}: temiz' for d in etiket.turdes_listesi(['vps'], ['pusula-is-takip']))
        self.assertIn('(1): zimmet', self.eksik(tam.replace('zimmet: temiz', 'zimmet: ?')))

    def test_benzer_ad_oburunun_yerine_gecmez(self):
        tam = ' · '.join(f'{d}: temiz' for d in etiket.turdes_listesi(['vps'], ['pusula-is-takip']) if d != 'nabiz')
        self.assertIn('nabiz-analiz', tam)
        self.assertIn('(1): nabiz.', self.eksik(tam))

    def test_projeye_ozgu_ve_makineyle_taranan(self):
        self.assertEqual(self.eksik('yok: yalnız tekrar takvimine özgü'), '')
        self.assertEqual(self.eksik('`araclar/guvenlik/tara.py` csv-formul bütün depolarda koştu, bulgu yok'), '')
        hepsi = self.eksik('`araclar/guvenlik/tara.py` koştu', self.VPS.replace('uygulanir=vps', 'uygulanir=hepsi'))
        self.assertIn('unite-atolyesi', hepsi)   # gizli depo taramaya girmez, ayrıca bakılır
        self.assertNotIn('zimmet', hepsi)

    def test_eski_kayit_etkilenmez(self):
        self.assertEqual(self.eksik('zimmet arandı', self.VPS.replace('2026-12-31', '2026-12-30')), '')

    def test_uygulamasi_olmayan_depo_sayilmaz(self):
        liste = etiket.turdes_listesi(['hepsi'])
        for d in ('ysfdurak', 'yapilacaklar', 'istatistik'):
            self.assertNotIn(d, liste)
        self.assertIn('kiyas', etiket.turdes_listesi(['mcp']))

    def test_sablon_sayim_formuyla_gelir_ve_bos_haliyle_gecmez(self):
        s = importlib.util.spec_from_file_location('yeni', os.path.join(KLASOR, 'hata-defteri-yeni.py'))
        yeni = importlib.util.module_from_spec(s)
        s.loader.exec_module(yeni)
        metin = yeni.sablon('Arayüz', 'Deneme', '2026-12-31', 'nabiz', 'vps')
        self.assertIn('kalkan: ?', metin)
        self.assertNotIn('nabiz: ?', metin)
        self.assertTrue(any('sayımı eksik' in h for h in kontrol.denetle('# D\n\n' + metin, PROJE | {'nabiz'})))


class TurdesKaniti(unittest.TestCase):
    """30 Aralık 2026: rafa gitmeden "temiz" yazmak. Kullanıcının önerisi: aynı barkodu tekrar tekrar okutan sayım yakalanır."""

    def hatalar(self, uret_no, degistir=lambda t: t):
        liste = etiket.turdes_listesi(['vps'], ['pusula-is-takip'])
        t = degistir(' · '.join(f'{d}@{uret_no(i)}: 0 eşleşme' for i, d in enumerate(liste)))
        return [h for h in kontrol.denetle('# D\n\n### ' + kayit(TurdesSayimi.VPS) + f'**Türdeş:** {t}\n', PROJE) if 'kanıtı yok' in h or 'aynı commit' in h]

    def test_her_depo_kendi_numarasiyla_gecer(self):
        self.assertEqual(self.hatalar(lambda i: f'{i:07x}'), [])

    def test_numarasiz_temiz_gecmez(self):
        h = self.hatalar(lambda i: f'{i:07x}', lambda t: __import__('re').sub(r'kalkan@\w+: 0 eşleşme', 'kalkan: temiz', t))
        self.assertEqual(len(h), 1)
        self.assertIn('kanıtı yok (1): kalkan.', h[0])

    def test_ayni_numara_iki_depoda_gecmez(self):
        self.assertTrue(any('aynı commit' in h for h in self.hatalar(lambda i: 'a1b2c3d')))


class TurdesArama(unittest.TestCase):
    """31 Aralık 2026: tek tip palet dıştan sayılır, karışık palet açılır, farkı çok olan önce."""

    def test_ayni_icerik_bir_kez_cok_eslesen_once(self):
        s = importlib.util.spec_from_file_location('ara', os.path.join(KLASOR, 'turdes-ara.py'))
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        with tempfile.TemporaryDirectory() as t:
            def depo(ad, dosyalar):
                k = os.path.join(t, ad)
                os.makedirs(k)
                for f, icerik in dosyalar.items():
                    with open(os.path.join(k, f), 'w', encoding='utf-8') as d:
                        d.write(icerik)
                for a in (['init', '-q'], ['add', '-A'], ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', ad]):
                    subprocess.run(['git', *a], cwd=k, check=True)
                return m.ara(k, 'kalip')
            sonuc = {'zimmet': depo('zimmet', {'ortak.js': 'kalip\n'}), 'nabiz': depo('nabiz', {'ortak.js': 'kalip\n', 'öz el.js': 'kalip\nkalip\n'}),
                     'kalkan': depo('kalkan', {'temiz.js': 'x\n'}), 'emanet': None}
        self.assertEqual(m.acilacaklar(sonuc), [(2, 'nabiz', 'öz el.js', []), (1, 'zimmet', 'ortak.js', ['nabiz:ortak.js'])])
        self.assertRegex(m.satir('nabiz', sonuc['nabiz']), r'^nabiz@[0-9a-f]{10}: 2 dosya eşleşti \(öz el\.js, ortak\.js\)$')
        self.assertRegex(m.satir('kalkan', sonuc['kalkan']), r'^kalkan@[0-9a-f]{10}: 0 dosya eşleşti$')
        self.assertEqual(m.satir('emanet', None), 'emanet: ?')


class OrtakKoruma(unittest.TestCase):
    """24 Aralık 2026: "bütün projelere uygulanır" kayıtların 571/693'ünün koruması tek projede kalıyordu."""
    HEPSI = IYI.replace('2026-12-18', '2026-12-25').replace('uygulanir=vps, mcp', 'uygulanir=hepsi')
    TURDES = '**Türdeş:** yok: deneme\n'

    def hatalar(self, metin):
        return [h for h in kontrol.denetle('# D\n\n### ' + metin + self.TURDES, PROJE) if 'tek projede' in h]

    def test_hepsi_ve_yerel_koruma_hata(self):
        self.assertTrue(self.hatalar(kayit(self.HEPSI)))

    def test_ortak_yol_ya_da_gerekce_temiz(self):
        self.assertFalse(self.hatalar(kayit(self.HEPSI).replace('`tests/a.test.js`', '`tests/a.test.js`; `araclar/guvenlik/tara.py` csv-formul')))
        self.assertFalse(self.hatalar(kayit(self.HEPSI).replace('`tests/a.test.js`', '`tests/a.test.js`; ortak: yok: alan bilgisi ister')))

    def test_eski_ya_da_tek_ture_ozgu_kayit_etkilenmez(self):
        self.assertFalse(self.hatalar(kayit(self.HEPSI.replace('2026-12-25', '2026-12-24'))))
        self.assertFalse(self.hatalar(kayit(IYI.replace('2026-12-18', '2026-12-25'))))


class AyriDosyalar(unittest.TestCase):
    """23 Aralık 2026: her yeni kayıt kendi dosyasında; arşive yeni kayıt girmez."""
    def setUp(self):
        self.g = tempfile.TemporaryDirectory()
        self.addCleanup(self.g.cleanup)

    def koy(self, ad, metin):
        with open(os.path.join(self.g.name, ad), 'w', encoding='utf-8') as f:
            f.write(metin)

    def hatalar(self):
        return etiket.denetle_dosyalar(self.g.name, ['Arayüz'])

    def test_dogru_dosya_temiz_ve_metne_girer(self):
        self.koy('2026-12-23-ornek.md', '<!-- bolum: Arayüz -->\n### ' + kayit(baslik='Ayrı dosyadaki'))
        self.assertEqual(self.hatalar(), [])
        son = etiket.kayitlar(etiket.defter_metni(self.g.name))[-1]
        self.assertEqual((son['baslik'], son['bolum']), ('Ayrı dosyadaki', 'Arayüz'))

    def test_bozuk_dosyalar_reddedilir(self):
        self.koy('Yanlış Ad.md', '<!-- bolum: Arayüz -->\n### ' + kayit())
        self.koy('2026-12-23-bolumsuz.md', '### ' + kayit())
        self.koy('2026-12-23-iki.md', '<!-- bolum: Arayüz -->\n### ' + kayit() + '\n### ' + kayit())
        self.assertEqual(len(self.hatalar()), 3)

    def test_ayni_baslik_iki_dosyada_reddedilir(self):
        for ad in ('bir', 'iki'):
            self.koy(f'2026-12-23-{ad}.md', '<!-- bolum: Arayüz -->\n### ' + kayit(baslik='Aynı olay'))
        h = [x for x in kontrol.denetle(etiket.defter_metni(self.g.name)) if 'aynı başlık' in x]
        self.assertEqual(len(h), 1)

    def test_arsive_yeni_kayit_girmez(self):
        self.assertEqual(kontrol.arsive_yeni('# D\n\n### ' + kayit()), [])
        self.assertEqual(len(kontrol.arsive_yeni('# D\n\n### ' + kayit(IYI.replace('2026-12-18', '2027-01-02')))), 1)

    def test_iki_dal_cakismadan_birlesir(self):
        def git(*a):
            return subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *a],
                                  cwd=self.g.name, capture_output=True, text=True, check=True).stdout
        git('init', '-q', '-b', 'main'); git('commit', '-q', '--allow-empty', '-m', 'ilk')
        for dal in ('bir', 'iki'):
            git('checkout', '-q', '-b', dal, 'main')
            self.koy(f'2026-12-23-{dal}.md', '<!-- bolum: Arayüz -->\n### ' + kayit(baslik=dal))
            git('add', '.'); git('commit', '-q', '-m', dal)
        git('checkout', '-q', 'main')
        git('merge', '-q', '--no-edit', 'bir'); git('merge', '-q', '--no-edit', 'iki')
        self.assertEqual([k['baslik'] for k in etiket.kayitlar(etiket.defter_metni(self.g.name))[-2:]], ['bir', 'iki'])


if __name__ == '__main__':
    unittest.main()
