"""İndirilen formlar (public/dosya): formül sonuçları dosyada kayıtlı mı, örnekler rehberle aynı mı, yarım form sessiz mi?

Çalıştırma: python3 -m unittest scripts/test_rehber_formlari.py   (openpyxl; LibreOffice varsa yarım doldurma da denenir)
Formlar scripts/rehber_formlari.py ile üretilir; bir sayı değişince betik yeniden çalıştırılır.
"""
import re, shutil, subprocess, tempfile, unittest
from pathlib import Path
from openpyxl import load_workbook

KOK = Path(__file__).resolve().parent.parent
DOSYA = KOK / 'public/dosya'
XLSX = sorted(DOSYA.glob('*.xlsx'))


def ac(ad, **k): return load_workbook(DOSYA / ad, **k)


class Kayitli(unittest.TestCase):
    def test_her_formulun_sonucu_dosyada(self):
        """Yeniden hesaplamayan görüntüleyici formül hücresini boş gösteriyordu: sonuç <v> olarak yazılı olmalı."""
        self.assertEqual(len(XLSX), 5)
        for yol in XLSX:
            f, v = load_workbook(yol), load_workbook(yol, data_only=True)
            n = 0
            for ws in f:
                ornek = ws.title in ('Örnek', 'Example')
                for satir in ws.iter_rows():
                    for c in satir:
                        if isinstance(c.value, str) and c.value.startswith('='):
                            d = v[ws.title][c.coordinate].value; n += 1
                            self.assertFalse(isinstance(d, str) and d.startswith('#'), f'{yol.name} {ws.title}!{c.coordinate}: {d}')
                            if ornek: self.assertIsNotNone(d, f'{yol.name} {ws.title}!{c.coordinate} sonucu yok')
            self.assertGreater(n, 10, yol.name)

    def test_ornekler_rehberdeki_sonuclar(self):
        for ad, s in (('reba-formu.xlsx', 'Örnek'), ('reba-worksheet.xlsx', 'Example')):
            w = ac(ad, data_only=True)[s]; self.assertEqual((w['C30'].value, w['D30'].value), (10, 5), ad)
        for ad, s in (('niosh-formu.xlsx', 'Örnek'), ('niosh-worksheet.xlsx', 'Example')):
            w = ac(ad, data_only=True)[s]
            self.assertEqual([round(w[h].value, 2) for h in ('C20', 'C21', 'D20', 'D21')], [6.52, 1.84, 12.99, 0.92], ad)
        w = ac('fine-kinney-tablosu.xlsx', data_only=True)['Örnek']
        self.assertEqual([w[h].value for h in ('H5', 'I5', 'P5', 'Q5', 'H6', 'P6', 'Q6')], [720, 'Tolerans gösterilemez', 120, 'Önemli', 420, 42, 'Olası'])

    def test_sekme_ve_boyun_metni(self):
        self.assertIn('Sıklık', ac('niosh-formu.xlsx').sheetnames)
        self.assertIn('arkaya herhangi bir eğilme', ac('reba-formu.xlsx')['REBA formu']['B8'].value)
        self.assertIn('any extension', ac('reba-worksheet.xlsx')['REBA form']['B8'].value)

    def test_evet_hayir_satirlari_sifir_gelir(self):
        w = ac('reba-formu.xlsx')['REBA formu']
        self.assertEqual([w[f'C{r}'].value for r in range(6, 25) if w[f'B{r}'].value.startswith('0 hayır · 1 evet')], [0] * 10)


@unittest.skipUnless(shutil.which('soffice'), 'LibreOffice yok')
class YarimForm(unittest.TestCase):
    def hesapla(self, ad, sayfa, girdi):
        wb = ac(ad)
        for h, v in girdi.items(): wb[sayfa][h] = v
        with tempfile.TemporaryDirectory() as g:
            wb.save(f'{g}/a.xlsx')
            subprocess.run(['soffice', f'-env:UserInstallation=file://{g}/p', '--headless', '--convert-to', 'xlsx', '--outdir', f'{g}/c', f'{g}/a.xlsx'], check=True, capture_output=True, timeout=180)
            return load_workbook(f'{g}/c/a.xlsx', data_only=True)[sayfa]

    def test_eksik_hucre_soylenir(self):
        w = self.hesapla('niosh-worksheet.xlsx', 'NIOSH form', {f'C{6+i}': v for i, v in enumerate([12, 40, 15, 60, 30, 4, 2])})
        self.assertEqual(w['C22'].value, 'empty cells: 1'); self.assertIn(w['D22'].value, (None, ''))
        # Yalnız puanlı satırlar yazılır; evet/hayır satırları 0 gelir → skor çıkar (rehber örneği 10)
        tam = {'C6': 3, 'C8': 2, 'C10': 1, 'C11': 1, 'C12': 2, 'C14': 3, 'C18': 2, 'C19': 2, 'C21': 1, 'C23': 1}
        self.assertEqual(self.hesapla('reba-formu.xlsx', 'REBA formu', tam)['C30'].value, 10)
        w = self.hesapla('reba-formu.xlsx', 'REBA formu', {k: v for k, v in tam.items() if k != 'C8'})
        self.assertEqual(w['C31'].value, 'boş hücre: 1')
        w = self.hesapla('fine-kinney-tablosu.xlsx', 'Risk tablosu', {'E5': 3, 'F5': 6})
        self.assertEqual(w['I5'].value, 'puan eksik')


if __name__ == '__main__':
    unittest.main()
