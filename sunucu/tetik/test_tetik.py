"""tetik.py testi: sahte GitHub API'si ve sahte saatle.
Çalıştırma: python3 -m unittest sunucu/tetik/test_tetik.py
"""
import http.server
import json
import os
import pathlib
import re
import shutil
import tempfile
import threading
import unittest
import importlib.util

BURASI = pathlib.Path(__file__).parent
KOK_DEPO = BURASI.parent.parent


class Sahte(http.server.BaseHTTPRequestHandler):
    istekler, dispatch_kodu = [], 204

    def _cevap(self, kod, govde=None):
        b = json.dumps(govde).encode() if govde is not None else b''
        self.send_response(kod)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        Sahte.istekler.append(('GET', self.path))
        if re.fullmatch(r'/repos/ysfdurak/[^/]+', self.path):
            return self._cevap(200, {'default_branch': 'main'})
        if '/actions/workflows/' in self.path:
            return self._cevap(200, {'state': 'active'})
        self._cevap(404, {'message': 'Not Found'})

    def do_POST(self):
        uzunluk = int(self.headers.get('Content-Length') or 0)
        govde = json.loads(self.rfile.read(uzunluk) or b'{}')
        Sahte.istekler.append(('POST', self.path, govde))
        if self.path.endswith('/dispatches'):
            kod = Sahte.dispatch_kodu
            return self._cevap(kod, None if kod == 204 else {'message': 'Resource not accessible by personal access token'})
        self._cevap(200, {})  # ntfy

    def log_message(self, *a):
        pass


