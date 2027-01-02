"""tara.py kurallarının testleri: hata defterindeki korumalar gerçekten yakalıyor mu?

Her test geçici bir git deposu kurar, içine bilerek hatalı dosya koyar ve kuralın bulgu verdiğini, doğru dosyanın ise
temiz geçtiğini görür. "Kalan yok" diyen bir taramaya güvenmeden önce onu bozup yakaladığını görmek gerekir
(hata defteri: "İngilizce taraması Türkçe harfsiz metni kaçırdı").

Çalıştırma: python3 -m unittest araclar/guvenlik/test_tara.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tara  # noqa: E402


def depo_kur(dosyalar):
    d = tempfile.mkdtemp(prefix='tara-test-')
    for yol, icerik in dosyalar.items():
        tam = os.path.join(d, yol)
        os.makedirs(os.path.dirname(tam), exist_ok=True)
        with open(tam, 'w', encoding='utf-8', newline='') as f:
            f.write(icerik)
    subprocess.run(['git', 'init', '-q'], cwd=d, check=True)
    subprocess.run(['git', 'add', '-A'], cwd=d, check=True)
    return d


class HepsiVar(set):
    def __contains__(self, _):
        return True


def kurallar(dosyalar):
    _, B = tara.tara(depo_kur(dosyalar))
    return {(k, y) for _, k, _, y in B}


class McpKatiGirdi(unittest.TestCase):
    """Hata defteri "MCP aracı yanlış yazılan alanı sessizce yok sayıyordu" (24 Aralık 2026)."""
    def test_gevsek_sema_bulunur_kati_sema_temiz(self):
        gevsek = "server.registerTool('a', { inputSchema: z.object({ x: z.string() }) }, f);\n"
        self.assertIn(('mcp-kati-girdi', 'server/mcp.js'), kurallar({'server/mcp.js': gevsek}))
        self.assertIn(('mcp-kati-girdi', 'app.py'), kurallar({'app.py': "m = FastMCP(name='x')\n"}))
        temiz = {'server/mcp.js': gevsek.replace('z.object', 'z.strictObject') + '// SDK z.object(...) ister\n', 'app.py': "m = FastMCP(name='x')\nkati_girdi(m)\n", 'src/sema.js': 'export const s = z.object({});\n'}
        self.assertFalse([k for k in kurallar(temiz) if k[0] == 'mcp-kati-girdi'])


class YanlisAlarm(unittest.TestCase):
    """24 Aralık 2026: 64 uyarının çoğu yanlış alarmdı; gerçek bulgu arada kayboluyordu."""
    def test_yanlis_alarmlar_susar_gercekler_kalir(self):
        susar = {'web/app.js': "const EK='csv'; f.text().then(txt => { let s = null; try { s = JSON.parse(txt); } catch (x) {} });\nD.iceAl(await f.text());\n",
                 'html/dist/x.html': 'QqKAIAKAKIA04NAEEAIQICQCAFIAFBAnRqKAIAK', 'tests/ekran/izin.py': "IZIN = 'https://olcum.ysfdurak.com/olcum.js'\n",
                 'demo/pyodide/1/pyodide.asm.mjs': "w.postMessage(1, '*')\n"}
        self.assertFalse([k for k in kurallar(susar) if k[0] in ('csv-kodlama', 'gizli-anahtar', 'gizlilik-baglantisi', 'postmessage')])
        gercek = {'web/app.js': "// csv\nconst t = await file.text(); satirlar(t);\n", 'a.py': "K = 'AK" "IAIOSFODNN7ABCDEFG'\n", 'web/b.js': "w.postMessage(1, '*')\n"}
        self.assertEqual({k[0] for k in kurallar(gercek)} & {'csv-kodlama', 'gizli-anahtar', 'postmessage'}, {'csv-kodlama', 'gizli-anahtar', 'postmessage'})

    def test_pipefail_altinda_docker_grep(self):
        kotu = "set -euo pipefail\nif docker ps --format '{{.Names}}' | grep -qx a; then :; fi\n"
        self.assertIn(('pipefail-grep', 'x.sh'), kurallar({'x.sh': kotu}))
        self.assertNotIn(('pipefail-grep', 'x.sh'), kurallar({'x.sh': kotu.replace('set -euo pipefail', 'set -eu')}))


class EskiKosu(unittest.TestCase):
    """Hata defteri "Yeni değişiklikte eski PR koşusu durmuyordu" (22 Aralık 2026)."""
    def test_esz(self):
        bas, is_ = 'on:\n  pull_request:\n', 'jobs:\n  a:\n    timeout-minutes: 20\n'
        self.assertTrue(tara.eski_kosu_surer(bas + is_))
        self.assertTrue(tara.eski_kosu_surer('on: [pull_request]\njobs:\n  a:\n'))
        self.assertFalse(tara.eski_kosu_surer(bas + 'concurrency:\n  group: x\n' + is_))
        self.assertFalse(tara.eski_kosu_surer(bas + is_ + '    concurrency:\n      group: x\n'))
        self.assertFalse(tara.eski_kosu_surer(bas + is_.replace('20', '3')))
        self.assertFalse(tara.eski_kosu_surer('on:\n  push:\n' + is_))


class KaynakDali(unittest.TestCase):
    """23 Aralık 2026: çift koşu üç Kesit deposunun kaynak dalında kalmıştı; tarama yalnız ana dalı görüyordu."""
    def test_yalniz_is_akisi_kurallari(self):
        kotu = {'uretec/a.py': "import pickle\npickle.loads(x)\n", '.github/workflows/t.yml': 'on: [push, pull_request]\npermissions:\n  contents: read\njobs:\n'}
        kos = lambda dosyalar: subprocess.run([sys.executable, tara.__file__, '--yalniz=actions-', '--dal=kaynak', depo_kur(dosyalar)], capture_output=True, text=True)
        r = kos(kotu)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn('kaynak dalları', r.stdout)
        self.assertIn('iki kez koşar', r.stdout)
        self.assertNotIn('pickle', r.stdout)
        self.assertEqual(kos({'uretec/a.py': kotu['uretec/a.py']}).returncode, 0)


class CiftKosu(unittest.TestCase):
    """Hata defteri "Her PR'ın testi iki kez koşuyordu" (22 Aralık 2026, 9 depo)."""
    def test_cift_kosan(self):
        for on in ('on:\n  push:\n  pull_request:\n', 'on: [push, pull_request]\n', 'on:\n  push:\n    branches-ignore: [main]\n  pull_request:\n',
                   'on:\n  pull_request:\n  push:\n    paths: [a/**]\n'):
            self.assertTrue(tara.cift_kosu('name: x\n' + on + 'jobs:\n  a:\n'), on)
        self.assertIn('actions-cift-kosu', {k for k, _ in kurallar({'.github/workflows/t.yml': 'on: [push, pull_request]\npermissions:\n  contents: read\njobs:\n'})})

    def test_tek_kosan(self):
        for on in ('on:\n  push:\n    branches: [main]   # not\n  pull_request:\n', 'on:\n  pull_request:\n', 'on:\n  push:\n    paths: [a/**]\n',
                   'on:\n  # push: yok\n  push:\n    branches:\n      - main\n  pull_request:\n', 'on:\n  push:\n    tags: [v*]\n  pull_request:\n'):
            self.assertFalse(tara.cift_kosu('name: x\n' + on + 'jobs:\n  a:\n'), on)


class OluEtiketAdimi(unittest.TestCase):
    """Hata defteri "Sürüm açıldı ama paketi üretilmedi" (24 Aralık 2026, video-zaman-etudu v2.7.5)."""
    ADIM = "jobs:\n  a:\n    steps:\n      - if: startsWith(github.ref, 'refs/tags/v')\n"

    def test_etiketi_dinlemeyen(self):
        for on in ('on:\n  push:\n    branches: [main]   # not\n  pull_request:\n  workflow_dispatch:\n', 'on:\n  workflow_dispatch:\n'):
            self.assertTrue(tara.olu_etiket_adimi('name: x\n' + on + self.ADIM), on)

    def test_dinleyen(self):
        for on in ("on:\n  push:\n    branches: [main]\n    tags: ['v*']\n", 'on:\n  push:\n  pull_request:\n', 'on:\n  release:\n    types: [published]\n'):
            self.assertFalse(tara.olu_etiket_adimi('name: x\n' + on + self.ADIM), on)
        self.assertFalse(tara.olu_etiket_adimi('on:\n  push:\n    branches: [main]\njobs:\n'), 'etiket adımı yok')


class AuditKomutu(unittest.TestCase):
    """Hata defteri "Paket taraması imaja giren araçları görmüyordu"."""
    def test_imaj_butun_paketleri_aliyorsa_hepsi_denetlenir(self):
        tam = 'COPY --from=derleme /kaynak/node_modules ./node_modules\n'
        self.assertNotIn('--prod', tara.audit_komutu('pnpm-lock.yaml', [tam]))
        self.assertNotIn('--omit=dev', tara.audit_komutu('package-lock.json', [tam]))

    def test_ayiklanan_ya_da_imajsiz_depoda_yalniz_calisma_paketleri(self):
        self.assertIn('--omit=dev', tara.audit_komutu('package-lock.json', []))
        self.assertIn('--omit=dev', tara.audit_komutu('package-lock.json', ['RUN npm ci --omit=dev\nCOPY --from=d /a/node_modules ./node_modules\n']))
        self.assertIn('--prod', tara.audit_komutu('pnpm-lock.yaml', []))


class UrlTry(unittest.TestCase):
    """Hata defteri "Tek bir bozuk adres ölçüm servisini kapatıyordu": new URL(req.url) try dışında."""
    def bul(self, govde):
        return {k for k, _ in kurallar({'server/app.js': govde}) if k == 'url-try'}

    def test_korumasiz_adres_yakalanir(self):
        self.assertEqual(self.bul("export async function isle(req, res) {\n  const url = new URL(req.url, 'http://x');\n}\n"), {'url-try'})

    def test_try_ya_da_catch_temiz(self):
        self.assertEqual(self.bul("async function isle(req, res) {\n  let url;\n  try { url = new URL(req.url, 'http://x'); } catch { return; }\n}\n"), set())
        self.assertEqual(self.bul("async function handle(req, res) {\n  const url = new URL(req.url, 'http://x');\n}\nconst h = (req, res) => handle(req, res).catch(() => {});\n"), set())


    def test_worker_ve_yardimci_islev_yanlis_alarm_vermez(self):
        self.assertEqual(self.bul("export async function GET(req) {\n  const url = new URL(req.url);\n}\n"), set())
        self.assertEqual(self.bul("function giris(html, req) {\n  const q = new URL(req.url, taban).searchParams;\n}\n"), set())


class AssetsignoreBeyazListe(unittest.TestCase):
    """Hata defteri "Beyaz liste .assetsignore yanlış alarm verdi" (ysfdurak.com #155): "*" + "!klasör" biçimi."""
    def bul(self, ignore):
        d = {'wrangler.jsonc': '{"assets": {"directory": "./"}}', 'tools/a.py': 'x\n', '.github/w.yml': 'x\n', 'demo/index.html': 'x\n'}
        if ignore is not None:
            d['.assetsignore'] = ignore
        return {y for k, y in kurallar(d) if k == 'assetsignore'}

    def test_beyaz_liste_kapali_sayilir(self):
        self.assertEqual(self.bul('# yalnız demo\n*\n!demo/\n'), set())

    def test_beyaz_listede_acilan_klasor_yakalanir(self):
        self.assertTrue(self.bul('*\n!demo/\n!tools/\n'))

    def test_bos_assetsignore_yakalanir(self):
        self.assertTrue(self.bul(''))


class OnizlemeAyari(unittest.TestCase):
    """Hata defteri "Önizleme derlemesi üretim ayarını devraldı" (İvme #42): onizleme-ayar kuralı."""
    DOGRU = """// yorum: "https://ornek" dizedeki // korunur
{
  "d1_databases": [{ "binding": "DB", "database_name": "x-db" }],
  "vars": { "X_VITRIN": "1", "OLCUM_URL": "https://olcum.ysfdurak.com", },
  "previews": {
    "d1_databases": [{ "binding": "DB", "database_name": "x-onizleme-db" }],
    "vars": { "X_VITRIN": "1", "OLCUM_URL": "" }
  },
  "env": { "kurum": {
    "vars": { "X_VITRIN": "0" },
    "d1_databases": [{ "binding": "DB", "database_name": "x-kurum-db" }],
    "previews": { "vars": { "X_VITRIN": "0" }, "d1_databases": [{ "binding": "DB", "database_name": "x-kurum-onizleme-db" }] }
  } }
}"""

    def sorun(self, metin):
        return tara.onizleme_sorunlari(tara.jsonc_coz(metin))

    def test_dogru_ayar_temiz(self):
        self.assertEqual(self.sorun(self.DOGRU), [])

    def test_kurum_ortaminda_previews_yoksa_yakalanir(self):
        bozuk = self.DOGRU.replace('"previews": { "vars": { "X_VITRIN": "0" }, "d1_databases": [{ "binding": "DB", "database_name": "x-kurum-onizleme-db" }] }', '"triggers": {}')
        self.assertTrue(any(s.startswith('env.kurum') and 'previews' in s for s in self.sorun(bozuk)))

    def test_eksik_degisken_yakalanir(self):
        bozuk = self.DOGRU.replace('"vars": { "X_VITRIN": "1", "OLCUM_URL": "" }', '"vars": { "OLCUM_URL": "" }')
        self.assertTrue(any('X_VITRIN' in s for s in self.sorun(bozuk)))

    def test_ayni_veritabani_yakalanir(self):
        self.assertTrue(any('aynı' in s for s in self.sorun(self.DOGRU.replace('x-onizleme-db', 'x-db'))))

    def test_onizlemede_olcum_adresi_yakalanir(self):
        bozuk = self.DOGRU.replace('"OLCUM_URL": "" }', '"OLCUM_URL": "https://olcum.ysfdurak.com" }')
        self.assertTrue(any('OLCUM_URL' in s for s in self.sorun(bozuk)))

    def test_ayarsiz_statik_site_temiz(self):
        self.assertEqual(self.sorun('{"assets": {"directory": "./"}, "previews": {}}'), [])

    def test_tarama_kurali_baglantili(self):
        r = kurallar({'wrangler.jsonc': '{"vars": {"A": "1"}, "assets": {"directory": "./dist"}}'})
        self.assertIn(('onizleme-ayar', 'wrangler.jsonc'), r)


class OrtakBetikEksik(unittest.TestCase):
    """23 Aralık 2026: tanimlar.html ortak-metin.js'i yüklemiyordu, sayfa "OrtakMetin is not defined" ile boş açıldı."""
    ORTAK = {'web/ortak-metin.js': '(function (root) { root.OrtakMetin = { ara() {} }; })(self);',
             'web/tanimlar.js': 'const l = liste.filter((x) => OrtakMetin.ara(q, x.ad));'}

    def dene(self, html, **ek):
        return tara.eksik_ortak_betikler({**self.ORTAK, 'web/tanimlar.html': html, **ek})

    def test_eksik_sayfa_yakalanir(self):
        self.assertEqual(self.dene('<script src="tanimlar.js" defer></script>'), [('web/tanimlar.html', 'web/tanimlar.js', 'OrtakMetin')])

    def test_yukleyen_sayfa_temiz(self):
        self.assertEqual(self.dene('<script src="ortak-metin.js?v=2"></script><script src="/tanimlar.js"></script>'), [])

    def test_kokten_yol_ve_korumali_kullanim(self):
        self.assertEqual(len(self.dene('<script src="/tanimlar.js"></script>')), 1)
        self.assertEqual(tara.eksik_ortak_betikler({'a.html': '<script src="a.js"></script>', 'a.js': "if (typeof OrtakMetin !== 'undefined') OrtakMetin.ara();"}), [])


class SiraliEngelleyenBetik(unittest.TestCase):
    """1 Ocak 2027 (Zimmet): CSP meta satırından sonraki beş engelleyen betik sırayla indi, telefonda LCP 5,1 sn."""
    META = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'">'

    def dene(self, bas, yol='web/index.html'):
        return tara.sirali_engelleyen_betikler({yol: f'<!doctype html><html><head>{bas}</head><body><script src="g.js"></script></body></html>'})

    def test_iki_engelleyen_yakalanir(self):
        self.assertEqual(self.dene(self.META + '<script src="i18n.js"></script><script src="ortak.js"></script><script src="app.js" defer></script>'),
                         [('web/index.html', ['i18n.js', 'ortak.js'])])

    def test_defer_async_module_ve_tek_betik_temiz(self):
        self.assertEqual(self.dene(self.META + '<script src="yukle.js"></script><script src="i18n.js" defer></script>'
                                   '<script src="b.js" async></script><script type="module" src="m.js"></script>'), [])

    def test_meta_yoksa_ya_da_betikler_metadan_onceyse_temiz(self):
        self.assertEqual(self.dene('<script src="a.js"></script><script src="b.js"></script>'), [])
        self.assertEqual(self.dene('<script src="a.js"></script><script src="b.js"></script>' + self.META), [])

    def test_satir_ici_betik_ve_govde_sayilmaz_test_sayfasi_atlanir(self):
        self.assertEqual(self.dene(self.META + '<script>var x=1</script><script src="a.js"></script>'), [])
        self.assertEqual(self.dene(self.META + '<script src="a.js"></script><script src="b.js"></script>', 'tests/ekran/x.html'), [])


class KodOnbellegi(unittest.TestCase):
    """Hata defteri "Yayından sonra yeni sayfa eski kodla açıldı" (Kıyas 0.6.0, 23 Aralık 2026)."""
    def bul(self, icerik):
        return {y for k, y in kurallar({'web/_headers': icerik}) if k == 'kod-onbellegi'}

    def test_sureli_kod_yakalanir(self):
        self.assertEqual(self.bul('/js/*\n  Cache-Control: public, max-age=300, must-revalidate\n'), {'web/_headers:2'})
        self.assertEqual(self.bul('/*\n  X-Frame-Options: DENY\n  Cache-Control: public, max-age=300\n'), {'web/_headers:3'})

    def test_dogru_kurallar_serbest(self):
        self.assertEqual(self.bul('/*\n  Strict-Transport-Security: max-age=31536000\n/js/*\n  Cache-Control: no-cache\n'), set())
        self.assertEqual(self.bul('/js/*\n  Cache-Control: public, max-age=0, must-revalidate\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n'), set())


class ExcelComYukleme(unittest.TestCase):
    """Hata defteri "Power Query yüklemesi betikle (COM) başlatılınca Excel dakikalarca takıldı" (Bütçe #23)."""
    def bul(self, icerik, ad='kurulum/Model_Kur.ps1'):
        return {y for k, y in kurallar({ad: icerik}) if k == 'excel-com-yukleme'}

    def test_connections_add2_yakalanir(self):
        self.assertEqual(self.bul('$wb = $xl.Workbooks.Open($yol)\n$c = $wb.Connections.Add2("Q", "", $baglanti, "Satis", 6, $true)\n'),
                         {'kurulum/Model_Kur.ps1:2'})

    def test_refreshall_yakalanir(self):
        self.assertTrue(self.bul('wb = xl.Workbooks.Open(p)\nwb.RefreshAll()\n', 'tools/yukle.py'))

    def test_yorum_ve_yapi_kurulumu_serbest(self):
        self.assertEqual(self.bul('# $wb.RefreshAll() burada yapılmaz: kullanıcı Veri > Tümünü Yenile der\n$wb.Queries.Add("Satis", $m)\n'), set())


class OlayDongusu(unittest.TestCase):
    """Hata defteri "Ara katman küresel kilidi olay döngüsünde bekledi: statik dosyalar bile durdu" (Emanet, 20 Aralık 2026)."""
    def bul(self, icerik, ad='uygulama/api.py'):
        return {y for k, y in kurallar({ad: icerik}) if k == 'olay-dongusu'}

    def test_async_icinde_kilit_yakalanir(self):
        self.assertEqual(self.bul('import threading\nKILIT = threading.RLock()\n\nasync def ara(scope):\n    with KILIT:\n        k = oku()\n'),
                         {'uygulama/api.py:5'})

    def test_kilit_alan_islevin_async_cagrisi_yakalanir(self):
        kod = ('def yerel_mi():\n    with KILIT:\n        return oku()\n\n'
               'async def ara(scope):\n    if yerel_mi():\n        pass\n')
        self.assertEqual(self.bul(kod), {'uygulama/api.py:6'})

    def test_scrypt_ve_sleep_yakalanir(self):
        self.assertEqual(self.bul('import hashlib, time\nasync def gir(i):\n    hashlib.scrypt(b"x", salt=b"y", n=2, r=1, p=1)\n    time.sleep(1)\n'),
                         {'uygulama/api.py:3', 'uygulama/api.py:4'})

    def test_is_parcaciginda_ic_islevde_izinli_ve_testte_serbest(self):
        kod = ('def yerel_mi():\n    with KILIT:\n        return oku()\n\n'
               'async def ara(scope):\n    await run_in_threadpool(yerel_mi)\n    def ic():\n        with KILIT:\n            pass\n'
               '    async with asyncio_kilidi:\n        pass\n\n'
               'async def yasam(app):   # olay-dongusu-izinli: açılış\n    with KILIT:\n        isit()\n')
        self.assertEqual(self.bul(kod), set())
        self.assertEqual(self.bul('async def ara():\n    with KILIT:\n        pass\n', 'tests/test_api.py'), set())

    def test_node_scryptsync_yakalanir_isaretli_serbest(self):
        self.assertEqual(self.bul("import { scryptSync } from 'node:crypto';\nconst d = (p, t) => scryptSync(p, t, 64);\n", 'server/app.js'),
                         {'server/app.js:2'})
        self.assertEqual(self.bul("const o = (p, t) => scryptSync(p, t, 64); // olay-dongusu-izinli: yalnız parola konurken\n"
                                  "// scryptSync( yorumda geçer\n", 'server/app.js'), set())
        self.assertEqual(self.bul("const o = scryptSync(p, t, 64);\n", 'tools/tohum.mjs'), set())


class FfmpegStdin(unittest.TestCase):
    """Hata defteri "Arka planda ffmpeg hiç bitmedi" (İngilizce Atölyesi tools/dogal-ses.py)."""
    def bul(self, icerik, ad='tools/ses.py'):
        return {y for k, y in kurallar({ad: icerik}) if k == 'ffmpeg-stdin'}

    def test_nostdin_yoksa_yakalanir(self):
        self.assertEqual(self.bul("import subprocess\nsubprocess.run(['ffmpeg', '-y', '-i', a, b], check=True)\n"), {'tools/ses.py:2'})

    def test_kabukta_da_yakalanir(self):
        self.assertTrue(self.bul('for f in *.wav; do\n  ffmpeg -y -i "$f" "${f%.wav}.ogg" &\ndone\n', 'tools/donustur.sh'))

    def test_nostdin_ve_boru_girdisi_serbest(self):
        self.assertEqual(self.bul("subprocess.run(['ffmpeg', '-nostdin', '-y', '-i', a, b])\n"
                                  "p = subprocess.Popen(['ffmpeg', '-y', '-f', 'rawvideo', '-i', '-', c], stdin=PIPE)\n"
                                  "subprocess.run(['ffmpeg', '-version'])\n"), set())


class OznitelikKacis(unittest.TestCase):
    """Hata defteri "Araç kimliği HTML özniteliğine kaçışsız yazılıyordu" (Kıvılcım #18): oznitelik-kacis kuralı."""
    def bul(self, satir):
        return {y for k, y in kurallar({'web/app.js': 'el.innerHTML = `' + satir + '`;\n'}) if k == 'oznitelik-kacis'}

    def test_kacissiz_kimlik_yakalanir(self):
        self.assertTrue(self.bul('<button data-onclick="sec(${c.id})">${esc(c.ad)}</button>'))

    def test_esc_ile_temiz(self):
        self.assertEqual(self.bul('<button data-onclick="sec(${esc(c.id)})">${esc(c.ad)}</button>'), set())



class OlayliEszamanlilik(unittest.TestCase):
    """check_run/workflow_run tetikli iş akışında concurrency iş düzeyinde olmalı (hata defteri: Ölçüm sağlığı denetimi kendi boş çalıştırmalarıyla iptal edildi)."""
    WF = '.github/workflows/x.yml'

    def test_is_akisi_duzeyinde_yakalanir(self):
        r = kurallar({self.WF: 'name: x\non:\n  check_run:\n    types: [completed]\npermissions:\n  contents: read\nconcurrency:\n  group: x\njobs:\n  a:\n    if: false\n    runs-on: ubuntu-latest\n'})
        self.assertIn(('actions-olay-esz', self.WF), r)

    def test_is_duzeyinde_temiz(self):
        r = kurallar({self.WF: 'name: x\non:\n  check_run:\n    types: [completed]\npermissions:\n  contents: read\njobs:\n  a:\n    concurrency:\n      group: x\n    if: false\n    runs-on: ubuntu-latest\n'})
        self.assertFalse([x for x in r if x[0] == 'actions-olay-esz'])

    def test_olaysiz_is_akisinda_serbest(self):
        r = kurallar({self.WF: 'name: x\non:\n  push:\npermissions:\n  contents: read\nconcurrency:\n  group: x\njobs:\n  a:\n    runs-on: ubuntu-latest\n'})
        self.assertFalse([x for x in r if x[0] == 'actions-olay-esz'])

class SureSiniri(unittest.TestCase):
    """Her işte süre sınırı: 29 Aralık 2026'da 193 işin 45'inde hiç yoktu, 56'sında 20 dakikanın üstündeydi."""

    def isler(self, *satir):
        return tara.sinirsiz_isler('on: push\njobs:\n' + ''.join(f'  {a}:\n    runs-on: ubuntu-latest\n{s}    steps:\n      - run: x\n' for a, s in satir))

    def test_sinirsiz_ve_gerekcesiz_uzun(self):
        self.assertEqual(self.isler(('a', ''), ('b', '    timeout-minutes: 45\n')), [('a', 'yok'), ('b', '45 dk')])

    def test_kisa_ve_gerekceli_temiz(self):
        self.assertEqual(self.isler(('a', '    timeout-minutes: 20\n'), ('b', '    timeout-minutes: 45   # neden: ölçümün kendisi\n')), [])

    def test_iki_kez_yazilan_sinir(self):
        """Pusula yük testi, 30 Aralık 2026: ikinci satır eklenince iş akışı hiç başlamadı."""
        self.assertEqual(self.isler(('a', '    timeout-minutes: 20\n    timeout-minutes: ${{ inputs.x && 90 || 25 }}   # neden: x\n')), [('a', 'iki kez yazılmış')])

    def test_adimdaki_sinir_is_siniri_sayilmaz(self):
        self.assertEqual(tara.sinirsiz_isler('jobs:\n  a:\n    runs-on: x\n    steps:\n      - run: x\n        timeout-minutes: 5\n'), [('a', 'yok')])

    def test_ortak_is_akisi_cagrisi_temiz(self):
        self.assertEqual(tara.sinirsiz_isler('jobs:\n  k:\n    uses: a/b/.github/workflows/c.yml@main\n'), [])


class YaziTipiIndirme(unittest.TestCase):
    """playwright install --with-deps chromium: 29 Aralık 2026'da dört işte 16-17 dakika yazı tipi indirme."""
    WF = '.github/workflows/x.yml'

    def kural(self, komut):
        return [k for k, _ in kurallar({self.WF: f'name: x\non:\n  pull_request:\npermissions:\n  contents: read\njobs:\n  a:\n    runs-on: ubuntu-latest\n    steps:\n      - run: {komut}\n'})]

    def test_chromium_icin_bulgu(self):
        self.assertIn('actions-yazi-tipi', self.kural('python3 -m playwright install --with-deps chromium'))

    def test_dogrusu_ve_webkit_temiz(self):
        for k in ('python3 -m playwright install chromium', 'npx playwright install --with-deps webkit'):
            self.assertNotIn('actions-yazi-tipi', self.kural(k))


class CmdTurkce(unittest.TestCase):
    def test_turkce_yol_yakalanir(self):
        r = kurallar({'Baslat.cmd': '@echo off\r\ncd /d "D:\\İndirilenler\\uygulama"\r\n'})
        self.assertIn(('cmd-turkce', 'Baslat.cmd:2'), r)

    def test_yorum_satiri_serbest(self):
        r = kurallar({'Baslat.cmd': '@echo off\r\nrem Yerel ağa açar\r\n:: Türkçe açıklama\r\ncd /d "%~dp0"\r\n'})
        self.assertFalse([x for x in r if x[0] == 'cmd-turkce'])

    def test_bat_uzantisi_da(self):
        r = kurallar({'kur.bat': 'echo Kurulum başladı\r\n'})
        self.assertIn(('cmd-turkce', 'kur.bat:1'), r)


class PsBrotli(unittest.TestCase):
    def test_br_yakalanir(self):
        r = kurallar({'denetim.ps1': "$r = Invoke-WebRequest $u -Headers @{ 'Accept-Encoding' = 'gzip, br' }\n"})
        self.assertIn(('ps-brotli', 'denetim.ps1:1'), r)

    def test_yalniz_gzip_serbest(self):
        r = kurallar({'denetim.ps1': "$r = Invoke-WebRequest $u -Headers @{ 'Accept-Encoding' = 'gzip' }\n"})
        self.assertFalse([x for x in r if x[0] == 'ps-brotli'])


class DanismaIstisnasi(unittest.TestCase):
    """npm audit danışma düzeyinde istisna (8 Aralık 2026, Sırdaş: exceljs'in kullanılmayan arşiv yolu)."""
    V = {
        'exceljs': {'severity': 'moderate', 'via': ['archiver']},
        'archiver': {'severity': 'moderate', 'via': ['archiver-utils']},
        'archiver-utils': {'severity': 'moderate', 'via': ['glob']},
        'glob': {'severity': 'moderate', 'via': [{'url': 'https://github.com/advisories/GHSA-c6wh-w8c3-cv3g'}]},
        'unzipper': {'severity': 'high', 'via': [{'url': 'https://github.com/advisories/GHSA-2756-j7rr-9464'}]},
    }

    def test_kabul_edilen_zincir_sayilmaz_yeni_acik_sayilir(self):
        say = tara.audit_say(self.V, {'GHSA-c6wh-w8c3-cv3g'})
        self.assertEqual(say.get('moderate', 0), 0)
        self.assertEqual(say.get('high', 0), 1)

    def test_kabul_yoksa_hepsi_sayilir(self):
        self.assertEqual(tara.audit_say(self.V, set()).get('moderate'), 4)

    def test_bitis_tarihi_gecince_istisna_duser(self):
        eski = tara.ISTISNA
        tara.ISTISNA = {'x': [{'kural': 'npm-audit-danisma', 'yer': 'a', 'danisma': ['GHSA-1'], 'bitis': '2027-01-01'}]}
        try:
            self.assertEqual(tara.kabul_edilen_danismalar('x', 'a', '2026-12-08'), {'GHSA-1'})
            self.assertEqual(tara.kabul_edilen_danismalar('x', 'a', '2027-01-02'), set())
        finally:
            tara.ISTISNA = eski



class NodeTavani(unittest.TestCase):
    """compose-node-tavan (10 Aralık 2026): Arıza Defteri 256 MB'lık kapta Node tavanı 262 MB'tı."""
    DF = {'Dockerfile': 'FROM node:22-alpine\nCMD ["node", "server/index.js"]\n'}

    def compose(self, ortam=''):
        return ('services:\n  app:\n    build: ..\n    mem_limit: 256m\n' + ortam)

    def test_tavan_yoksa_bulgu(self):
        r = kurallar({**self.DF, 'deploy/compose.yml': self.compose()})
        self.assertIn(('compose-node-tavan', 'deploy/compose.yml'), r)

    def test_tavan_sinirin_ustundeyse_bulgu(self):
        r = kurallar({**self.DF, 'deploy/compose.yml': self.compose('    environment:\n      NODE_OPTIONS: --max-old-space-size=262\n')})
        self.assertIn(('compose-node-tavan', 'deploy/compose.yml'), r)

    def test_uygun_tavan_ve_node_olmayan_kap_temiz(self):
        r = kurallar({**self.DF, 'deploy/compose.yml': self.compose('    environment:\n      NODE_OPTIONS: --max-old-space-size=166\n')})
        self.assertFalse([x for x in r if x[0] == 'compose-node-tavan'])
        r = kurallar({'Dockerfile': 'FROM python:3.12-slim\n', 'deploy/compose.yml': self.compose()})
        self.assertFalse([x for x in r if x[0] == 'compose-node-tavan'])


class NodeYamaSabit(unittest.TestCase):
    """docker-yama ve dependabot-docker (21 Aralık 2026): node:26-bookworm-slim genel etiketi VPS önbelleğinde CVE'li
    yamada kaldı; 10 depo node:26.15.1-bookworm-slim'e sabitlendi. Sabit yama Dependabot docker'sız eskir."""
    BOT = '.github/dependabot.yml'
    NPM = 'version: 2\nupdates:\n  - package-ecosystem: "npm"\n    directory: "/"\n'
    DOCKER = NPM + '  - package-ecosystem: "docker"\n    directory: "/"\n'

    def test_ana_surum_etiketi_bulgu(self):
        for img in ('node:26-bookworm-slim', 'node:26', 'node:lts-alpine', 'docker.io/library/node:22-alpine'):
            r = kurallar({'Dockerfile': f'FROM {img}\n', self.BOT: self.DOCKER})
            self.assertIn(('docker-yama', 'Dockerfile'), r, img)
        r = kurallar({'kurulum/Dockerfile': 'FROM --platform=linux/amd64 node:26-slim AS derle\n', self.BOT: self.DOCKER})
        self.assertIn(('docker-yama', 'kurulum/Dockerfile'), r)

    def test_yama_sabit_temiz(self):
        for img in ('node:26.15.1-bookworm-slim', 'node:26.15.1', 'node:26.15.1-slim@sha256:abc', 'python:3.12-slim'):
            r = kurallar({'Dockerfile': f'FROM {img}\n', self.BOT: self.DOCKER})
            self.assertFalse([x for x in r if x[0] in ('docker-yama', 'dependabot-docker')], img)

    def test_dependabot_docker_yoksa_bulgu(self):
        r = kurallar({'Dockerfile': 'FROM node:26.15.1-bookworm-slim\n', self.BOT: self.NPM})
        self.assertIn(('dependabot-docker', self.BOT), r)
        self.assertNotIn('dependabot-docker', {k for k, _ in kurallar({'index.html': '<p>x</p>', self.BOT: self.NPM})})


class ApacheNotice(unittest.TestCase):
    """Apache-2.0 depoda NOTICE eksikse uyarır; Shield (LICENSE.md) depoda istemez."""
    def test_apache_notice_yok(self):
        self.assertIn('lisans', [k for k, *_ in kurallar({'LICENSE': 'Apache License\nVersion 2.0', 'index.html': '<p>x</p>'})])

    def test_apache_notice_var(self):
        self.assertNotIn('lisans', [k for k, *_ in kurallar({'LICENSE': 'Apache License', 'NOTICE': 'x', 'index.html': '<p>x</p>'})])

    def test_shield_notice_istemez(self):
        self.assertNotIn('lisans', [k for k, *_ in kurallar({'LICENSE.md': 'PolyForm Shield 1.0.0', 'index.html': '<p>x</p>'})])


class SinirsizIfade(unittest.TestCase):
    """Hata defteri "Uzun metin sunucuyu bekletti" (1 Ocak 2027): uzunluk sınırı ifadeden önce gelir."""
    EPOSTA = r'/^[^\s@]+@[^\s@]+\.[^\s@]+$/'

    def bul(self, kod, ad='server/a.js'):
        return bool(tara.geri_izleyen_ifadeler({ad: kod}))

    def test_eposta_sinirsiz_bulunur(self):
        E = self.EPOSTA
        for kod in (f"if (!{E}.test(b.email)) throw Error('x');\n", "if (!/^\\S+@\\S+\\.\\S+$/.test(email)) throw Error('x');\n",
                    f"const BICIM = {E};\nexport const uygun = (v) => BICIM.test(v);\n",
                    f"if (!ad.trim() || ad.length > 120 || !{E}.test(email)) return;\n",   # sınır başka alanın
                    f"const uygun = (v) => {E}.test(v) && v.length <= 254;\n"):   # sınır ifadeden sonra
            self.assertTrue(self.bul(kod), kod)
        self.assertTrue(self.bul('BICIM = re.compile(r"^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$")\n\n\ndef uygun(v):\n    return BICIM.match(v)\n', 'paket/a.py'))

    def test_eposta_sinirli_temiz(self):
        E = self.EPOSTA
        for kod in (f"ensure(typeof v.email === 'string' && v.email.length <= 254 && {E}.test(v.email));\n",
                    f"const iletisim = temiz(b.iletisim, 200);\nif (iletisim && !{E}.test(iletisim)) throw Error('x');\n",
                    f"const i = g.i ? String(g.i).trim().slice(0, 200) : '';\nif (!{E}.test(i)) throw Error('x');\n",
                    "const B = /^[^\\s@]+@[^\\s@][^\\s@.]*\\.[^\\s@]+$/;\nexport const u = (v) => B.test(v);\n",   # parçalar noktayı paylaşmaz
                    "if (!/^[^@\\s]+@[^@\\s]+$/.test(v)) return;\n", f"// eski: {E}.test(v)\n"):
            self.assertFalse(self.bul(kod), kod)
        self.assertFalse(self.bul('B = re.compile(r"^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$")\n\n\ndef uygun(v):\n    return len(v) <= 254 and B.match(v)\n', 'paket/a.py'))
        self.assertFalse(self.bul(f"{E}.test(v)\n", 'tools/kullanici.js'), 'komut satırı aracı: bekleyen başka kullanıcı yok')

    def test_yer_tutucudan_kurulan_ifade(self):
        kur = ("const src = parts.map((x) => { const m = x.match(/^\\{(\\d+)\\}$/); return m ? '([\\\\s\\\\S]*)' : x; }).join('');\n"
               "const re = new RegExp('^' + src + '$');\n")
        self.assertTrue(self.bul(kur + 'const r = s.match(re);\n', 'lib/i18n/translate.mjs'))
        self.assertTrue(self.bul(kur + 'if (lines.length > 1) r = s.match(re);\n'), 'satır sayısı uzunluk sınırı değil')
        self.assertFalse(self.bul(kur + 'const EN_UZUN = 1000;\nif (s.length > EN_UZUN) return s;\nconst r = s.match(re);\n'))

    def test_tara_lib_klasorunu_da_okur_ve_orta_yazar(self):
        _, B = tara.tara(depo_kur({'lib/domain.mjs': f'ok({self.EPOSTA}.test(v.email));\n'}))
        self.assertIn(('orta', 'sinirsiz-ifade', 'lib/domain.mjs'), {(s, k, y) for s, k, _, y in B})


if __name__ == '__main__':
    unittest.main()


class PortfoyAralikKurallari(unittest.TestCase):
    """Aralık 2026 portföy taraması: satır içi CSP, ortak sözlük, şablon kopyası sapması."""
    SAYFA = '<!doctype html><html><head><meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\'{ek}"></head><body>' + 'x' * 200 + '</body></html>'

    def test_unsafe_inline_yakalanir(self):
        r = {k for k, _ in kurallar({'index.html': self.SAYFA.format(ek=" 'unsafe-inline'")})}
        self.assertIn('csp-satir-ici', r)

    def test_self_serbest(self):
        r = {k for k, _ in kurallar({'index.html': self.SAYFA.format(ek='')})}
        self.assertNotIn('csp-satir-ici', r)

    def test_sozluk_kaynak_kodu(self):
        self.assertIn('ortak-sozluk', {k for k, _ in kurallar({'web/app.js': "const t = 'Kaynak kodu';\n"})})
        self.assertNotIn('ortak-sozluk', {k for k, _ in kurallar({'web/app.js': "const t = 'Kaynak kod';\n// Kaynak kodu okunur\n"})})
        # İçerikteki hatayı bildiren düğmenin ortak adı "Sorun bildir"dir (sozluk.json); ortak-sozluk onu yasaklamaz
        self.assertNotIn('ortak-sozluk', {k for k, _ in kurallar({'hakkinda.html': '<p>Sorunun yanındaki <b>Sorun bildir</b> bağlantısı</p>\n'})})

    def test_kopya_sapma(self):
        sablon = open(os.path.join(tara.KOK, 'sablonlar/kurum-paketi/node/csv.js'), encoding='utf-8').read()
        self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({'server/csv.js': sablon})})
        self.assertIn('kopya-sapma', {k for k, _ in kurallar({'server/csv.js': sablon + '\nexport const ek = 1;\n'})})

    def test_kopya_sapma_evren(self):
        kaynak = open(os.path.join(tara.KOK, 'sablonlar/evren/evren.json'), encoding='utf-8').read()
        self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({'evren/evren.json': kaynak})})
        self.assertIn('kopya-sapma', {k for k, _ in kurallar({'evren/evren.json': kaynak.replace('"Nihat Bozkurt"', '"Nihat Bozok"')})})
        # Projenin kendi "evren.json" adlı dosyası (kaynak anahtarı yok) karışmaz.
        self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({'veri/evren.json': '{"x": 1}'})})

    def test_kosmayan_test(self):
        def var(akis, **ek):
            return 'kosmayan-test' in {k for k, _ in kurallar({'.github/workflows/t.yml': akis, 'tests/a.test.mjs': '1', **ek})}
        self.assertTrue(var('run: npm run build'))
        for akis in ('run: node --test tests/', 'run: node --test tests/*.test.mjs', 'run: node --test tests/a.test.mjs', 'run: node --test'):
            self.assertFalse(var(akis + '\n'), akis)
        self.assertFalse(var('run: npm test', **{'package.json': '{"scripts":{"test":"node --test tests/"}}'}))
        elle = 'def test_bir(): pass\ndef test_iki(): pass\nfor t in (test_bir,): t()\n'
        self.assertTrue(var('run: node --test && python3 e2e/test_x.py\n', **{'e2e/test_x.py': elle}))
        self.assertFalse(var('run: node --test && python3 e2e/test_x.py\n', **{'e2e/test_x.py': elle + 'test_iki()\n'}))

    def test_kopya_sapma_ortak_ceviri(self):
        kaynak = open(os.path.join(tara.KOK, 'araclar/i18n/i18n.js'), encoding='utf-8').read()
        self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({'web/i18n.js': kaynak})})
        self.assertIn('kopya-sapma', {k for k, _ in kurallar({'web/i18n.js': kaynak + '\nwindow.x = 1;\n'})})

    def test_kopya_sapma_ice_aktarma(self):
        # Ortak çatı paket 1 (21 Aralık 2026): JS ve Python kopyası, projede başka adla ve lib/ altında da izlenir.
        for kaynak_yol, hedef in (('sablonlar/ice-aktarma/ice-aktarma.mjs', 'lib/ice-aktarma.mjs'),
                                  ('sablonlar/ice-aktarma/ice-aktarma.mjs', 'web/js/ice-aktarma.js'),
                                  ('sablonlar/ice-aktarma/ice_aktarma.py', 'paket/ice_aktarma.py')):
            kaynak = open(os.path.join(tara.KOK, kaynak_yol), encoding='utf-8').read()
            self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({hedef: kaynak})}, hedef)
            bozuk = kaynak.replace("SURUM = '", "SURUM = 'x", 1)
            self.assertIn('kopya-sapma', {k for k, _ in kurallar({hedef: bozuk})}, hedef)

    def test_kopya_sapma_ortak_cati(self):
        # Ortak çatı paket 2-6 (22 Aralık 2026): modül, klasik betik ve Python kopyası izlenir.
        for ad, hedef in (('zaman.mjs', 'src/cekirdek/ortak-zaman.js'), ('arayuz.klasik.cjs', 'web/ortak-arayuz.js'), ('metin.mjs', 'lib/ortak-metin.mjs'),
                          ('mcp-kapisi.mjs', 'server/ortak-mcp.js'), ('metin.py', 'paket/ortak_metin.py')):
            kaynak = open(os.path.join(tara.KOK, 'sablonlar/ortak-cati', ad), encoding='utf-8').read()
            self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({hedef: kaynak})}, hedef)
            self.assertIn('kopya-sapma', {k for k, _ in kurallar({hedef: kaynak.replace("SURUM = '", "SURUM = 'x", 1)})}, hedef)

    def test_utc_gun(self):
        kotu = "const bugun = new Date().toISOString().slice(0, 10);\n"
        self.assertIn('utc-gun', {k for k, _ in kurallar({'web/app.js': kotu})})
        self.assertNotIn('utc-gun', {k for k, _ in kurallar({'tests/a.test.js': kotu, 'tools/x.mjs': kotu})})
        self.assertNotIn('utc-gun', {k for k, _ in kurallar({'web/app.js': "const bugun = trGunu();\nconst an = new Date().toISOString();\n"})})

    def test_sabit_saat_dilimi(self):
        kotu = {'web/app.js': "const g = new Date(t).toLocaleDateString('tr-TR', { timeZone: 'Europe/Istanbul' });\n",
                'src/a.js': "const s = Date.parse(g + 'T23:59:59+03:00');\n", 'lib/b.ts': 'const y = new Date(Date.now() + 3 * 3600e3);\n',
                'c.py': 'TR = timezone(timedelta(hours=3))\n'}
        temiz = {'web/app.js': "const g = f(t, { timeZone: saatDilimi() });\n// eskiden timeZone: 'Europe/Istanbul'\n", 'src/ortak-zaman.js': kotu['src/a.js'],
                 'src/a.js': 'const ucSaat = 3 * 3600e3; if (yas > ucSaat) sil();\n', 'tests/a.test.js': kotu['web/app.js']}
        with mock.patch.object(tara, 'SAAT_AYARLI', HepsiVar()):
            self.assertEqual({y for k, y in kurallar(kotu) if k == 'sabit-saat-dilimi'}, set(kotu))
            self.assertFalse([k for k, _ in kurallar(temiz) if k == 'sabit-saat-dilimi'])
        self.assertFalse([k for k, _ in kurallar(kotu) if k == 'sabit-saat-dilimi'], 'yalnız başka ülkede kurulabilecek ürünlerde')
        self.assertLessEqual({'ivme-oneri-kaizen', 'pusula-is-takip', 'destek-merkezi'}, tara.SAAT_AYARLI)

    def test_sayi_alani_tekerlek(self):
        alan = '<input id="n" type="number" min="1">'
        self.assertIn('sayi-alani-tekerlek', {k for k, _ in kurallar({'web/index.html': alan})})
        self.assertIn('sayi-alani-tekerlek', {k for k, _ in kurallar({'web/app.js': "el('input', { type: 'number', min: 1 })"})})
        self.assertNotIn('sayi-alani-tekerlek', {k for k, _ in kurallar({'web/index.html': alan, 'web/app.js': 'OrtakArayuz.sayiAlaniKoru();'})})
        self.assertNotIn('sayi-alani-tekerlek', {k for k, _ in kurallar({'web/app.js': "if (c.type === 'number') x();"})})

    def test_kopya_proje_sabiti_serbest(self):
        sablon = open(os.path.join(tara.KOK, 'sablonlar/kurum-paketi/node/yedek.mjs'), encoding='utf-8').read()
        yerel = re.sub(r"const VARSAYILAN_DB = .*", "const VARSAYILAN_DB = join(process.env.DATA_DIR || '/data', 'kalkan.db');", sablon)
        self.assertNotIn('kopya-sapma', {k for k, _ in kurallar({'tools/yedek.mjs': yerel})})


