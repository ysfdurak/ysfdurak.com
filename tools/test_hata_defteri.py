"""Hata defteri etiket denetimi ve dizin üretimi (tools/hata_defteri_etiket.py, tools/hata-defteri-kontrol.py)."""
import importlib.util
import json
import os
import sys
import unittest

KLASOR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KLASOR)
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


if __name__ == '__main__':
    unittest.main()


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