def yukle():
    spec = importlib.util.spec_from_file_location('tetik', BURASI / 'tetik.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class Tetik(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sunucu = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Sahte)
        threading.Thread(target=cls.sunucu.serve_forever, daemon=True).start()
        cls.adres = f'http://127.0.0.1:{cls.sunucu.server_address[1]}'

    @classmethod
    def tearDownClass(cls):
        cls.sunucu.shutdown()

    def setUp(self):
        self.d = tempfile.mkdtemp()
        Sahte.istekler, Sahte.dispatch_kodu = [], 204
        (pathlib.Path(self.d) / 'takvim.txt').write_text(
            '7 1 * * *  ysfdurak.com ortak-yuk-testi.yml\n41 4 * * *  ysfdurak.com istemci-performans.yml hepsi=false\n47 5 * * 1  destek-merkezi ajan.yml  # pazartesi\n23 9 1 * *  kalkan durum.yml\n')
        self.eski = dict(os.environ)
        os.environ.update({'TETIK_KOK': self.d, 'TETIK_TAKVIM': str(pathlib.Path(self.d) / 'takvim.txt'), 'TETIK_API': self.adres,
                           'GITHUB_TOKEN': 'sahte', 'NOBETCI_URL': self.adres + '/konu', 'TETIK_ENV': '/yok'})

    def tearDown(self):
        os.environ.clear()
        os.environ.update(self.eski)
        shutil.rmtree(self.d)

    def kos(self, an, *arg):
        os.environ['TETIK_SIMDI'] = an
        return yukle().main(list(arg))

    def dispatchler(self):
        return [i[1].split('/')[3] + '/' + i[1].split('/')[6] for i in Sahte.istekler if i[0] == 'POST' and i[1].endswith('/dispatches')]

    def bildirimler(self):
        return [i[2] for i in Sahte.istekler if i[0] == 'POST' and not i[1].endswith('/dispatches')]

    def test_zamaninda_bir_kez(self):
        # Perşembe 10 Aralık 2026, Türkiye saati
        self.assertEqual(self.kos('2026-12-11T01:05:00+03:00'), 0)
        self.assertEqual(self.dispatchler(), [])
        self.kos('2026-12-11T01:10:00+03:00')
        self.assertEqual(self.dispatchler(), ['ysfdurak.com/ortak-yuk-testi.yml'])
        post = [i for i in Sahte.istekler if i[0] == 'POST'][0]
        self.assertEqual(post[2], {'ref': 'main'})
        self.kos('2026-12-11T01:15:00+03:00')
        self.assertEqual(len(self.dispatchler()), 1, 'aynı zaman dilimi ikinci kez tetiklendi')
        self.kos('2026-12-12T01:10:00+03:00')
        self.assertEqual(len(self.dispatchler()), 2, 'ertesi gece tetiklenmedi')

    def test_girdiler_gonderilir(self):
        self.kos('2026-12-11T04:45:00+03:00')
        post = [i for i in Sahte.istekler if i[0] == 'POST' and 'istemci-performans' in i[1]]
        self.assertEqual(post[0][2], {'ref': 'main', 'inputs': {'hepsi': 'false'}})
        self.kos('2026-12-11T09:00:00+03:00', 'simdi', 'ysfdurak.com', 'istemci-performans.yml')
        post = [i for i in Sahte.istekler if i[0] == 'POST' and 'istemci-performans' in i[1]]
        self.assertEqual(post[-1][2]['inputs'], {'hepsi': 'false'}, 'elle başlatma takvimdeki girdiyi kullanmadı')

    def test_dal_yazilan_satir_o_dalda_baslar(self):
        # 23 Aralık 2026: Kesit'in durum.yml'si `kaynak` dalında; ana dalda başlatılamaz, GitHub zamanlayıcısı da görmez.
        (pathlib.Path(self.d) / 'takvim.txt').write_text('23 9 1 * *  kesit-sql@kaynak durum.yml\n23 9 1 * *  kalkan durum.yml\n')
        self.assertEqual(self.kos('2027-01-01T09:25:00+03:00'), 0)
        g = {i[1]: i[2]['ref'] for i in Sahte.istekler if i[0] == 'POST' and i[1].endswith('/dispatches')}
        self.assertEqual(g, {'/repos/ysfdurak/kesit-sql/actions/workflows/durum.yml/dispatches': 'kaynak',
                             '/repos/ysfdurak/kalkan/actions/workflows/durum.yml/dispatches': 'main'})
        Sahte.istekler = []
        self.assertEqual(self.kos('2027-01-01T09:25:00+03:00', 'dene'), 0)
        self.assertIn(('GET', '/repos/ysfdurak/kesit-sql/actions/workflows/durum.yml'), Sahte.istekler)

    def test_gercek_takvim_okunur(self):
        satirlar = yukle().takvim_oku(BURASI / 'takvim.txt')
        pusula = [x for x in satirlar if (x['depo'], x['akis']) == ('pusula-is-takip', 'yuk-testi.yml')]
        self.assertEqual(pusula[0]['girdiler'], {'kademeler': '1000'}, 'Pusula gece koşusu yalnız 1000 kişi olmalı')

    def test_saat_utc_degil_turkiye(self):
        # 01:07 TR = 22:07 UTC (önceki gün); UTC ile yazılmış an da aynı sonucu vermeli
        self.kos('2026-12-10T22:09:00+00:00')
        self.assertEqual(self.dispatchler(), ['ysfdurak.com/ortak-yuk-testi.yml'])

    def test_bayat_zaman_atlanir_gec_acilis_yakalanir(self):
        self.kos('2026-12-11T03:00:00+03:00')   # 01:07'den 113 dk sonra: pencere (90) dışında
        self.assertEqual(self.dispatchler(), [])
        self.kos('2026-12-12T02:20:00+03:00')   # 73 dk sonra: sunucu geç açıldı, yine de başlatılır
        self.assertEqual(self.dispatchler(), ['ysfdurak.com/ortak-yuk-testi.yml'])

    def test_haftalik_ve_aylik(self):
        self.kos('2026-12-14T05:50:00+03:00')   # Pazartesi
        self.assertIn('destek-merkezi/ajan.yml', self.dispatchler())
        Sahte.istekler.clear()
        self.kos('2026-12-15T05:50:00+03:00')   # Salı
        self.assertNotIn('destek-merkezi/ajan.yml', self.dispatchler())
        self.kos('2027-01-01T09:30:00+03:00')
        self.assertIn('kalkan/durum.yml', self.dispatchler())

    def test_hata_bir_kez_bildirilir_ve_yeniden_denenir(self):
        Sahte.dispatch_kodu = 403
        self.assertEqual(self.kos('2026-12-11T01:10:00+03:00'), 1)
        self.kos('2026-12-11T01:15:00+03:00')
        self.assertEqual(len(self.dispatchler()), 2, 'hatadan sonra yeniden denenmedi')
        self.assertEqual(len(self.bildirimler()), 1, 'aynı hata için birden çok bildirim')
        self.assertIn('HTTP 403', self.bildirimler()[0]['message'])
        Sahte.dispatch_kodu = 204
        self.kos('2026-12-11T01:20:00+03:00')
        self.kos('2026-12-11T01:25:00+03:00')
        self.assertEqual(len(self.dispatchler()), 3, 'başarıdan sonra tekrar tetiklendi')
        gunluk = (pathlib.Path(self.d) / 'gunluk.txt').read_text()
        self.assertIn('HATA', gunluk)
        self.assertIn('TAMAM', gunluk)

    def test_anahtar_yoksa_durur(self):
        del os.environ['GITHUB_TOKEN']
        self.assertEqual(self.kos('2026-12-11T01:10:00+03:00'), 2)
        self.assertEqual(self.dispatchler(), [])

    def test_bozuk_takvim(self):
        (pathlib.Path(self.d) / 'takvim.txt').write_text('7 1 * *  ysfdurak.com x.yml\n')
        with self.assertRaises(ValueError):
            self.kos('2026-12-11T01:10:00+03:00')
        (pathlib.Path(self.d) / 'takvim.txt').write_text('*/5 1 * * *  ysfdurak.com x.yml\n')
        with self.assertRaises(ValueError):
            self.kos('2026-12-11T01:10:00+03:00')
        (pathlib.Path(self.d) / 'takvim.txt').write_text('5 1 * * *  ysfdurak.com x.yml hepsi\n')
        with self.assertRaises(ValueError):
            self.kos('2026-12-11T01:10:00+03:00')


class Kapsam(unittest.TestCase):
    """Bu depoda zamanlanmış her iş akışı (sağlık kontrolü hariç) gerçek takvimde olmalı;
    yoksa yeni iş akışı yine GitHub'ın geç zamanlayıcısına kalır."""

    def test_takvim_bu_depodaki_zamanlanmis_akislari_kapsar(self):
        m = yukle()
        takvim = {(s['depo'], s['akis']) for s in m.takvim_oku(BURASI / 'takvim.txt')}
        eksik = []
        for p in sorted((KOK_DEPO / '.github' / 'workflows').glob('*.yml')):
            metin = p.read_text(encoding='utf-8')
            if re.search(r'^\s*-\s*cron:', metin, re.M) and p.name != 'saglik-kontrolu.yml':
                if ('ysfdurak.com', p.name) not in takvim:
                    eksik.append(p.name)
                if not re.search(r'^\s*workflow_dispatch:', metin, re.M):
                    eksik.append(p.name + ' (workflow_dispatch yok: sunucudan başlatılamaz)')
        self.assertEqual(eksik, [], 'sunucu/tetik/takvim.txt eksik: ' + ', '.join(eksik))

    def test_istatistik_arsivi_actions_zamanlayicisinda_degil(self):
        """İstatistik arşivi sunucuda koşar (24 Aralık 2026): gizli depoda zamanlanmış Actions işi dakika kotasına
        takılınca hiç başlamadı. Şablonda cron, takvimde satır olmamalı; elle yedek için workflow_dispatch kalır."""
        m = yukle()
        takvim = {(s['depo'], s['akis']) for s in m.takvim_oku(BURASI / 'takvim.txt')}
        metin = (KOK_DEPO / 'sablonlar/istatistik/arsiv.yml').read_text(encoding='utf-8')
        self.assertNotRegex(metin, r'(?m)^\s*-\s*cron:', 'arşivin gece koşusu sunucuda: sunucu/istatistik')
        self.assertRegex(metin, r'(?m)^\s*workflow_dispatch:')
        self.assertNotIn(('istatistik', 'arsiv.yml'), takvim)
        self.assertTrue((KOK_DEPO / 'sunucu/istatistik/ysf-istatistik.sh').exists())


if __name__ == '__main__':
    unittest.main()