class KararKurallari(unittest.TestCase):
    """Aralık 2026 kararları kural oldu: SECURITY.md, tek Node sürümü, azaltılmış hareket, [hidden], saat dilimi,
    gizlilik bağlantısı. Her kural önce bozuk örnekte bulgu vermeli, düzeltilmiş örnekte susmalı."""

    def k(self, dosyalar):
        return {k for k, _ in kurallar(dosyalar)}

    def test_security_md(self):
        self.assertIn('security-md', self.k({'README.md': 'x'}))
        self.assertNotIn('security-md', self.k({'SECURITY.md': 'x'}))

    def test_node_surumu(self):
        akis = ".github/workflows/ci.yml"
        self.assertIn('node-surumu', self.k({akis: "    with:\n      node-version: 22\n"}))
        self.assertNotIn('node-surumu', self.k({akis: "    with:\n      node-version: 26\n"}))

    def test_azaltilmis_hareket(self):
        self.assertIn('azaltilmis-hareket', self.k({'a.css': '.x{animation: don 1s}'}))
        self.assertNotIn('azaltilmis-hareket', self.k({'a.css': '.x{animation: don 1s}@media (prefers-reduced-motion: reduce){.x{animation:none}}'}))

    def test_yazi_tipi_yuklenmiyor(self):
        # Kıvılcım, 28 Aralık 2026: 'DM Sans' adla çağrılıyordu, @font-face yoktu
        self.assertIn('yazi-tipi-yuklenmiyor', self.k({'style.css': "body{font-family:'DM Sans',system-ui,sans-serif}"}))
        self.assertIn('yazi-tipi-yuklenmiyor', self.k({'style.css': "h2{font:500 26px 'Manrope',system-ui}"}))
        yuklu = "@font-face{font-family:'DM Sans';src:url(fonts/dm.woff2) format('woff2')}body{font-family:'DM Sans',system-ui}"
        self.assertNotIn('yazi-tipi-yuklenmiyor', self.k({'style.css': yuklu}))
        self.assertNotIn('yazi-tipi-yuklenmiyor', self.k({'style.css': "body{font-family:'Segoe UI',Roboto,'Helvetica Neue',Arial}"}))
        google = '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&display=swap" rel="stylesheet"><style>body{font-family:"DM Sans"}</style>'
        self.assertNotIn('yazi-tipi-yuklenmiyor', self.k({'index.html': google}))
        self.assertNotIn('yazi-tipi-yuklenmiyor', self.k({'tests/a.css': "body{font-family:'DM Sans'}"}))
        # Tanım taranmayan klasörde (vendor/, lib/) olabilir: Duruş lib/fonts/fonts.css, İngilizce Atölyesi vendor/fonts.css
        self.assertNotIn('yazi-tipi-yuklenmiyor', self.k({'lib/fonts/fonts.css': "@font-face{font-family:'IBM Plex Sans';src:url(p.woff2)}",
                                                          'index.html': "<style>body{font-family:'IBM Plex Sans',sans-serif}</style>"}))

    def test_hidden_ezme(self):
        d = {'a.css': '.kutu{display:flex}', 'index.html': '<div class="kutu" hidden></div>'}
        self.assertIn('hidden-ezme', self.k(d))
        d['a.css'] += '[hidden]{display:none!important}'
        self.assertNotIn('hidden-ezme', self.k(d))
        self.assertNotIn('hidden-ezme', self.k({'a.css': '.k{display:flex;overflow: hidden }'}))

    def test_saat_dilimi_yalniz_sunucuda(self):
        py = {'app/zaman.py': 'import datetime\nbugun = datetime.date.today()\n'}
        self.assertIn('saat-dilimi', self.k({**py, 'Dockerfile': 'FROM python'}))
        self.assertNotIn('saat-dilimi', self.k(py))  # masaüstü: yerel saat doğrudur
        self.assertNotIn('saat-dilimi', self.k({**py, 'Dockerfile': 'FROM python', 'app/__init__.py': "os.environ['TZ']='<+03>-3'; time.tzset()\n"}))

    def test_gizlilik_baglantisi(self):
        d = {'index.html': '<script src="https://olcum.ysfdurak.com/o.js"></script>'}
        self.assertIn('gizlilik-baglantisi', self.k(d))
        self.assertNotIn('gizlilik-baglantisi', self.k({'tools/build.js': "if (html.includes('olcum.ysfdurak.com')) throw new Error('x');"}))   # derleme denetimi ölçüm değildir
        d['index.html'] += '<a href="https://ysfdurak.com/tr/gizlilik/">Gizlilik</a>'
        self.assertNotIn('gizlilik-baglantisi', self.k(d))

    def test_geri_bildirim_yolu(self):
        self.assertIn('geri-bildirim-yolu', self.k({'index.html': '<h1>Uygulama</h1>'}))
        self.assertNotIn('geri-bildirim-yolu', self.k({'index.html': '<script src="geri-bildirim.js" defer></script>'}))
        self.assertNotIn('geri-bildirim-yolu', self.k({'index.html': '<a href="mailto:iletisim@ysfdurak.com">Geri bildirim ver</a>'}))
        self.assertIn('geri-bildirim-yolu', self.k({'Desktop/MainWindow.xaml': '<Window/>'}))
        self.assertIn('geri-bildirim-yolu', self.k({'web/index.html': '<h1>A</h1>', 'web/vendor/x.mjs': 'mailto:'}))   # kütüphanedeki eşleşme sayılmaz
        self.assertNotIn('geri-bildirim-yolu', self.k({'servis/app.py': 'print(1)'}))   # arayüzsüz servis
        pyside = {'app/main_window.py': 'class P(QMainWindow): pass'}
        self.assertIn('geri-bildirim-yolu', self.k(pyside))
        self.assertNotIn('geri-bildirim-yolu', self.k({**pyside, 'app/geri_bildirim.py': 'u = f"mailto:{a}"'}))
        self.assertIn('geri-bildirim-yolu', self.k({**pyside, 'tools/kontrol.py': 'issues/new'}))   # araçtaki eşleşme sayılmaz
        self.assertNotIn('geri-bildirim-yolu', self.k({'docs/index.html': '<h1>Belge</h1>'}))   # belge sayfası sayılmaz

    def test_kurum_geri_bildirim(self):
        # Ortak ölçüm yalnız resmî demoda yüklenir; kurum kiti olan projede şablon kopyası da olmalı (15 Aralık 2026).
        yukleyici = "if (location.hostname === 'x.ysfdurak.com') { s.src = 'https://olcum.ysfdurak.com/olcum.js'; }"
        d = {'web/index.html': '<script src="app.js"></script>', 'web/app.js': yukleyici, 'kurulum/compose.yml': 'services: {}'}
        self.assertIn('kurum-geri-bildirim', self.k(d))
        self.assertNotIn('geri-bildirim-yolu', self.k(d))   # eski kural ölçüm betiğini yol sayıyordu: bu boşluk yakalanmıyordu
        self.assertNotIn('kurum-geri-bildirim', self.k({**d, 'web/geri-bildirim.js': '/* şablon */'}))
        self.assertNotIn('kurum-geri-bildirim', self.k({**d, 'web/kesit.js': 'var u = KESIT_CONFIG.feedbackFormUrl;'}))   # projenin kendi kurum adresi
        self.assertIn('kurum-geri-bildirim', self.k({**d, 'node_modules/x/geri-bildirim.js': ''}))   # kütüphanedeki sayılmaz
        self.assertNotIn('kurum-geri-bildirim', self.k({k: v for k, v in d.items() if not k.startswith('kurulum/')}))   # kurum kiti yok
        ivme = {'app/page.tsx': 'x', 'app/olcum.ts': 's.src = ayar.url + "/olcum.js";', 'KURULUM.md': '# Kurulum'}
        self.assertIn('kurum-geri-bildirim', self.k(ivme))

    def test_her_istisnanin_gerekcesi_var(self):
        # 30 Aralık 2026: "her istisna gerekçesiyle" kuralı yazılıydı ama denetlenmiyordu; boş gerekçe taramayı susturabilirdi.
        bos = [(d, i.get('kural')) for d, liste in tara.ISTISNA.items() if isinstance(liste, list)
               for i in liste if not str(i.get('neden', '')).strip()]
        self.assertEqual(bos, [])

    def test_suresi_dolan_istisna(self):
        tara.ISTISNA['deneme-depo'] = [{'kural': 'lisans', 'neden': 'x', 'bitis': '2020-01-01'}]
        try:
            self.assertFalse(tara.istisna_mi('deneme-depo', 'lisans', '', bugun='2026-12-08'))
            self.assertIn(('deneme-depo', 'lisans', '', '2020-01-01'), tara.SURESI_DOLAN)
            self.assertTrue(tara.istisna_mi('deneme-depo', 'lisans', '', bugun='2019-12-31'))
        finally:
            del tara.ISTISNA['deneme-depo']


