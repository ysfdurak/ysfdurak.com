"""Python sunucu çalışma zamanı (i18n.py): i18n.js ile aynı sonuç."""
import json
import os
import re
import sys
import tempfile
import threading
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n  # noqa: E402

KAT = {'Kayıt bulunamadı.': 'Record not found.', '{0} kayıt': '{0, plural, one {# record} other {# records}}',
       'Forklift arızası': 'Forklift failure', '{0} ile {1}': '{1} with {0}',
       'durum {0}': '{0, select, acik {open} other {closed}}', 'Roller atandı: {0}': 'Roles assigned: {0}',
       'Çağrıların {0} {1} çözüyor': '{1} resolves {0} of calls', '{0} çözüm{1}': '{0} resolutions{1}',
       'En benzer {0} geçmiş çağrının {1} tanesini o çözmüş.': '{1} of the {0} most similar past calls were resolved by them.'}


class Calisma(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
            f.write('window.I18N_EN = ' + json.dumps(KAT, ensure_ascii=False) + ';\n')
        i18n.katalog_yukle(f.name)
        os.unlink(f.name)

    def test_turkce_yalniz_bicimler(self):
        j = i18n.dil_ayarla('tr')
        self.assertEqual(i18n.__('{0} kayıt', [3]), '3 kayıt')
        i18n.dil_geri_al(j)

    def test_ingilizce_cogul_secim_sira(self):
        j = i18n.dil_ayarla('en')
        self.assertEqual(i18n.__('Kayıt bulunamadı.'), 'Record not found.')
        self.assertEqual(i18n.__('{0} kayıt', [1]), '1 record')
        self.assertEqual(i18n.__('{0} kayıt', [2]), '2 records')
        self.assertEqual(i18n.__('{0} kayıt', ['6,5']), '6.5 records')
        self.assertEqual(i18n.__('{0} ile {1}', ['A', 'B']), 'B with A')
        self.assertEqual(i18n.__('durum {0}', ['acik']), 'open')
        self.assertEqual(i18n.veri('Forklift arızası'), 'Forklift failure')
        self.assertEqual(i18n.veri('Kendi verim'), 'Kendi verim')
        i18n.dil_geri_al(j)

    def test_sakli_metin_desenle_ve_arguman(self):
        j = i18n.dil_ayarla('en')
        self.assertEqual(i18n.desen_cevir('Roller atandı: Ali'), 'Roles assigned: Ali')
        self.assertEqual(i18n.desen_cevir("Çağrıların %67'sini Deniz Aksoy çözüyor"), 'Deniz Aksoy resolves 67% of calls')
        self.assertEqual(i18n.desen_cevir('Konuyu bilen çözümü yazar'), 'Konuyu bilen çözümü yazar')
        self.assertEqual(i18n.__('{0} ile {1}', ['Forklift arızası', 'Roller atandı: Ali']), 'Roles assigned: Ali with Forklift failure')
        # art arda eklenmiş cümleler (Emanet atama nedeni): her cümle ayrı; katalogda olmayan cümle Türkçe kalır
        self.assertEqual(i18n.desen_cevir('Roller atandı: Ali. En benzer 15 geçmiş çağrının 3 tanesini o çözmüş.'),
                         'Roles assigned: Ali. 3 of the 15 most similar past calls were resolved by them.')
        self.assertEqual(i18n.desen_cevir('Serbest not. İkinci cümle.'), 'Serbest not. İkinci cümle.')
        i18n.dil_geri_al(j)

    def test_sure_is_siniri_ve_cok_satir(self):
        """i18n.test.mjs'teki süre, iş sınırı ve çok satır denemelerinin aynısı; metinler katalogdan üretilir."""
        kat = {'{0}: {1} ara {2} bul {3} cam {4} dur {5} ek.': '{5}: {4} ara {3} bul {2} cam {1} dur {0} ek.', '{0}. satır: {1}': 'Row {0}: {1}',
               '{0} saat': '{0} hours', 'Devir: {0}': 'Handover: {0}', '{0} ile {1} arasında olmalı.': '{0} must be between {1}.',
               '{0} · {1} için {2} gün': '{2} days for {0} · {1}', 'Dosya okunamadı.': 'Could not read the file.',
               'Hesap açıldı\nŞifre gönderildi': 'Account unlocked\nPassword sent', 'Kişi bekledi.\n    {0}': 'The person waited.\n    {0}', 'Şifre gönderildi': 'WRONG'}
        onceki, cevir = dict(i18n._KATALOG), i18n.desen_cevir
        j = i18n.dil_ayarla('en')

        def katalog(k):
            i18n._KATALOG.clear(), i18n._KATALOG.update(k), i18n._DESENLER.clear(), i18n._ONBELLEK.clear()

        def uzun_metinler(n):
            for k in kat:
                p = re.split(r'\{\d+\}', k)
                for u in {x for x in p if x.strip()} | {'5'.join(p)}:
                    r = (u * (n // len(u) + 1))[:n]
                    yield from (r, '5' + r, r + '5', p[0] + '5' + r + p[-1])

        def ic(n):
            return '7' + ''.join(' saat' for _ in range(n))

        def satir(n, f):
            return '\n'.join(f(i) for i in range(1, n + 1))
        try:
            katalog(kat)
            self.assertEqual(cevir('bir: 2 ara 3 bul 4 cam 5 dur 6 ek.'), '6: 5 ara 4 bul 3 cam 2 dur bir ek.')
            for n in (400, 1900, 100_000):
                for m in uzun_metinler(n):
                    for metin in (m, re.sub('(.{60})', r'\1\n', m)):
                        t = time.monotonic()
                        cevir(metin)
                        self.assertLess(time.monotonic() - t, 0.25, f'{n} harf')
            self.assertEqual(cevir(ic(2)), '7 hours hours')
            self.assertEqual(cevir(ic(300)), ic(300))
            cevir(ic(20))
            self.assertEqual(cevir(ic(300)), ic(300))
            self.assertEqual(i18n.__('{0}. satır: {1}', [3, ic(300)]), 'Row 3: ' + ic(300))
            self.assertEqual(cevir(f'Dosya okunamadı.\n1. satır: {ic(300)}\n2. satır: {ic(1)}'), f'Could not read the file.\n1. satır: {ic(300)}\nRow 2: 7 hours')
            for n in (1, 20, 50, 150):
                self.assertEqual(cevir('Dosya okunamadı.\n' + satir(n, lambda i: f'{i}. satır: Ali ile {i} saat arasında olmalı.')),
                                 'Could not read the file.\n' + satir(n, lambda i: f'Row {i}: Ali must be between {i} hours.'))
            self.assertEqual(cevir('  Dosya okunamadı.\r\n\n\t5 saat\nserbest not'), '  Could not read the file.\r\n\n\t5 hours\nserbest not')
            l = cevir(satir(260, lambda i: f'{i} saat')).split('\n')
            self.assertEqual([len(l), l[0], l[199], l[200], l[259]], [260, '1 hours', '200 hours', '201 saat', '260 saat'])
            agir = satir(150, lambda i: f'{i}. satır: {i}' + ' saat' * 10)
            c = cevir(agir).split('\n')
            self.assertTrue(c[0].startswith('Row 1: 1 hours'))
            self.assertEqual([c[149], len(c)], [agir.split('\n')[149], 150])
            self.assertEqual(cevir('Kişi bekledi.\n    5 saat'), 'The person waited.\n    5 hours')
            self.assertEqual(cevir('Devir: Hesap açıldı\nŞifre gönderildi\n3. satır: 5 saat'), 'Handover: Account unlocked\nPassword sent\nRow 3: 5 hours')
            for i in range(400):   # 400 × 1.900 harf: önbellek harf sınırında boşalır
                cevir(f'not {i} ' + 'ş' * 1900)
            self.assertLessEqual(sum(len(k) for k in i18n._ONBELLEK), 500_000)
        finally:
            katalog(onceki)
            i18n.dil_geri_al(j)

    def test_satir_oneki_ad_sanilmaz(self):
        """i18n.test.mjs'teki ONEK denemeleri: iki çalışma zamanı aynı sonucu verir."""
        js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n.test.mjs'), encoding='utf-8').read()
        govde = js[js.index('const ONEK = {') + 13:]
        kat = dict(re.findall(r"'([^']+)': '([^']*)'", govde[:govde.index('};')]))
        ornek = [(a, b) for a, b in re.findall(r"assert\.equal\(g\.__d\('([^']+)'\), '([^']+)'\)", govde)]
        self.assertEqual((len(kat), len(ornek)), (9, 5))
        onceki = dict(i18n._KATALOG)
        j = i18n.dil_ayarla('en')
        try:
            for k in (kat, onceki):
                i18n._KATALOG.clear(), i18n._KATALOG.update(k), i18n._DESENLER.clear(), i18n._ONBELLEK.clear()
                for a, b in ornek if k is kat else ():
                    self.assertEqual(i18n.desen_cevir(a), b)
        finally:
            i18n.dil_geri_al(j)

    def test_eksik_listelenir(self):
        j = i18n.dil_ayarla('en')
        self.assertEqual(i18n.__('Katalogda olmayan ileti'), 'Katalogda olmayan ileti')
        self.assertIn('Katalogda olmayan ileti', i18n.i18n_eksik())
        i18n.dil_geri_al(j)

    def test_dil_istek_basina(self):
        sonuc = {}

        def is_(d):
            i18n.dil_ayarla(d)
            sonuc[d] = i18n.__('Kayıt bulunamadı.')
        t = [threading.Thread(target=is_, args=(d,)) for d in ('en', 'tr')]
        [x.start() for x in t]
        [x.join() for x in t]
        self.assertEqual(sonuc, {'en': 'Record not found.', 'tr': 'Kayıt bulunamadı.'})


if __name__ == '__main__':
    unittest.main()
