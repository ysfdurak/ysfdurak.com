"""Sunucu kurum kitinin demo anahtarları (15 Aralık 2026).

Nabız kiti MOD=demo ile çıkmıştı: üretici KURUM listesinde Nabız'ın demo anahtarı (MOD) yoktu, duman testi de Nabız'da
anlamı olmayan DEMO_MODE=false ile koşuyordu. Demo kipinde kurum alanı her gün örnek veriyle baştan yazıldığı için
kılavuzu izleyen kurumun verisi silinirdi. Bu test her projenin demo anahtarının kitte kurum değerine çevrildiğini ve
duman testinin aynı değerle koştuğunu denetler.

Kullanım: python3 -m unittest araclar/kurulum/test_sunucu_kit.py
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sunucu_kit_uret as kit  # noqa: E402

# Demo değerleri: üretici bunları kurum değerine çevirmeli
DEMO_DEGERI = {'DEMO_MODE': 'true', 'MOD': 'demo', 'SENTETIK': 'true', 'EMANET_ZIYARETCI': '1',
               'MCP_ENABLED': 'true', 'MCP_ACIK': '1', 'EMANET_MCP': '1'}


def env_uret(anahtar, ornek):
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, '.env.example'), 'w', encoding='utf-8').write(ornek)
        return kit.env(d, kit.PROJELER[anahtar])


def degerler(metin):
    out = {}
    for s in metin.splitlines():
        if '=' in s and not s.startswith('#'):
            k, v = s.split('=', 1)
            out[k.strip()] = v.strip()
    return out


class DemoAnahtari(unittest.TestCase):
    def test_her_proje_kitte_kurum_kipinde(self):
        for anahtar, demo in kit.DEMO_ANAHTARI.items():
            with self.subTest(proje=anahtar):
                self.assertIn(demo, kit.KURUM, f'{demo} KURUM listesinde yok')
                ornek = '\n'.join(f'{k}={v}' for k, v in DEMO_DEGERI.items()) + '\nAPP_URL=https://x.test/\n'
                d = degerler(env_uret(anahtar, ornek))
                self.assertEqual(d[demo], kit.KURUM[demo], f'{anahtar}: kitte {demo}={d[demo]}')
                for k in ('MCP_ENABLED', 'MCP_ACIK', 'EMANET_MCP'):
                    self.assertEqual(d[k], kit.KURUM[k], f'{anahtar}: kitte {k} açık kaldı')

    def test_duman_testi_kurum_kipinde_koşar(self):
        for anahtar, demo in kit.DEMO_ANAHTARI.items():
            with self.subTest(proje=anahtar):
                d = degerler(kit.PROJELER[anahtar]['duman'])
                self.assertEqual(d.get(demo), kit.KURUM[demo],
                                 f'{anahtar}: duman testi {demo}={kit.KURUM[demo]} ile koşmalı (şimdi: {d.get(demo)})')

    def test_demo_anahtarı_olan_her_proje_listede(self):
        # Demo/ziyaretçi kipi olan bütün sunucu projeleri DEMO_ANAHTARI'nda olmalı; yeni proje unutulmasın
        demosuz = {'nabiz-analiz', 'diyalog-atolyesi', 'termin-olasiligi'}  # ziyaretçi alanı ya da örnek veri üreticisi yok
        self.assertEqual(set(kit.PROJELER) - set(kit.DEMO_ANAHTARI) - demosuz, set())

    def test_nabiz_kurum_girisi_eklenir(self):
        d = degerler(env_uret('nabiz', 'MOD=demo\nSITE_SIFRESI=\n'))
        self.assertEqual(d['MOD'], 'kurum')
        self.assertEqual(d['GIRIS'], 'kisi')


class KapAyari(unittest.TestCase):
    def test_node_yigini_korunur_demo_ayari_atilir(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'deploy'))
            open(os.path.join(d, 'deploy/docker-compose.ortak.yml'), 'w', encoding='utf-8').write(
                'name: x\nservices:\n  x:\n    build: .\n    environment:\n      NODE_OPTIONS: --max-old-space-size=208\n'
                '      EMANET_MCP: "1"\n    mem_limit: 320m\n')
            c = kit.compose(d, 'x', kit.PROJELER['nabiz'])
        self.assertIn('NODE_OPTIONS: --max-old-space-size=208', c)
        self.assertNotIn('EMANET_MCP', c)


class Kilavuz(unittest.TestCase):
    def test_yedek_onerisi_calisan_veritabanini_kopyalamaz(self):
        # 22 Aralık 2026: kılavuzlar çalışan SQLite birimini tar ile kopyalatıyordu; yoğun yazmada yedeklerin hepsi bozuk çıktı
        for anahtar, p in kit.PROJELER.items():
            with self.subTest(proje=anahtar):
                t = kit.belge('.', p, anahtar)
                self.assertNotIn('tar czf', t)
                self.assertIn('| Yedek |', t)
                self.assertNotRegex(t, r'\{[A-Z_]+\}', 'doldurulmamış yer tutucu')

    def test_zimmet_ilk_yonetici_komutu_var_olan_komut(self):
        self.assertNotIn('kullanici.js ekle', kit.PROJELER['zimmet']['ilk'])


if __name__ == '__main__':
    unittest.main()
