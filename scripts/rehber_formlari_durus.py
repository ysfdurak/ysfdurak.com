"""Rehberlerdeki ergonomi formları: Duruş'un basılı formunun boş PDF'i ve aynı düzende kendi hesaplayan Excel'i (TR/EN).

REBA, RULA, OWAS, ROSA → bos_formlar.js; KIM (kaldırma, itme-çekme), NIOSH, gürültü, WBGT, aydınlatma → bos_formlar_ek.js.

Form düzeni uygulamada bir kez tanımlıdır (durusModel / genelModel); rehberdeki dosya oradan üretilir, uygulamanın çıktısıyla ayrışmaz.
Çalıştırma: python3 scripts/rehber_formlari_durus.py ../durus-ergonomi   (playwright + Chromium, openpyxl, pypdf, LibreOffice)
"""
import base64, functools, http.server, json, sys, tempfile, threading
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from playwright.sync_api import sync_playwright
from rehber_formlari import CIKTI, sonucla
import rehber_formlari_ergo as ergo

BURASI = Path(__file__).parent
JS = ''.join((BURASI / f).read_text(encoding='utf-8') for f in ('bos_formlar.js', 'bos_formlar_ek.js'))
VERI = BURASI / 'veri/ergo-tablolar.json'; HUCRE = BURASI / 'veri/form-hucreleri.json'
# (grup, satır) işaretleri rehberlerdeki örneklerdir; grup sırası formdaki sırayla aynıdır
ORNEK = {
    'reba': (('Alçak paletten koli alma', 'Picking a carton from a low pallet'), [[1, 2], [2, 1], [3, 0], [3, 2], [4, 2], [5, 2], [6, 1], [7, 1], [8, 1], [9, 1]], [[1, 1], [2, 0], [3, 0], [4, 2], [5, 1], [6, 0], [7, 0], [8, 1], [9, 1]]),
    'rula': (('Paketleme masası', 'Packing bench'), [[1, 1], [2, 0], [3, 2], [3, 3], [4, 0], [5, 2], [6, 1], [7, 0], [8, 0], [9, 0]], [[1, 0], [2, 0], [3, 0], [4, 0], [5, 1], [6, 0], [7, 0], [8, 0], [9, 0]]),
    'owas': (('Koli alma: alçak palet / palet yükseltici', 'Carton lift: low pallet / pallet raiser'), [[1, 1], [2, 0], [3, 3], [4, 1]], [[1, 0], [2, 0], [3, 1], [4, 1]]),
    'rosa': (('Planlama uzmanı, dizüstü bilgisayar', 'Planner working on a laptop'), [[1, 3], [1, 5], [2, 0], [3, 2], [4, 3], [5, 2], [6, 1], [6, 6], [7, 2], [8, 0], [8, 2], [9, 1], [10, 1], [10, 2], [11, 2], [12, 1], [12, 3], [13, 2]], [[1, 0], [2, 0], [3, 0], [4, 0], [5, 2], [6, 0], [7, 2], [8, 0], [9, 1], [10, 0], [11, 2], [12, 0], [13, 2]])}
ADRES = {'tr': {'reba': 'reba-nasil-hesaplanir', 'rula': 'rula-nedir-reba-farki', 'owas': 'owas-nedir', 'rosa': 'ofis-ergonomisi-rosa'}, 'en': {'reba': 'reba-assessment', 'rula': 'rula-assessment', 'owas': 'owas-method', 'rosa': 'rosa-office-ergonomics'}}

