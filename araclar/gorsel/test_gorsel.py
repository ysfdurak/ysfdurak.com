"""gorsel.py testi: yerel sunucuda dört sayfa (sabit, taşan, hata atan, her koşuda değişen) ve üç koşu.
Çalıştırma: python3 araclar/gorsel/test_gorsel.py   (Playwright Chromium ve Pillow gerekir)
"""
import http.server
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading

BURASI = pathlib.Path(__file__).parent
SAYAC = {'n': 0}
ETIKETLER = '<meta name="description" content="Deneme sayfası"><meta property="og:title" content="Deneme">'
KALIP = '<!doctype html><html lang="tr"><meta name="viewport" content="width=device-width,initial-scale=1">{etiket}<body style="margin:0;font:16px sans-serif">{}</body></html>'
SAYFALAR = {
    '/sabit': '<h1>Sabit sayfa</h1><p>Hiçbir şey değişmez.</p>',
    '/tasan': '<h1>Taşan</h1><pre class="kod" style="white-space:pre">' + 'x' * 120 + '</pre>',
    '/hata': '<h1>Hata</h1><script>null.kaydet()</script>',
    '/csp': '<h1>Sıkı CSP</h1><p>Satır içi stile izin vermeyen site.</p>',
    '/oturum': '<h1>Giriş</h1><script>fetch("/api/oturum")</script>',
    # Etiketleri betik ekliyor (sunucunun/uygulamanın eklediği gibi): kaynak HTML'de yok ama çalışan sayfada var, bulgu değil
    '/betik-etiket': '<h1>Uygulama</h1><script>for (const [k, v, d] of [["name", "description", "Açıklama"], ["property", "og:title", "Başlık"]]) '
                     '{ const m = document.createElement("meta"); m.setAttribute(k, v); m.content = d; document.head.append(m); }</script>',
    '/etiketsiz': '<h1>Etiketsiz</h1>',
    # Kart düğmesinin adı iç öğelerden gelir: Claude'un tarayıcı aracı bunu "adsız" gösterir, Chromium doğru hesaplar
    '/kart': '<button><b>Yeni öneri</b><small>Fotoğrafla ya da yazarak</small></button><a href="/sabit"><span>Ana sayfa</span></a>',
    '/adsiz': '<h1>Simge</h1><button><svg width="16" height="16"></svg></button>',
}
ETIKETSIZ = {'/betik-etiket', '/etiketsiz'}
CSP = "default-src 'self'; style-src 'self'; script-src 'self'"


class Isleyici(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/oturum':  # misafirin oturum sorgusu: 401, tarayıcı konsola "Failed to load resource" yazar
            self.send_response(401)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"error":"oturum yok"}')
            return
        if self.path == '/degisen':
            SAYAC['n'] += 1
            renk = ['#c00', '#0a0', '#00c', '#aa0'][SAYAC['n'] % 4]
            govde = f'<h1>Değişen</h1><div class="kutu" style="height:300px;background:{renk}"></div>'
        else:
            govde = SAYFALAR.get(self.path, '<h1>yok</h1>')
        b = KALIP.format(govde, etiket='' if self.path in ETIKETSIZ else ETIKETLER).encode()
        self.send_response(200 if self.path in SAYFALAR or self.path == '/degisen' else 404)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        if self.path == '/csp':
            self.send_header('Content-Security-Policy', CSP)
        self.end_headers()
        self.wfile.write(b)

    def log_message(self, *a):
        pass


def kos(d, izler, onceki, cikti):
    (d / 'izler.json').write_text(json.dumps(izler))
    r = subprocess.run([sys.executable, str(BURASI / 'gorsel.py'), str(d / 'siteler.json'), str(d / 'izler.json'), str(onceki), str(cikti)],
                       capture_output=True, text=True, timeout=300, env={**os.environ, 'GORSEL_BEKLENEN': str(d / 'beklenen.json'), 'GORSEL_ETIKET': str(d / 'etiket.json')})
    return r.returncode, json.loads((cikti / 'ozet.json').read_text())


