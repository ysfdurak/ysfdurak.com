"""statik_paket.py: kurum kopyası ölçüm/izleme göndermez, dış adresler listelenir, IIS/nginx dosyaları oluşur.

Çalıştırma: python3 -m unittest araclar/kurulum/test_statik_paket.py
"""
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request

BETIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'statik_paket.py')


def paketle(dosyalar, lisans=True):
    k, h = tempfile.mkdtemp(), tempfile.mkdtemp()
    if lisans and not any(x in dosyalar for x in ('LICENSE.md', 'LICENSE')):
        dosyalar = {**dosyalar, 'LICENSE.md': 'PolyForm Shield 1.0.0'}
    for yol, icerik in dosyalar.items():
        os.makedirs(os.path.dirname(os.path.join(k, yol)) or k, exist_ok=True)
        open(os.path.join(k, yol), 'w', encoding='utf-8').write(icerik)
    hedef = os.path.join(h, 'paket')
    r = subprocess.run([sys.executable, BETIK, k, hedef, '--ad', 'Deneme', '--surum', '1.0.0'], capture_output=True, text=True, cwd=k)
    return r, hedef


class StatikPaket(unittest.TestCase):
    def test_apache_lisans_ve_notice_pakete_girer(self):
        r, h = paketle({'index.html': '<p>x</p>', 'LICENSE': 'Apache License 2.0', 'NOTICE': 'Deneme\nCopyright 2026'})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.exists(os.path.join(h, 'LICENSE')))
        self.assertTrue(os.path.exists(os.path.join(h, 'NOTICE')))

    def test_lisanssiz_paket_cikmaz(self):
        r, _ = paketle({'index.html': '<p>x</p>'}, lisans=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn('Lisans dosyası bulunamadı', r.stderr)

    def test_geri_bildirim_sablonu_kalinti_sayilmaz(self):
        # Şablon açıklamasında ortak ölçümün adı geçer; birebir kopya pakete girer, değiştirilmiş kopya durdurur.
        sablon = open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(BETIK))), 'sablonlar', 'geri-bildirim', 'geri-bildirim.js'), encoding='utf-8').read()
        self.assertIn('olcum.ysfdurak.com', sablon)
        r, h = paketle({'index.html': '<script src="geri-bildirim.js" defer></script>', 'geri-bildirim.js': sablon})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(open(os.path.join(h, 'geri-bildirim.js'), encoding='utf-8').read(), sablon)
        eski = sablon.replace('sonOdak = derinOdak();', 'sonOdak = document.activeElement;')   # şablonun önceki sürümü
        r, _ = paketle({'index.html': '<p>x</p>', 'geri-bildirim.js': eski})
        self.assertEqual(r.returncode, 0, r.stderr)
        r, _ = paketle({'index.html': '<p>x</p>', 'geri-bildirim.js': sablon + "\nvar h = 'olcum.ysfdurak.com';"})
        self.assertEqual(r.returncode, 1)
        self.assertIn('kalıntısı: geri-bildirim.js', r.stderr)

    def test_olcum_ve_izleme_cikar(self):
        html = ('<meta http-equiv="Content-Security-Policy" content="script-src \'self\' https://olcum.ysfdurak.com https://gc.zgo.at">'
                '<script defer src="https://olcum.ysfdurak.com/o.js"></script><script src="olcum.js"></script>'
                '<script data-goatcounter="https://x.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script><p>uygulama</p>')
        r, h = paketle({'index.html': html, 'olcum.js': 'fetch("https://olcum.ysfdurak.com/v1")'})
        self.assertEqual(r.returncode, 0, r.stderr)
        t = open(os.path.join(h, 'index.html'), encoding='utf-8').read()
        self.assertNotIn('olcum.ysfdurak.com', t)
        self.assertNotIn('gc.zgo.at', t)
        self.assertIn('<p>uygulama</p>', t)
        self.assertNotIn('olcum.ysfdurak.com', open(os.path.join(h, 'olcum.js'), encoding='utf-8').read())

    def test_kesit_baglayicisi_cikar(self):
        html = ('<meta http-equiv="Content-Security-Policy" content="script-src \'self\' https://olcum.ysfdurak.com; connect-src https://olcum.ysfdurak.com; base-uri \'none\'">'
                '<script src="../tasima.js"></script><script src="../olcum-ders.js" data-proje="kesit-sql" defer></script><p>ders</p>')
        r, h = paketle({'ders/a/index.html': html, 'olcum-ders.js': "/* olcum.ysfdurak.com */ s.src='https://olcum.ysfdurak.com/olcum.js';"})
        self.assertEqual(r.returncode, 0, r.stderr)
        t = open(os.path.join(h, 'ders/a/index.html'), encoding='utf-8').read()
        self.assertNotIn('olcum', t)
        self.assertIn('tasima.js', t)
        self.assertNotIn('olcum.ysfdurak.com', open(os.path.join(h, 'olcum-ders.js'), encoding='utf-8').read())

    def test_satir_ici_betik_ozeti_yenilenir(self):
        # Kesit SQL: adresi çıkarılan satır içi betiğin CSP özeti eski kalınca uygulama hiç açılmıyordu
        import base64
        import hashlib

        def ozet(s):
            return base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
        betik = "const A='https://olcum.ysfdurak.com'; başla();"
        html = (f'<meta http-equiv="Content-Security-Policy" content="script-src \'self\' \'sha256-{ozet(betik)}\'">'
                f'<script src="olcum.js"></script><script>{betik}</script>')
        r, h = paketle({'index.html': html})
        self.assertEqual(r.returncode, 0, r.stderr)
        t = open(os.path.join(h, 'index.html'), encoding='utf-8').read()
        yeni = t.split('<script>')[1].split('</script>')[0]
        self.assertNotIn('olcum.ysfdurak.com', yeni)
        self.assertIn(f'sha256-{ozet(yeni)}', t)

    def test_ci_ozeti_pakete_girmez(self):
        r, h = paketle({'index.html': '<p>ders</p>', 'release-manifest.json': '{"note": "ölçüm olcum.ysfdurak.com"}'})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(os.path.join(h, 'release-manifest.json')))

    def test_dis_adres_listesi(self):
        r, h = paketle({'index.html': '<script src="https://cdn.jsdelivr.net/x.js"></script><a href="https://docs.scipy.org/">kaynak</a>',
                        'ders.js': '"https://cdn.example.com/a.js"'})
        d = open(os.path.join(h, 'DIS-BAGLANTILAR.md'), encoding='utf-8').read()
        self.assertIn('cdn.jsdelivr.net', d)
        self.assertNotIn('docs.scipy.org', d)  # gezinme bağlantısı yük değil
        self.assertNotIn('cdn.example.com', d)  # ders metnindeki örnek

    def test_iis_nginx_ve_haric(self):
        r, h = paketle({'index.html': 'x', '_headers': '/*\n  X-Frame-Options: DENY\n', 'wrangler.jsonc': '{}',
                        'tests/a.test.js': 'x', 'node_modules/p/i.js': 'x'})
        self.assertIn('X-Frame-Options', open(os.path.join(h, 'web.config'), encoding='utf-8').read())
        self.assertIn('add_header X-Frame-Options', open(os.path.join(h, 'nginx-ornek.conf'), encoding='utf-8').read())
        # types bloğu nginx'in kendi türlerini siler; include yoksa index.html indirilen dosyaya döner (22 Aralık 2026)
        self.assertIn('include /etc/nginx/mime.types;', open(os.path.join(h, 'nginx-ornek.conf'), encoding='utf-8').read())
        self.assertIn('add_header Cache-Control "no-cache" always;', open(os.path.join(h, 'nginx-ornek.conf'), encoding='utf-8').read())
        self.assertIn('<add name="Cache-Control" value="no-cache" />', open(os.path.join(h, 'web.config'), encoding='utf-8').read())
        self.assertIn('fileExtension=".whl"', open(os.path.join(h, 'web.config'), encoding='utf-8').read())
        for yok in ('wrangler.jsonc', 'tests', 'node_modules'):
            self.assertFalse(os.path.exists(os.path.join(h, yok)), yok)


    @unittest.skipUnless(shutil.which('nginx'), 'nginx kurulu değil')
    def test_nginx_ornegi_sayfayi_acar(self):
        """Örnek gerçek nginx ile çalışır; sayfa indirilen dosya değil, sayfa olarak gelir."""
        r, h = paketle({'index.html': '<h1>x</h1>', 'a.js': 'var a', 'b.css': 'a{}', 'c.webmanifest': '{}', '_headers': '/*\n  X-Frame-Options: DENY\n'})
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            port = s.getsockname()[1]
        os.chmod(os.path.dirname(h), 0o755)
        ornek = open(os.path.join(h, 'nginx-ornek.conf'), encoding='utf-8').read()
        ornek = ornek.replace('listen 443 ssl;', f'listen 127.0.0.1:{port};').replace('/var/www/uygulama', h)
        with tempfile.TemporaryDirectory() as g:
            ayar = os.path.join(g, 'n.conf')
            open(ayar, 'w', encoding='utf-8').write(f'daemon off; pid {g}/pid; error_log {g}/hata; events {{}} http {{ access_log off; '
                                                    f'client_body_temp_path {g}/1; proxy_temp_path {g}/2; fastcgi_temp_path {g}/3; '
                                                    f'uwsgi_temp_path {g}/4; scgi_temp_path {g}/5; default_type application/octet-stream; {ornek} }}')
            n = subprocess.Popen(['nginx', '-c', ayar], stderr=subprocess.DEVNULL)
            try:
                tur = {}
                for d in ('index.html', 'a.js', 'b.css', 'c.webmanifest'):
                    for _ in range(50):
                        try:
                            tur[d] = urllib.request.urlopen(f'http://127.0.0.1:{port}/{d}', timeout=2).headers.get_content_type()
                            break
                        except urllib.error.HTTPError as e:
                            tur[d] = f'HTTP {e.code}'
                            break
                        except OSError:
                            time.sleep(0.1)
                self.assertEqual(tur.get('index.html'), 'text/html')
                self.assertIn('javascript', tur.get('a.js', ''))
                self.assertEqual(tur.get('b.css'), 'text/css')
                self.assertEqual(tur.get('c.webmanifest'), 'application/manifest+json')
            finally:
                n.terminate()
                n.wait()


