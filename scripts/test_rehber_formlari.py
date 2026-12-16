"""İndirilen formlar (public/dosya): formül sonuçları dosyada kayıtlı mı, örnekler rehberle aynı mı, yarım form sessiz mi?

Çalıştırma: python3 -m unittest scripts/test_rehber_formlari.py   (openpyxl; LibreOffice varsa yarım doldurma da denenir)
Üreticiler: rehber_formlari.py (NIOSH, Fine-Kinney), rehber_formlari_ergo.py (gürültü, WBGT), rehber_formlari_durus.py (REBA, RULA, OWAS, ROSA: Duruş'un kendi formu).
"""
import json, random, re, shutil, subprocess, tempfile, unittest, zipfile
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string

KOK = Path(__file__).resolve().parent.parent
DOSYA = KOK / 'public/dosya'
REBA = json.loads(subprocess.check_output(['node', '-e', "require('vm').runInThisContext(require('fs').readFileSync('public/js/hesaplayicilar.js','utf8'));const{REBA_A,REBA_B,REBA_C}=YsfHesap;console.log(JSON.stringify({A:REBA_A,B:REBA_B,C:REBA_C}))"], cwd=KOK))
XLSX = sorted(DOSYA.glob('*.xlsx'))


def ac(ad, **k): return load_workbook(DOSYA / ad, **k)


class Kayitli(unittest.TestCase):
    def test_her_formulun_sonucu_dosyada(self):
        """Yeniden hesaplamayan görüntüleyici formül hücresini boş gösteriyordu: sonuç <v> olarak yazılı olmalı."""
        self.assertEqual(len(XLSX), 16)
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
        for k, bek in (('reba', (10, 5)), ('rula', (5, 3)), ('rosa', (6, 3)), ('owas', (3, 1))):
            for son, o in (('formu', ('Örnek önce', 'Örnek sonra')), ('worksheet', ('Example before', 'Example after'))):
                w = ac(f'{k}-{son}.xlsx', data_only=True); self.assertEqual(tuple(w[x][SONUC[k]].value for x in o), bek, f'{k} {son}')
        for ad, s in (('niosh-formu.xlsx', 'Örnek'), ('niosh-worksheet.xlsx', 'Example')):
            w = ac(ad, data_only=True)[s]
            self.assertEqual([round(w[h].value, 2) for h in ('C20', 'C21', 'D20', 'D21')], [6.52, 1.84, 12.99, 0.92], ad)
        w = ac('fine-kinney-tablosu.xlsx', data_only=True)['Örnek']
        self.assertEqual([w[h].value for h in ('H5', 'I5', 'P5', 'Q5', 'H6', 'P6', 'Q6')], [720, 'Tolerans gösterilemez', 120, 'Önemli', 420, 42, 'Olası'])

    def test_ergonomi_ornekleri_rehberdeki_sonuclar(self):
        """rehber_formlari_ergo.py: Gürültü, WBGT, OWAS çizelgesi ve Fine-Kinney (EN) örnekleri yazılardaki sayılarla aynı."""
        al = lambda ad, s, h: [ac(ad, data_only=True)[s][x].value for x in h.split()]
        self.assertEqual(al('gurultu-formu.xlsx', 'Örnek', 'B15 E15'), [86.4, 81.4]); self.assertEqual(al('noise-worksheet.xlsx', 'Example', 'B15 E15'), [86.4, 81.4])
        self.assertEqual([round(x * 100) for x in al('gurultu-formu.xlsx', 'Örnek', 'D6 D7 D8')], [86, 14, 1])
        for ad, s in (('wbgt-formu.xlsx', 'Örnek'), ('wbgt-worksheet.xlsx', 'Example')): self.assertEqual([round(x, 1) for x in al(ad, s, 'C11 C12 C13 D11 D12 D13')], [29.6, 26.6, 3, 27.8, 28.2, -0.4], ad)
        self.assertEqual(al('owas-formu.xlsx', 'Örnek gözlem', 'H5 H6 H7 H8'), [3, 1, 2, 4]); self.assertEqual(al('owas-worksheet.xlsx', 'Example observations', 'H5 H6 H7 H8'), [3, 1, 2, 4])
        self.assertEqual(al('fine-kinney-worksheet.xlsx', 'Example', 'H5 P5 H6 P6'), [720, 120, 420, 42])

    def test_rehberlerdeki_form_baglantilari(self):
        """Sayfadaki her form bağlantısının dosyası var, her dosyanın bağlantısı var."""
        bag = {m for f in [*KOK.glob('src/pages/tr/rehber/*.md'), *KOK.glob('src/pages/en/guides/*.md')] for m in re.findall(r'href="/dosya/([^"]+)"', f.read_text(encoding='utf-8'))}
        self.assertEqual(bag, {f.name for f in DOSYA.iterdir()})

    def test_sekme_ve_boyun_metni(self):
        self.assertIn('Sıklık', ac('niosh-formu.xlsx').sheetnames)

    def test_durus_formu_bos_ve_tam(self):
        """Boş form seçili satır, kişi adı ya da ölçü taşımaz; açı çizimleri ve işaret listesi yerinde."""
        for k, n, g in (('reba', 35, 6), ('rula', 35, 5), ('owas', 17, 3), ('rosa', 59, 0)):
            for ad in (f'{k}-formu.xlsx', f'{k}-worksheet.xlsx'):
                w = ac(ad); ws = w.worksheets[0]; kutu = isaret(ws); metin = ' '.join(str(c.value) for r in ws.iter_rows() for c in r if c.value is not None)
                self.assertTrue(all(ws[x].value is None for x in kutu), ad); self.assertNotIn('●', metin.replace('Sarı kutulara ●', '').replace('Put a ●', '')); self.assertNotIn('§', metin); self.assertNotIn('____', metin)
                self.assertEqual(len(kutu), n, ad)
                with zipfile.ZipFile(DOSYA / ad) as z: self.assertEqual(len([x for x in z.namelist() if x.startswith('xl/media/')]) >= g, True, ad)


