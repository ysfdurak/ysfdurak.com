"""scripts/olcum_saglik.py uçtan uca: yerel ölçüm sunucusu (PGlite) + gerçek Chromium + sahte proje sayfaları.
Sağlam proje 🟢, olcum.js'i olmayan sayfa ve yanlış proje adı 🔴 ve doğru nedenle. Playwright Chromium ve Node ister.
Çalıştırma: python3 scripts/test_olcum_saglik.py
"""
import importlib.util
import os
import pathlib
import subprocess
import sys
import time
import unittest

KOK = pathlib.Path(__file__).resolve().parent.parent
ANAHTAR = 'c' * 64
SUNUCU = r"""
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';
import { PGlite } from '@electric-sql/pglite';
import { kur } from './src/depo.js';
import { uygulamaOlustur } from './src/uygulama.js';
const db = new PGlite(); const tuz = await kur(db);
const projeler = JSON.parse(readFileSync('./projeler.json', 'utf8'));
const s = createServer(uygulamaOlustur({ db, tuz, projeler, kokenler: ['https://ysfdurak.com', 'https://*.ysfdurak.com'],
  yonetim: { kullanici: 'y', sifre: 'x'.repeat(12) }, sentetikAnahtar: process.env.A }));
s.listen(0, () => console.log(s.address().port));
"""
BETIK = (KOK / 'sunucu/olcum/public/olcum.js').read_text(encoding='utf-8')


def sayfa(proje, olcumlu=True):
    etiket = f'<script src="https://olcum.ysfdurak.com/olcum.js" data-proje="{proje}" data-dugme="yok" data-ekran="otomatik"></script>' if olcumlu else ''
    return f'<!doctype html><body style="height:2000px">deneme{etiket}</body>'


class UctanUca(unittest.TestCase):
    def test_saglam_ve_kopuk_projeler(self):
        node = subprocess.Popen(['node', '--input-type=module', '-e', SUNUCU], cwd=KOK / 'sunucu/olcum',
                                env={**os.environ, 'A': ANAHTAR}, stdout=subprocess.PIPE, text=True)
        try:
            port = int(node.stdout.readline())
            os.environ.update(OLCUM_SENTETIK_ANAHTARI=ANAHTAR, OLCUM_ADRES=f'http://127.0.0.1:{port}', SADECE='ivme,kalkan,zimmet')
            os.environ.pop('GITHUB_TOKEN', None)
            spec = importlib.util.spec_from_file_location('olcum_saglik', KOK / 'scripts/olcum_saglik.py')
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            sonuc = {}
            m.raporla = lambda s: sonuc.update({x['proje']: x for x in s}) or 0

            def kur(c):
                def yol(r):
                    u = r.request.url
                    if u.endswith('/olcum.js'):
                        return r.fulfill(body=BETIK, content_type='application/javascript')
                    if u.startswith('https://olcum.ysfdurak.com/v1/'):
                        return r.fulfill(response=r.fetch(url=u.replace('https://olcum.ysfdurak.com', f'http://127.0.0.1:{port}')))
                    if 'ivme.' in u:
                        return r.fulfill(body=sayfa('ivme'), content_type='text/html')
                    if 'kalkan.' in u:
                        return r.fulfill(body=sayfa('kalkan', olcumlu=False), content_type='text/html')
                    if 'zimmet.' in u:
                        return r.fulfill(body=sayfa('yanlis-ad'), content_type='text/html')
                    return r.abort()
                c.route('**/*', yol)
            m.main(kur)
            self.assertTrue(sonuc['ivme']['ok'], sonuc['ivme'])
            self.assertFalse(sonuc['kalkan']['ok'])
            self.assertIn('olcum.js sayfada çalışmıyor', sonuc['kalkan']['neden'])
            self.assertFalse(sonuc['zimmet']['ok'])
            self.assertIn('sunucu reddetti: HTTP 400', sonuc['zimmet']['neden'])
        finally:
            node.kill()
            node.wait()
            node.stdout.close()

    def test_hedefler(self):
        spec = importlib.util.spec_from_file_location('olcum_saglik', KOK / 'scripts/olcum_saglik.py')
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        os.environ.pop('SADECE', None)
        h = {x['proje']: x for x in m.hedefler()}
        self.assertEqual(h['pusula']['url'], 'https://pusula.ysfdurak.com/')  # 31 Aralık 2026'dan beri ortak ölçümde
        self.assertEqual(h['site']['url'], 'https://ysfdurak.com/tr/')
        # Aynı alan adındaki uygulamalar kendi sayfasını açar (21 Aralık 2026: beş Kesit uygulaması ana sayfayı açıp yanlış alarm verdi)
        self.assertEqual(h['kesit-sql']['url'], 'https://kesit.ysfdurak.com/sql/')
        self.assertEqual(len({x['url'] for x in h.values()}), len(h))
        self.assertIn('başka proje adına gönderdi: kesit', m.neden(h['kesit-sql'], {'olcumYuklu': True, 'yanit': 200, 'gonderen': 'kesit'}, None))
        m.YOL = {}
        with self.assertRaises(SystemExit):
            m.hedefler()
        self.assertEqual(h['ivme-en']['url'], 'https://ivme-en.ysfdurak.com/')


if __name__ == '__main__':
    unittest.main()