class OlcumSozu(unittest.TestCase):
    """15 Aralık 2026: "veri dışarı gitmez" sözü veren dokuz projede yanlış YÜKSEK alarm (şablonun başlık yorumu)."""
    def bul(self, dosyalar):
        with mock.patch.dict(tara.KAPSAM, {'soz': {'deneme-soz': 'cihazdan çıkmaz sözü'}}):
            d = depo_kur(dosyalar)
            yeni = os.path.join(os.path.dirname(d), 'deneme-soz')
            os.rename(d, yeni)
            try:
                return {k for _, k, _, _ in tara.tara(yeni)[1]} & {'olcum-soz', 'gizlilik-baglantisi'}
            finally:
                shutil.rmtree(yeni)

    def test_ortak_sablon_temiz(self):
        sablon = open(os.path.join(tara.KOK, 'sablonlar/geri-bildirim/geri-bildirim.js'), encoding='utf-8').read()
        self.assertIn('olcum.ysfdurak.com', sablon)   # adres yorumda duruyor; kural yine de susmalı
        self.assertEqual(self.bul({'web/geri-bildirim.js': sablon, 'web/index.html': '<h1>x</h1>'}), set())

    def test_gercek_adres_yakalanir(self):
        for ad, kod in (('yükleyici', "s.src = 'https://olcum.ysfdurak.com/olcum.js';"),
                        ('protokolsüz', "s.src = '//olcum.ysfdurak.com/olcum.js';"),
                        ('satır sonu yorumu', "fetch(U); // olcum.ysfdurak.com"),
                        ('yorumdan sonra kod', "/* ölçüm */ fetch('https://olcum.ysfdurak.com/v1');")):
            with self.subTest(ad):
                self.assertIn('olcum-soz', self.bul({'web/app.js': '// başlık\n' + kod + '\n'}))
        self.assertIn('olcum-soz', self.bul({'web/index.html': '<!-- ölçüm --><script src="https://olcum.ysfdurak.com/olcum.js"></script>'}))


