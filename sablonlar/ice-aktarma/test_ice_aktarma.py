"""İçe aktarma paketi: ortak vakalar (vakalar.json). JS eşi ice-aktarma.test.mjs aynı dosyayı okur; iki uygulama aynı
sonucu verir. Vakadaki adlar JS yazımıyla; burada snake_case'e çevrilir (baslikSatiri → baslik_satiri)."""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)
import esitlik_kos  # noqa: E402
import esitlik_uret  # noqa: E402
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

    def test_iade_raporu(self):
        """300 satır, on eksi yazımı; toplamlar pandas ile, metne çevrilmeden önceki doğru tutarlardan (K3 eki)."""
        rapor = json.load(open(os.path.join(BURASI, 'iade-raporu.json'), encoding='utf-8'))
        d = [P.sayi_oku(s[2], 'tr') for s in rapor['satirlar']]
        self.assertNotIn(None, d)
        self.assertEqual(round(sum(d), 2), rapor['toplam'])
        self.assertEqual(round(sum(x for x in d if x < 0), 2), rapor['iade'])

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

    # ---- 1.2.0: bozuk dosya sessizce okunmaz (ortak kural K4). Beklenen değerler vakalar.json'da elle yazılıdır.

    def test_ayrac_sec(self):
        for m, b in V['sec']:
            s = P.ayrac_sec(m)
            for k, d in b.items():
                self.assertEqual(s.get(k), d, (m, k))
        for m, a in V['ayrac']:
            self.assertEqual(P.ayrac_sec(m)['ayrac'], a, m)

    def test_alan_sayisi_denetle(self):
        for v in V['alan']:
            with self.subTest(v['ad']):
                if 'hata' in v:
                    with self.assertRaises(P.IceAktarmaHatasi) as h:
                        P.alan_sayisi_denetle(v['satirlar'], v['baslik'])
                    self.assertEqual((h.exception.kod, h.exception.ayrinti), (v['hata'], v['ayrinti']))
                else:
                    self.assertEqual(P.alan_sayisi_denetle(v['satirlar'], v['baslik']), secenek(v['beklenen']))

    def test_k4(self):
        """K4: fazla alan, eksik alan ve kapanmayan tırnak; uyarı var ve okunan + atlanan = veri satırı."""
        def ad(a):
            return next(v for v in V['tablo'] if v['ad'].startswith(a))
        fazla, eksik = (P.tablo_oku(ad(a)['metin']) for a in ('K4 fazla alan', 'K4 eksik alan'))
        self.assertEqual(([u['kod'] for u in fazla['uyarilar']], fazla['atlananlar'][0]['neden']), (['alan-sayisi'], 'alan-fazla'))
        self.assertTrue(P.uyari_metni(fazla['uyarilar'][0]).endswith('ilk örnek: satır 3. Bu satırlar alınmadı: toplamlar eksik olabilir.'))
        self.assertTrue(all(len(r['hucreler']) == 4 and r['hucreler'][3] != '' for r in fazla['satirlar']), 'sütun kaymadı')
        self.assertEqual(([u['kod'] for u in eksik['uyarilar']], eksik['doldurulanlar']), (['alan-dolduruldu'], [3]))
        with self.assertRaises(P.IceAktarmaHatasi) as h:
            P.tablo_oku(ad('K4 kapanmayan')['metin'])
        self.assertEqual((h.exception.kod, h.exception.ayrinti['dosyaSatiri']), ('kapanmayan-tirnak', 4))
        with self.assertRaises(P.IceAktarmaHatasi):
            P.satirlari_oku('a;b\n"x;1\n')
        self.assertEqual(P.satirlara_ayir('a;b\n"x;1\n')[0], [['a', 'b'], ['x;1\n']])   # eskisi gibi sessiz: dönüşü değişmedi
        for v in V['tablo']:
            if 'hata' in v:
                continue
            t = P.tablo_oku(girdi(v), **secenek(v.get('secenekler')))
            self.assertEqual(t['ozet']['okunan'] + t['ozet']['atlanan'], t['ozet']['veri'], v['ad'])
            self.assertEqual((t['ozet']['okunan'], t['ozet']['atlanan']), (len(t['satirlar']), len(t['atlananlar'])))

    def test_veri_satiri_suphe_uyari_metni(self):
        for h, b in V['veriSatiri']:
            self.assertEqual(P.veri_satiri_mi(h), b, h)
        for hx, b in V['suphe']:
            self.assertEqual(P.kodlama_suphesi(bytes.fromhex(hx)), b, hx)
        for u, m, *dil in V['uyariMetni']:
            self.assertEqual(P.uyari_metni(u, *dil), m)

    def test_yazma_engeli(self):
        """Listede olmayanı pasife alan akış atlanan, doldurulan ya da onay bekleyen dosyayla yazmaz (denetim 3-02)."""
        for v in V['engel']:
            self.assertEqual(P.yazma_engeli(P.tablo_oku(v['metin'])), secenek(v['beklenen']) or None, v['ad'])
        self.assertEqual(P.kod_metni('alan-eksik'), P.HATA_METINLERI['alan-eksik'])
        self.assertEqual(list(P.HATA_METINLERI), list(P.HATA_METINLERI_EN))

    def test_kapanacaklar(self):
        """Listede olmayan kayıt gösterilir, onaysız ve boş anahtarla kapanmaz; dosyanın sağlamlığına bakılmaz (denetim 4)."""
        for v in V['kapanacak']:
            k = P.kapanacaklar(v['mevcut'], v['gelen'], **secenek(v['secenekler']))
            self.assertEqual(k, secenek(v['beklenen']), v['ad'])
            if v['tr'] is not None:
                self.assertEqual([P.kapanacak_metni(k), P.kapanacak_metni(k, 'en')], [v['tr'], v['en']], v['ad'])
        self.assertIn('300 kaydın 1 tanesi (%<1)', P.kapanacak_metni(P.kapanacaklar(range(1, 301), range(1, 300))))

    def test_cok_satirli_not_yanlis_alarm(self):
        """Gerçek çok satırlı notlar (ayraçlı, madde listeli, kod anan) en çok %2 dosyada uyarı verir; tek tırnak çiftinin sonraki
        satırı yuttuğu, ilk sütunu kod olan dosyaların hepsi yazma_engeli'nde durur. Hakem: üreticinin kendisi."""
        r, alarm = random.Random(4101), 0
        n1 = ['Bant durdu', 'Motor ısındı', 'Rulman sesi var', 'Müşteri arandı']
        n2 = ['rulman değişti; test edildi', '2. kez arandı; dönülecek', '1) kapağı aç; 2) temizle', 'YZ-07 ile aynı', '- kayış', 'bkz. YZ-12; aynı model']
        for _ in range(200):
            bas = ['No', 'Müşteri', 'Tutar', 'Not'][:r.choice([2, 3, 4])]
            bas[-1] = 'Not'
            tam = [[f'YZ-{i:02d}', r.choice(['Ali Er', 'Ece Su']), f'{r.randint(1, 999)},5'][:len(bas) - 1]
                   + ['\n'.join([r.choice(n1)] + r.sample(n2, r.randint(0, 3)))] for i in range(1, r.choice([6, 21, 61]))]
            t = P.tablo_oku(P.csv_yaz([bas] + tam))
            self.assertEqual([x['hucreler'] for x in t['satirlar']], tam)
            alarm += P.yazma_engeli(t) is not None
            duz = [';'.join([*s[:-1], s[-1].split('\n')[0]]) for s in tam]
            i = r.randrange(len(duz) - 1)
            duz[i], duz[i + 1] = duz[i].rsplit(';', 1)[0] + ';"' + duz[i].rsplit(';', 1)[1], duz[i + 1] + '"'
            self.assertIsNotNone(P.yazma_engeli(P.tablo_oku('\r\n'.join([';'.join(bas)] + duz))), duz[i:i + 2])
        self.assertLessEqual(alarm, 4)

    def test_sonda_eksik_alan(self):
        """Denetim 3-01: boş son hücrelerin ayracı yazılmamış 120 dosyada sağlam satır kaybı 0; ortadan alanı düşen satırların
        en az %80'i atlanır (kalanı türü aynı sütuna kayar: Tutar yerine Miktar) ve içeri giren kaymış satırın hepsi doldurulanlar'dadır. Hakem: üreticinin hücreleri."""
        r = random.Random(27)
        adres = ['Atatürk Cad. No:5, Kat 2, Kadıköy', 'Merkez Mah. 12/4', 'Fevzi Çakmak Sk. No 7, Bornova', 'Çınarlı']
        bas = ['Sipariş No', 'Müşteri', 'Adres', 'Tarih', 'Tutar', 'Miktar', 'Açıklama', 'Onay']
        kayan = giren = 0
        for n in range(120):
            tam = []
            for i in range(60):
                bos = [x if r.random() < 0.4 else '' for x in ('acil', 'evet')]
                tam.append([f'SP{i:05d}', r.choice(['Ayşe Işık', 'Ali Er']), r.choice(adres), f'{r.randint(1, 28):02d}.12.2026',
                            f'{r.randint(1, 99999)},{r.randint(10, 99)}', str(r.randint(1, 900)), *bos])
            yazilan, bozuk = [], set()
            for i, s in enumerate(tam):
                s = list(s)
                if n % 2 and r.random() < 0.1:
                    del s[r.randrange(1, 5)]
                    bozuk.add(i + 2)
                while s[-1] == '':
                    s.pop()
                yazilan.append(s)
            t = P.tablo_oku(P.csv_yaz([bas] + yazilan))
            okunan = {x['satir']: x['hucreler'] for x in t['satirlar']}
            self.assertEqual(t['ayrac'], ';')
            for i, s in enumerate(tam):
                if i + 2 not in bozuk:
                    self.assertEqual(okunan.get(i + 2), s, (n, i))
            kayan += len(bozuk)
            giren += len(bozuk & set(okunan))
            self.assertLessEqual(bozuk & set(okunan), set(t['doldurulanlar']))
        self.assertGreater(kayan, 200)
        self.assertLess(giren, kayan * 0.2)

    def test_cok_satirli_gidis_donus(self):
        """Uygulamanın yazdığı dosya geri okunur: çok satırlı, ayraçlı, tırnaklı hücreler (is-uygulamalari-2-2-01)."""
        satirlar = [['No', 'Açıklama', 'İşlem', 'Not']]
        for i in range(1, 201):
            satirlar.append([str(i), f'Bant {i} durdu;\r\nmotor "M{i}" ısındı', 'rulman\ndeğişti' if i % 3 else '12" boru, 3 adet', '' if i % 5 else 'a;b'])
        for ayrac in (';', ',', '\t', '|'):
            t = P.tablo_oku(P.csv_yaz(satirlar, ayrac=ayrac), ornek_denetimi=False)
            self.assertEqual([t['basliklar']] + [r['hucreler'] for r in t['satirlar']], satirlar, ayrac)
            self.assertEqual((t['ayrac'], t['uyarilar'], t['atlananlar']), (ayrac, [], []))


