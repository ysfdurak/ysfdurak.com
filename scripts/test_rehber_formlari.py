"""İndirilen formlar (public/dosya): formül sonuçları dosyada kayıtlı mı, örnekler rehberle aynı mı, yarım form sessiz mi?

Çalıştırma: python3 -m unittest scripts/test_rehber_formlari.py   (openpyxl; LibreOffice varsa yarım doldurma da denenir)
Formlar scripts/rehber_formlari.py ile üretilir; bir sayı değişince betik yeniden çalıştırılır.
"""
import json, random, re, shutil, subprocess, tempfile, unittest, zipfile
from pathlib import Path
from openpyxl import load_workbook

KOK = Path(__file__).resolve().parent.parent
DOSYA = KOK / 'public/dosya'
XLSX = sorted(DOSYA.glob('*.xlsx'))


def ac(ad, **k): return load_workbook(DOSYA / ad, **k)


class Kayitli(unittest.TestCase):
    def test_her_formulun_sonucu_dosyada(self):
        """Yeniden hesaplamayan görüntüleyici formül hücresini boş gösteriyordu: sonuç <v> olarak yazılı olmalı."""
        self.assertEqual(len(XLSX), 11)
        for yol in XLSX:
            f, v = load_workbook(yol), load_workbook(yol, data_only=True)
            n = 0
            for ws in f:
                for satir in ws.iter_rows():
                    for c in satir:
                        if isinstance(c.value, str) and c.value.startswith('='):
                            d = v[ws.title][c.coordinate].value; n += 1
                            self.assertFalse(isinstance(d, str) and d.startswith('#'), f'{yol.name} {ws.title}!{c.coordinate}: {d}')
            self.assertGreater(n, 10, yol.name)
            # Boş kalan sonuç ("") da <v> ile yazılı olmalı; yalnız <f> olan hücre hesaplamayan görüntüleyicide kayıp görünür
            with zipfile.ZipFile(yol) as z: self.assertEqual([x for i in z.namelist() if i.startswith('xl/worksheets/sheet') for x in re.findall(r'<c [^>]*><f>[^<]*</f>(?!<v>)', z.read(i).decode('utf-8'))], [], yol.name)

    def test_ornekler_rehberdeki_sonuclar(self):
        for ad, s in (('reba-formu.xlsx', 'Örnek'), ('reba-worksheet.xlsx', 'Example')):
            w = ac(ad, data_only=True)[s]; self.assertEqual((w['C30'].value, w['D30'].value), (10, 5), ad)
        for ad, s in (('niosh-formu.xlsx', 'Örnek'), ('niosh-worksheet.xlsx', 'Example')):
            w = ac(ad, data_only=True)[s]
            self.assertEqual([round(w[h].value, 2) for h in ('C20', 'C21', 'D20', 'D21')], [6.52, 1.84, 12.99, 0.92], ad)
        w = ac('fine-kinney-tablosu.xlsx', data_only=True)['Örnek']
        self.assertEqual([w[h].value for h in ('H5', 'I5', 'P5', 'Q5', 'H6', 'P6', 'Q6')], [720, 'Tolerans gösterilemez', 120, 'Önemli', 420, 42, 'Olası'])

    def test_ergonomi_ornekleri_rehberdeki_sonuclar(self):
        """rehber_formlari_ergo.py: RULA, ROSA, gürültü, WBGT ve OWAS örnekleri yazılardaki sayılarla aynı."""
        al = lambda ad, s, h: [ac(ad, data_only=True)[s][x].value for x in h.split()]
        self.assertEqual(al('rula-formu.xlsx', 'Örnek', 'C24 C25 C26 C27 C28 D28'), [4, 5, 3, 4, 5, 3])
        self.assertEqual(al('rosa-formu.xlsx', 'Örnek', 'C40 C41 C42 C43 D40 D41 D42 D43'), [5, 4, 6, 6, 3, 2, 2, 3])
        self.assertEqual(al('gurultu-formu.xlsx', 'Örnek', 'B15 E15'), [86.4, 81.4])
        self.assertEqual([round(x * 100) for x in al('gurultu-formu.xlsx', 'Örnek', 'D6 D7 D8')], [86, 14, 1])
        for ad, s in (('wbgt-formu.xlsx', 'Örnek'), ('wbgt-worksheet.xlsx', 'Example')): self.assertEqual([round(x, 1) for x in al(ad, s, 'C11 C12 C13 D11 D12 D13')], [29.6, 26.6, 3, 27.8, 28.2, -0.4], ad)
        self.assertEqual(al('owas-formu.xlsx', 'Örnek', 'H5 H6 H7 H8'), [3, 1, 2, 4])

    def test_rehberlerdeki_form_baglantilari(self):
        """Sayfadaki her form bağlantısının dosyası var, her dosyanın bağlantısı var."""
        bag = {m for f in [*KOK.glob('src/pages/tr/rehber/*.md'), *KOK.glob('src/pages/en/guides/*.md')] for m in re.findall(r'href="/dosya/([^"]+)"', f.read_text(encoding='utf-8'))}
        self.assertEqual(bag, {f.name for f in DOSYA.iterdir()})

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
        return self.ac_hesapla(wb)[sayfa]

    def ac_hesapla(self, wb):
        with tempfile.TemporaryDirectory() as g:
            wb.save(f'{g}/a.xlsx')
            subprocess.run(['soffice', f'-env:UserInstallation=file://{g}/p', '--headless', '--convert-to', 'xlsx', '--outdir', f'{g}/c', f'{g}/a.xlsx'], check=True, capture_output=True, timeout=180)
            return load_workbook(f'{g}/c/a.xlsx', data_only=True)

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

    def test_rastgele_girdiler_tabloyla_ayni(self):
        """RULA, ROSA ve OWAS formülleri, Duruş'un hesabının (calcRULA, ROSA calc, OWAS_T) Python karşılığıyla aynı sonucu verir."""
        V = json.loads((KOK / 'scripts/veri/ergo-tablolar.json').read_text(encoding='utf-8')); R = random.Random(16); kis = lambda x, a, b: max(a, min(b, x))
        def rula(d):
            u, l, w, n, t = kis(d[0] + d[1] + d[2] - d[3], 1, 6), kis(d[4] + d[5], 1, 3), kis(d[6] + d[7], 1, 4), kis(sum(d[9:12]), 1, 6), kis(sum(d[12:15]), 1, 6); ek = d[16] + d[17]
            return V['RULA_C'][min(V['RULA_A'][u-1][l-1][w-1][d[8]-1] + ek, 8) - 1][min(V['RULA_B'][n-1][t-1][d[15]-1] + ek, 7) - 1]
        def rosa(d):
            s = kis(V['ROSA_CHAIR'][kis(sum(d[:5]), 2, 8) - 2][kis(sum(d[5:12]), 2, 9) - 2] + d[12], 1, 10)
            return max(s, V['ROSA_B'][kis(sum(d[19:23]), 0, 6)][kis(sum(d[13:19]), 0, 7)], V['ROSA_C'][kis(sum(d[23:28]), 0, 7)][kis(sum(d[28:34]), 0, 7)])
        for ad, sayfa, f, sonuc, n in (('rula-formu.xlsx', 'RULA formu', rula, 28, 18), ('rosa-formu.xlsx', 'ROSA ofis ergonomisi formu', rosa, 43, 34)):
            wb = ac(ad); ws = wb[sayfa]; sinir = {str(a): (int(dv.formula1), int(dv.formula2)) for dv in ws.data_validations.dataValidation for a in dv.sqref.ranges}; bek = {}
            for k in range(60):
                y = wb.copy_worksheet(ws); y.title = f'k{k}'
                for h in 'CD':
                    d = [R.choice([0, 2]) if ws[f'B{6+i}'].value == '0 hayır · 2 evet' else R.randint(*sinir[f'{h}{6+i}']) for i in range(n)]; bek[y.title, h] = f(d)
                    for i, v in enumerate(d): y[f'{h}{6+i}'] = v
            b = self.ac_hesapla(wb); self.assertEqual({k: b[k[0]][f'{k[1]}{sonuc}'].value for k in bek}, bek, ad); self.assertGreater(len(set(bek.values())), 3)
        wb = ac('owas-formu.xlsx'); ws = wb['Gözlem']; bek = {}
        for r in range(5, 55):
            k = [R.randint(1, x) for x in (4, 3, 7, 3)]; bek[r] = V['OWAS_T'][k[0]-1][k[1]-1][k[2]-1][k[3]-1]
            for h, v in zip('DEFG', k): ws[f'{h}{r}'] = v
        b = self.ac_hesapla(wb); self.assertEqual({r: b['Gözlem'][f'H{r}'].value for r in bek}, bek)
        self.assertEqual([b['Özet'][f'B{6+i}'].value for i in range(4)], [list(bek.values()).count(i + 1) for i in range(4)])


if __name__ == '__main__':
    unittest.main()