class OlculenDocsUygulama(unittest.TestCase):
    """21 Aralık 2026: Kesit Excel uygulaması docs/'tan yayımlanıyor; yükleyici orada olunca "yükleyici yok" denmemeli."""
    def test_docs_altindaki_uygulama_sayilir(self):
        with mock.patch.dict(tara.KAPSAM, {'olculen': {'deneme-docs': 'deneme-docs'}}), mock.patch.object(tara, 'PROJELER', {'deneme-docs'}):
            d = depo_kur({'docs/index.html': '<meta http-equiv="Content-Security-Policy" content="connect-src https://olcum.ysfdurak.com">'
                                             '<script src="olcum-ders.js" data-proje="deneme-docs"></script>',
                          'docs/olcum-ders.js': "s.src = 'https://olcum.ysfdurak.com/olcum.js';"})
            yeni = os.path.join(os.path.dirname(d), 'deneme-docs')
            os.rename(d, yeni)
            try:
                k = {k for _, k, _, _ in tara.tara(yeni)[1]}
            finally:
                shutil.rmtree(yeni)
        self.assertNotIn('olcum-eksik', k)
        self.assertNotIn('olcum-kimlik', k)


class OrtakAdKurallari(unittest.TestCase):
    def k(self, dosyalar):
        return {k for k, _ in kurallar(dosyalar)}

    def test_derleme_artigi(self):
        self.assertIn('derleme-artigi', self.k({'tests/yuk/__pycache__/s.cpython-313.pyc': ''}))
        self.assertNotIn('derleme-artigi', self.k({'tests/yuk/senaryo.py': ''}))

    def test_csv_kodlama(self):
        kod = 'async function onFile(f) { if (/\\.csv$/.test(f.name)) load(parse(await f.text())); }'
        self.assertIn('csv-kodlama', self.k({'app/import.tsx': kod}))
        self.assertNotIn('csv-kodlama', self.k({'app/import.tsx': kod + ' new TextDecoder("windows-1254")'}))
        self.assertNotIn('csv-kodlama', self.k({'tests/import.test.ts': kod}))
        self.assertNotIn('csv-kodlama', self.k({'app/a.ts': 'const r = await res.text(); // csv'}))
        # Uygulamanın kendi JSON dosyası CSV sayılmaz; aynı dosyada CSV de File.text() ile okunuyorsa bulgu kalır (19 Aralık 2026)
        json_oku = 'async function tarifAc(f) { const j = JSON.parse(await f.text()); } const csvDokum = decodeText(buf); // csv'
        self.assertNotIn('csv-kodlama', self.k({'web/js/app.js': json_oku}))
        self.assertIn('csv-kodlama', self.k({'web/js/app.js': json_oku + ' async function csvAl(f) { return parse(await f.text()); }'}))

    def test_csv_formul_turu_arguman_olarak_geciren_indirme(self):
        # WDL biçimi: indirme ortak işlevde, tür argüman (19 Aralık 2026); hücre kaçışı başka dosyada
        indir = "function csv(rows, name) { WDL.ui.downloadText(U.csvText(rows), name, 'text/csv'); }"
        util = r"""function csvText(r) { return r.map(x => x.map(h => '"' + String(h).replace(/"/g, '""') + '"').join(';')).join('\n'); }"""
        self.assertIn('csv-formul', self.k({'src/ui/labViews.js': indir, 'src/util.js': util}))
        korumali = util + r""" function csvCell(h) { return /^[=+\-@\t]/.test(h) && isNaN(h) ? "'" + h : h; }"""
        self.assertNotIn('csv-formul', self.k({'src/ui/labViews.js': indir, 'src/util.js': korumali}))
        self.assertNotIn('csv-formul', self.k({'src/ui/labViews.js': indir, 'src/util.js': util + ' const csvSafe = h => h; csvSafe(1);'}))
        # Blob türü yazımı eski kuralla aynı kalır
        blob = r"""new Blob([rows.map(h => h.replace(/"/g, '""'))], {type: 'text/csv'})"""
        self.assertIn('csv-formul', self.k({'web/a.js': blob}))

    def test_eski_cevirmen_ve_i18n_denetimi(self):
        self.assertIn('eski-cevirmen', self.k({'web/ceviri.js': 'new MutationObserver(cevir)'}))
        self.assertIn('eski-cevirmen', self.k({'ceviri.json': '{}'}))
        self.assertNotIn('eski-cevirmen', self.k({'web/i18n.js': 'G.__ = function () {}'}))
        self.assertIn('i18n-denetimi', self.k({'i18n.json': '{}'}))
        self.assertNotIn('i18n-denetimi', self.k({'i18n.json': '{}', '.github/workflows/test.yml': 'run: python3 tools/i18n/i18n_kontrol.py'}))

    def test_ortak_ad(self):
        self.assertIn('ortak-ad', self.k({'web/app.js': "btn.textContent = 'Excel indir';"}))
        self.assertNotIn('ortak-ad', self.k({'web/app.js': "btn.textContent = 'Excel\\'e aktar';"}))
        self.assertNotIn('ortak-ad', self.k({'ders/menu/index.html': '<b>Kılavuz</b>'}))  # ders içeriği sayılmaz

    def test_csv_excel_adi(self):
        kotu = "el('a', { href: '/v1/disa/ozet.csv', download: '' }, 'Excel\\'e aktar')"
        self.assertIn('disa-aktarma-adi', self.k({'web/app.js': kotu}))
        self.assertNotIn('disa-aktarma-adi', self.k({'web/app.js': kotu.replace("aktar')", "aktar (CSV)')")}))


