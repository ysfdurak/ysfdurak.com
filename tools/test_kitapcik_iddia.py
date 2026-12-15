"""kitapcik-iddia-kontrol.py testi. Çalıştırma: python3 -m unittest tools/test_kitapcik_iddia.py"""
import importlib.util
import os
import unittest

_s = importlib.util.spec_from_file_location('kik', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kitapcik-iddia-kontrol.py'))
K = importlib.util.module_from_spec(_s)
_s.loader.exec_module(K)


def kurallar(ad, satir):
    return [k for k, *_ in K.aykirilar({ad: satir + '\n'})]


class Test(unittest.TestCase):
    def test_kaynaksiz_iddia_yakalanir(self):
        self.assertEqual(kurallar('api-http.md', "**Senin projelerinde:** İvme çakışmada \"kayıt değişti\" mesajı verir."), ['kaynak'])

    def test_kaynak_gosteren_iddia_temiz(self):
        for s in ("**Senin projelerinde:** İvme'de `lib/store.ts` çakışmada 409 döndürür.",
                  '**Senin projelerinde:** Yük testinde darboğaz veritabanıydı (ivme #57).',
                  "**Senin projelerinde:** 7 Aralık 2026'da ölçüldü.",
                  '**Senin projelerinde:** Darboğaz işlemci olabilir [doğrulanacak].'):
            self.assertEqual(kurallar('api-http.md', s), [], s)

    def test_panelde_gozlemsiz_bos_iddiasi_yakalanir(self):
        self.assertEqual(kurallar('cloudflare.md', '**Senin projelerinde:** Rules sayfasında bütün kural türleri boş (`Rules`).'), ['bos'])

    def test_gozlem_tarihli_bos_iddiasi_temiz(self):
        self.assertEqual(kurallar('cloudflare.md', "**Senin projelerinde:** `Rules → Overview` boş (6 Aralık 2026, \"No rules\" metni görüldü)."), [])

    def test_panel_disi_kitapcikta_bos_kelimesi_serbest(self):
        self.assertEqual(kurallar('veritabani.md', "**Senin projelerinde:** İvme'de `drizzle/0000` göçü boş D1'de tabloları kurar."), [])

    def test_tabandaki_satir_bulgu_degil_degisen_satir_bulgu(self):
        eski = '**Senin projelerinde:** İkisi de kullanılmıyor.'
        taban = {f'{k}:{o}' for k, _, _, o, _ in K.aykirilar({'github.md': eski})}
        yeni = [b for b in K.aykirilar({'github.md': eski + ' Rota sayfası kullanılıyor.'}) if f'{b[0]}:{b[3]}' not in taban]
        self.assertTrue(taban and yeni)


if __name__ == '__main__':
    unittest.main()
