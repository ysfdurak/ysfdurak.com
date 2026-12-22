"""İçe aktarma paketi: ortak vakalar (vakalar.json). JS eşi ice-aktarma.test.mjs aynı dosyayı okur; iki uygulama aynı
sonucu verir. Vakadaki adlar JS yazımıyla; burada snake_case'e çevrilir (baslikSatiri → baslik_satiri)."""
import json
import os
import re
import sys
import unittest

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)
import ice_aktarma as P  # noqa: E402

V = json.load(open(os.path.join(BURASI, 'vakalar.json'), encoding='utf-8'))


def yilan(ad):
    return re.sub(r'([A-Z])', lambda m: '_' + m.group(1).lower(), ad)


def secenek(s):
    return {yilan(k): v for k, v in (s or {}).items()}


def girdi(v):
    return bytes.fromhex(v['hex']) if 'hex' in v else v['metin']


class IceAktarma(unittest.TestCase):
    def test_metin_coz(self):
        for v in V['metin']:
            with self.subTest(v['ad']):
                if 'hata' in v:
                    with self.assertRaises(P.IceAktarmaHatasi) as h:
                        P.metin_coz(bytes.fromhex(v['hex']))
                    self.assertEqual(h.exception.kod, v['hata'])
                else:
                    self.assertEqual(P.metin_coz(bytes.fromhex(v['hex'])), {'metin': v['metin'], 'kodlama': v['kodlama']})

    def test_sayi(self):
        for v, dil, beklenen in V['sayi']:
            with self.subTest(v=v, dil=dil):
                r = P.sayi_coz(v, dil)
                self.assertEqual(r, beklenen)
                self.assertEqual({k: type(x) for k, x in r.items() if k != 'deger'}, {k: type(x) for k, x in beklenen.items() if k != 'deger'})
                self.assertEqual(P.sayi_oku(v, dil), beklenen['deger'] if beklenen['durum'] == 'sayi' else None)

    def test_sutunu_coz(self):
        for d, dil, beklenen in V['sutun']:
            self.assertEqual(P.sutunu_coz(d, dil), beklenen, d)

    def test_baslik_anahtari(self):
        for g, b in V['baslik']:
            self.assertEqual(P.baslik_anahtari(g), b, g)

    def test_basliklari_esle(self):
        for v in V['esle']:
            self.assertEqual(P.basliklari_esle(v['basliklar'], v['alanlar']), v['beklenen'])

    def test_ayrac_bul(self):
        for m, a in V['ayrac']:
            self.assertEqual(P.ayrac_bul(m), a, m)

    def test_satirlara_ayir(self):
        for m, satirlar, a in V['ayir']:
            self.assertEqual(P.satirlara_ayir(m), (satirlar, a), m)

    def test_csv_ayristir(self):
        for m, a, b in V['csv']:
            self.assertEqual(P.csv_ayristir(m, a), b, m)

    def test_ornek_satir(self):
        for h, b in V['ornek']:
            self.assertEqual(P.ornek_satir_mi(h), b, h)

    def test_csv_hucre(self):
        for v, s, b in V['csvHucre']:
            self.assertEqual(P.csv_hucre(v, **s), b, v)

    def test_gidis_donus(self):
        for v in V['gidisDonus']:
            metin = P.csv_yaz(v['satirlar'], **v['secenekler'])
            for g in (metin, metin.encode('utf-8')):
                t = P.tablo_oku(g, ornek_denetimi=False)
                self.assertEqual(t['basliklar'], v['satirlar'][0])
                self.assertEqual([r['hucreler'] for r in t['satirlar']], v['satirlar'][1:])
                self.assertEqual(t['ayrac'], v['secenekler'].get('ayrac', ';'))

    def test_tablo_oku(self):
        for v in V['tablo']:
            with self.subTest(v['ad']):
                if 'hata' in v:
                    with self.assertRaises(P.IceAktarmaHatasi) as h:
                        P.tablo_oku(girdi(v), **secenek(v.get('secenekler')))
                    self.assertEqual(h.exception.kod, v['hata'])
                    if 'ayrinti' in v:
                        self.assertEqual(h.exception.ayrinti, v['ayrinti'])
                    continue
                t = P.tablo_oku(girdi(v), **secenek(v.get('secenekler')))
                for k, b in v['beklenen'].items():
                    self.assertEqual(t[yilan(k)], b, k)


if __name__ == '__main__':
    unittest.main()