class IngilizceGunAy(unittest.TestCase):
    """22 Aralık 2026: İngilizce sürümler gerçek dosyayla denenince 10 projede tarih gg.aa sırasıyla sabit çıktı."""
    def k(self, govde, **ek):
        return [k for k, _ in kurallar({'web/app.js': govde, 'web/i18n-en.js': 'x', **ek})]

    def test_elle_dizilen_tarih_ve_excel_bicimi_yakalanir(self):
        for g in ("const g = x.split('-').reverse().join('.');", 'const g = `${a.slice(8, 10)}.${a.slice(5, 7)}`;', "row.getCell(3).numFmt='dd.mm.yyyy';"):
            self.assertIn('en-gun-ay', self.k(g), g)

    def test_ay_adi_olan_dosya_ve_turkce_depo_temiz(self):
        self.assertNotIn('en-gun-ay', self.k("const AY = ['Jan', 'Feb'];\nconst g = x.split('-').reverse().join('.');"))
        self.assertNotIn('en-gun-ay', [k for k, _ in kurallar({'web/app.js': "const g = x.split('-').reverse().join('.');"})])


class McpEvKlasoru(unittest.TestCase):
    """MCP turu, 19 Aralık 2026: klasör verilmeyen yerel MCP ev klasörünün tamamını izinli sayıyordu."""
    def kodlar(self, govde):
        return [k for k, _ in kurallar({'mcp/server.mjs': govde, 'README.md': 'x'})]

    def test_ev_klasoru_varsayilani_yakalanir(self):
        self.assertIn('mcp-ev-klasoru', self.kodlar("const ROOTS = (args.length ? args : [os.homedir()]).map(r => path.resolve(r));"))

    def test_klasorsuz_kapali_temiz(self):
        self.assertNotIn('mcp-ev-klasoru', self.kodlar("const ROOTS = args.map(r => path.resolve(r));\nconst ayar = path.join(os.homedir(), '.sirdas');"))


