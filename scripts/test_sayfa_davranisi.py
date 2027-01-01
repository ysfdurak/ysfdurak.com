"""Derlenmiş sitede (dist) gerçek tarayıcı denemesi: hesaplayıcılar, rehber formları, aramalar, telefon düzeni.

Çalıştırma: npm run build && python3 scripts/test_sayfa_davranisi.py   (Playwright Chromium ister)
Tarih sabitlenir (15 Aralık 2026 Salı); dış adreslere istek atılmaz.
"""
import functools, http.server, re, threading, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

DIST = Path(__file__).resolve().parent.parent / 'dist'


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Sayfa(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert (DIST / 'tr/index.html').exists(), 'önce npm run build'
        cls.srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=str(DIST)))
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.kok = f'http://127.0.0.1:{cls.srv.server_port}'
        cls.pw = sync_playwright().start(); cls.b = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls): cls.b.close(); cls.pw.stop(); cls.srv.shutdown(); cls.srv.server_close()

    def setUp(self):
        self.c = self.b.new_context(viewport={'width': 1280, 'height': 1000}, color_scheme='light', accept_downloads=True)
        self.c.route(lambda u: not u.startswith(self.kok) and u.startswith('http'), lambda r: r.abort())
        self.p = self.c.new_page(); self.p.clock.set_fixed_time('2026-12-15T09:00:00+03:00')
        self.onay, self.cevap = [], False
        self.p.on('dialog', lambda d: (self.onay.append(d.message), d.accept() if self.cevap else d.dismiss()))

    def tearDown(self): self.c.close()
    def git(self, yol): self.p.goto(self.kok + yol, wait_until='load'); return self.p
    def sonuc(self): return self.p.locator('.ka-sonuc').first.inner_text() + ' ' + self.p.locator('.ka-dokum').inner_text()
    def dugme(self, ad): self.p.get_by_role('button', name=ad, exact=True).first.click()

    def test_bozuk_adres_parcasi_sayfa_hatasi_vermez(self):
        # Tur 2 (19 Aralık): elle ya da bağlantıyla gelen bozuk #% parçası decodeURIComponent'i patlatıp süzgeç betiğini durduruyordu
        hatalar = []; self.p.on('pageerror', lambda e: hatalar.append(str(e)))
        for yol in ('/tr/projeler/#%E0%A4%A', '/en/projects/#%', '/tr/rota/#%', '/tr/rehber/#%ZZ'):
            self.git(yol); self.p.wait_for_timeout(200)
        self.assertEqual(hatalar, [])

    def test_binlik_ayirici(self):
        self.git('/tr/rehber/takt-zamani-nedir/'); self.p.fill('[name=talep]', '1.800'); s = self.sonuc()
        self.assertIn('14,0 sn', s); self.assertIn('1.800 = 1800', s)
        self.p.fill('[name=talep]', '1,8'); self.assertIn('tam sayı', self.sonuc())
        self.p.fill('[name=talep]', '1800'); self.p.fill('[name=is]', '42,3'); self.assertIn('3,02 → 4', self.sonuc())
        self.git('/tr/rehber/hat-dengeleme-yamazumi/'); self.p.fill('[name=yuk]', '1.200 1.350'); self.p.fill('[name=takt]', '1.400'); self.assertIn('1.350,0 sn', self.sonuc())
        self.git('/tr/rehber/zaman-etudu-nasil-yapilir/'); self.p.fill('[name=gozlem]', '1.250 1.300 1.275'); self.assertIn('1.275,00 sn', self.sonuc())
        self.p.fill('[name=gozlem]', '12,4,11,8,13,1'); self.assertIn('virgülle değil boşluk', self.sonuc())

    def test_ingilizce_ondalik_virgul(self):
        self.git('/en/guides/yamazumi-line-balancing/'); self.p.fill('[name=yuk]', '13,5 12,5 14 8')
        s = self.sonuc(); self.assertIn('use a dot for decimals', s); self.assertNotIn('%', s)
        self.p.fill('[name=yuk]', '13.5 12.5 14 8'); s = self.sonuc(); self.assertIn('86%', s); self.assertIn('Busiest station', s); self.assertNotIn('Bottleneck', s)
        self.git('/en/guides/niosh-lifting-equation/'); self.p.fill('[name=kg]', '1,5'); self.assertIn('use a dot for decimals (1.5)', self.sonuc())
        self.assertIn('recovery', self.p.locator('.ka').inner_text())

    def test_wbgt(self):
        for yol, hata in (('/en/guides/wbgt-heat-stress/', 'between'), ('/tr/rehber/isi-stresi-wbgt/', 'arasında')):
            self.git(yol); self.p.fill('[name=ta]', '') if self.p.locator('[name=ta]').is_enabled() else None
            self.assertTrue(self.p.locator('[name=ta]').is_disabled()); self.assertIn('WBGT = 26', self.sonuc())
            self.p.select_option('[name=gunes]', '1'); self.p.fill('[name=ta]', ''); self.assertIn(hata, self.sonuc())
            self.p.select_option('[name=gunes]', '0'); self.assertIn('WBGT = 26', self.sonuc())
        self.p.select_option('[name=M]', '415')
        for tg in ('30,7', '30,6'):
            self.p.fill('[name=tg]', tg); self.assertNotRegex(self.sonuc(), r'[+-]0,0 °C')
        self.p.fill('[name=tnw]', '40'); self.p.fill('[name=tg]', '20'); self.assertIn('ölçümü kontrol et', self.sonuc())

    def test_uzun_hatali_girdi_ekrani_tasirmaz(self):
        # Ön test 18 Aralık 2026 (hoyrat, tohum 20261218): hata rozeti kullanıcının yazdığını alıntılıyor, 600 harflik
        # boşluksuz girdi 360 px'te sayfayı 8.000 px yana taşırıyordu.
        self.p.set_viewport_size({'width': 360, 'height': 800})
        for yol, alan in (('/tr/rehber/zaman-etudu-nasil-yapilir/', 'gozlem'), ('/tr/rehber/hat-dengeleme-yamazumi/', 'yuk')):
            self.git(yol); self.p.fill(f'[name={alan}]', 'W' * 600); self.sonuc()
            self.assertLessEqual(self.p.evaluate('document.documentElement.scrollWidth'), 361, yol)

    def test_niosh_ve_fine_kinney_yuvarlama(self):
        self.git('/tr/rehber/niosh-kaldirma-denklemi/'); self.dugme('Rehberdeki örneği yükle')
        self.p.fill('[name=kg]', '6,54'); s = self.sonuc(); self.assertIn('Risk artmış', s); self.assertNotIn('LI = 1,00 ', s.replace('\n', ' ')); self.assertRegex(s, r'LI = 1,00\d')
        self.git('/tr/rehber/fine-kinney-risk-analizi/'); self.p.select_option('[name=O]', '0.5'); self.p.select_option('[name=F]', '0.5'); self.assertIn('= 0,25', self.sonuc())

    def test_ornek_sormadan_silmez(self):
        for yol, secici, dugme in (('/tr/rehber/8d-nedir/', '.ka input[type=text]', 'Örneği doldur'), ('/tr/rehber/5-neden-balik-kilcigi/', '.ka input[type=text]', 'Örneği yükle'), ('/tr/rehber/toplanti-tutanagi-nasil-yazilir/', '.ka input[type=text]', 'Örneği yükle')):
            self.git(yol); self.onay.clear(); self.cevap = False
            self.dugme(dugme); self.assertEqual(self.onay, [], 'boş formda sormaz'); self.git('/tr/rehber/')
            self.p.evaluate('localStorage.clear()'); self.git(yol); k = self.p.locator(secici).first; k.fill('Benim konum')
            self.dugme(dugme); self.assertEqual(len(self.onay), 1, yol); self.assertEqual(k.input_value(), 'Benim konum')
            self.cevap = True; self.dugme(dugme); self.assertNotEqual(k.input_value(), 'Benim konum')
        self.git('/tr/rehber/fmea-nedir/'); self.onay.clear(); self.cevap = False; self.p.fill('[name=hata]', 'Kendi satırım'); self.dugme('Satırı tabloya ekle'); self.dugme('Örneği yükle')
        self.assertEqual(len(self.onay), 1); self.assertIn('Kendi satırım', self.p.locator('.ka-tablo').inner_text())
        self.git('/tr/rehber/zaman-etudu-nasil-yapilir/'); self.onay.clear(); self.dugme('Rehberdeki örneği yükle'); self.assertEqual(self.onay, [])
        self.p.fill('[name=gozlem]', '9 9 9'); self.dugme('Rehberdeki örneği yükle'); self.assertEqual(len(self.onay), 1); self.assertEqual(self.p.input_value('[name=gozlem]'), '9 9 9')

    def test_ingilizce_8d_formu(self):
        # 8D formu İngilizce sayfada İngilizce çalışır: örnek, uyarılar ve sayaç; taslak Türkçe formla karışmaz.
        self.git('/tr/rehber/8d-nedir/'); self.p.locator('.ka input[type=text]').first.fill('Türkçe taslak')
        self.git('/en/guides/8d-problem-solving/'); ka = self.p.locator('.ka'); self.assertEqual(ka.locator('input[type=text]').first.input_value(), '')
        self.assertIn('0 / 9 steps filled in', ka.inner_text()); self.dugme('Fill in the example')
        m = ka.inner_text(); self.assertIn('9 / 9 steps filled in', m); self.assertIn('All steps are filled in.', m)
        self.assertNotRegex(m, '[ığşİĞŞçÇöÖüÜ]', 'İngilizce formda Türkçe metin')
        self.assertIn('drop test', ka.locator('textarea').nth(4).input_value())
        ka.locator('textarea').nth(4).fill('human error'); m = ka.inner_text(); self.assertIn('stops at "human error"', m); self.assertIn('why was it not detected', m)
        ka.locator('textarea').nth(3).fill(''); self.assertIn('D3 is empty', ka.inner_text())
        self.git('/tr/rehber/8d-nedir/'); self.assertEqual(self.p.locator('.ka input[type=text]').first.input_value(), 'Türkçe taslak')

    def test_ingilizce_5_neden_araci(self):
        """Araç İngilizce sayfada bütünüyle İngilizce: yazılar, örnek, uyarılar ve CSV; Türkçe sayfanın kaydına karışmaz."""
        self.git('/en/guides/fishbone-5-whys/'); self.dugme('Load the example'); ka = self.p.locator('.ka')
        for m in ('Why: The machine stopped?', 'Verified root cause', 'People'): self.assertIn(m, ka.inner_text())
        yazi = ka.inner_text() + ka.evaluate("k => [...k.querySelectorAll('input,textarea')].map(x => x.placeholder + x.value).join(' ')")
        self.assertEqual(re.findall(r'\w*[çğışöüÇĞİŞÖÜ]\w*', yazi), [])
        with self.p.expect_download() as i: self.dugme('Download for Excel (CSV)')
        csv = Path(i.value.path()).read_bytes().decode('utf-8-sig'); self.assertEqual(i.value.suggested_filename, 'root-cause.csv'); self.assertTrue(csv.startswith('Section,Item,Content')); self.assertNotRegex(csv, r'[çğışöüÇĞİŞÖÜ]')
        self.git('/tr/rehber/5-neden-balik-kilcigi/'); self.assertEqual(self.p.locator('.ka input[type=text]').first.input_value(), '')

    def test_fmea_onlem_alanlari(self):
        self.git('/tr/rehber/fmea-nedir/'); self.p.fill('[name=hata]', 'Yanlış ürün'); self.dugme('Satırı tabloya ekle')
        self.assertIn('200 ve üstü yüksek', self.p.locator('.ka').inner_text())
        self.p.locator('.ka-onlem summary').click(); self.p.fill('[name=onlem]', 'Barkod zorunlu'); self.p.fill('[name=sorumlu]', 'Can Öz'); self.p.fill('[name=termin]', '2026-12-22')
        for ad, v in (('ys', '7'), ('yo', '4'), ('yd', '1')): self.p.select_option(f'[name={ad}]', v)
        self.p.reload(); self.assertIn('Barkod zorunlu · Can Öz · 22.12.2026 · yeni RPN 28', self.p.locator('.ka-onlem summary').inner_text())
        with self.p.expect_download() as i: self.dugme("Excel'e indir (CSV)")
        csv = Path(i.value.path()).read_bytes().decode('utf-8-sig').split('\r\n')
        self.assertTrue(csv[0].endswith('Önlem;Sorumlu;Termin;Yeni Ş;Yeni O;Yeni S;Yeni RPN')); self.assertTrue(csv[1].endswith('Barkod zorunlu;Can Öz;22.12.2026;7;4;1;28'), csv[1])

    def test_tutanak_ornegi_ve_bos_sablon(self):
        self.git('/tr/rehber/toplanti-tutanagi-nasil-yazilir/'); self.p.evaluate('window.print = () => {}')
        for gun in range(14, 21):  # haftanın her günü: hafta sonu termin yok, sayım cuma
            self.cevap = True; self.p.clock.set_fixed_time(f'2026-12-{gun}T09:00:00+03:00'); self.dugme('Örneği yükle')
            t = re.findall(r'(\d\d)\.12\.2026', self.p.locator('.ka-tablo').inner_text()); self.assertEqual(len(t), 4)
            for x in t: self.assertNotIn(int(x) % 7, (5, 6), f'{gun} Aralık: {x} hafta sonu')  # 19=Cmt, 20=Paz
            self.assertEqual(int(t[2]) % 7, 4, 'cuma')
        self.dugme('Boş şablonu yazdır'); self.p.emulate_media(media='print')
        w = self.p.evaluate("[...document.querySelectorAll('#ka-baski table.ka-bilgi tr:nth-child(2) td')].map(x => x.getBoundingClientRect().width)")
        self.assertLess(w[0] / sum(w), 0.35, w)

    def test_aramalar_ve_dil_dugmesi(self):
        self.git('/tr/rehber/')
        for q in ('niosh', 'ishikawa', 'FINE', 'PIVOT', 'gurultu'): self.p.fill('.rehber-suz input', q); self.assertGreater(int(self.p.locator('.rehber-sonuc').inner_text().split()[0]), 0, q)
        self.git('/tr/rota/')
        for q in ('power bi', 'nabiz', 'sirdas', 'kiyas', 'VIDEO'): self.p.fill('.rota-suz input', q); self.assertGreater(int(self.p.locator('.rota-sonuc').inner_text().split()[0]), 0, q)
        self.p.fill('.rota-suz input', ''); n = 0
        for b in self.p.locator('[data-kume-sec]:not([data-kume-sec=""])').all(): b.click(); n += int(self.p.locator('.rota-sonuc').inner_text().split()[0])
        self.assertEqual(n, self.p.locator('.rota-kart').count(), 'küme düğmeleri bütün kayıtları kapsar')
        self.git('/tr/rehber/takt-zamani-nedir/'); self.p.locator('.site-header .lang').click(); self.p.wait_for_url('**/en/guides/#turkish-only'); self.assertTrue(self.p.locator('#turkish-only').is_visible())
        self.git('/en/guides/'); self.assertFalse(self.p.locator('#turkish-only').is_visible())

    def test_ana_sayfa_sayilari_ve_demo_dili(self):
        for yol in ('/tr/', '/en/'):
            self.git(yol); canli = int(self.p.locator('.hero-stats strong').first.inner_text())
            n = sum(int(x.split()[0]) for x in self.p.locator('.kume-kart .kume-alt').all_inner_texts()) + int(self.p.locator('.kume-yan a').inner_text().split()[0])
            self.assertEqual(n, canli, yol)
        for a in self.p.locator('.kanit-card .try').all(): self.assertIn('lang=en', a.get_attribute('href'))
        self.assertGreaterEqual(self.p.locator('main a[href^="/en/guides/"]').count(), 4); self.assertEqual(self.p.locator('footer a[href="/en/guides/"]').count(), 1)
        self.git('/tr/'); self.assertRegex(self.p.locator('#rehber-h + .alt').inner_text(), r'9 konu kümesinde')

    def test_bos_ileti_ve_bos_filtre(self):
        self.git('/en/contact/'); self.p.locator('[data-eposta-ac]').click(); self.assertIn('short message', self.p.locator('.kopyalandi').inner_text()); self.assertEqual(self.p.locator('[name=mesaj]').get_attribute('aria-invalid'), 'true')
        self.git('/tr/projeler/'); self.p.locator('[data-kat=yan]').click(); self.p.locator('[data-plat=sunucu]').click(); self.assertIn('uyan proje yok', self.p.locator('.filtre-sonuc').inner_text())
        self.p.locator('[data-filtre-temizle]').click(); self.assertTrue(self.p.locator('.project-card').first.is_visible()); self.assertFalse(self.p.locator('[data-filtre-temizle]').is_visible())

    def test_nasil_calisiyorum_listesi(self):
        for yol in ('/tr/nasil-calisiyorum/', '/en/how-i-work/'):
            self.git(yol); satir = self.p.locator('.nasil-proje'); toplam = satir.count(); self.assertGreaterEqual(toplam, 20)
            for alan in ('kume', 'yuk'):
                n = 0
                for b in self.p.locator(f'[data-alan={alan}]:not([data-deger=""])').all():
                    b.click(); g = self.p.locator('.nasil-proje:visible').count(); self.assertIn(f'({g})', b.inner_text()); n += g
                self.assertEqual(n, toplam, f'{yol} {alan}: düğmeler bütün projeleri kapsar'); self.p.locator(f'[data-alan={alan}][data-deger=""]').click()
            self.p.locator('[data-alan=kume][data-deger=yan]').click(); self.p.locator('[data-alan=yuk][data-deger=gecti]').click()
            self.assertEqual(self.p.locator('.nasil-proje:visible').count(), 0); self.p.locator('[data-nasil-temizle]').click(); self.assertEqual(self.p.locator('.nasil-proje:visible').count(), toplam)
        self.git('/tr/projeler/pusula/'); self.p.locator('.dogrulama summary').click(); self.p.locator('.dog-alt a[href*="nasil-calisiyorum"]').click()
        self.p.wait_for_url('**/nasil-calisiyorum/#pusula'); self.assertTrue(self.p.locator('#pusula .ic').is_visible())

    def test_kalite_araclari_kaydedilemeyince_soyler(self):
        """1 Ocak 2027: depo dolu ya da kapalıyken "yalnız bu tarayıcıda saklanır" yazıyordu; yenileyince satır gidiyordu."""
        dolu = "Storage.prototype.setItem = function () { if (window.__dolu !== false) throw new DOMException('dolu', 'QuotaExceededError'); }"
        kapali = "Object.defineProperty(window, 'localStorage', { configurable: true, get() { throw new DOMException('kapalı', 'SecurityError'); } })"
        for betik in (dolu, kapali):
            for yol, once, sonra in (('/tr/rehber/fmea-nedir/', 'saklanır', 'Kaydedilemedi'), ('/en/guides/8d-problem-solving/', 'stays in this browser', 'Not saved')):
                q = self.c.new_page(); hatalar = []; q.on('pageerror', lambda e: hatalar.append(str(e))); q.add_init_script(betik); q.goto(self.kok + yol, wait_until='load')
                self.assertIn(once, q.locator('.ka-not').inner_text())   # daha yazılan bir şey yok
                if '/en/' in yol: q.locator('.ka textarea').first.fill('x')
                else: q.fill('.ka [name=hata]', 'Yanlış ürün'); q.locator('.ka').get_by_role('button', name='Satırı tabloya ekle').click(); self.assertIn('Yanlış ürün', q.locator('.ka-tablo').inner_text())
                self.assertIn(sonra, q.locator('.ka-not').inner_text()); self.assertEqual(hatalar, [])
                if betik is dolu:   # yer açılınca uyarı kalkar
                    q.evaluate('window.__dolu = false')
                    if '/en/' in yol: q.locator('.ka textarea').last.fill('y')
                    else: q.fill('.ka [name=hata]', 'İkinci'); q.locator('.ka').get_by_role('button', name='Satırı tabloya ekle').click()
                    self.assertIn(once, q.locator('.ka-not').inner_text())
                q.close()

    def test_kalite_araclari_ayni_anda_yazinca_harf_dusmez(self):
        """1 Ocak 2027: öteki sekme son harfi daha görmeden yazarsa depodaki eski metin geri geliyordu. Gecikmiş kayıt elle yazılır."""
        yol, A = '/tr/rehber/8d-nedir/', 'ka-8d-v1'; hatalar = []; self.git(yol); gecikmis = lambda v: self.p.evaluate("([a, v]) => { const o = JSON.parse(localStorage.getItem(a) || '{}'); localStorage.setItem(a, JSON.stringify(Object.assign(o, v))); }", [A, v])
        kayit = lambda: self.p.evaluate("a => JSON.parse(localStorage.getItem(a))", A)
        q = self.c.new_page(); q.on('pageerror', lambda e: hatalar.append(str(e))); q.goto(self.kok + yol, wait_until='load'); d0, d1, d8 = (q.locator('.ka textarea').nth(i) for i in (0, 1, 8))
        # self.p aynı sayfayı açık tutar ve kendi formu boştur; gecikmiş kaydı o bağlamdan yazmak öteki sekmenin yazmasıdır
        d0.press_sequentially('abc'); d1.press_sequentially('xy'); gecikmis({'D0': 'ab', 'D1': '', 'D8': 'öte'}); q.wait_for_timeout(100)
        self.assertEqual([d0.input_value(), d1.input_value(), d8.input_value()], ['abc', 'xy', 'öte'])
        gecikmis({'D8': 'öteki'}); q.wait_for_timeout(100); self.assertEqual(d8.input_value(), 'öteki')   # ötekinin yazmayı sürdürdüğü alan da gelir
        q.wait_for_timeout(1700); self.assertEqual([kayit()[k] for k in ('D0', 'D1', 'D8')], ['abc', 'xy', 'öteki'])
        gecikmis({'D0': 'ab'}); q.wait_for_timeout(100); self.assertEqual(d0.input_value(), 'ab')   # sonradan bilerek değiştirilen alan alınır
        d0.fill('son'); gecikmis({'D0': 'ab'}); q.wait_for_timeout(100); q.goto('about:blank'); self.assertEqual(kayit()['D0'], 'son')   # sekme kapanırken de kaybolmaz
        # FMEA satırı: önlem yazılırken gelen gecikmiş kayıt yazıyı geri almaz, satır sayısı değişmez
        q.goto(self.kok + '/tr/rehber/fmea-nedir/', wait_until='load'); q.fill('.ka [name=hata]', 'A'); q.locator('.ka').get_by_role('button', name='Satırı tabloya ekle', exact=True).click(); q.wait_for_timeout(1700)
        q.locator('.ka-onlem summary').click(); o = q.locator('[name=onlem]').first; o.press_sequentially('barko'); eski = self.p.evaluate("localStorage.getItem('ka-rpn-v1')"); o.press_sequentially('d')
        self.p.evaluate("v => localStorage.setItem('ka-rpn-v1', v)", eski); q.wait_for_timeout(1900); self.assertEqual(q.locator('[name=onlem]').first.input_value(), 'barkod')
        self.assertEqual(self.p.evaluate("JSON.parse(localStorage.getItem('ka-rpn-v1')).map(r => [r.hata, r.onlem])"), [['A', 'barkod']]); self.assertEqual(hatalar, [])

    def test_aydinlatma_sinirin_altini_gosterir(self):
        self.git('/tr/rehber/aydinlatma-olcumu-nasil-yapilir/'); k = lambda d: self.p.locator(f'[data-hesap=isik] {d}').inner_text()
        for ort, enaz, ana, oran in (('749,99', '0', '749,99 lx', '%99,999'), ('750', '525', '750 lx', '%100'), ('599,9', '0', '599,9 lx', '%79,99'), ('660', '480', '660 lx', '%88')):
            self.p.select_option('[data-hesap=isik] [name=alan]', '9'); self.p.fill('[data-hesap=isik] [name=ort]', ort); self.p.fill('[data-hesap=isik] [name=enaz]', enaz)
            self.assertIn('Ortalama = ' + ana, k('.ka-sonuc')); self.assertIn(oran, k('.ka-dokum'))

    def test_kalite_araclari_iki_sekme(self):
        """31 Aralık 2026: ikinci sekmede eklenen tek satır, birincinin bütün FMEA tablosunu siliyordu. storage olayı gelmeyen (dondurulmuş) sekme de denenir."""
        hatalar = []; self.cevap = True
        kayit = lambda a: self.p.evaluate("a => JSON.parse(localStorage.getItem(a) || 'null')", a)
        def ac(yol, sagir=False):
            q = self.c.new_page(); q.on('pageerror', lambda e: hatalar.append(str(e))); q.on('dialog', lambda d: d.accept())
            if sagir: q.add_init_script("addEventListener('storage', e => e.stopImmediatePropagation(), true)")
            q.goto(self.kok + yol, wait_until='load'); return q
        def bas(q, ad): q.locator('.ka').get_by_role('button', name=ad, exact=True).first.click()
        def sat(q, m): q.fill('.ka [name=hata]', m); bas(q, 'Satırı tabloya ekle')
        adlar = lambda: sorted(r['hata'] for r in kayit('ka-rpn-v1'))
        self.git('/tr/rehber/fmea-nedir/')
        for sagir in (False, True):
            self.p.evaluate("localStorage.setItem('ka-rpn-v1', JSON.stringify([{hata: 'Eski', s: 5, o: 5, d: 5}, {hata: 'Eski', s: 5, o: 5, d: 5}]))")   # kimliksiz eski kayıt, iki aynı satır
            a, b = ac('/tr/rehber/fmea-nedir/', sagir), ac('/tr/rehber/fmea-nedir/', sagir)
            for i in range(3): sat(a, f'A{i}')
            sat(b, 'B0'); self.assertEqual(adlar(), ['A0', 'A1', 'A2', 'B0', 'Eski', 'Eski'], f'sağır={sagir}')
            # aynı satırın ayrı alanları iki sekmede
            for q, alan, m in ((a, 'onlem', 'barkod'), (b, 'sorumlu', 'Ece')):
                q.evaluate("() => document.querySelectorAll('.ka-onlem details').forEach(d => { d.open = true; })"); q.locator('tr:has([aria-label="A2 satırını sil"]) + tr').locator(f'[name={alan}]').fill(m)
            r = [x for x in kayit('ka-rpn-v1') if x.get('onlem') or x.get('sorumlu')]; self.assertEqual([(x['onlem'], x['sorumlu']) for x in r], [('barkod', 'Ece')], f'sağır={sagir}')
            # silinen satır öteki sekmenin kaydıyla geri gelmez
            a.locator('[aria-label="A1 satırını sil"]').click(); sat(b, 'B1'); self.assertEqual(adlar(), ['A0', 'A2', 'B0', 'B1', 'Eski', 'Eski'], f'sağır={sagir}')
            bas(a, 'Tabloyu temizle'); sat(b, 'B2'); self.assertEqual(adlar(), ['B1', 'B2'] if sagir else ['B2'], f'sağır={sagir}')   # a'nın hiç görmediği B1 temizlenmiş sayılmaz
            a.reload(wait_until='load'); self.assertEqual(a.locator('.ka-onlem').count(), len(adlar())); a.close(); b.close()
        # açık önlem satırı ve yazılan alan, öteki sekme kaydedince kapanmaz
        a, b = ac('/tr/rehber/fmea-nedir/'), ac('/tr/rehber/fmea-nedir/'); a.locator('.ka-onlem summary').first.click(); a.locator('[name=onlem]').first.fill('yarım'); sat(b, 'B3'); a.wait_for_timeout(100)
        self.assertEqual(a.evaluate("[document.activeElement.name, document.activeElement.value, document.querySelectorAll('.ka-onlem').length]"), ['onlem', 'yarım', 3])
        # tarayıcı verisi silinince öteki sekme eskileri geri yazmaz; örnek yükleme ve temizleme çalışır
        a.evaluate('localStorage.clear()'); b.wait_for_timeout(100); sat(b, 'tek'); self.assertEqual(adlar(), ['tek'])
        bas(b, 'Örneği yükle'); self.assertEqual(len(kayit('ka-rpn-v1')), 4); a.close(); b.close()
        # formlar: ayrı alanlar birlikte kalır, temizlenen form geri gelmez, sayfa yenilenince durur
        kutu = lambda q, i: q.locator('.ka-govde :is(input[type=text], textarea)').nth(i)
        for yol, anahtar, (i, ka), (j, kb), temizle in (('/tr/rehber/8d-nedir/', 'ka-8d-v1', (1, 'D0'), (9, 'D8'), 'Formu temizle'), ('/en/guides/8d-problem-solving/', 'ka-8d-en-v1', (1, 'D0'), (9, 'D8'), 'Clear the worksheet'),
                ('/tr/rehber/5-neden-balik-kilcigi/', 'ka-5neden-v1', (0, 'problem'), (6, 'cevre'), 'Temizle'), ('/en/guides/fishbone-5-whys/', 'ka-5neden-v1-en', (0, 'problem'), (6, 'cevre'), 'Clear'),
                ('/tr/rehber/toplanti-tutanagi-nasil-yazilir/', 'ka-tutanak-v1', (0, 'ad'), (7, 'gundem'), 'Temizle')):
            for sagir in (False, True):
                a, b = ac(yol, sagir), ac(yol, sagir); kutu(a, i).fill('A yazdı'); kutu(b, j).fill('B yazdı'); v = kayit(anahtar)
                self.assertEqual((v[ka], v[kb]), ('A yazdı', 'B yazdı'), f'{yol} sağır={sagir}'); b.wait_for_timeout(100); self.assertEqual(kutu(b, i).input_value(), 'A yazdı', yol)
                a.reload(wait_until='load'); self.assertEqual(kutu(a, j).input_value(), 'B yazdı')
                bas(a, temizle); kutu(b, j).fill('yeni'); v = kayit(anahtar); self.assertEqual((v[ka], v[kb]), ('', 'yeni'), f'{yol} sağır={sagir}: temizlenen geri geldi'); bas(b, temizle); a.close(); b.close()
        # 5 Neden zinciri: ayrı basamaklar; tutanak aksiyonu: biri bitti der, öteki siler ve ekler
        a, b = ac('/tr/rehber/5-neden-balik-kilcigi/'), ac('/tr/rehber/5-neden-balik-kilcigi/', True); a.locator('.ka-zincir input').nth(0).fill('sigorta'); b.locator('.ka-zincir input').nth(1).fill('yatak'); self.assertEqual(kayit('ka-5neden-v1')['zincir'], ['sigorta', 'yatak'])
        a.close(); b.close(); a, b = ac('/tr/rehber/toplanti-tutanagi-nasil-yazilir/'), ac('/tr/rehber/toplanti-tutanagi-nasil-yazilir/')
        bas(a, 'Örneği yükle'); b.wait_for_timeout(100); self.assertEqual(b.locator('.ka-sil').count(), 4); a.locator('.ka-tablo input[type=checkbox]').first.check(); b.wait_for_timeout(100); b.locator('.ka-sil').nth(1).click()
        b.locator('.ka-aksiyon-gir input').first.fill('Yeni rampayı haftaya dene'); bas(b, 'Aksiyonu ekle'); L = kayit('ka-tutanak-v1')['aksiyonlar']; self.assertEqual([x['durum'] for x in L], ['Tamam', 'Açık', 'Açık', 'Açık']); self.assertEqual(L[-1]['is'], 'Yeni rampayı haftaya dene')
        import base64, json; h = b.locator('a.ka-baglanti').get_attribute('href').split('#tutanak=')[1]; y = json.loads(base64.urlsafe_b64decode(h + '=' * (-len(h) % 4))); self.assertEqual(set(y['aksiyonlar'][0]), {'is', 'sorumlu', 'termin', 'durum'})   # iç kimlik Pusula'ya gitmez
        self.assertEqual(hatalar, [])

    def test_telefon_duzeni(self):
        for w in (390, 360, 320):
            self.p.set_viewport_size({'width': w, 'height': 800})
            for yol in ('/tr/', '/en/', '/en/contact/', '/tr/iletisim/', '/tr/rota/', '/tr/projeler/', '/tr/nasil-calisiyorum/', '/en/how-i-work/', '/en/guides/niosh-lifting-equation/', '/tr/rehber/fmea-nedir/', '/en/privacy/'):
                self.git(yol); g = self.p.evaluate("document.documentElement.scrollWidth"); self.assertLessEqual(g, w, f'{yol} {w} px yana kayıyor')
                son = self.p.evaluate("[...document.querySelectorAll('.site-header nav a')].pop().getBoundingClientRect().right"); self.assertLessEqual(son, w, f'{yol} {w}: son menü öğesi görünmüyor')
        self.git('/en/'); self.assertGreaterEqual(self.p.evaluate("document.querySelector('.bolum h2').getBoundingClientRect().left"), 16)

    def test_rehber_tablosunda_kelime_bolunmez(self):
        """Telefonda harflerden oluşan kelime satır ortasında kesilmez ("Yerleştir-me"); tire ve aralıktan geçmek serbest."""
        bolunen = r"""() => { const o = []; for (const t of document.querySelectorAll('.guide table')) { const g = document.createTreeWalker(t, NodeFilter.SHOW_TEXT);
          while (g.nextNode()) for (const m of g.currentNode.data.matchAll(/[\p{L}\d%.,]+/gu)) { const r = document.createRange(); r.setStart(g.currentNode, m.index); r.setEnd(g.currentNode, m.index + m[0].length);
            if (new Set([...r.getClientRects()].map((x) => Math.round(x.top))).size > 1) o.push(m[0]); } } return o; }"""
        yollar = sorted('/' + str(f.parent.relative_to(DIST)) + '/' for d in ('tr/rehber', 'en/guides') for f in (DIST / d).glob('*/index.html'))
        self.assertGreater(len(yollar), 30)
        for w in (390, 360):
            self.p.set_viewport_size({'width': w, 'height': 800})
            for yol in yollar:
                self.git(yol); self.assertEqual(self.p.evaluate(bolunen), [], f'{yol} {w} px')
                self.assertLessEqual(self.p.evaluate('document.documentElement.scrollWidth'), w, f'{yol} {w} px yana kayıyor')


if __name__ == '__main__':
    unittest.main()