# Ölçü girilen formlar: dosya adları, rehber adresleri, iş adı, önce ve sonra (g: ölçüler, m: işaretler)
D_ = lambda tr, en: {'tr': tr, 'en': en}
EK = {
    'kim19': (('kim-kaldirma-formu', 'kim-lifting-worksheet'), ('kim-yontemi-kaldirma-tasima', 'kim-lifting-holding-carrying'), ('Alçak paletten koli alıp banda taşıma', 'Moving cartons from a low pallet to a conveyor'), {'g': {'n': 300, 'kg': 12, 'pw': 7}, 'm': [['hd', 0], ['ek0a', 0], ['un', 8], ['or', 1]]}, {'g': {'n': 300, 'kg': 12, 'pw': 3}, 'm': [['hd', 0], ['or', 0]]}),
    'kimpp': (('kim-itme-cekme-formu', 'kim-pushing-pulling-worksheet'), ('kim-itme-cekme', 'kim-pushing-pulling'), ('El transpaletiyle palet taşıma', 'Moving pallets with a hand pallet truck'), {'g': {'dist': 1800, 'kg': 600, 'veh': 8}, 'm': [['way', 0], ['ck', 3], ['pos', 1], ['or', 0]]}, {'g': {'dist': 1200, 'kg': 600, 'veh': 8}, 'm': [['way', 0], ['pos', 0], ['or', 0]]}),
    'niosh': (('niosh-formu', 'niosh-worksheet'), ('niosh-kaldirma-denklemi', 'niosh-lifting-equation'), ('Alçak paletten konveyöre koli', 'Low pallet to conveyor'), {'g': {'kg': 12, 'H': 40, 'V': 15, 'D': 60, 'A': 30, 'F': 4}, 'm': [['cp', 1], ['dur', 1]]}, {'g': {'kg': 12, 'H': 30, 'V': 72, 'D': 25, 'A': 0, 'F': 4}, 'm': [['cp', 1], ['dur', 1]]}),
    # Ses düzeyleri NIOSH HHE 2021-0111-3391 (2023) şişeleme odası ölçümleri; süreler rehberdeki varsayım
    'noise': (('gurultu-formu', 'noise-worksheet'), ('gurultu-maruziyeti-hesaplama', 'noise-exposure-calculation'), ('Şişeleme hattında operatör', 'Operator on a bottling line'),
              [('ist', 83.9, 6), ('kase', 88.0, 0.5), ('hava', 99.7, 0.25), ('mola', 72.2, 1.25)], [('ist', 83.9, 6), ('kase', 88.0, 0.5), ('mola', 72.2, 1.5)]),
    'heat': (('wbgt-formu', 'wbgt-worksheet'), ('isi-stresi-wbgt', 'wbgt-heat-stress'), ('Kapalı rampada elle yükleme', 'Manual loading at an enclosed dock'), {'g': {'tnw': 26, 'tg': 38}, 'm': [['env', 0], ['M', 3], ['acc', 0]]}, {'g': {'tnw': 26, 'tg': 32}, 'm': [['env', 0], ['M', 2], ['acc', 0]]}),
    'light': (('aydinlatma-formu', 'lighting-worksheet'), ('aydinlatma-olcumu-nasil-yapilir', 'workplace-lighting-measurement'), ('Dikiş atölyesi, akşam vardiyası', 'Sewing workshop, evening shift'), [820, 760, 690, 540, 610, 720, 480, 660], [860, 820, 780, 740, 800, 840, 590, 890])}