class BaglantiSiniri(unittest.TestCase):
    """Hata defteri "Boştaki bağlantılar 200'lük sınırı doldurdu, Emanet her isteğe 503 verdi" (23 Aralık 2026)."""
    def kodlar(self, govde):
        return [k for k, _ in kurallar({'servis/__main__.py': govde, 'README.md': 'x'})]

    def test_dusuk_sabit_sinir_yakalanir(self):
        for g in ('uvicorn.run(app, limit_concurrency=200)', 'uvicorn.run(app, timeout_keep_alive=5, limit_concurrency = 64)',
                  'uvicorn.run(app, limit_concurrency=int(os.environ.get("EMANET_ESZAMANLI", "200")))'):
            self.assertIn('baglanti-siniri', self.kodlar(g), g)

    def test_yuksek_ya_da_ortamdan_gelen_sinir_ve_test_temiz(self):
        for g in ('uvicorn.run(app, limit_concurrency=4000)', 'uvicorn.run(app, limit_concurrency=kapi.baglanti_siniri())'):
            self.assertNotIn('baglanti-siniri', self.kodlar(g), g)
        self.assertNotIn('baglanti-siniri', [k for k, _ in kurallar({'tests/test_eski.py': 'Config(app, limit_concurrency=64)'})])


class GrafikEkseni(unittest.TestCase):
    """Hata defteri "Gerçek Excel'de grafik eksen yazıları görünmüyordu" (23 Aralık 2026)."""
    def test_ekseni_acmayan_grafik_yakalanir(self):
        self.assertIn('grafik-ekseni', [k for k, _ in kurallar({'rapor.py': 'from openpyxl.chart import BarChart\nws.add_chart(BarChart())\n'})])

    def test_ekseni_acan_ve_test_dosyasi_temiz(self):
        for D in ({'rapor.py': 'from openpyxl.chart import BarChart\nc = BarChart()\nc.x_axis.delete = False\nc.y_axis.delete = False\n'},
                  {'tests/test_rapor.py': 'from openpyxl.chart import BarChart\n'}, {'okuma.py': 'from openpyxl import load_workbook\n'}):
            self.assertNotIn('grafik-ekseni', [k for k, _ in kurallar(D)])


