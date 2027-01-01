"""İndirilen formlar (public/dosya): formül sonuçları dosyada kayıtlı mı, örnekler rehberle aynı mı, yarım form sessiz mi?

Çalıştırma: python3 -m unittest scripts/test_rehber_formlari.py   (openpyxl; LibreOffice varsa yarım doldurma da denenir)
Üreticiler: rehber_formlari_durus.py (ergonomi formları, Duruş'un kendi kalıbı), rehber_formlari.py (Fine-Kinney), rehber_formlari_etut.py (iş etüdü formları).
"""
import json, math, os, random, re, shutil, subprocess, tempfile, unittest, zipfile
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
        self.assertEqual(len(XLSX), 30)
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
        for k, sonuc, bek in (('kim19', 'cSm cSf', ([80, 96], [44, 60])), ('kimpp', 'cSm cSf', ([42, 54.6], [21, 27.3])), ('niosh', 'cRWL cLI', ([6.52, 1.84], [12.99, 0.92])), ('noise', 'clex', ([87.1], [83.6])), ('heat', 'cW cR cF', ([29.6, 26, 3.6], [27.8, 28, -0.2])), ('light', 'cE cN cU cO', ([660, 480, 0.73, 0.88], [790, 590, 0.75, 1.05]))):
            for ad, sayfalar in zip(EK[k], (('Örnek önce', 'Örnek sonra'), ('Example before', 'Example after'))):
                w = ac(ad, data_only=True)
                for x, b in zip(sayfalar, bek): self.assertEqual([round(w[x][HUCRE[ad]['c'][h]].value, 1 if k == 'heat' else 2) for h in sonuc.split()], b, f'{ad} {x}')
        w = ac('fine-kinney-tablosu.xlsx', data_only=True)['Örnek']
        self.assertEqual([w[h].value for h in ('H5', 'I5', 'P5', 'Q5', 'H6', 'P6', 'Q6')], [720, 'Tolerans gösterilemez', 120, 'Önemli', 420, 42, 'Olası'])

    def test_ergonomi_ornekleri_rehberdeki_sonuclar(self):
        """rehber_formlari_ergo.py: Gürültü, WBGT, OWAS çizelgesi ve Fine-Kinney (EN) örnekleri yazılardaki sayılarla aynı."""
        al = lambda ad, s, h: [ac(ad, data_only=True)[s][x].value for x in h.split()]
        self.assertEqual([round(ac('gurultu-formu.xlsx', data_only=True)['Örnek önce'][HUCRE['gurultu-formu.xlsx']['c'][f'cp{i}']].value * 100) for i in range(4)], [36, 8, 56, 1])
        self.assertEqual(al('owas-formu.xlsx', 'Örnek gözlem', 'H5 H6 H7 H8'), [3, 1, 2, 4]); self.assertEqual(al('owas-worksheet.xlsx', 'Example observations', 'H5 H6 H7 H8'), [3, 1, 2, 4])
        self.assertEqual(al('fine-kinney-worksheet.xlsx', 'Example', 'H5 P5 H6 P6'), [720, 120, 420, 42])

    def test_etut_formlari_rehberdeki_sonuclar(self):
        """rehber_formlari_etut.py: dikim hattı örneği rehberlerdeki sayılarla aynı, boş form sessiz."""
        al = lambda ad, s, h: [ac(ad, data_only=True)[s][x].value for x in h.split()]
        self.assertEqual(al('zaman-etudu-formu.xlsx', 'Örnek', 'AA8 AA9 AA14 AB9 AB14'), [27, 9, 39, 'Evet', 'Hayır']); self.assertEqual(round(al('zaman-etudu-formu.xlsx', 'Örnek', 'AD20')[0]), 1770)
        w = ac('zaman-etudu-formu.xlsx', data_only=True)['Örnek']; self.assertEqual([w[f'AB{r}'].value for r in range(5, 18)].count('Evet'), 10)
        self.assertEqual(al('is-orneklemesi-formu.xlsx', 'Örnek', 'G5 G13 G14 G16'), [48, 70, 332, 'Yok'])
        for s, b in (('Örnek önce', [388.9, 15, 35, 69]), ('Örnek sonra', [118.2, 15, 89, 228])):
            v = al('hat-dengeleme-formu.xlsx', s, 'I22 I23 I24 I25'); self.assertEqual([round(v[0], 1), v[1], round(v[2] * 100), v[3]], b)
        self.assertEqual(al('balik-kilcigi-formu.xlsx', 'Örnek çizim', 'G7 A4 A5'), ['Ara stok yığılması', 'Yerleşim', 'kötü yerleşim'])
        for ad, h in (('zaman-etudu-formu.xlsx', 'AA5 AB5 AD5 AD20'), ('is-orneklemesi-formu.xlsx', 'G14 G15'), ('hat-dengeleme-formu.xlsx', 'K3 I22 I23 I24 I25 J22')):
            self.assertTrue(all(x in (None, '') for x in al(ad, 'Form', h)), ad)

    def test_etut_formlari_ingilizcesi_ayni_sonucu_verir(self):
        """en_ceviri.py: İngilizce formun her sayısı Türkçesiyle aynı; formül metni ya da sayfa adı çevrilirken başvuru kopmamış."""
        for tr, en in (('zaman-etudu', 'time-study'), ('is-orneklemesi', 'work-sampling'), ('hat-dengeleme', 'line-balancing'), ('balik-kilcigi', 'fishbone')):
            a, b = ac(f'{tr}-formu.xlsx', data_only=True), ac(f'{en}-worksheet.xlsx', data_only=True); self.assertEqual(len(a.worksheets), len(b.worksheets)); n = 0
            for x, y in zip(a.worksheets, b.worksheets):
                for satir in x.iter_rows():
                    for c in satir:
                        v = y[c.coordinate].value; n += isinstance(c.value, (int, float))
                        if isinstance(c.value, (int, float)): self.assertEqual(v, c.value, f'{en} {y.title}!{c.coordinate}')
                        else: self.assertEqual(v in (None, ''), c.value in (None, ''), f'{en} {y.title}!{c.coordinate}')
            self.assertTrue(n or tr == 'balik-kilcigi', en)
        self.assertEqual([ac('time-study-worksheet.xlsx', data_only=True)['Example'][h].value for h in ('AB8', 'AB9')], ['No', 'Yes'])
        self.assertEqual(ac('fishbone-worksheet.xlsx', data_only=True)['Example diagram']['G7'].value, 'Work piles up')

    def test_rehberlerdeki_form_baglantilari(self):
        """Sayfadaki her form bağlantısının dosyası var, her dosyanın bağlantısı var."""
        bag = {m for f in [*KOK.glob('src/pages/tr/rehber/*.md'), *KOK.glob('src/pages/en/guides/*.md')] for m in re.findall(r'href="/dosya/([^"]+)"', f.read_text(encoding='utf-8'))}
        self.assertEqual(bag, {f.name for f in DOSYA.iterdir()})

    def test_olculu_formlar_bos(self):
        """KIM, NIOSH, gürültü, WBGT: ilk iki sayfada ölçü ve işaret yok, jeton kalmamış, sonuç boş."""
        for k, adlar in EK.items():
            for ad in adlar:
                w, v = ac(ad), ac(ad, data_only=True)
                for n in (0, 1):
                    ws = w.worksheets[n]; H = HUCRE[ad]; metin = ' '.join(str(c.value) for r in ws.iter_rows() for c in r if c.value is not None)
                    self.assertNotIn('§', metin, ad); self.assertTrue(all(ws[a].value is None for q, a in H['c'].items() if q[0] == 'g'), ad); self.assertTrue(all(ws[a].value is None for L in H['m'].values() for a in L), ad)
                    self.assertTrue(all(v.worksheets[n][H['c'][q]].value in (None, '') for q in H['c'] if q in ('cSm', 'cSf', 'cLI', 'clex', 'cF')), ad)

    def test_ingilizce_formda_turkce_yok(self):
        for f in XLSX:
            if f.name.endswith('worksheet.xlsx'):
                metin = ' '.join(str(c.value) for ws in ac(f.name) for r in ws.iter_rows() for c in r if isinstance(c.value, str)).replace('Duruş', '')
                self.assertEqual(re.findall(r'\w*[çğışöüÇĞİŞÖÜ]\w*|\bdk\b|\bsaat\b|\bKaynak\b', metin), [], f.name)

    def test_durus_formu_bos_ve_tam(self):
        """Boş form seçili satır, kişi adı ya da ölçü taşımaz; açı çizimleri ve işaret listesi yerinde."""
        for k, n, g in (('reba', 35, 6), ('rula', 35, 5), ('owas', 17, 3), ('rosa', 59, 0)):
            for ad in (f'{k}-formu.xlsx', f'{k}-worksheet.xlsx'):
                w = ac(ad); ws = w.worksheets[0]; kutu = isaret(ws); metin = ' '.join(str(c.value) for r in ws.iter_rows() for c in r if c.value is not None)
                self.assertTrue(all(ws[x].value is None for x in kutu), ad); self.assertNotIn('●', metin.replace('Sarı kutulara ●', '').replace('Put a ●', '')); self.assertNotIn('§', metin); self.assertNotIn('____', metin)
                self.assertEqual(len(kutu), n, ad)
                with zipfile.ZipFile(DOSYA / ad) as z: self.assertEqual(len([x for x in z.namelist() if x.startswith('xl/media/')]) >= g, True, ad)


