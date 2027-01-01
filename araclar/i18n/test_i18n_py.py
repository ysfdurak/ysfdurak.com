"""Python sunucu çalışma zamanı (i18n.py): i18n.js ile aynı sonuç."""
import json
import os
import re
import sys
import tempfile
import threading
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