class DiziFormulu(unittest.TestCase):
    """Hata defteri "Üst üste aleyhte ay gerçek Excel'de hep sıfırdı" (23 Aralık 2026)."""
    def test_sumproduct_icinde_max_yakalanir(self):
        self.assertIn(('dizi-formulu', 'sablon.py'), kurallar({'sablon.py': 'ws["A1"] = f"=IF(B1=1,C1-SUMPRODUCT(MAX((1-{x})*{y})))"\n'}))

    def test_dizi_formulu_ve_test_dosyasi_temiz(self):
        for D in ({'sablon.py': 'ws["A1"] = ArrayFormula("A1", "=MAX((1-B1:B9)*C1:C9)")\n# eskiden SUMPRODUCT(MAX(dizi)) idi\n'},
                  {'tests/test_x.py': 'R = "=SUMPRODUCT(MAX((A1:A3)*1))"\n'}):
            self.assertNotIn('dizi-formulu', [k for k, _ in kurallar(D)])


class SoruDenetimi(unittest.TestCase):
    """Hata defteri "Soruların cevabı şıkların biçiminden anlaşılıyordu" (22-23 Aralık 2026)."""
    BANKA = 'const Q = [' + ','.join('{q: "s%d", options: ["a%d", "b"], correct: 0}' % (i, i) for i in range(45)) + '];\n'

    def test_denetimsiz_banka_yakalanir(self):
        self.assertIn(('soru-denetimi', ''), kurallar({'icerik/sorular.js': self.BANKA}))

    def test_denetimi_olan_ya_da_kucuk_banka_temiz(self):
        for D in ({'icerik/sorular.js': self.BANKA, 'tests/kor-cozucu.cjs': '//\n'},
                  {'icerik/sorular.js': 'const Q = [{q: "s", options: ["a", "b"], correct: 0}];\n'}):
            self.assertFalse({x for x in kurallar(D) if x[0] == 'soru-denetimi'})


