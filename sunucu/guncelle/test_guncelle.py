"""guncelle.py testi: sahte git, docker ve GitHub API'siyle (ağ ve sunucu gerekmez).
Çalıştırma: python3 -m unittest sunucu/guncelle/test_guncelle.py
"""
import importlib.util
import json
import os
import pathlib
import shutil
import tempfile
import unittest

BURASI = pathlib.Path(__file__).parent
A, B, C = 'a' * 40, 'b' * 40, 'c' * 40


def yukle():
    spec = importlib.util.spec_from_file_location('guncelle', BURASI / 'guncelle.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class Dunya:
    """Sunucunun sahtesi: depolar (yerel/uzak sha), kaplar (imaj, sağlık), GitHub koşuları."""

    def __init__(self, ev):
        self.ev = ev
        self.uzak, self.yerel, self.degisen = {}, {}, {}
        self.imaj = {}            # kap → (id, ad)
        self.saglik = {}          # kap → 'true healthy' | 'true unhealthy' ...
        self.yeni_saglik = {}     # kurulumdan sonra kabın sağlığı
        self.betik_kodu = 0
        self.yedek = (0, 'YEDEK /var/backups/postgres/kurulum-oncesi/destek_1.db.gz\n')
        self.cekilen = None       # betik istenenden başka commit kurarsa
        self.kosular = {}         # sha → [koşu]
        self.prler = {}           # merge sha → head sha
        self.cagrilar, self.haberler, self.metinler = [], [], []
        self.caddy = 'true'
        self.altyapi = 'd' * 40   # depodaki sunucu/altyapi ağacı
        self.sinama = (0, 'SINAMA TAMAM 11 proje\n')

    def calistir(self, args, kullanici=False, cwd=None, sure=120):
        self.cagrilar.append((tuple(args), cwd))
        a = list(args)
        if a[:2] == ['git', 'ls-remote']:
            depo = a[2].rsplit('/', 1)[1][:-4]
            return (0, f'{self.uzak[depo]}\tHEAD\n') if depo in self.uzak else (2, '')
        if a[:2] == ['git', '-C']:
            yol, alt = a[2], a[3]
            ad = os.path.basename(yol)
            if alt == 'rev-parse' and a[4].startswith('HEAD:'):
                return 0, self.altyapi + '\n'
            if alt == 'rev-parse':
                return (0, self.yerel[ad] + '\n') if ad in self.yerel else (128, '')
            if alt == 'diff':
                return 0, '\n'.join(self.degisen.get(ad, []))
            if alt == 'pull':
                self.yerel[ad] = self.uzak[ad]
                return 0, ''
            if alt == 'log':  # commit yalnız depoya çekildiyse okunur
                return (0, 'Örnek değişiklik (#1)\n') if self.yerel.get(ad) == a[-1] else (128, 'bad object')
            return 0, ''
        if a[0] == 'env' and a[-1] == 'sinama':
            return self.sinama
        if a[0] == 'bash' and a[1].endswith('yedek.sh'):
            return self.yedek
        ortam = {}
        while a[0] == 'env' or '=' in a[0]:
            if '=' in a[0]:
                ortam.update([a[0].split('=', 1)])
            a = a[1:]
        if a[0] == 'bash':  # kurulum betiği: kodu çeker, yeni imajı derler
            betik = os.path.basename(a[1])
            if betik == 'caddy-kur.sh':
                with open(os.path.join(self.ev, '.ysf-altyapi-surum'), 'w') as f:
                    f.write(self.altyapi + '\n')
                return 0, ''
            ad = {'kurulum-destek.sh': 'destek-merkezi', 'kurulum-olcum.sh': 'ysfdurak.com'}[betik]
            kap = {'kurulum-destek.sh': 'destek', 'kurulum-olcum.sh': 'olcum'}[betik]
            self.yerel[ad] = self.cekilen or ortam.get('YSF_HEDEF') or self.uzak.get(ad, self.yerel.get(ad))
            if self.betik_kodu == 0:
                self.imaj[kap] = ('sha256:yeni', self.imaj[kap][1])
                self.saglik[kap] = self.yeni_saglik.get(kap, 'true healthy')
            return self.betik_kodu, 'betik çıktısı'
        if a[:2] == ['docker', 'inspect']:
            kap, bicim = a[-1], a[3]
            if kap == 'caddy':
                return 0, self.caddy
            if kap not in self.imaj:
                return 1, 'No such object'
            return 0, (f'{self.imaj[kap][0]} {self.imaj[kap][1]}' if '.Image' in bicim else self.saglik[kap])
        if a[:2] == ['docker', 'tag']:
            for k, (i, ad) in self.imaj.items():
                if ad == a[3]:
                    self.imaj[k] = (a[2], ad)
            return 0, ''
        if a[:3] == ['docker', 'compose', '-f']:
            for k, (i, _) in self.imaj.items():
                if i == 'sha256:eski':
                    self.saglik[k] = 'true healthy'
            return 0, ''
        return 0, ''

    def istek(self, yol):
        if '/pulls' in yol:
            sha = yol.split('/commits/')[1].split('/')[0]
            h = self.prler.get(sha)
            return 200, ([{'merge_commit_sha': sha, 'merged_at': '2026-12-21T10:00:00Z', 'head': {'sha': h}}] if h else [])
        if 'head_sha=' in yol:
            sha = yol.split('head_sha=')[1].split('&')[0]
            olay = 'push' if 'event=push' in yol else None
            return 200, {'workflow_runs': [k for k in self.kosular.get(sha, []) if not olay or k['event'] == olay]}
        return 404, None


def kosu(ad, olay, durum='completed', sonuc='success'):
    return {'name': ad, 'path': f'.github/workflows/{ad}.yml', 'event': olay, 'status': durum, 'conclusion': sonuc}


class Guncelle(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.ev = os.path.join(self.t, 'ev')
        for d in ('destek-merkezi', 'ysfdurak.com'):
            os.makedirs(os.path.join(self.ev, d, '.git'))
        liste = os.path.join(self.t, 'projeler.txt')
        with open(liste, 'w', encoding='utf-8') as f:
            f.write('destek destek-merkezi destek-merkezi kurulum-destek.sh destek deploy/docker-compose.ortak.yml\n'
                    'kalkan kalkan kalkan kurulum-kalkan.sh kalkan deploy/docker-compose.ortak.yml\n'
                    'olcum ysfdurak.com ysfdurak.com kurulum-olcum.sh olcum sunucu/olcum/compose.yml sunucu/olcum/\n')
        self.liste, self.prog = liste, os.path.join(self.t, 'bin', 'ysf-guncelle')
        os.makedirs(os.path.dirname(self.prog))
        with open(self.prog, 'w') as f:
            f.write('eski program\n')
        os.environ.update(GUNCELLE_KOK=os.path.join(self.t, 'kok'), GUNCELLE_LISTE=liste, GUNCELLE_EV=self.ev,
                          GUNCELLE_PROGRAM=self.prog,
                          GUNCELLE_SIMDI='2026-12-21T12:00:00+03:00', NOBETCI_URL='',
                          GUNCELLE_TETIK=str(BURASI.parent / 'tetik' / 'tetik.py'), GUNCELLE_TAKVIM=os.path.join(self.t, 'takvim.txt'))
        self.m = yukle()
        self.w = Dunya(self.ev)
        self.m.calistir, self.m.istek, self.m.bekle = self.w.calistir, self.w.istek, lambda sn: None
        self.m.haber = lambda b, mt, oncelik=4: (self.w.haberler.append((b, oncelik)), self.w.metinler.append(mt))
        w = self.w
        w.uzak = {'ysfdurak.com': A, 'destek-merkezi': B}
        w.yerel = {'ysfdurak.com': A, 'destek-merkezi': A}
        w.imaj = {'destek': ('sha256:eski', 'destek-destek'), 'olcum': ('sha256:o', 'olcum-olcum')}
        w.saglik = {'destek': 'true healthy', 'olcum': 'true healthy'}

    def tearDown(self):
        shutil.rmtree(self.t)
        for k in ('GUNCELLE_TETIK', 'GUNCELLE_TAKVIM', 'GUNCELLE_KOK', 'GUNCELLE_LISTE', 'GUNCELLE_EV', 'GUNCELLE_SIMDI', 'NOBETCI_URL'):
            os.environ.pop(k, None)

    def durum(self):
        with open(os.path.join(self.t, 'kok', 'durum.json'), encoding='utf-8') as f:
            return json.load(f)

    def betikler(self):   # kurulum betikleri (kurulum öncesi yedek ayrı denenir)
        return [a[-1] for a, _ in self.w.cagrilar if 'bash' in a[:3] and a[-1].endswith('.sh') and 'caddy-kur' not in a[-1]]

    def _yesil(self):
        self.w.kosular = {B: [kosu('test', 'push')]}

    def test_kurulumdan_once_yedek_alinir_alinamazsa_kurulmaz(self):
        self._yesil()
        self.w.yedek = (1, 'yedek alınamadı: disk dolu\n')
        self.m.tur(); self.m.tur()
        self.assertEqual(self.w.yerel['destek-merkezi'], A, 'yeni sürüm kurulmadı')
        self.assertEqual([h for h, _ in self.w.haberler], ['destek: yedek alınamadı, yeni sürüm kurulmadı'], 'bir kez haber')
        self.w.yedek = (0, 'YOK demo kipi\n')   # sorun geçince kendiliğinden kurulur
        self.m.tur()
        self.assertEqual(self.w.yerel['destek-merkezi'], B)

    def test_bozuk_kurulum_haberinde_yedegin_yeri_yazar(self):
        self._yesil()
        self.w.yeni_saglik['destek'] = 'true unhealthy'
        self.m.tur()
        self.assertIn('kurulum-oncesi/destek_1.db.gz', self.w.metinler[-1])

    def test_yalniz_testi_yesil_commit_kurulur(self):
        self._yesil()
        self.m.tur()
        betik = next(a for a, _ in self.w.cagrilar if a[-1].endswith('kurulum-destek.sh'))
        self.assertIn(f'YSF_HEDEF={B}', betik)

    def test_betik_baska_surum_kurarsa_basarili_sayilmaz(self):
        self._yesil()
        self.w.cekilen = C
        self.m.tur()
        self.assertNotEqual(self.m.durum_oku()['kurulu'].get('destek'), B)

    def test_haftada_bir_eski_imaj_silinir_veriye_dokunulmaz(self):
        self.m.tur(); self.m.tur()
        prune = [a for a, _ in self.w.cagrilar if 'prune' in a]
        self.assertEqual([a[1] for a in prune], ['image', 'builder'], 'haftada bir kez')
        self.assertFalse([a for a in prune if '-a' in a or '--all' in a or 'volume' in a or 'system' in a])
        os.environ['GUNCELLE_SIMDI'] = '2026-12-29T12:00:00+03:00'
        self.m.tur()
        self.assertEqual(len([a for a, _ in self.w.cagrilar if 'prune' in a]), 4)

    def test_github_bir_saat_okunamazsa_bir_kez_haber(self):
        self.w.uzak = {}
        for _ in range(20):
            self.m.tur()
        self.assertEqual([h for h, _ in self.w.haberler], ["Güncelleyici GitHub'ı okuyamıyor"])

    def test_liste_gercek_dosya_ve_sira(self):
        p = self.m.projeler_oku(BURASI / 'projeler.txt')
        adlar = [x['ad'] for x in p]
        self.assertLess(adlar.index('ariza'), adlar.index('nabiz-analiz'))
        self.assertLess(adlar.index('nabiz-analiz'), adlar.index('nabiz'))
        kok = BURASI.parent
        for x in p:
            self.assertTrue((kok / x['betik']).is_file(), x['betik'])
        self.assertEqual(next(x for x in p if x['ad'] == 'olcum')['yol'], 'sunucu/olcum/')

    def test_degerlendir(self):
        d = self.m.degerlendir
        self.assertIsNone(d([]))
        self.assertIsNone(d([kosu('kurulum-kiti', 'push', 'in_progress', None)]))  # ilgisiz iş beklenmez
        self.assertEqual(d([kosu('test', 'push', 'in_progress', None)]), 'bekle')
        self.assertEqual(d([kosu('test', 'push'), kosu('ci', 'push', sonuc='failure')]), 'hayir')
        self.assertEqual(d([kosu('test', 'push'), kosu('test', 'push', sonuc='cancelled')]), 'evet')

    def test_yesil_pr_hemen_kurulur(self):
        self.w.prler[B] = C
        self.w.kosular[C] = [kosu('test', 'pull_request')]
        self.w.kosular[B] = [kosu('test', 'push', 'in_progress', None)]  # main koşusu beklenmez: PR yeşil
        self.m.tur()
        self.assertEqual(len(self.betikler()), 1)
        d = self.durum()
        self.assertEqual(d['kurulu']['destek'], B)
        self.assertEqual(d['son']['destek']['sonuc'], 'kuruldu')
        self.assertIn(('destek güncellendi', 2), self.w.haberler)
        self.assertIn('Örnek değişiklik (#1)', self.w.metinler[-1])  # kısa kimlik değil, başlık
        # kurulum yusuf olarak, sitedeki betikle
        self.assertTrue(self.betikler()[0].endswith('ysfdurak.com/sunucu/kurulum-destek.sh'))

    def test_kirmizi_kurulmaz_ve_tekrar_denenmez(self):
        self.w.prler[B] = C
        self.w.kosular[C] = [kosu('test', 'pull_request', sonuc='failure')]
        self.m.tur()
        self.m.tur()
        self.assertEqual(self.betikler(), [])
        self.assertEqual(self.durum()['kotu']['destek'], B)
        self.assertEqual(len([h for h in self.w.haberler if 'kırmızı' in h[0]]), 1)

    def test_sagliksiz_ise_eskiye_doner(self):
        self.w.kosular[B] = [kosu('test', 'push')]
        self.w.yeni_saglik['destek'] = 'true unhealthy'
        self.m.tur()
        komutlar = [c[0] for c in self.w.cagrilar]
        self.assertIn(('docker', 'tag', 'sha256:eski', 'destek-destek'), komutlar)
        up = [c for c in self.w.cagrilar if c[0][:2] == ('docker', 'compose')]
        self.assertEqual(up[0][0][-1], '--no-build')
        self.assertTrue(up[0][1].endswith('destek-merkezi/deploy'))
        self.assertEqual(self.w.imaj['destek'][0], 'sha256:eski')
        d = self.durum()
        self.assertEqual(d['kotu']['destek'], B)
        self.assertIn('eski sürüme dönüldü', d['son']['destek']['sonuc'])
        self.assertEqual([h[1] for h in self.w.haberler if 'kurulamadı' in h[0]], [5])
        self.w.cagrilar.clear()
        self.m.tur()  # aynı commit yeniden denenmez
        self.assertEqual(self.betikler(), [])

    def test_betik_hatasi_imaj_degismediyse_dokunmaz(self):
        self.w.kosular[B] = [kosu('test', 'push')]
        self.w.betik_kodu = 1
        self.m.tur()
        self.assertFalse(any(c[0][:2] == ('docker', 'tag') for c in self.w.cagrilar))
        self.assertIn('imaj değişmemişti', self.durum()['son']['destek']['sonuc'])

    def test_kosu_yoksa_on_dakika_bekler(self):
        self.m.tur()
        self.assertEqual(self.betikler(), [])
        os.environ['GUNCELLE_SIMDI'] = '2026-12-21T12:11:00+03:00'
        self.m.tur()
        self.assertEqual(len(self.betikler()), 1)

    def test_altyapi_degisince_her_sey_durur(self):
        self.w.kosular[B] = [kosu('test', 'push')]
        self.w.uzak['ysfdurak.com'] = C
        self.w.degisen['ysfdurak.com'] = ['sunucu/altyapi/Caddyfile']
        self.m.tur()
        self.m.tur()
        self.assertEqual(self.betikler(), [])
        self.assertFalse(any(c[0][3:4] == ('pull',) for c in self.w.cagrilar if c[0][:2] == ('git', '-C')))
        self.assertEqual(len([h for h in self.w.haberler if 'Altyapı' in h[0]]), 1)

    def test_cekilmis_ama_kurulmamis_altyapi_durdurur(self):
        """YSF-02: altyapı değişikliği başka yoldan (elle git pull, eski betik) sunucuya indiyse de sessiz kalmaz."""
        self.w.kosular[B] = [kosu('test', 'push')]
        self.m.tur()                                    # ilk tur: çalışan altyapı kurulu sayılır, kurulum sürer
        self.assertEqual(len(self.betikler()), 1)
        self.w.altyapi = 'e' * 40
        self.w.uzak['destek-merkezi'] = C
        self.w.kosular[C] = [kosu('test', 'push')]
        self.m.tur()
        self.m.tur()
        self.assertEqual(len(self.betikler()), 1)
        self.assertEqual(len([h for h in self.w.haberler if 'kurulmadı' in h[0]]), 1)
        self.w.calistir(['bash', 'sunucu/caddy-kur.sh'])  # kullanıcı kurdu: kendiliğinden devam eder
        self.m.tur()
        self.assertEqual(len(self.betikler()), 2)

    def test_proje_betikleri_siteyi_cekmez_caddyye_dokunmaz(self):
        for satir in (BURASI / 'projeler.txt').read_text(encoding='utf-8').splitlines():
            p = satir.split('#', 1)[0].split()
            if p:
                metin = (BURASI.parent / p[3]).read_text(encoding='utf-8')
                self.assertNotRegex(metin, r'restart caddy|up -d.*caddy', p[3])
                if p[0] != 'olcum':   # ölçüm servisinin kodu bu depodadır
                    self.assertNotRegex(metin, r'ysfdurak\.com\s*(&&|;)?\s*git pull|-C ~/ysfdurak\.com pull', p[3])

    def test_sunucu_araci_degisince_haber_ama_kurulum_surer(self):
        self.w.kosular[B] = [kosu('test', 'push')]
        self.w.kosular[C] = [kosu('kontrol', 'push')]
        self.w.uzak['ysfdurak.com'] = C
        self.w.degisen['ysfdurak.com'] = ['sunucu/nobetci.sh', 'README.md']
        self.m.tur()
        self.assertEqual(self.w.yerel['ysfdurak.com'], C)
        self.assertTrue(any('elle kurulum' in h[0] for h in self.w.haberler))
        self.assertTrue(any(b.endswith('kurulum-destek.sh') for b in self.betikler()))
        self.assertFalse(any(b.endswith('kurulum-olcum.sh') for b in self.betikler()))  # ölçüm yolu değişmedi

    def test_olcum_yalniz_kendi_yolu_degisince(self):
        self.w.uzak['destek-merkezi'] = A  # destek güncel
        self.w.uzak['ysfdurak.com'] = C
        self.w.kosular[C] = [kosu('kontrol', 'push')]
        self.w.degisen['ysfdurak.com'] = ['sunucu/olcum/src/sunucu.js']
        self.m.tur()
        self.assertEqual([os.path.basename(b) for b in self.betikler()], ['kurulum-olcum.sh'])
        self.assertEqual(self.durum()['kurulu']['olcum'], C)

    def test_kurulu_olmayan_proje_atlanir(self):
        self.w.uzak['kalkan'] = B  # kalkan dizini ve kabı yok: ilk kurulum elle
        self.w.uzak['destek-merkezi'] = A
        self.m.tur()
        self.assertEqual(self.betikler(), [])

    def takvim(self, kurulu, depo):
        os.makedirs(os.path.join(self.ev, 'ysfdurak.com', 'sunucu', 'tetik'), exist_ok=True)
        pathlib.Path(self.t, 'takvim.txt').write_text(kurulu, encoding='utf-8')
        pathlib.Path(self.ev, 'ysfdurak.com', 'sunucu', 'tetik', 'takvim.txt').write_text(depo, encoding='utf-8')
        self.m.tur()
        self.m.tur()
        return pathlib.Path(self.t, 'takvim.txt').read_text(encoding='utf-8')

    def test_takvim_degisince_kendiliginden_kurulur(self):
        yeni = '53 5 * * * aday_atolyesi yuk-testi.yml\n'
        self.assertEqual(self.takvim('53 5 * * 1 aday_atolyesi yuk-testi.yml\n', yeni), yeni)
        self.assertEqual(len([h for h in self.w.haberler if 'takvimi güncellendi' in h[0]]), 1)

    def test_bozuk_ya_da_bos_takvim_eskisini_ezmez(self):
        eski = '53 5 * * 1 aday_atolyesi yuk-testi.yml\n'
        for bozuk in ('53 5 * * aday\n', '# yalnız açıklama\n'):
            self.assertEqual(self.takvim(eski, bozuk), eski)
        self.assertEqual(len([h for h in self.w.haberler if 'okunamadı' in h[0]]), 2)
        self.assertFalse(os.path.exists(os.path.join(self.t, 'takvim.txt.yeni')))

    def test_durdur(self):
        self.w.kosular[B] = [kosu('test', 'push')]
        self.m.main(['durdur'])
        self.m.tur()
        self.assertEqual(self.betikler(), [])
        self.m.main(['devam'])
        self.m.tur()
        self.assertEqual(len(self.betikler()), 1)

    def test_simdi_kotu_isaretini_kaldirir(self):
        self.w.kosular[B] = [kosu('test', 'push', sonuc='failure')]
        self.m.tur()
        self.assertEqual(self.betikler(), [])
        self.assertEqual(self.m.main(['simdi', 'destek']), 0)
        self.assertEqual(len(self.betikler()), 1)
        self.assertNotIn('destek', self.durum()['kotu'])

    def test_caddy_duserse_acil_haber(self):
        self.w.kosular[B] = [kosu('test', 'push')]
        self.w.caddy = 'false'
        self.m.tur()
        self.assertTrue(any('Caddy' in h[0] and h[1] == 5 for h in self.w.haberler))


    # --- kendini güncelleme ---
    def yeni_surum(self, prog='yeni program\n'):
        k = os.path.join(self.ev, 'ysfdurak.com', 'sunucu', 'guncelle')
        os.makedirs(k, exist_ok=True)
        with open(os.path.join(k, 'guncelle.py'), 'w') as f:
            f.write(prog)
        with open(self.liste) as f, open(os.path.join(k, 'projeler.txt'), 'w') as g:
            g.write(f.read())

    def oku(self, yol):
        with open(yol) as f:
            return f.read()

    def test_kendini_gunceller_eskisi_yedekte(self):
        self.yeni_surum()
        self.w.uzak['destek-merkezi'] = A
        self.m.tur()
        self.assertEqual(self.oku(self.prog), 'yeni program\n')
        self.assertEqual(self.oku(os.path.join(self.t, 'kok', 'yedek', 'ysf-guncelle')), 'eski program\n')
        self.assertTrue(self.durum()['kendi']['deneme'])
        self.assertIn(('Güncelleyici kendini güncelledi', 2), self.w.haberler)
        sinama = [c[0] for c in self.w.cagrilar if c[0][-1] == 'sinama'][0]
        self.assertIn('-I', sinama)  # aday yalnız kendi dosyasıyla açılır
        # sonraki turu yeni kod çalıştırır: ilk tur geçince deneme işareti kalkar
        with open(self.liste, 'rb') as f:
            self.m._ACILIS = (b'yeni program\n', f.read())
        self.m.tur()
        self.assertFalse(self.durum()['kendi']['deneme'])

    def test_kurulduğu_turda_deneme_bitmis_sayilmaz(self):
        self.yeni_surum()
        self.w.uzak['destek-merkezi'] = A
        self.m.tur()  # bu turu eski kod çalıştırdı
        self.m.tur()  # _ACILIS hâlâ eski: deneme sürer
        self.assertTrue(self.durum()['kendi']['deneme'])

    def test_deneme_gecmezse_eskisi_kalir_tekrar_denenmez(self):
        self.yeni_surum()
        self.w.uzak['destek-merkezi'] = A
        self.w.sinama = (1, 'Traceback: SyntaxError\n')
        self.m.tur()
        self.m.tur()
        self.assertEqual(self.oku(self.prog), 'eski program\n')
        self.assertEqual(len([c for c in self.w.cagrilar if c[0][-1] == 'sinama']), 1)
        self.assertEqual(len([h for h in self.w.haberler if 'denemeyi geçmedi' in h[0]]), 1)

    def test_ilk_turda_dusen_yeni_surum_eskiye_doner(self):
        self.yeni_surum()
        self.w.uzak['destek-merkezi'] = A
        self.m.tur()
        def patla():
            raise RuntimeError('yeni sürümde hata')
        self.m.tur = patla
        self.assertEqual(self.m.main([]), 1)
        self.assertEqual(self.oku(self.prog), 'eski program\n')
        d = self.durum()
        self.assertFalse(d['kendi']['deneme'])
        self.assertIn(d['kendi']['surum'], d['kendi']['kotu'])
        self.assertTrue(any('eskisine dönüldü' in h[0] for h in self.w.haberler))

    def test_hata_deneme_disinda_yukari_cikar(self):
        def patla():
            raise RuntimeError('beklenmeyen')
        self.m.tur = patla
        with self.assertRaises(RuntimeError):
            self.m.main([])

    def test_sinama_gercek_liste_ve_betikler(self):
        os.environ['GUNCELLE_LISTE'] = str(BURASI / 'projeler.txt')
        os.environ['GUNCELLE_EV'] = str(BURASI.parent.parent.parent)
        if (BURASI.parent.parent.name) != 'ysfdurak.com':
            self.skipTest('depo klasörü ysfdurak.com adında değil')
        m = yukle()
        self.assertEqual(m.sinama(), 0)
        os.environ['GUNCELLE_EV'] = self.ev
        self.assertEqual(yukle().sinama(), 1)  # betikler yok

    def test_guncelleyici_degisikligi_elle_listesinde_degil(self):
        self.assertFalse(any(e.startswith('sunucu/guncelle/') for e in self.m.ELLE))
        self.assertIn('sunucu/kurulum-guncelle.sh', self.m.ELLE)


if __name__ == '__main__':
    unittest.main()
