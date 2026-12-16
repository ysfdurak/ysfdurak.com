"""REBA, RULA, OWAS ve ROSA: Duruş'un kendi basılı formunun boş PDF'i ve aynı düzende kendi hesaplayan Excel'i (TR/EN).

Form düzeni uygulamada bir kez tanımlıdır (durusModel / genelModel); rehberdeki dosya oradan üretilir, uygulamanın çıktısıyla ayrışmaz.
Çalıştırma: python3 scripts/rehber_formlari_durus.py ../durus-ergonomi   (playwright + Chromium, openpyxl, pypdf, LibreOffice)
"""
import base64, functools, http.server, sys, tempfile, threading
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from playwright.sync_api import sync_playwright
from rehber_formlari import CIKTI, sonucla
import rehber_formlari_ergo as ergo

JS = (Path(__file__).parent / 'bos_formlar.js').read_text(encoding='utf-8')
# (grup, satır) işaretleri rehberlerdeki örneklerdir; grup sırası formdaki sırayla aynıdır
ORNEK = {
    'reba': (('Alçak paletten koli alma', 'Picking a carton from a low pallet'), [[1, 2], [2, 1], [3, 0], [3, 2], [4, 2], [5, 2], [6, 1], [7, 1], [8, 1], [9, 1]], [[1, 1], [2, 0], [3, 0], [4, 2], [5, 1], [6, 0], [7, 0], [8, 1], [9, 1]]),
    'rula': (('Paketleme masası', 'Packing bench'), [[1, 1], [2, 0], [3, 2], [3, 3], [4, 0], [5, 2], [6, 1], [7, 0], [8, 0], [9, 0]], [[1, 0], [2, 0], [3, 0], [4, 0], [5, 1], [6, 0], [7, 0], [8, 0], [9, 0]]),
    'owas': (('Koli alma: alçak palet / palet yükseltici', 'Carton lift: low pallet / pallet raiser'), [[1, 1], [2, 0], [3, 3], [4, 1]], [[1, 0], [2, 0], [3, 1], [4, 1]]),
    'rosa': (('Planlama uzmanı, dizüstü bilgisayar', 'Planner working on a laptop'), [[1, 3], [1, 5], [2, 0], [3, 2], [4, 3], [5, 2], [6, 1], [6, 6], [7, 2], [8, 0], [8, 2], [9, 1], [10, 1], [10, 2], [11, 2], [12, 1], [12, 3], [13, 2]], [[1, 0], [2, 0], [3, 0], [4, 0], [5, 2], [6, 0], [7, 2], [8, 0], [9, 1], [10, 0], [11, 2], [12, 0], [13, 2]])}
ADRES = {'tr': {'reba': 'reba-nasil-hesaplanir', 'rula': 'rula-nedir-reba-farki', 'owas': 'owas-nedir', 'rosa': 'ofis-ergonomisi-rosa'}, 'en': {'reba': 'reba-assessment', 'rula': 'rula-assessment', 'owas': 'owas-method', 'rosa': 'rosa-office-ergonomics'}}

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
        b = p.chromium.launch()
        for dil, D in (('tr', ergo.tr), ('en', ergo.en)):
            url = f'http://127.0.0.1:{s.server_port}/' + ('en/' if dil == 'en' else '')
            pg = b.new_context(locale='tr-TR' if dil == 'tr' else 'en-GB', service_workers='block', bypass_csp=True).new_page(); hata = []; pg.on('pageerror', lambda e: hata.append(str(e)))
            def ver(r):   # form modeli sayfanın kapalı kapsamında; betik yalnız burada, yayınlanan dosyaya dokunmadan içeri alınır
                q = r.fetch(); t = q.text(); assert t.count('window.__durus=') == 1; r.fulfill(response=q, body=t.replace('window.__durus=', "DOLGU.gir='#fff8df';\n" + JS + '\nwindow.__durus='))
            pg.route(url, ver); pg.goto(url); pg.wait_for_function('!!window.bosForm')
            for k, (is_, once, sonra) in ORNEK.items():
                ad = f'{k}-{D("formu", "worksheet")}'; adres = f'ysfdurak.com/{D("tr/rehber", "en/guides")}/{ADRES[dil][k]}'
                pdf = base64.b64decode(pg.evaluate('([k,a])=>formPdf(bosForm(k,a),a)', [k, adres])); (hedef / f'{ad}.pdf').write_bytes(pdf)
                if k == 'owas':
                    w = PdfWriter(); [w.append(PdfReader(x)) for x in (hedef / f'{ad}.pdf', g / f'gozlem-{dil}.pdf')]; w.add_metadata({'/Title': D('OWAS değerlendirme formu ve gözlem çizelgesi', 'OWAS assessment form and observation sheet')}); w.write(hedef / f'{ad}.pdf')
                say = len(PdfReader(hedef / f'{ad}.pdf').pages); assert say == (2 if k == 'owas' else 1), (ad, say)
                sf = sayfalar(k) if sayfalar else [[D('Önce', 'Before'), None], [D('Sonra', 'After'), None], [D('Örnek önce', 'Example before'), once], [D('Örnek sonra', 'Example after'), sonra]]
                x = pg.evaluate('K=>formXlsx(K)', {'k': k, 'en': dil == 'en', 'is': D(*is_), 'adres': adres, 'sayfalar': sf, 'taban': base64.b64encode((g / f'taban-{dil}.xlsx').read_bytes()).decode() if k == 'owas' else None})
                yol = hedef / f'{ad}.xlsx'; yol.write_bytes(base64.b64decode(x)); sonucla(yol)
            assert not hata, hata
        b.close()

if __name__ == '__main__':
    uret(Path(sys.argv[1]).resolve())
    for f in sorted(CIKTI.iterdir()): print(f.name, f.stat().st_size)