class SentetikDemo(unittest.TestCase):
    """Hata defteri "Gerçek video kararı Duruş'ta uygulandı, Zaman Etüdü'nde demo sentetik kaldı" (20 Aralık 2026)."""

    def test_uygulamanin_actigi_sentetik_video_yakalanir(self):
        k = kurallar({'Web/js/app.js': 'const D = { video: "demo/sentetik-depo-etudu.mp4" };\n'})
        self.assertIn(('sentetik-demo', 'Web/js/app.js'), k)

    def test_cop_adam_gorseli_yakalanir(self):
        k = kurallar({'index.html': '<img src="ornek/cop-adam.png">\n'})
        self.assertIn(('sentetik-demo', 'index.html'), k)

    def test_gercek_video_ve_testteki_fikstur_temiz(self):
        k = kurallar({'Web/js/app.js': 'const D = { video: "demo/gercek-etiketleme.mp4" };\n',
                      'Web/tests/e2e.py': 'open("demo/sentetik-depo-etudu.mp4")\n',
                      'Tools/DemoVideo/demo_video.py': 'OUT = "synthetic-warehouse-study.mp4"\n',
                      'src/data/projects.ts': 'video: "/video/sentetik-veri-atolyesi-tanitim-tr.mp4"\n'})
        self.assertFalse({x for x in k if x[0] == 'sentetik-demo'})

    def test_buyuk_tek_satir_dosya_hizli_taranir(self):
        """İlk sürüm sınırsız [\\w-/.]* deseni ve her dosyada yorum ayıklamayla haftalık taramayı 15+ dakika uzattı."""
        import time
        buyuk = 'var a="' + ('x/y.z-' * 400000) + '";\n'
        t = time.time()
        k = kurallar({'Web/js/app.min.js': buyuk})
        self.assertLess(time.time() - t, 20)
        self.assertFalse({x for x in k if x[0] == 'sentetik-demo'})


class SessizYesil(unittest.TestCase):
    """Hata defteri "Denetim kanıtını bulamayınca yeşil kalıyordu" (25 Aralık 2026): Pusula sunucuda.sh ve ortak yük testi
    calistir.sh'de set -e altında arka plan alt kabuğu düşünce kod dosyası yazılmadı, sınır "dosya varsa bak" dediği için
    iş yeşil kaldı. Her biçimde: eski hâli bulgu, düzeltilmiş hâli temiz."""

    def bul(self, dosyalar):
        return [(y, m) for m, y in tara.sessiz_yesil(list(dosyalar), lambda f: dosyalar[f])]

    def is_akisi(self, govde, adim_ek=''):
        return {'.github/workflows/ci.yml': 'name: ci\non: [pull_request]\npermissions: {}\njobs:\n  t:\n    runs-on: ubuntu-latest\n'
                '    steps:\n      - uses: actions/checkout@v7\n      - name: Denetim\n' + adim_ek + '        run: |\n'
                + ''.join(f'          {s}\n' for s in govde.split('\n'))}

    def test_set_e_altinda_arka_plan_kod_dosyasi(self):
        eski = 'set -euo pipefail\n( node ajan.mjs > "$OUT/ajan.txt" 2>&1; echo $? > "$OUT/ajan-kod.txt" ) &\nwait\n'
        yeni = 'set -euo pipefail\n( kod=0; node ajan.mjs > "$OUT/ajan.txt" 2>&1 || kod=$?\n  echo "$kod" > "$OUT/ajan-kod.txt" ) &\nwait\n'
        self.assertTrue(self.bul({'tools/sunucuda.sh': eski}))
        self.assertFalse(self.bul({'tools/sunucuda.sh': yeni}))
        self.assertFalse(self.bul({'tools/a.sh': 'set +e\nnode x; echo $? > k.txt\n'}), 'set -e yoksa $? doğru okunur')
        self.assertTrue(self.bul(self.is_akisi('node ajan.mjs > a.txt\necho $? > kod.txt')), 'Actions kabuğu da bash -e')

    def test_kod_dosyasi_varsa_bak(self):
        eski = 'if [ -f sonuc/ajan-kod.txt ] && [ "$(cat sonuc/ajan-kod.txt)" != 0 ]; then exit 1; fi'
        yeni = 'kod=$(cat sonuc/ajan-kod.txt 2>/dev/null || echo yok); [ "$kod" = 0 ] || { echo "::error::ajan kodu: $kod"; exit 1; }'
        self.assertTrue(self.bul(self.is_akisi(eski)))
        self.assertTrue(self.bul({'tools/sinir.sh': 'set -eu\n' + eski + '\n'}))
        self.assertFalse(self.bul(self.is_akisi(yeni)))

    def test_boru_hatti_cikis_kodunu_yutar(self):
        self.assertTrue(self.bul(self.is_akisi('python3 tests/test_api.py | tee test.log')))
        self.assertTrue(self.bul(self.is_akisi('cd tools && node build.mjs | tee /tmp/derleme.txt')))
        self.assertFalse(self.bul(self.is_akisi('set -o pipefail\npython3 tests/test_api.py | tee test.log')))
        self.assertFalse(self.bul(self.is_akisi('python3 tests/test_api.py | tee test.log', '        shell: bash\n')), 'shell: bash = -eo pipefail')
        self.assertFalse(self.bul(self.is_akisi('docker logs x 2>&1 | tail -20\ngrep -c a b.txt | head -1\nnode a.mjs || x=$(cat k | head -1)')))

    def test_test_komutu_or_true(self):
        for s in ('npm test || true', 'python3 -m pytest -q || :', 'node --test tests/a.test.mjs || exit 0', 'bash tools/kontrol.sh || echo uyarı'):
            self.assertTrue(self.bul(self.is_akisi(s)), s)
        for s in ('tail -n 40 ekran.log || true', "grep -E '^(BULGU|ÖZET)' sonuc.txt >> \"$GITHUB_STEP_SUMMARY\" || true",
                  'kod=0; npm test || kod=$?', 'pkill -f "wrangler.js dev" || true'):
            self.assertFalse(self.bul(self.is_akisi(s)), s)

    def test_continue_on_error(self):
        is_duzeyi = {'.github/workflows/a.yml': 'jobs:\n  t:\n    runs-on: x\n    continue-on-error: true\n    steps:\n      - run: npm test\n'}
        self.assertTrue(self.bul(is_duzeyi))
        sonra_okunmaz = {'.github/workflows/a.yml': 'jobs:\n  t:\n    runs-on: x\n    steps:\n      - name: Yük\n        continue-on-error: true\n'
                         '        run: k6 run a.js\n      - run: echo bitti\n'}
        self.assertTrue(self.bul(sonra_okunmaz))
        sonra_okunur = {'.github/workflows/a.yml': sonra_okunmaz['.github/workflows/a.yml'] + '      - name: Sınır\n        if: always()\n        run: node sinir.mjs k6.json\n'}
        self.assertFalse(self.bul(sonra_okunur))

    def test_node_test_hic_dosya_bulmaz(self):
        F = {'tests/a.test.mjs': '', 'mcp/sunucu.test.mjs': ''}
        self.assertTrue(self.bul({**F, 'package.json': '{"scripts": {"test": "node --test test/*.test.mjs"}}'}), 'test/ yok, tests/ var')
        self.assertFalse(self.bul({**F, 'package.json': '{"scripts": {"test": "node --test tests/*.test.mjs"}}'}))
        self.assertFalse(self.bul({**F, 'mcp/package.json': '{"scripts": {"test": "node --test ../tests/*.test.mjs"}}'}))
        self.assertFalse(self.bul({**F, 'package.json': '{"scripts": {"test": "node --import ./a.mjs --test"}}'}), 'varsayılan desen eşleşiyor')
        self.assertTrue(self.bul({'src/a.mjs': '', 'package.json': '{"scripts": {"test": "node --test"}}'}))
        self.assertTrue(self.bul({**F, **self.is_akisi('node --test "spec/**/*.test.mjs"')}))
        self.assertTrue(self.bul({'package.json': '{"scripts": {"test": "vitest run --passWithNoTests"}}'}))

    def test_pr_tabani_once_gelmeli(self):
        self.assertTrue(self.bul(self.is_akisi('node tools/sw-kontrol.mjs "${{ github.event.before || github.event.pull_request.base.sha }}"')))
        self.assertFalse(self.bul(self.is_akisi('node tools/sw-kontrol.mjs "${{ github.event.pull_request.base.sha || github.event.before }}"')))

    def test_kanit_yoksa_atlandi_deyip_gecmek(self):
        eski = "catch { console.log(`Taban commit (${base}) bulunamadı; denetim atlandı.`); process.exit(0); }\n"
        yeni = "catch { console.error(`Taban commit (${base}) bulunamadı: denetim yapılamadı.`); process.exit(1); }\n"
        self.assertTrue(self.bul({'tools/sw-kontrol.mjs': eski}))
        self.assertFalse(self.bul({'tools/sw-kontrol.mjs': yeni}))
        self.assertFalse(self.bul({'tools/surum.sh': 'echo "Yeni sürüm yok; yayın atlandı."; exit 0\n'}), 'yayın atlamak denetim değil')

    def test_tara_bulguyu_orta_onemle_yazar(self):
        self.assertIn(('sessiz-yesil', 'tools/sunucuda.sh'), kurallar({'tools/sunucuda.sh': 'set -e\n( node a; echo $? > k ) &\n'}))