def main():
    sunucu = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Isleyici)
    threading.Thread(target=sunucu.serve_forever, daemon=True).start()
    a = f'http://127.0.0.1:{sunucu.server_address[1]}'
    d = pathlib.Path(tempfile.mkdtemp())
    # Gerçek beklenen.json'a bağlı kalmasın: deneme sitesi için kendi listesi.
    (d / 'beklenen.json').write_text(json.dumps({'deneme401': ['the server responded with a status of 401']}))
    (d / 'siteler.json').write_text(json.dumps({'siteler': [['sabit', a + '/sabit', 'statik'], ['tasan', a + '/tasan', 'statik'],
                                                             ['hata', a + '/hata', 'statik'], ['degisen', a + '/degisen', 'statik'],
                                                             ['csp', a + '/csp', 'statik'],
                                                             # deneme beklenen.json'da "deneme401" için 401 beklenir; aynı sayfa başka adla bulgu vermeli
                                                             ['deneme401', a + '/oturum', 'statik'], ['oturum', a + '/oturum', 'statik'],
                                                             ['betik-etiket', a + '/betik-etiket', 'statik'], ['etiketsiz', a + '/etiketsiz', 'statik'],
                                                             ['kart', a + '/kart', 'statik'], ['adsiz', a + '/adsiz', 'statik']]}))
    iz = {'sabit': 'i1', 'tasan': 'i1', 'hata': 'i1', 'degisen': 'i1', 'csp': 'i1', 'deneme401': 'i1', 'oturum': 'i1',
          'betik-etiket': 'i1', 'etiketsiz': 'i1', 'kart': 'i1', 'adsiz': 'i1'}
    sorun = []

    k1, o1 = kos(d, iz, d / 'yok', d / 'k1')
    b1 = '\n'.join(o1['bulgular'])
    if k1 != 1: sorun.append(f'1. koşu çıkış {k1}, beklenen 1')
    if 'tasan (telefon): yatay taşma' not in b1 or 'pre.kod' not in b1: sorun.append('taşma ya da taşan öğe yakalanmadı')
    if 'hata (telefon): konsol hatası' not in b1: sorun.append('konsol hatası yakalanmadı')
    if 'sabit' in b1: sorun.append('sabit sayfa bulgu verdi')
    if 'tasan (masaustu): yatay taşma' in b1: sorun.append('masaüstünde taşma yanlış alarm')
    if 'csp' in b1: sorun.append("style-src 'self' kullanan site bulgu verdi (maske stili CSP'ye takıldı)")
    if 'deneme401' in b1: sorun.append('beklenen.json\'daki 401 iletisi bulgu sayıldı')
    if 'oturum (telefon): konsol hatası' not in b1 or '401' not in b1: sorun.append('beklenmeyen 401 konsol iletisi yakalanmadı')
    if 'betik-etiket' in b1: sorun.append('betiğin eklediği etiketler görülmedi (kaynak HTML okunmuş gibi)')
    if 'etiketsiz (masaustu): çalışan sayfada etiket yok: aciklama, paylasim' not in b1: sorun.append('eksik açıklama/paylaşım etiketi yakalanmadı')
    if 'kart' in b1: sorun.append('içeriğinden adını alan kart düğmesi adsız sayıldı')
    if 'adsiz (masaustu): erişilebilir adı boş button' not in b1: sorun.append('adsız simge düğmesi yakalanmadı')

    _, o2 = kos(d, iz, d / 'k1', d / 'k2')
    if not any('degisen' in g and 'izleniyor' in g for g in o2['gozden']): sorun.append('yayın aynıyken ilk değişim "izleniyor" olmadı')
    if any('degisen' in b for b in o2['bulgular']): sorun.append('tek seferlik değişim bulgu sayıldı')
    if any('sabit' in x for x in o2['bulgular'] + o2['gozden']): sorun.append('sabit sayfa değişti göründü')

    _, o3 = kos(d, iz, d / 'k2', d / 'k3')
    if not any('degisen' in b and 'üst üste' in b for b in o3['bulgular']): sorun.append('yayın aynıyken üst üste değişim bulgu olmadı')
    if not (d / 'k3' / 'degisen-telefon-fark.png').exists(): sorun.append('fark görüntüsü yazılmadı')
    # Bulgu yerini söyler: değişen kutu ve öğenin seçicisi (maske.json'a girecek ad); değişmeyen başlık öğe sayılmaz
    if not any('degisen' in b and 'değişen alan' in b and 'div.kutu' in b and 'h1' not in b for b in o3['bulgular']):
        sorun.append('bulgu değişen öğeyi (div.kutu) göstermedi: ' + ' | '.join(b for b in o3['bulgular'] if 'degisen' in b))

    _, o4 = kos(d, {**iz, 'degisen': 'i2'}, d / 'k3', d / 'k4')
    if any('degisen' in b for b in o4['bulgular']): sorun.append('yeni yayındaki değişim bulgu sayıldı')
    if not any('degisen' in g and 'yeni yayın' in g for g in o4['gozden']): sorun.append('yeni yayın değişimi gözden geçir listesine girmedi')

    sunucu.shutdown()
    for s in sorun:
        print('HATA ', s)
    print('görsel fark testi: ' + ('sorun var' if sorun else 'tamam'))
    sys.exit(1 if sorun else 0)


if __name__ == '__main__':
    main()