SONUC = {'reba': 'T55', 'rula': 'W63', 'rosa': 'R74', 'owas': 'L9'}
def isaret(ws): return sorted({c.coordinate for dv in ws.data_validations.dataValidation if '●' in (dv.formula1 or '') for q in dv.sqref.ranges for satir in ws.iter_rows(q.min_row, q.max_row, q.min_col, q.max_col) for c in satir}, key=lambda x: (column_index_from_string(re.match('[A-Z]+', x)[0]), int(re.search(r'\d+', x)[0])))
def gruplar(ws):
    """Alt alta gelen işaret kutuları bir gruptur: [(adres, puan, ek mi)]."""
    G = []; onceki = None
    for x in isaret(ws):
        c = ws[x]; p = c.offset(0, 1)
        if onceki and (c.column, c.row) == (onceki[0], onceki[1] + 1): G[-1].append((x, p.value, '+' in p.number_format))
        else: G.append([(x, p.value, '+' in p.number_format)])
        onceki = (c.column, c.row)
    return G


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
        for ad, metin in (('reba-formu.xlsx', 'işaretlenecek: 7'), ('reba-worksheet.xlsx', 'to mark: 7')):   # 8 bölümden biri işaretli
            w = ac(ad).sheetnames[0]; self.assertEqual(self.hesapla(ad, w, {'L17': 'x'})['T55'].value, metin)
        w = self.hesapla('fine-kinney-tablosu.xlsx', 'Risk tablosu', {'E5': 3, 'F5': 6})
        self.assertEqual(w['I5'].value, 'puan eksik')

    def test_rastgele_girdiler_tabloyla_ayni(self):
        """REBA, RULA, OWAS ve ROSA formundaki işaretler, yayımlanmış tabloların Python karşılığıyla aynı sonucu verir."""
        V = json.loads((KOK / 'scripts/veri/ergo-tablolar.json').read_text(encoding='utf-8')); R = random.Random(16); kis = lambda x, a, b: max(a, min(b, x))
        A, B, C = (REBA[x] for x in 'ABC')
        def reba(g):
            t, n, l, yuk, u, f, w, kav, akt = g; t, n, l, u, w = min(t, 5), min(n, 3), min(l, 4), kis(u, 1, 6), min(w, 3)
            return C[min(A[n-1][t-1][l-1] + yuk, 12) - 1][min(B[f-1][u-1][w-1] + kav, 12) - 1] + akt
        def rula(g):
            u, l, w, d, n, t, b, kas, yuk = g; u, l, w, n, t = kis(u, 1, 6), min(l, 3), min(w, 4), min(n, 6), min(t, 6)
            return V['RULA_C'][min(V['RULA_A'][u-1][l-1][w-1][d-1] + kas + yuk, 8) - 1][min(V['RULA_B'][n-1][t-1][b-1] + kas + yuk, 7) - 1]
        def owas(g): return V['OWAS_T'][g[0]-1][g[1]-1][g[2]-1][g[3]-1]
        def rosa(g):
            sh, dp, ar, bk, sd, mo, md, ph, pd, ms, xd, kb, kd = g
            return max(kis(V['ROSA_CHAIR'][kis(sh + dp, 2, 8) - 2][kis(ar + bk, 2, 9) - 2] + sd, 1, 10), V['ROSA_B'][kis(ph + pd, 0, 6)][kis(mo + md, 0, 7)], V['ROSA_C'][kis(ms + xd, 0, 7)][kis(kb + kd, 0, 7)])
        for k, f in (('reba', reba), ('rula', rula), ('owas', owas), ('rosa', rosa)):
            wb = ac(f'{k}-formu.xlsx'); ws = wb.worksheets[0]; G = gruplar(ws); bek = {}
            for q in range(60):
                y = wb.copy_worksheet(ws); y.title = f'k{q}'; top = []
                for L in G:
                    tek = L if any(p < 0 for _, p, _ in L) and any(p == 0 for _, p, _ in L) else [x for x in L if not x[2]]; ek = [x for x in L if x not in tek]
                    sec = ([R.choice(tek)] if tek else []) + [x for x in ek if R.random() < .35]; top.append(sum(p for _, p, _ in sec))
                    for a, _, _ in sec: y[a] = '●' if q % 2 else 'x'
                bek[y.title] = f(top)
            b = self.ac_hesapla(wb); self.assertEqual({x: b[x][SONUC[k]].value for x in bek}, bek, k); self.assertGreater(len(set(bek.values())), 2)
        wb = ac('owas-formu.xlsx'); ws = wb['Gözlem']; bek = {}
        for r in range(5, 55):
            k = [R.randint(1, x) for x in (4, 3, 7, 3)]; bek[r] = V['OWAS_T'][k[0]-1][k[1]-1][k[2]-1][k[3]-1]
            for h, v in zip('DEFG', k): ws[f'{h}{r}'] = v
        b = self.ac_hesapla(wb); self.assertEqual({r: b['Gözlem'][f'H{r}'].value for r in bek}, bek)
        self.assertEqual([b['Özet'][f'B{6+i}'].value for i in range(4)], [list(bek.values()).count(i + 1) for i in range(4)])


if __name__ == '__main__':
    unittest.main()