HUCRE = json.loads((KOK / 'scripts/veri/form-hucreleri.json').read_text(encoding='utf-8'))
EK = {'kim19': ('kim-kaldirma-formu.xlsx', 'kim-lifting-worksheet.xlsx'), 'kimpp': ('kim-itme-cekme-formu.xlsx', 'kim-pushing-pulling-worksheet.xlsx'), 'niosh': ('niosh-formu.xlsx', 'niosh-worksheet.xlsx'), 'noise': ('gurultu-formu.xlsx', 'noise-worksheet.xlsx'), 'heat': ('wbgt-formu.xlsx', 'wbgt-worksheet.xlsx'), 'light': ('aydinlatma-formu.xlsx', 'lighting-worksheet.xlsx')}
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


# LibreOffice yoksa yerelde atlanır; CI'da atlanamaz: site-kontrolu.yml "rehber-libreoffice" işi LIBREOFFICE_SART=1 ile koşar
# (25 Aralık 2026, sessiz yeşil: bu sınıf CI'da hiç koşmuyordu, "OK (skipped=3)" yeşil görünüyordu).
LIBREOFFICE_SART = os.environ.get('LIBREOFFICE_SART') == '1'


@unittest.skipUnless(shutil.which('soffice') or LIBREOFFICE_SART, 'LibreOffice yok')
class YarimForm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which('soffice'):
            raise AssertionError('LIBREOFFICE_SART=1 ama soffice yok: formüller hesaplanmadan geçilmez')

    def hesapla(self, ad, sayfa, girdi):
        wb = ac(ad)
        for h, v in girdi.items(): wb[sayfa][h] = v
        return self.ac_hesapla(wb)[sayfa]

    def ac_hesapla(self, wb):
        with tempfile.TemporaryDirectory() as g:
            wb.save(f'{g}/a.xlsx')
            subprocess.run(['soffice', f'-env:UserInstallation=file://{g}/p', '--headless', '--convert-to', 'xlsx', '--outdir', f'{g}/c', f'{g}/a.xlsx'], check=True, capture_output=True, timeout=180)
            return load_workbook(f'{g}/c/a.xlsx', data_only=True)

    def test_ilk_gozlemler_ve_sifir(self):
        """1 Ocak 2027: tek gözlemde "gereken gözlem 0" ve %100-%100 aralık; 0 yazılan ölçüm ve sürede #SAYI/0! çıkıyordu. Üç kitap tek seferde hesaplanır."""
        gor = lambda ws, kat: [ws.__setitem__(f'C{5 + i}', k) for i, k in enumerate(kat)]
        for ad, calis, dur, erken, yeter in (('is-orneklemesi-formu.xlsx', 'Çalışıyor', 'Bekliyor', 'Henüz erken: en az 30 gözlem topla', 'Gözlem yeterli'), ('work-sampling-worksheet.xlsx', 'Running', 'Waiting', 'Too early: collect at least 30 observations', 'Enough observations')):
            wb = ac(ad); ana = wb.worksheets[0]; adlar = []
            for n, kat in enumerate(([calis], [calis] * 3, [calis] * 29, [calis] * 40, [calis] * 20 + [dur] * 20, [])):   # aynı kitapta altı deneme: sayfa kopyalanır
                ws = wb.copy_worksheet(ana); ws.title = f'D{n}'; adlar.append(ws.title); ws['F5'], ws['F6'] = calis, dur; gor(ws, kat)
            w = self.ac_hesapla(wb); oku = lambda d, h: [w[d][x].value or '' for x in h.split()]
            for d in adlar[:3]: self.assertEqual(oku(d, 'H5 I5 J5 G14 G15'), [1, '', '', 385, erken], f'{ad} {d}')
            self.assertEqual(oku('D3', 'G14 G15'), [385, erken.replace(erken, '345' + (' gözlem daha gerekli' if ad[0] == 'i' else ' more observations needed'))])
            self.assertAlmostEqual(w['D3']['I5'].value, 1 - 3 / 40); self.assertEqual(w['D3']['J5'].value, 1); self.assertEqual(w['D3']['I6'].value, 0); self.assertAlmostEqual(w['D3']['J6'].value, 3 / 40)   # üçler kuralı
            self.assertEqual(oku('D4', 'G14'), [385]); self.assertAlmostEqual(w['D4']['I5'].value, .5 - 1.96 * math.sqrt(.25 / 40), 6); self.assertEqual(oku('D5', 'G14 G15 I5'), ['', '', ''])
        for ad in ('zaman-etudu-formu.xlsx', 'time-study-worksheet.xlsx'):
            wb = ac(ad); ws = wb.worksheets[0]; ws['N3'] = .12
            for r, olcum in enumerate(([0, 0], [0], [0, 5], [10, 10], [10, 12])):
                ws[f'AC{5 + r}'] = 1
                for i, x in enumerate(olcum): ws.cell(5 + r, 3 + i).value = x
            w = self.ac_hesapla(wb).worksheets[0]; self.assertEqual([[w[f'{h}{r}'].value or '' for h in ('Z', 'AA', 'AB')] for r in (5, 6)], [['', '', '']] * 2, ad)
            self.assertEqual([w['AA8'].value, w['AB8'].value], [2, 'Evet' if ad[0] == 'z' else 'Yes']); self.assertTrue(w['Z9'].value > 0)
            self.assertFalse([c.coordinate for r in w.iter_rows() for c in r if isinstance(c.value, str) and c.value.startswith('#')], ad)
        for ad in ('gurultu-formu.xlsx', 'noise-worksheet.xlsx'):
            c = HUCRE[ad]['c']
            for satir, pay in (([(85, 0)], ['']), ([(85, 4), (85, 4)], [.5, .5]), ([(85, 0), (85, 4)], ['', 1])):
                w = self.hesapla(ad, ac(ad).sheetnames[0], {c[q + str(i)]: v for i, s in enumerate(satir) for q, v in zip(('gL', 'gT'), s)})
                self.assertEqual([w[c[f'cp{i}']].value or '' for i in range(len(satir))], pay, f'{ad} {satir}')

    def test_eksik_hucre_soylenir(self):
        H = HUCRE['niosh-worksheet.xlsx']; w = self.hesapla('niosh-worksheet.xlsx', 'Before', {H['c']['g' + q]: v for q, v in zip('kg H V D A F'.split(), (12, 40, 15, 60, 30, 4))} | {H['m']['dur'][1]: 'x'})   # kavrama işaretlenmedi
        self.assertEqual(w[H['c']['cLI']].value, 'missing: 1')
        for ad, metin in (('reba-formu.xlsx', 'işaretlenecek: 7'), ('reba-worksheet.xlsx', 'to mark: 7')):   # 8 bölümden biri işaretli
            w = ac(ad).sheetnames[0]; self.assertEqual(self.hesapla(ad, w, {'L17': 'x'})['T55'].value, metin)
        w = self.hesapla('fine-kinney-tablosu.xlsx', 'Risk tablosu', {'E5': 3, 'F5': 6})
        self.assertEqual(w['I5'].value, 'puan eksik')

    def test_rula_tablolari_yayindakiyle_ayni(self):
        """Ergonautas (UPV) RULA yardım sayfası, Tablo 13, 14, 17; Duruş tools/e2e/yayin-tablolari.mjs ile aynı kaynak. Elle değiştirme:
        29 Aralık 2026'ya kadar A tablosunda bir hücre 4 yerine 3'tü ve indirilen formda da öyle basılıyordu."""
        V = json.loads((KOK / 'scripts/veri/ergo-tablolar.json').read_text(encoding='utf-8')); duz = lambda s: [int(x) for x in s.split()]
        ac_ = lambda t: [y for x in t for y in (ac_(x) if isinstance(x, list) else [x])]
        self.assertEqual(ac_(V['RULA_A']), duz('''
        1 2 2 2 2 3 3 3
        2 2 2 2 3 3 3 3
        2 3 3 3 3 3 4 4
        2 3 3 3 3 4 4 4
        3 3 3 3 3 4 4 4
        3 4 4 4 4 4 5 5
        3 3 4 4 4 4 5 5
        3 4 4 4 4 4 5 5
        4 4 4 4 4 5 5 5
        4 4 4 4 4 5 5 5
        4 4 4 4 4 5 5 5
        4 4 4 5 5 5 6 6
        5 5 5 5 5 6 6 7
        5 6 6 6 6 7 7 7
        6 6 6 7 7 7 7 8
        7 7 7 7 7 8 8 9
        8 8 8 8 8 9 9 9
        9 9 9 9 9 9 9 9'''))
        self.assertEqual(ac_(V['RULA_B']), duz('''
        1 3 2 3 3 4 5 5 6 6 7 7
        2 3 2 3 4 5 5 5 6 7 7 7
        3 3 3 4 4 5 5 6 6 7 7 7
        5 5 5 6 6 7 7 7 7 7 8 8
        7 7 7 7 7 8 8 8 8 8 8 8
        8 8 8 8 8 8 8 9 9 9 9 9'''))
        self.assertEqual(ac_(V['RULA_C']), duz('''
        1 2 3 3 4 5 5
        2 2 3 4 4 5 5
        3 3 3 4 4 5 6
        3 3 3 4 5 6 6
        4 4 4 5 6 7 7
        4 4 5 6 6 7 7
        5 5 6 6 7 7 7
        5 5 6 7 7 7 7'''))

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

    def test_olculu_formlar_rastgele(self):
        """KIM, NIOSH, gürültü, WBGT ve aydınlatma Excel'i, yöntemin bağımsız yazılmış Python hesabıyla aynı sonucu verir."""
        V = json.loads((KOK / 'scripts/veri/ergo-tablolar.json').read_text(encoding='utf-8')); R = random.Random(19); kis = lambda x, a, b: max(a, min(b, x)); yuv = lambda x, n: math.floor(x * 10**n + .5 + 1e-9) / 10**n
        def ara(x, T):
            if x <= T[0][0]: return 1
            for (a, p), (b, q) in zip(T, T[1:]):
                if x <= b: return p + (q - p) * (x - a) / (b - a)
            return 10
        def kim19(g, m):
            n, kg, pw = g['n'], g['kg'], g['pw']; i = next(j for j, b in enumerate([5, 10, 15, 20, 25, 30, 35, 40, 1e9]) if kg <= b); u = [1 if j in m['un'] else 0 for j in range(10)]
            ek = sum(max([0] + [p for h, p in zip('as', P) if m[f'ek{q}{h}']]) for q, P in enumerate(((1, 3), (1, 3), (.5, 1), (1, 2))))
            t = [0, 2, 4][m['hd'][0]] + pw + min(6, ek) + max(u[0], 2*u[1]) + max(u[2], 2*u[3]) + u[4] + max(u[5], 2*u[6]) + u[7] + max(2*u[8], 5*u[9]) + [0, 2, 4][m['or'][0]]
            return [yuv(ara(n, V['KIM_T']) * (L[i] + t), 1) for L in (V['KIM_M'], V['KIM_F'])]
        def kimpp(g, m):
            T = ara(g['dur'], V['KPP_DUR']) if 'dur' in g else ara(g['dist'], V['KPP_DIST']); v = g['veh']; i = next(j for j, b in enumerate([50, 100, 200, 300, 400, 600, 800, 1000, 1300, 1e9]) if g['kg'] <= b); L = V['KPP_LOAD'][i][v-1]; L = 100 if L is None else L
            yol = 0 if v >= 9 else V['KPP_WAY'][m['way'][0]][0 if v == 1 else 1 if v <= 3 else 2] + max([0] + [[5, 10, 25][q] for q in m['egim']])
            c = [1 if q in m['ck'] else 0 for q in range(6)]; x = min(4, 3*c[0] + max(c[1], 3*c[2]) + 3*c[3] + c[4] + 2*c[5]); a = min(4, sum([2, 3, 2, 2][q] for q in m['ar']))
            b = T * (L + yol + x + a + [3, 5, 8][m['pos'][0]] + [0, 2, 4][m['or'][0]]) * (.7 if m['iki'] else 1); return [yuv(b, 1), yuv(b * 1.3, 1)]
        def niosh(g, m):
            H, W, D, A = (g[q] for q in 'HVDA'); c = m['cp'][0]
            r = 23 * (1 if H <= 25 else 0 if H > 63 else 25/H) * (0 if W > 175 else 1 - .003*abs(W-75)) * (1 if D <= 25 else 0 if D > 175 else .82 + 4.5/D) * (0 if A > 135 else 1 - .0032*A) * next(q for q in V['NF'] if q[0] == g['F'])[1 + m['dur'][0]*2 + (W >= 75)] * (1 if c == 0 else (1 if W >= 75 else .95) if c == 1 else .9)
            return ['∞' if r == 0 else g['kg'] / r]
        def noise(g, m): return [yuv(10 * math.log10(sum(g[f'T{i}'] / 8 * 10**(g[f'L{i}'] / 10) for i in range(8) if f'L{i}' in g)), 1)]
        def heat(g, m):
            W = .7*g['tnw'] + (.2*g['tg'] + .1*g['ta'] if m['env'] == [1] else .3*g['tg']); M = [115, 180, 300, 415, 520][m['M'][0]]; tab = {115: (33, 32), 180: (30, 29), 300: (28, 26), 415: (26, 23), 520: (25, 20)}[M]; return [W - (min(56.7 - 11.5*math.log10(M), tab[0]) if m['acc'] == [0] else min(59.9 - 14.1*math.log10(M), tab[1]))]
        REF = [(100, .4), (100, .4), (150, .5), (200, .4), (300, .5), (200, .4), (200, .6), (300, .6), (500, .6), (750, .7), (1000, .7)]
        def light(g, m):   # Duruş ve rehber hesaplayıcısıyla aynı kural: oran eşikleri, düşük U₀ en az 2. düzey
            L = [g[f'L{i}'] for i in range(12) if f'L{i}' in g]; e, u = REF[m['area'][0]]; o = round(sum(L) / len(L) / e, 6); return [o]
        tek, cok = (lambda n: [R.randrange(n)]), (lambda n, p=.25: [i for i in range(n) if R.random() < p])
        girdi = {'kim19': lambda: ({'n': R.randint(1, 3000), 'kg': R.randint(6, 90) / 2, 'pw': R.choice([0, 3, 5, 7, 9, 10, 13, 15, 18, 20])}, {'hd': tek(3), 'or': tek(3), 'un': cok(10), **{f'ek{q}{h}': cok(1) for q in range(4) for h in 'as'}}),
                 'kimpp': lambda: ({R.choice(['dist', 'dur']): R.randint(1, 600), 'kg': R.randint(10, 1500), 'veh': R.randint(1, 10)}, {'way': tek(5), 'egim': cok(3), 'ck': cok(6), 'ar': cok(4), 'pos': tek(3), 'or': tek(3), 'iki': cok(1)}),
                 'niosh': lambda: ({'kg': R.randint(1, 40), 'H': R.randint(15, 66), 'V': R.randint(0, 180), 'D': R.randint(0, 178), 'A': R.randint(0, 140), 'F': R.choice([.2, .5, *range(1, 17)])}, {'cp': tek(3), 'dur': tek(3)}),
                 'noise': lambda: ({q + str(i): v for i in range(R.randint(1, 8)) for q, v in (('L', R.randint(60, 110)), ('T', R.randint(1, 16) / 4))}, {}),
                 'heat': lambda: ({'tnw': R.randint(150, 320) / 10, 'tg': R.randint(200, 500) / 10, 'ta': R.randint(200, 400) / 10}, {'env': tek(2), 'M': tek(5), 'acc': tek(2)}),
                 'light': lambda: ({f'L{i}': R.randint(20, 1500) for i in R.sample(range(12), R.randint(1, 12))}, {'area': tek(11), 'gun': tek(2)})}
        for k, f in (('kim19', kim19), ('kimpp', kimpp), ('niosh', niosh), ('noise', noise), ('heat', heat), ('light', light)):
            wb = ac(EK[k][0]); ws = wb.worksheets[0]; H = HUCRE[EK[k][0]]; bek = {}
            for q in range(60):
                g, m = girdi[k](); y = wb.copy_worksheet(ws); y.title = f'k{q}'; bek[y.title] = f(g, m)
                for a, v in g.items(): y[H['c']['g' + a]] = v
                for a, L in m.items():
                    for i in L: y[H['m'][a][i]] = '●'
            b = self.ac_hesapla(wb)
            for x, d in bek.items():
                for h, v in zip({'kim19': ('cSm', 'cSf'), 'kimpp': ('cSm', 'cSf'), 'niosh': ('cLI',), 'noise': ('clex',), 'heat': ('cF',), 'light': ('cO',)}[k], d):
                    s = b[x][H['c'][h]].value; self.assertTrue(s == v if isinstance(v, str) or isinstance(s, str) else abs(s - v) < (.051 if k.startswith('kim') and abs(v * 20 - round(v * 20)) < 1e-6 else 1e-6), f'{k} {x} {h}: {s} != {v}')


if __name__ == '__main__':
    unittest.main()
