"""bozma.py'nin kendisi: açığı buluyor mu, korunan kuralda susuyor mu, denetleyemediğinde yeşil kalmıyor mu?"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bozma  # noqa: E402

KOD = '''def izinli(gun, bas, bit):
    """bas <= gun: bu metin bozulmaz"""
    return bas <= gun and gun <= bit


def kirmizi(puan):
    return puan >= 60  # puan >= 60
'''
TEST = '''import unittest
from kural import izinli, kirmizi


class T(unittest.TestCase):
    def test(self):
        self.assertTrue(izinli(5, 1, 5))
        self.assertTrue(izinli(1, 1, 5))
        self.assertFalse(izinli(6, 1, 5))
        self.assertTrue(kirmizi(90))
        self.assertFalse(kirmizi(7))
'''
KOMUT = f'"{sys.executable}" -m unittest -q test_kural'


class Bozma(unittest.TestCase):
    def proje(self, kurallar, test=TEST, **ek):
        d = tempfile.mkdtemp()
        for ad, m in (('kural.py', KOD), ('test_kural.py', test), ('bozma.json', json.dumps(dict(komut=KOMUT, kurallar=kurallar, **ek)))):
            bozma.yaz(os.path.join(d, ad), m)
        return d

    def kos(self, d, *a):
        c = io.StringIO()
        with contextlib.redirect_stdout(c):
            kod = bozma.main(['--kok', d, '--ayar', 'bozma.json', *a])
        return kod, c.getvalue()

    IZIN = dict(id='izin', dosya='kural.py', eski='gun <= bit', yeni='gun < bit', kural='İznin son günü de izinli')
    SINIR = dict(id='sinir', dosya='kural.py', eski='return puan >= 60', yeni='return puan >= 65', kural='Kırmızı sınırı 60')

    def test_korunan_kural_yesil_korunmayan_kirmizi(self):
        self.assertEqual(self.kos(self.proje([self.IZIN]))[0], 0)
        kod, c = self.kos(self.proje([self.IZIN, self.SINIR]))
        self.assertEqual(kod, 1)
        self.assertIn('AÇIK', c)
        self.assertIn('1 yakalandı, 1 açık', c)

    def test_asil_dosyaya_dokunmaz(self):
        d = self.proje([self.IZIN, self.SINIR])
        self.kos(d)
        self.assertEqual(bozma.oku(os.path.join(d, 'kural.py')), KOD)

    def test_degisen_kod_ve_derlenmeyen_yanlis_bayattir(self):
        for k in (dict(self.IZIN, eski='gun <= son'), dict(self.IZIN, eski='gun'), dict(self.IZIN, yeni='gun <= (bit'), dict(self.IZIN, dosya='yok.py')):
            kod, c = self.kos(self.proje([k]))
            self.assertEqual(kod, 1, k)
            self.assertIn('1 bayat', c)

    def test_bayat_denetimi_test_kosmadan_bulur(self):
        self.assertEqual(self.kos(self.proje([self.IZIN, self.SINIR], 'bu testler koşsaydı patlardı'), '--bayat')[0], 0)
        kod, c = self.kos(self.proje([self.IZIN, dict(self.SINIR, eski='return puan >= 70')]), '--bayat')
        self.assertEqual((kod, 'BAYAT sinir' in c, 'BAYAT izin' in c), (1, True, False))

    def test_temiz_kod_kirmiziysa_denetlenemedi(self):
        self.assertEqual(self.kos(self.proje([self.IZIN], TEST.replace('kirmizi(7)', 'kirmizi(70)')))[0], 2)

    def test_bos_ve_eksik_ayar_yesil_sayilmaz(self):
        self.assertEqual(self.kos(self.proje([]))[0], 2)
        self.assertEqual(self.kos(self.proje([dict(id='x', dosya='kural.py', eski='gun', yeni='')]))[0], 2)
        self.assertEqual(self.kos(self.proje([self.IZIN, self.IZIN]))[0], 2)
        self.assertEqual(self.kos(self.proje([self.IZIN]), '--sec', 'yok')[0], 2)

    def test_denk_gerekcesiyle_yesil(self):
        self.assertEqual(self.kos(self.proje([dict(self.SINIR, denk='örnek gerekçe')]))[0], 0)

    def test_sonsuz_dongu_yakalanmis_sayilir(self):
        k = dict(self.IZIN, eski='    return puan >= 60', yeni='    while True: pass\n    return puan >= 60')
        d = self.proje([k])
        asil, bozma.max = max, lambda *a: 2   # yalnız bu testte: 60 sn'lik alt sınırı bekleme
        try:
            kod, c = self.kos(d)
        finally:
            del bozma.max
        self.assertEqual((kod, 'süre doldu' in c), (0, True))
        self.assertIs(asil, max)

    def test_hizli_takim_kacirinca_butun_takim_kosar(self):
        # Kısa takım hiçbir şey sınamıyor: korunan kural yine yakalanmalı, korunmayan yine açık kalmalı.
        bos = f'"{sys.executable}" -c "import kural"'
        kod, c = self.kos(self.proje([self.IZIN, self.SINIR], hizli=bos))
        self.assertEqual(kod, 1)
        self.assertIn('1 yakalandı, 1 açık', c)

    def test_dilimler_butun_kurallari_bir_kez_gezer(self):
        d = self.proje([dict(self.IZIN, id=f'k{i}') for i in range(5)])
        adlar = sorted(s.split('\t')[0] for i in (1, 2) for s in self.kos(d, '--dilim', f'{i}/2', '--liste')[1].splitlines())
        self.assertEqual(adlar, [f'k{i}' for i in range(5)])

    def test_rastgele_yalniz_koda_yazar_tohumla_ayni_kalir_ve_rapordur(self):
        d = self.proje([], rastgele=dict(kaynak=['kural.py']))
        a = bozma.rastgele_yanlislar(d, ['kural.py'], 7, 50)
        self.assertEqual(a, bozma.rastgele_yanlislar(d, ['kural.py'], 7, 50))
        self.assertEqual(len(a), 4)   # bas <= gun, and, gun <= bit, puan >= 60; belge metni ve yorum sayılmaz
        kod, c = self.kos(d, '--yalniz', 'rastgele', '--adet', '50')
        self.assertEqual(kod, 0)
        self.assertIn('4 yanlış yazıldı, 3 yakalandı, 1 açık', c)
        self.assertEqual(self.kos(self.proje([]), '--yalniz', 'rastgele')[0], 2)


if __name__ == '__main__':
    unittest.main()