class Esitlik(unittest.TestCase):
    """İki eş aynı girdide aynı sonucu verir: 2.000 tohumlu rastgele CSV (ayraç, tırnak, çok satırlı hücre, üst ve dip
    satırlar, eksik/fazla alan, kodlama). Sağlam dosyalarda hakem üreticinin yazdığı hücreler ve Python csv (strict)."""
    ADET, TOHUM = 2000, 20261227

    @classmethod
    def setUpClass(cls):
        cls.vakalar = esitlik_uret.uret(cls.ADET, cls.TOHUM)
        cls.py = json.loads(json.dumps(esitlik_kos.kos(P, cls.vakalar)))

    def test_iki_es_ayni_sonuc(self):
        node = shutil.which('node')
        if not node:
            self.skipTest('node yok')
        with tempfile.TemporaryDirectory() as d:
            yol = os.path.join(d, 'vakalar.json')
            json.dump(self.vakalar, open(yol, 'w', encoding='utf-8'), ensure_ascii=False)
            cikti = subprocess.run([node, os.path.join(BURASI, 'esitlik-kos.mjs'), yol], capture_output=True, text=True, check=True).stdout
        js = json.loads(cikti)
        self.assertEqual(len(js), self.ADET)
        farkli = [v['no'] for v, a, b in zip(self.vakalar, js, self.py) if a != b]
        self.assertEqual(farkli, [], f'{len(farkli)} vakada JS ve Python farklı')
        self.assertEqual([c['no'] for c in js if 'cokme' in json.dumps(c)], [])

    def test_saglam_dosyada_hakem(self):
        import csv
        import io
        saglam = [(v, c) for v, c in zip(self.vakalar, self.py) if 'saglam' in v['tur']]
        self.assertGreaterEqual(len(saglam), 300)

        def kirp(tablo):
            return [[h.strip(' \t\r\n\u00a0') for h in r] for r in tablo]
        for v, c in saglam:
            t = c['tablo']
            okunan = [t['basliklar']] + [r['hucreler'] for r in t['satirlar']]
            self.assertEqual(okunan, kirp([v['beklenen']['basliklar']] + v['beklenen']['satirlar']), v['no'])
            # Temiz dosyada uyarı ve atlanan satır yanlış alarmdır
            self.assertEqual((t['uyarilar'], t['atlananlar'], t['ayrac']), ([], [], v['ayrac']), v['no'])
            if 'metin' in v:    # ikinci hakem: Python csv modülü, katı kipte
                hakem = list(csv.reader(io.StringIO(v['metin'], newline=''), delimiter=v['ayrac'], strict=True))
                self.assertEqual(okunan, kirp(hakem), v['no'])


if __name__ == '__main__':
    unittest.main()