# Aydınlatma örneğinde alan satırı: İnce montaj, dikiş, kalite kontrol (Duruş LUX sırasında 'fine')
ISIK_SATIR = 9
ORTAM = {'ist': ('Şişe yerleştirme istasyonu', 'Bottle placing station'), 'kase': ('Titreşimli kasenin yanı', 'Next to the vibratory bowl'),
         'hava': ('Basınçlı havayla kurutma', 'Drying with compressed air'), 'mola': ('Mola, yalnız konveyör', 'Breaks, conveyor only')}

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def uret(depo, hedef=CIKTI, sayfalar=None):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=str(depo))); threading.Thread(target=s.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory() as g:
        g = Path(g); ergo.owas_taban(ergo.tr, g / 'taban-tr.xlsx'); ergo.owas_taban(ergo.en, g / 'taban-en.xlsx')
        ergo.pdfler([(g / 'gozlem-tr.pdf', ergo.owas_html(ergo.tr), 'tr'), (g / 'gozlem-en.pdf', ergo.owas_html(ergo.en), 'en')])
        with sync_playwright() as p: _uret(p, s, g, hedef, sayfalar)
    s.shutdown()

def _uret(p, s, g, hedef, sayfalar):
        b = p.chromium.launch(); hucre = {}
        for dil, D in (('tr', ergo.tr), ('en', ergo.en)):
            url = f'http://127.0.0.1:{s.server_port}/' + ('en/' if dil == 'en' else '')
            pg = b.new_context(locale='tr-TR' if dil == 'tr' else 'en-GB', service_workers='block', bypass_csp=True).new_page(); hata = []; pg.on('pageerror', lambda e: hata.append(str(e)))
            def ver(r):   # form modeli sayfanın kapalı kapsamında; betik yalnız burada, yayınlanan dosyaya dokunmadan içeri alınır
                q = r.fetch(); t = q.text(); assert t.count('window.__durus=') == 1; r.fulfill(response=q, body=t.replace('window.__durus=', "DOLGU.gir='#fff8df';\n" + JS + '\nwindow.__durus='))
            pg.route(url + 'uygulama.js*', ver); pg.goto(url); pg.wait_for_function('!!window.bosForm')   # betik sayfadan uygulama.js'e taşındı
            for k, (is_, once, sonra) in ORNEK.items():
                ad = f'{k}-{D("formu", "worksheet")}'; adres = f'ysfdurak.com/{D("tr/rehber", "en/guides")}/{ADRES[dil][k]}'
                pdf = base64.b64decode(pg.evaluate('([k,a])=>formPdf(bosForm(k,a),a)', [k, adres])); (hedef / f'{ad}.pdf').write_bytes(pdf)
                if k == 'owas':
                    w = PdfWriter(); [w.append(PdfReader(x)) for x in (hedef / f'{ad}.pdf', g / f'gozlem-{dil}.pdf')]; w.add_metadata({'/Title': D('OWAS değerlendirme formu ve gözlem çizelgesi', 'OWAS assessment form and observation sheet')}); w.write(hedef / f'{ad}.pdf')
                say = len(PdfReader(hedef / f'{ad}.pdf').pages); assert say == (2 if k == 'owas' else 1), (ad, say)
                sf = sayfalar(k) if sayfalar else [[D('Önce', 'Before'), None], [D('Sonra', 'After'), None], [D('Örnek önce', 'Example before'), once], [D('Örnek sonra', 'Example after'), sonra]]
                x = pg.evaluate('K=>formXlsx(K)', {'k': k, 'en': dil == 'en', 'is': D(*is_), 'adres': adres, 'sayfalar': sf, 'taban': base64.b64encode((g / f'taban-{dil}.xlsx').read_bytes()).decode() if k == 'owas' else None})
                yol = hedef / f'{ad}.xlsx'; yol.write_bytes(base64.b64decode(x)); sonucla(yol)
            for k, (adlar, sayfa, is_, once, sonra) in EK.items():
                i = dil == 'en'; adres = f'ysfdurak.com/{D("tr/rehber", "en/guides")}/{sayfa[i]}'; yol = hedef / f'{adlar[i]}.pdf'
                yol.write_bytes(base64.b64decode(pg.evaluate('([k,a])=>formPdf(ekForm(k),a)', [k, adres]))); say = len(PdfReader(yol).pages); assert say == 1, (yol.name, say)
                if k == 'noise': once, sonra = ({'g': {q + str(j): v for j, (o, L, T) in enumerate(x) for q, v in (('o', ORTAM[o][i]), ('L', L), ('T', T))}} for x in (once, sonra))
                if k == 'light': once, sonra = ({'g': {**{q + str(j): v for j, L in enumerate(x) for q, v in (('o', D('Makine', 'Machine') + f' {j + 1} · ' + D('iğne bölgesi', 'needle area')), ('L', L))}, 'duz': D('Makine tablası', 'Machine bed'), 'cih': D('Lüksmetre', 'Lux meter')}, 'm': [['area', ISIK_SATIR], ['gun', 0]]} for x in (once, sonra))
                x = pg.evaluate('K=>formXlsxEk(K)', {'k': k, 'is': is_[i], 'adres': adres, 'sayfalar': [[D('Önce', 'Before'), None], [D('Sonra', 'After'), None], [D('Örnek önce', 'Example before'), once], [D('Örnek sonra', 'Example after'), sonra]]})
                yol = hedef / f'{adlar[i]}.xlsx'; yol.write_bytes(base64.b64decode(x)); sonucla(yol); hucre[yol.name] = pg.evaluate('hucreler')
            v = json.loads(VERI.read_text(encoding='utf-8')); v.update(pg.evaluate('ekTablo()')); VERI.write_text(json.dumps(v, separators=(',', ':')), encoding='utf-8')
            assert not hata, hata
        HUCRE.write_text(json.dumps(hucre, indent=1, sort_keys=True) + '\n', encoding='utf-8')
        b.close()

if __name__ == '__main__':
    uret(Path(sys.argv[1]).resolve())
    import pdf_baglanti; pdf_baglanti.hepsi()   # rehber adresi tıklanır, belge bilgisi tek biçim (scripts/pdf_baglanti.py)
    for f in sorted(CIKTI.iterdir()): print(f.name, f.stat().st_size)