if __name__ == '__main__':
    unittest.main()


class CevrimdisiIddiasi(unittest.TestCase):
    """Kurulum belgesi pakette olmayan özelliği vaat etmez (26 Aralık 2026: dört projede belge PWA diyordu, uygulamada yoktu)."""
    BELGE = '# Kurulum\n\n**HTTPS gerekir:** uygulama telefona kurulabilir (PWA) ve çevrimdışı çalışır.\n'

    def kos(self, dosyalar, belge):
        k, h = tempfile.mkdtemp(), tempfile.mkdtemp()
        for yol, icerik in {**dosyalar, 'LICENSE.md': 'PolyForm Shield 1.0.0', 'KURULUM.md': belge}.items():
            os.makedirs(os.path.dirname(os.path.join(k, yol)) or k, exist_ok=True)
            open(os.path.join(k, yol), 'w', encoding='utf-8').write(icerik)
        return subprocess.run([sys.executable, BETIK, os.path.join(k, 'web'), os.path.join(h, 'paket'), '--ad', 'Deneme', '--surum', '1.0.0', '--kurulum', 'KURULUM.md'],
                              capture_output=True, text=True, cwd=k)

    def test_iddia_var_ozellik_yok_paket_durur(self):
        r = self.kos({'web/index.html': '<p>x</p>'}, self.BELGE)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn('KURULUM.md:3', r.stderr)
        self.assertIn('sw.js', r.stderr)
        self.assertIn('.webmanifest', r.stderr)

    def test_yalniz_biri_varsa_da_durur(self):
        r = self.kos({'web/index.html': '<p>x</p>', 'web/sw.js': '// x'}, self.BELGE)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertNotIn('sw.js (service worker)', r.stderr)
        self.assertIn('.webmanifest', r.stderr)

    def test_iddia_var_ozellik_var_paket_cikar(self):
        r = self.kos({'web/index.html': '<p>x</p>', 'web/sw.js': '// x', 'web/manifest.webmanifest': '{}'}, self.BELGE)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_iddia_yoksa_ozellik_aranmaz(self):
        r = self.kos({'web/index.html': '<p>x</p>'}, '# Kurulum\n\nBoş liste: uygulama internetsiz (yalnız kurum ağında) çalışır. Works fully offline on the intranet.\n')
        self.assertEqual(r.returncode, 0, r.stderr)


class KosulluIzleme(unittest.TestCase):
    def test_ayara_bagli_betik_paketi_durdurmaz(self):
        # Kesit SQL: sayaç betiği yalnız config.js'te kod varsa yüklenir; pakette ayar boş → koşullu not, hata değil
        r, h = paketle({'index.html': "<script>if(GC.code){sc.src='https://gc.zgo.at/count.js'}</script>",
                        'config.js': "goatcounter: '' // https://KOD.goatcounter.com"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('Koşullu', open(os.path.join(h, 'DIS-BAGLANTILAR.md'), encoding='utf-8').read())

    def test_dogrudan_etiket_durdurur_degil_cikarilir(self):
        r, h = paketle({'index.html': '<script async src="//gc.zgo.at/count.js"></script>'})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn('gc.zgo.at', open(os.path.join(h, 'index.html'), encoding='utf-8').read())
