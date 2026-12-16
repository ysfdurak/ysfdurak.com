"""Rehberlerden indirilen formlar: public/dosya/*.xlsx ve *.pdf (REBA, NIOSH TR/EN; Fine-Kinney TR).

Tablolar public/js/hesaplayicilar.js'teki çekirdekten okunur; form, sayfa hesaplayıcısı ve rehber aynı tabloyu kullanır.
Formül sonuçları LibreOffice ile hesaplanıp dosyaya yazılır: yeniden hesaplamayan görüntüleyicide (telefon, önizleme) de görünür.
Çalıştırma: python3 scripts/rehber_formlari.py   (openpyxl, playwright + Chromium, node, LibreOffice ister)
"""
import json, re, subprocess, tempfile, zipfile
from xml.sax.saxutils import escape
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter as H
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright

KOK = Path(__file__).resolve().parent.parent
CIKTI = KOK / 'public/dosya'
T = json.loads(subprocess.check_output(['node', '-e', "require('vm').runInThisContext(require('fs').readFileSync('public/js/hesaplayicilar.js','utf8'));const{REBA_A,REBA_B,REBA_C,NIOSH_FM}=YsfHesap;console.log(JSON.stringify({A:REBA_A,B:REBA_B,C:REBA_C,FM:NIOSH_FM}))"], cwd=KOK))

KOYU, ACIK, GIRDI = PatternFill('solid', fgColor='12304A'), PatternFill('solid', fgColor='E8F1F8'), PatternFill('solid', fgColor='FFF7D6')
INCE = Side(style='thin', color='B8C4CE'); CERCEVE = Border(INCE, INCE, INCE, INCE)
RISK = {'d': 'C6EFCE', 'o': 'FFEB9C', 'y': 'F8CBAD'}

def yaz(ws, h, v, kalin=False, dolgu=None, girdi=False, bicim=None, orta=False, renk='000000', boy=11, cerceve=True):
    c = ws[h]; c.value = v; c.font = Font(name='Calibri', bold=kalin, color=renk, size=boy)
    if girdi: c.fill = GIRDI; c.protection = Protection(locked=False)
    elif dolgu: c.fill = dolgu
    if bicim: c.number_format = bicim
    c.alignment = Alignment(horizontal='center' if orta else None, vertical='center', wrap_text=True)
    if cerceve: c.border = CERCEVE
    return c
def ust(ws, baslik, alt, son):
    yaz(ws, 'A1', baslik, True, boy=15, cerceve=False); ws.merge_cells(f'A1:{son}1'); ws.row_dimensions[1].height = 24
    yaz(ws, 'A2', alt, renk='5A6772', boy=10, cerceve=False); ws.merge_cells(f'A2:{son}2'); ws.row_dimensions[2].height = 32
def baski(ws, yatay=False):
    ws.page_setup.paperSize = 9; ws.page_setup.orientation = 'landscape' if yatay else 'portrait'
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.sheet_view.showGridLines = False
def risk_rengi(ws, aralik, ilk, kurallar):
    for k, f in kurallar: ws.conditional_formatting.add(aralik, FormulaRule(formula=[f.replace('#', ilk)], fill=PatternFill('solid', bgColor=RISK[k]), stopIfTrue=True))

def sonuclu_kaydet(wb, yol):
    """Kaydet, LibreOffice ile hesaplat, sonuçları aynı dosyanın formül hücrelerine <v> olarak yaz (biçim openpyxl'inki kalır)."""
    wb.save(yol)
    with tempfile.TemporaryDirectory() as g:
        subprocess.run(['soffice', f'-env:UserInstallation=file://{g}/profil', '--headless', '--convert-to', 'xlsx', '--outdir', f'{g}/c', str(yol)], check=True, capture_output=True, timeout=180)
        deger = load_workbook(f'{g}/c/{yol.name}', data_only=True)
    with zipfile.ZipFile(yol) as z: parca = [(i, z.read(i)) for i in z.infolist()]
    for k, (i, veri) in enumerate(parca):
        m = re.fullmatch(r'xl/worksheets/sheet(\d+)\.xml', i.filename)
        if not m: continue
        ws = deger[wb.sheetnames[int(m[1]) - 1]]
        def isle(x):
            v = ws[x[1]].value; oz = re.sub(r' t="\w+"', '', x[2])
            if isinstance(v, str) and v.startswith('#'): raise ValueError(f'{yol.name} {ws.title}!{x[1]}: {v}')
            return f'<c r="{x[1]}"{oz} t="str">{x[3]}<v>{escape(v or "")}</v></c>' if v is None or isinstance(v, str) else f'<c r="{x[1]}"{oz}>{x[3]}<v>{v!r}</v></c>'
        parca[k] = (i, re.sub(r'<c r="([A-Z]+\d+)"([^>]*)>(<f>.*?</f>)<v\s*/?>(?:</v>)?</c>', isle, veri.decode('utf-8')).encode('utf-8'))
    with zipfile.ZipFile(yol, 'w', zipfile.ZIP_DEFLATED) as z:
        for i, veri in parca: z.writestr(i, veri)
def eksik(aralik, n, dolu, en):
    """Form yarım doluysa boş bırakma: kaç hücrenin eksik olduğunu yaz. dolu: formla 0 olarak gelen hücre sayısı."""
    return f'IF(COUNT({aralik})={dolu},"",{'"empty cells: "' if en else '"boş hücre: "'}&({n}-COUNT({aralik})))'

# ---------- REBA ----------
def reba_xlsx(dil):
    en = dil == 'en'; D = lambda t, e: e if en else t
    alanlar = [
        (D('Gövde', 'Trunk'), D('1 dik · 2: 0–20° · 3: 20–60° öne ya da 20°+ arkaya · 4: 60°+ öne', '1 upright · 2: 0–20° · 3: 20–60° forward or 20°+ back · 4: 60°+ forward'), 1, 4, 3, 2),
        (D('Gövde dönük / yana eğik', 'Trunk twisted / side-bent'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Boyun', 'Neck'), D('1: 0–20° öne · 2: 20°+ öne ya da arkaya herhangi bir eğilme', '1: 0–20° forward · 2: 20°+ forward or any extension'), 1, 2, 2, 1),
        (D('Boyun dönük / yana eğik', 'Neck twisted / side-bent'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Bacaklar', 'Legs'), D('1 iki ayakta, yürüyor, oturuyor · 2 tek ayak ya da dengesiz', '1 both legs, walking, sitting · 2 one leg or unstable'), 1, 2, 1, 1),
        (D('Diz bükülmesi', 'Knee flexion'), D('0: 30° altı · 1: 30–60° · 2: 60°+ (oturmuyorsa)', '0: under 30° · 1: 30–60° · 2: 60°+ (not sitting)'), 0, 2, 1, 0),
        (D('Yük', 'Load'), D('0: 5 kg altı · 1: 5–10 kg · 2: 10 kg üstü', '0: under 5 kg · 1: 5–10 kg · 2: over 10 kg'), 0, 2, 2, 2),
        (D('Ani yük / darbe', 'Shock / rapid force'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Üst kol', 'Upper arm'), D('1: ±20° · 2: 20°+ geri ya da 20–45° ileri · 3: 45–90° · 4: 90°+', '1: ±20° · 2: 20°+ back or 20–45° forward · 3: 45–90° · 4: 90°+'), 1, 4, 3, 2),
        (D('Kol yana açık / dönük', 'Arm abducted / rotated'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Omuz kalkık', 'Shoulder raised'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Kol destekli / yaslanmış', 'Arm supported / leaning'), D('0 hayır · 1 evet (puanı 1 azaltır)', '0 no · 1 yes (lowers the score by 1)'), 0, 1, 0, 0),
        (D('Ön kol', 'Forearm'), D('1: 60–100° · 2: 60° altı ya da 100° üstü', '1: 60–100° · 2: under 60° or over 100°'), 1, 2, 2, 1),
        (D('Bilek', 'Wrist'), D('1: 0–15° · 2: 15°+', '1: 0–15° · 2: 15°+'), 1, 2, 2, 1),
        (D('Bilek yana kırık / dönük', 'Wrist deviated / twisted'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Kavrama', 'Coupling'), D('0 iyi · 1 orta · 2 kötü · 3 kabul edilemez', '0 good · 1 fair · 2 poor · 3 unacceptable'), 0, 3, 1, 1),
        (D('1 dk’dan uzun sabit bölge', 'Body part static over 1 min'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0),
        (D('Dakikada 4+ küçük tekrar', 'Small repeats over 4 / min'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 1, 1),
        (D('Hızlı büyük değişim / dengesiz zemin', 'Rapid large changes / unstable base'), D('0 hayır · 1 evet', '0 no · 1 yes'), 0, 1, 0, 0)]
    evet_hayir = [a[2:4] == (0, 1) for a in alanlar]
    wb = Workbook(); tab = D('Tablolar', 'Tables')
    def sayfa(ws, dolu):
        ust(ws, D('REBA değerlendirme formu', 'REBA assessment worksheet'), D('Sarı hücrelere puanı yaz; skor kendiliğinden hesaplanır. Evet/hayır satırları 0 (hayır) ile gelir. Aynı işi önlemden sonra bir daha puanla.', 'Type the scores in the yellow cells; the result is calculated. The yes/no rows start at 0 (no). Score the job again after the fix.'), 'D')
        for i, (e, v) in enumerate([(D('İş / istasyon', 'Job / station'), D('Alçak paletten koli alma', 'Picking a carton from a low pallet')), (D('Değerlendiren / tarih', 'Assessor / date'), '')]):
            yaz(ws, f'A{3+i}', e, True, ACIK); yaz(ws, f'B{3+i}', v if dolu else None, girdi=True); ws.merge_cells(f'B{3+i}:D{3+i}')
        for h, b in zip('ABCD', [D('Ne puanlanıyor?', 'Item'), D('Puan seçenekleri', 'Score options'), D('Önce', 'Before'), D('Sonra', 'After')]): yaz(ws, f'{h}5', b, True, KOYU, renk='FFFFFF', orta=h in 'CD')
        for i, (ad, sec, en_az, en_cok, o, s) in enumerate(alanlar):
            r = 6 + i; yaz(ws, f'A{r}', ad, True); yaz(ws, f'B{r}', sec, boy=10)
            dv = DataValidation(type='whole', operator='between', formula1=str(en_az), formula2=str(en_cok), allow_blank=True, showErrorMessage=True, errorTitle='REBA', error=D(f'{en_az} ile {en_cok} arasında bir tam sayı yaz.', f'Enter a whole number from {en_az} to {en_cok}.')); ws.add_data_validation(dv)
            for h, v in (('C', o), ('D', s)): yaz(ws, f'{h}{r}', v if dolu else 0 if evet_hayir[i] else None, girdi=True, orta=True); dv.add(f'{h}{r}')
            ws.row_dimensions[r].height = 30
        r0 = 6 + len(alanlar); n = len(alanlar)
        satir = [
            (D('Tablo A', 'Table A'), lambda h: f"INDEX({tab}!$B$4:$M$8,MIN(5,{h}6+{h}7),(MIN(3,{h}8+{h}9)-1)*4+{h}10+{h}11)"),
            (D('Skor A (+ yük)', 'Score A (+ load)'), lambda h: f'{h}{r0}+{h}12+{h}13'),
            (D('Tablo B', 'Table B'), lambda h: f"INDEX({tab}!$B$13:$G$18,MAX(1,MIN(6,{h}14+{h}15+{h}16-{h}17)),({h}18-1)*3+MIN(3,{h}19+{h}20))"),
            (D('Skor B (+ kavrama)', 'Score B (+ coupling)'), lambda h: f'{h}{r0+2}+{h}21'),
            (D('Tablo C', 'Table C'), lambda h: f"INDEX({tab}!$B$23:$M$34,{h}{r0+1},{h}{r0+3})"),
            (D('REBA skoru (+ aktivite)', 'REBA score (+ activity)'), lambda h: f'{h}{r0+4}+{h}22+{h}23+{h}24'),
            (D('Risk düzeyi', 'Risk level'), lambda h: 'IF({0}<=1,"{1}",IF({0}<=3,"{2}",IF({0}<=7,"{3}",IF({0}<=10,"{4}","{5}"))))'.format(f'{h}{r0+5}', *D(['Önemsiz', 'Düşük', 'Orta', 'Yüksek', 'Çok yüksek'], ['Negligible', 'Low', 'Medium', 'High', 'Very high'])))]
        for i, (ad, f) in enumerate(satir):
            r = r0 + i; yaz(ws, f'A{r}', ad, True, ACIK); yaz(ws, f'B{r}', D('hesaplanır', 'calculated'), dolgu=ACIK, boy=10, renk='5A6772')
            for h in 'CD': yaz(ws, f'{h}{r}', f'=IF(COUNT({h}6:{h}{5+n})<{n},{eksik(f"{h}6:{h}{5+n}", n, sum(evet_hayir), en) if i == 6 else chr(34) * 2},{f(h)})', i >= 5, ACIK, orta=True)
        risk_rengi(ws, f'C{r0+5}:D{r0+6}', f'C${r0+5}', [('d', 'AND(ISNUMBER(#),#<=3)'), ('o', 'AND(ISNUMBER(#),#<=7)'), ('y', 'ISNUMBER(#)')])
        r = r0 + 8; yaz(ws, f'A{r}', D('Kaynak: Hignett ve McAtamney (2000). Form: ysfdurak.com/tr/rehber/reba-nasil-hesaplanir', 'Source: Hignett and McAtamney (2000). Form: ysfdurak.com/en/guides/reba-assessment'), boy=9, renk='5A6772', cerceve=False); ws.merge_cells(f'A{r}:D{r}')
        for h, g in zip('ABCD', (30, 62, 12, 12)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'A6'; baski(ws)
    a = wb.active; a.title = D('REBA formu', 'REBA form'); sayfa(a, False)
    sayfa(wb.create_sheet(D('Örnek', 'Example')), True)
    t = wb.create_sheet(tab); t['A1'] = D('Tablo A: satır gövde (1–5), sütun boyun 1–3 × bacak 1–4', 'Table A: rows trunk (1–5), columns neck 1–3 × legs 1–4')
    for n in range(3):
        for l in range(4):
            yaz(t, f'{H(2+n*4+l)}3', D(f'Boyun {n+1} / {l+1}', f'Neck {n+1} / {l+1}'), True, ACIK, boy=9, orta=True)
            for g in range(5): yaz(t, f'{H(2+n*4+l)}{4+g}', T['A'][n][g][l], orta=True)
    for g in range(5): yaz(t, f'A{4+g}', g + 1, True, ACIK, orta=True)
    t['A10'] = D('Tablo B: satır üst kol (1–6), sütun ön kol 1–2 × bilek 1–3', 'Table B: rows upper arm (1–6), columns forearm 1–2 × wrist 1–3')
    for f in range(2):
        for w in range(3):
            yaz(t, f'{H(2+f*3+w)}12', D(f'Ön kol {f+1} / {w+1}', f'Forearm {f+1} / {w+1}'), True, ACIK, boy=9, orta=True)
            for u in range(6): yaz(t, f'{H(2+f*3+w)}{13+u}', T['B'][f][u][w], orta=True)
    for u in range(6): yaz(t, f'A{13+u}', u + 1, True, ACIK, orta=True)
    t['A20'] = D('Tablo C: satır Skor A (1–12), sütun Skor B (1–12)', 'Table C: rows Score A (1–12), columns Score B (1–12)')
    for b in range(12):
        yaz(t, f'{H(2+b)}22', b + 1, True, ACIK, orta=True); yaz(t, f'A{23+b}', b + 1, True, ACIK, orta=True)
        for k in range(12): yaz(t, f'{H(2+b)}{23+k}', T['C'][k][b], orta=True)
    for h in ('A1', 'A10', 'A20'): t[h].font = Font(bold=True)
    for i in range(2, 14): t.column_dimensions[H(i)].width = 11
    t.column_dimensions['A'].width = 8; baski(t)
    sonuclu_kaydet(wb, CIKTI / D('reba-formu.xlsx', 'reba-worksheet.xlsx'))

# ---------- NIOSH ----------
def niosh_xlsx(dil):
    en = dil == 'en'; D = lambda t, e: e if en else t
    wb = Workbook(); tab = D('Sıklık', 'Frequency'); ref = f"'{tab}'"
    alanlar = [(D('Yük (kg)', 'Load (kg)'), D('Kaldırılan nesnenin ağırlığı', 'Weight of the object (1 lb = 0.45 kg)'), 12, 12), (D('H · Yatay mesafe (cm)', 'H · Horizontal distance (cm)'), D('Ayak bileklerinin ortasından ellerin ortasına', 'Midpoint of the ankles to the hands (1 in = 2.54 cm)'), 40, 30), (D('V · El yüksekliği (cm)', 'V · Hand height (cm)'), D('Ellerin yerden yüksekliği, kaldırmanın başında', 'Hands above the floor at the origin'), 15, 72), (D('D · Dikey mesafe (cm)', 'D · Vertical travel (cm)'), D('Başlangıç ile varış yüksekliği farkı', 'Difference between origin and destination height'), 60, 25), (D('A · Dönme (°)', 'A · Twist (°)'), D('Gövdenin dönme açısı', 'Trunk twist angle'), 30, 0), (D('Kaldırma / dakika', 'Lifts per minute'), D('Listeden seç (0,2 = 5 dakikada bir)', 'Pick from the list (0.2 = once every 5 min)'), 4, 4), (D('Süre', 'Duration'), D('1: 1 saate kadar (ardından sürenin 1,2 katı toparlanma) · 2: 1–2 saat (0,3 katı) · 3: 2–8 saat; toparlanma yoksa 3', '1: up to 1 hour (then recovery of 1.2 × that time) · 2: 1–2 hours (0.3 ×) · 3: 2–8 hours; without recovery use 3'), 2, 2), (D('Kavrama', 'Coupling'), D('1 iyi · 2 orta · 3 kötü', '1 good · 2 fair · 3 poor'), 2, 2)]
    def sayfa(ws, dolu):
        ust(ws, D('NIOSH kaldırma denklemi formu', 'NIOSH lifting equation worksheet'), D('Sarı hücreleri doldur; önerilen ağırlık sınırı (RWL) ve kaldırma indeksi (LI) hesaplanır.', 'Fill in the yellow cells; the recommended weight limit (RWL) and lifting index (LI) are calculated.'), 'D')
        yaz(ws, 'A3', D('İş / istasyon', 'Job / station'), True, ACIK); yaz(ws, 'B3', D('Alçak paletten konveyöre koli', 'Low pallet to conveyor') if dolu else None, girdi=True); ws.merge_cells('B3:D3')
        yaz(ws, 'A4', D('Değerlendiren / tarih', 'Assessor / date'), True, ACIK); yaz(ws, 'B4', None, girdi=True); ws.merge_cells('B4:D4')
        for h, b in zip('ABCD', [D('Ölçü', 'Measurement'), D('Nasıl alınır?', 'How to take it'), D('Önce', 'Before'), D('Sonra', 'After')]): yaz(ws, f'{h}5', b, True, KOYU, renk='FFFFFF', orta=h in 'CD')
        sinir = [('decimal', 0.1, 200), ('decimal', 0, 200), ('decimal', 0, 250), ('decimal', 0, 250), ('decimal', 0, 180), None, ('whole', 1, 3), ('whole', 1, 3)]
        for i, (ad, nasil, o, s) in enumerate(alanlar):
            r = 6 + i; yaz(ws, f'A{r}', ad, True); yaz(ws, f'B{r}', nasil, boy=10); ws.row_dimensions[r].height = 44 if i == 6 else 18
            dv = DataValidation(type='list', formula1=f'{ref}!$A$4:$A$21', allow_blank=True) if sinir[i] is None else DataValidation(type=sinir[i][0], operator='between', formula1=str(sinir[i][1]), formula2=str(sinir[i][2]), allow_blank=True)
            dv.showErrorMessage = True; ws.add_data_validation(dv)
            for h, v in (('C', o), ('D', s)): yaz(ws, f'{h}{r}', v if dolu else None, girdi=True, orta=True); dv.add(f'{h}{r}')
        f = [('HM', lambda h: f'IF({h}7<=25,1,IF({h}7>63,0,25/{h}7))'), ('VM', lambda h: f'IF({h}8>175,0,1-0.003*ABS({h}8-75))'), ('DM', lambda h: f'IF({h}9<=25,1,IF({h}9>175,0,0.82+4.5/{h}9))'), ('AM', lambda h: f'IF({h}10>135,0,1-0.0032*{h}10)'),
             ('FM', lambda h: f'INDEX({ref}!$B$4:$G$21,MATCH({h}11,{ref}!$A$4:$A$21,0),({h}12-1)*2+IF({h}8>=75,2,1))'), ('CM', lambda h: f'IF({h}13=1,1,IF({h}13=2,IF({h}8<75,0.95,1),0.9))'),
             ('RWL (kg)', lambda h: f'23*{h}14*{h}15*{h}16*{h}17*{h}18*{h}19'), ('LI', lambda h: f'IF({h}20=0,"∞",{h}6/{h}20)'),
             (D('Yorum', 'Reading'), lambda h: 'IF({0}="∞","{5}",IF({0}<=1,"{1}",IF({0}<=2,"{2}",IF({0}<=3,"{3}","{4}"))))'.format(f'{h}21', *D(['Kabul edilebilir', 'İyileştirme önerilir', 'İyileştirme gerekli', 'Yeniden tasarla', 'Sınır dışı'], ['Acceptable', 'Improvement advised', 'Improvement needed', 'Redesign', 'Out of range'])))]
        acik = D(['Yatay çarpan', 'Dikey çarpan', 'Mesafe çarpanı', 'Dönme çarpanı', 'Sıklık çarpanı', 'Kavrama çarpanı', '23 × HM × VM × DM × AM × FM × CM', 'Yük ÷ RWL', 'En küçük çarpan, önce düzeltilecek koşuldur'], ['Horizontal multiplier', 'Vertical multiplier', 'Distance multiplier', 'Asymmetry multiplier', 'Frequency multiplier', 'Coupling multiplier', '23 × HM × VM × DM × AM × FM × CM', 'Load ÷ RWL', 'The smallest multiplier is the condition to fix first'])
        for i, (ad, g) in enumerate(f):
            r = 14 + i; yaz(ws, f'A{r}', ad, True, ACIK); yaz(ws, f'B{r}', acik[i], dolgu=ACIK, boy=10)
            for h in 'CD': yaz(ws, f'{h}{r}', f'=IF(COUNT({h}6:{h}13)<8,{eksik(f"{h}6:{h}13", 8, 0, en) if i == 8 else chr(34) * 2},{g(h)})', i >= 6, ACIK, orta=True, bicim='0.0' if i == 6 else '0.00' if i > 6 else '0.000')
        risk_rengi(ws, 'C21:D22', 'C$21', [('y', '#="∞"'), ('d', 'AND(ISNUMBER(#),#<=1)'), ('o', 'AND(ISNUMBER(#),#<=3)'), ('y', 'ISNUMBER(#)')])
        yaz(ws, 'A24', D('Kaynak: NIOSH 94-110 (Waters ve ark., 1994). Form: ysfdurak.com/tr/rehber/niosh-kaldirma-denklemi', 'Source: NIOSH 94-110 (Waters et al., 1994). Form: ysfdurak.com/en/guides/niosh-lifting-equation'), boy=9, renk='5A6772', cerceve=False); ws.merge_cells('A24:D24')
        for h, g in zip('ABCD', (28, 50, 20, 20)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'A6'; baski(ws)
    a = wb.active; a.title = D('NIOSH formu', 'NIOSH form'); sayfa(a, False); sayfa(wb.create_sheet(D('Örnek', 'Example')), True)
    t = wb.create_sheet(tab); t['A1'] = D('Sıklık çarpanı (FM): süre ve el yüksekliğine göre', 'Frequency multiplier (FM) by duration and hand height'); t['A1'].font = Font(bold=True)
    for i, b in enumerate([D('Kaldırma/dk', 'Lifts/min')] + [f'{s} · V {v} 75' for s in D(['≤1 sa', '1–2 sa', '2–8 sa'], ['≤1 h', '1–2 h', '2–8 h']) for v in ('<', '≥')]): yaz(t, f'{H(1+i)}3', b, True, ACIK, orta=True); t.column_dimensions[H(1+i)].width = 15
    for i, r in enumerate(T['FM'] + [[16, 0, 0, 0, 0, 0, 0]]):
        for k, v in enumerate(r): yaz(t, f'{H(1+k)}{4+i}', v, k == 0, orta=True, bicim='0.00' if k else None)
    t['A23'] = D('16 = dakikada 15’ten fazla', '16 = more than 15 a minute'); baski(t)
    sonuclu_kaydet(wb, CIKTI / D('niosh-formu.xlsx', 'niosh-worksheet.xlsx'))

# ---------- Fine-Kinney ----------
OLAS = [(0.2, 'Hemen hemen imkânsız'), (0.5, 'Zayıf ihtimal'), (1, 'Oldukça düşük ihtimal'), (3, 'Nadir ama olabilir'), (6, 'Kuvvetle muhtemel'), (10, 'Çok kuvvetli ihtimal')]
FREK = [(0.5, 'Yılda bir ya da daha az'), (1, 'Yılda birkaç kez'), (2, 'Ayda bir'), (3, 'Haftada bir'), (6, 'Günde bir ya da birkaç kez'), (10, 'Sürekli, saatte birden fazla')]
SIDD = [(1, 'Önemsiz, ilk yardım'), (3, 'Hafif, iş günü kaybı yok'), (7, 'Önemli, iş günü kaybı'), (15, 'Ciddi, uzun tedavi'), (40, 'Ölüm'), (100, 'Birden fazla ölüm')]
SINIF = [('20’den az', 'Önemsiz', 'Mevcut kontroller sürdürülür'), ('20 ve üzeri, 70’ten az', 'Olası', 'Gözetim altında tut, önlem planla'), ('70 ve üzeri, 200’den az', 'Önemli', 'Planlı önlem al'), ('200 ve üzeri, 400’den az', 'Yüksek', 'Kısa sürede önlem al'), ('400 ve üzeri', 'Tolerans gösterilemez', 'Hemen önlem al, gerekirse işi durdur')]
FK_ORNEK = [['Ana koridor', 'Forklift ile yayanın aynı koridoru kullanması', 'Çarpma, ölüm', 3, 6, 40, 'Fiziksel bariyerli yaya yolu, ayna, mavi ışık', 'Vardiya amiri', None, 0.5, 6, 40], ['Toplama', 'Alçak paletten 12 kg koli alma', 'Bel rahatsızlığı', 6, 10, 7, 'Palet yükseltici, saatlik rotasyon', 'Süreç sorumlusu', None, 1, 6, 7]]
def fk_xlsx():
    wb = Workbook()
    def sayfa(ws, veri, n):
        ust(ws, 'Fine-Kinney risk değerlendirme tablosu', 'Sarı hücreleri doldur; O, F ve Ş puanını listeden seç. Risk puanı ve sınıfı hesaplanır. Örnekler ve eşikler işyerine göre gözden geçirilmelidir.', 'Q')
        b = ['No', 'Bölüm / faaliyet', 'Tehlike', 'Olası sonuç', 'O', 'F', 'Ş', 'Risk', 'Sınıf', 'Önlem', 'Sorumlu', 'Termin', 'O', 'F', 'Ş', 'Kalan risk', 'Kalan sınıf']
        for h, g in (('E3', 'Önlemden önce'), ('M3', 'Önlemden sonra')): yaz(ws, h, g, True, ACIK, orta=True)
        ws.merge_cells('E3:I3'); ws.merge_cells('M3:Q3')
        yaz(ws, 'A3', 'İşyeri / ekip / tarih', True, ACIK, boy=10); ws.merge_cells('A3:B3'); yaz(ws, 'C3', None, girdi=True); ws.merge_cells('C3:D3'); ws.row_dimensions[3].height = 20
        for i, x in enumerate(b): yaz(ws, f'{H(i+1)}4', x, True, KOYU, renk='FFFFFF', orta=True)
        son = 4 + n
        for h, a in (('E', 'A'), ('F', 'D'), ('G', 'G')):
            dv = DataValidation(type='list', formula1=f'Puanlar!${a}$4:${a}$9', allow_blank=True, showErrorMessage=True, error='Puanı listeden seç.'); ws.add_data_validation(dv)
            dv.add(f'{h}5:{h}{son}'); dv.add(f'{chr(ord(h)+8)}5:{chr(ord(h)+8)}{son}')
        for i in range(n):
            r = 5 + i; v = veri[i] if i < len(veri) else [None] * 12
            yaz(ws, f'A{r}', i + 1, orta=True)
            for h, x in zip('BCDEFGJKLMNO', v): yaz(ws, f'{h}{r}', x, girdi=True, orta=h in 'EFGLMNO', bicim='dd.mm.yyyy' if h == 'L' else None, boy=10)
            yaz(ws, f'H{r}', f'=IF(COUNT(E{r}:G{r})<3,"",E{r}*F{r}*G{r})', True, ACIK, orta=True)
            for h, rs, ilk, sn in (('I', 'H', 'E', 'G'), ('Q', 'P', 'M', 'O')): yaz(ws, f'{h}{r}', f'=IF({rs}{r}="",IF(COUNT({ilk}{r}:{sn}{r})=0,"","puan eksik"),IF({rs}{r}<20,"Önemsiz",IF({rs}{r}<70,"Olası",IF({rs}{r}<200,"Önemli",IF({rs}{r}<400,"Yüksek","Tolerans gösterilemez")))))', dolgu=ACIK, orta=True, boy=10)
            yaz(ws, f'P{r}', f'=IF(COUNT(M{r}:O{r})<3,"",M{r}*N{r}*O{r})', True, ACIK, orta=True); ws.row_dimensions[r].height = 34
        for a, ilk in ((f'H5:I{son}', '$H5'), (f'P5:Q{son}', '$P5')): risk_rengi(ws, a, ilk, [('d', 'AND(ISNUMBER(#),#<70)'), ('o', 'AND(ISNUMBER(#),#<200)'), ('y', 'ISNUMBER(#)')])
        for h, g in zip('ABCDEFGHIJKLMNOPQ', (5, 18, 32, 22, 6, 6, 6, 9, 15, 34, 16, 12, 6, 6, 6, 9, 15)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'C5'; ws.print_title_rows = '3:4'; baski(ws, True)
    a = wb.active; a.title = 'Risk tablosu'; sayfa(a, [], 40); sayfa(wb.create_sheet('Örnek'), FK_ORNEK, 2)
    p = wb.create_sheet('Puanlar'); p['A1'] = 'Puan tabloları ve risk sınıfları'; p['A1'].font = Font(bold=True, size=13)
    for h, ad, l in (('A', 'Olasılık (O)', OLAS), ('D', 'Frekans (F)', FREK), ('G', 'Şiddet (Ş)', SIDD)):
        h2 = chr(ord(h) + 1); yaz(p, f'{h}3', ad, True, KOYU, renk='FFFFFF'); yaz(p, f'{h2}3', 'Anlamı', True, KOYU, renk='FFFFFF')
        for i, (v, m) in enumerate(l): yaz(p, f'{h}{4+i}', v, True, orta=True); yaz(p, f'{h2}{4+i}', m)
        p.column_dimensions[h].width = 24 if h == 'A' else 14; p.column_dimensions[h2].width = 30
    for i, x in enumerate(('Risk puanı', 'Sınıf', None, 'Ne yapılmalı?')):
        if x: yaz(p, f'{"ABCD"[i]}12', x, True, KOYU, renk='FFFFFF')
    for i, (a1, b1, c1) in enumerate(SINIF): yaz(p, f'A{13+i}', a1, True); yaz(p, f'B{13+i}', b1); yaz(p, f'D{13+i}', c1); p.merge_cells(f'D{13+i}:E{13+i}')
    p['A20'] = 'Yöntem: Fine (1971), Kinney ve Wiruth (1976). Form: ysfdurak.com/tr/rehber/fine-kinney-risk-analizi'; baski(p, True)
    sonuclu_kaydet(wb, CIKTI / 'fine-kinney-tablosu.xlsx')

# ---------- PDF (elle doldurmak için) ----------
CSS = """@page{size:A4;margin:11mm 12mm}*{box-sizing:border-box}body{font:9.6pt/1.3 'DejaVu Sans','Liberation Sans',sans-serif;color:#14212c;margin:0}h1{font-size:15pt;margin:0 0 2mm}h2{font-size:10.5pt;margin:3mm 0 1mm;color:#12304a}
.ust{display:grid;grid-template-columns:2fr 1fr 1fr;gap:3mm;margin-bottom:2mm}.ust div{border-bottom:1px solid #8796a3;height:8mm;font-size:8pt;color:#51606c}table{border-collapse:collapse;width:100%}td,th{border:1px solid #9fb0bd;padding:1mm 1.6mm;font-size:8.4pt;text-align:left}th{background:#e8f1f8}
.k{width:14mm;background:#fff9e3}.s td,.s th{text-align:center;padding:.55mm;font-size:7.8pt}.iki{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.formul{border:1.5px solid #12304a;padding:2mm 3mm;margin:2mm 0;font-size:10pt}.dip{margin-top:3mm;font-size:7.6pt;color:#51606c}.kb{height:9.5mm}"""
def sk(bas, satir, sinif='s'): return f'<table class="{sinif}">' + (('<tr>' + ''.join(f'<th{o}>{x}</th>' for x, o in bas) + '</tr>') if bas else '') + ''.join('<tr>' + ''.join(f'<{"th" if i == 0 else "td"}>{x}</{"th" if i == 0 else "td"}>' for i, x in enumerate(r)) + '</tr>' for r in satir) + '</table>'
def ust_h(D): return '<div class="ust">' + ''.join(f'<div>{x}</div>' for x in (D('İş / istasyon', 'Job / station'), D('Değerlendiren', 'Assessor'), D('Tarih', 'Date'))) + '</div>'
def giris(D, l, b=None, ad=None): return '<table><tr><th>' + (ad or D('Bölge', 'Item')) + '</th><th>' + (b or D('Puan seçenekleri', 'Score options')) + '</th><th class="k">' + (D('Değer', 'Value') if b else D('Puan', 'Score')) + '</th></tr>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="k"></td></tr>' for a, b in l) + '</table>'
def reba_html(D):
    A = giris(D, [(D('Gövde', 'Trunk'), D('1 dik · 2: 0–20° · 3: 20–60° öne, 20°+ arkaya · 4: 60°+ öne · +1 dönük/yana eğik', '1 upright · 2: 0–20° · 3: 20–60° forward, 20°+ back · 4: 60°+ forward · +1 twisted/side-bent')), (D('Boyun', 'Neck'), D('1: 0–20° öne · 2: 20°+ öne ya da arkaya herhangi bir eğilme · +1 dönük/yana eğik', '1: 0–20° forward · 2: 20°+ forward or any extension · +1 twisted/side-bent')), (D('Bacaklar', 'Legs'), D('1 iki ayakta · 2 tek ayak/dengesiz · +1 diz 30–60° · +2 diz 60°+', '1 both legs · 2 one leg/unstable · +1 knees 30–60° · +2 knees 60°+')), (D('Yük', 'Load'), D('0: 5 kg altı · 1: 5–10 kg · 2: 10 kg üstü · +1 ani yük', '0: under 5 kg · 1: 5–10 kg · 2: over 10 kg · +1 shock'))])
    B = giris(D, [(D('Üst kol', 'Upper arm'), D('1: ±20° · 2: 20°+ geri, 20–45° ileri · 3: 45–90° · 4: 90°+ · +1 yana açık/dönük · +1 omuz kalkık · −1 destekli', '1: ±20° · 2: 20°+ back, 20–45° forward · 3: 45–90° · 4: 90°+ · +1 abducted/rotated · +1 shoulder raised · −1 supported')), (D('Ön kol', 'Forearm'), D('1: 60–100° · 2: 60° altı ya da 100° üstü', '1: 60–100° · 2: under 60° or over 100°')), (D('Bilek', 'Wrist'), D('1: 0–15° · 2: 15°+ · +1 yana kırık/dönük', '1: 0–15° · 2: 15°+ · +1 deviated/twisted')), (D('Kavrama', 'Coupling'), D('0 iyi · 1 orta · 2 kötü · 3 kabul edilemez', '0 good · 1 fair · 2 poor · 3 unacceptable')), (D('Aktivite', 'Activity'), D('+1 sabit 1 dk+ · +1 dakikada 4+ tekrar · +1 hızlı değişim/dengesiz', '+1 static over 1 min · +1 over 4 repeats/min · +1 rapid change/unstable'))])
    tA = sk([(D('Gövde', 'Trunk'), '')] + [(D('Boyun ', 'Neck ') + str(n), ' colspan=4') for n in (1, 2, 3)], [[D('Bacak', 'Legs')] + [1, 2, 3, 4] * 3] + [[g + 1] + [T['A'][n][g][l] for n in range(3) for l in range(4)] for g in range(5)])
    tB = sk([(D('Üst kol', 'Upper arm'), '')] + [(D('Ön kol ', 'Forearm ') + str(n), ' colspan=3') for n in (1, 2)], [[D('Bilek', 'Wrist')] + [1, 2, 3] * 2] + [[u + 1] + [T['B'][f][u][w] for f in range(2) for w in range(3)] for u in range(6)])
    tC = sk([('A \\ B', '')] + [(i, '') for i in range(1, 13)], [[a + 1] + T['C'][a] for a in range(12)])
    return f"<h1>{D('REBA değerlendirme formu', 'REBA assessment worksheet')}</h1>{ust_h(D)}<h2>{D('Grup A ve yük', 'Group A and load')}</h2>{A}<h2>{D('Grup B, kavrama ve aktivite', 'Group B, coupling and activity')}</h2>{B}<div class='iki'><div><h2>{D('Tablo A', 'Table A')}</h2>{tA}</div><div><h2>{D('Tablo B', 'Table B')}</h2>{tB}</div></div><h2>{D('Tablo C (satır Skor A, sütun Skor B)', 'Table C (rows Score A, columns Score B)')}</h2>{tC}<div class='formul'>{D('Tablo A ____ + yük ____ = <b>Skor A ____</b> &nbsp; Tablo B ____ + kavrama ____ = <b>Skor B ____</b><br>Tablo C ____ + aktivite ____ = <b>REBA ____</b>', 'Table A ____ + load ____ = <b>Score A ____</b> &nbsp; Table B ____ + coupling ____ = <b>Score B ____</b><br>Table C ____ + activity ____ = <b>REBA ____</b>')}</div><b>{D('1 önemsiz · 2–3 düşük · 4–7 orta · 8–10 yüksek · 11–15 çok yüksek risk', '1 negligible · 2–3 low · 4–7 medium · 8–10 high · 11–15 very high risk')}</b><div class='dip'>{D('Hignett ve McAtamney (2000). Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/reba-nasil-hesaplanir', 'Hignett and McAtamney (2000). Worked example and calculator: ysfdurak.com/en/guides/reba-assessment')}</div>"
def niosh_html(D):
    v = lambda x: f'{x:.2f}' if not D('1', '') else f'{x:.2f}'.replace('.', ',')
    n = lambda x: str(x) if not D('1', '') else str(x).replace('.', ',')
    G = giris(D, [(D('Yük', 'Load'), 'kg'), ('H', D('Yatay mesafe, cm: ayak bileklerinin ortasından ellere', 'Horizontal distance, cm: midpoint of the ankles to the hands')), ('V', D('Ellerin yerden yüksekliği, cm', 'Hand height above the floor, cm')), ('D', D('Başlangıç ile varış yüksekliği farkı, cm', 'Vertical travel, cm')), ('A', D('Gövdenin dönme açısı, °', 'Trunk twist angle, °')), ('F', D('Dakikadaki kaldırma ve toplam süre. 1 saate kadar sınıfı ardından sürenin 1,2 katı, 1–2 saat sınıfı 0,3 katı toparlanma ister; yoksa 2–8 saat', 'Lifts per minute and total duration. The up-to-1-hour class needs recovery of 1.2 × that time afterwards, the 1–2 hour class 0.3 ×; otherwise use 2–8 hours')), (D('Kavrama', 'Coupling'), D('iyi / orta / kötü', 'good / fair / poor'))], D('Nasıl alınır?', 'How to take it'), D('Ölçü', 'Measurement'))
    C = giris(D, [('HM', D('25 ÷ H (H 25’ten azsa 1; 63’ten fazlaysa 0)', '25 ÷ H (1 if H is under 25; 0 if over 63)')), ('VM', D('1 − 0,003 × |V − 75| (V 175’ten fazlaysa 0)', '1 − 0.003 × |V − 75| (0 if V is over 175)')), ('DM', D('0,82 + 4,5 ÷ D (D 25’ten azsa 1; 175’ten fazlaysa 0)', '0.82 + 4.5 ÷ D (1 if D is under 25; 0 if over 175)')), ('AM', D('1 − 0,0032 × A (A 135’ten fazlaysa 0)', '1 − 0.0032 × A (0 if A is over 135)')), ('FM', D('aşağıdaki tablodan', 'from the table below')), ('CM', D('iyi 1 · orta 0,95 (V ≥ 75 ise 1) · kötü 0,90', 'good 1 · fair 0.95 (1 if V ≥ 75) · poor 0.90'))], D('Hesap', 'Calculation'), D('Çarpan', 'Multiplier'))
    F = sk([(D('Kaldırma/dk', 'Lifts/min'), ' rowspan=2')] + [(x, ' colspan=2') for x in D(['1 saate kadar', '1–2 saat', '2–8 saat'], ['Up to 1 hour', '1–2 hours', '2–8 hours'])], []).replace('</table>', '<tr>' + '<th>V &lt; 75</th><th>V ≥ 75</th>' * 3 + '</tr>' + ''.join('<tr><th>' + (D('≤ ', '≤ ') if r[0] == 0.2 else '') + n(r[0]) + '</th>' + ''.join(f'<td>{v(x)}</td>' for x in r[1:]) + '</tr>' for r in T['FM']) + '</table>')
    return f"<h1>{D('NIOSH kaldırma denklemi formu', 'NIOSH lifting equation worksheet')}</h1>{ust_h(D)}<h2>{D('1. Ölçüler (kaldırmanın başladığı noktada)', '1. Measurements (at the origin of the lift)')}</h2>{G}<h2>{D('2. Çarpanlar', '2. Multipliers')}</h2>{C}<div class='formul'>RWL = 23 × HM ____ × VM ____ × DM ____ × AM ____ × FM ____ × CM ____ = <b>____ kg</b><br>LI = {D('Yük', 'Load')} ____ ÷ RWL ____ = <b>____</b></div><h2>{D('Sıklık çarpanı (FM)', 'Frequency multiplier (FM)')}</h2>{F}<p><b>{D('LI 1 ve altı: çoğu çalışan için kabul edilebilir · 1–2: iyileştirme önerilir · 2–3: iyileştirme gerekli · 3 üstü: işi yeniden tasarla', 'LI 1 or less: acceptable for most workers · 1–2: improvement recommended · 2–3: improvement needed · over 3: redesign the task')}</b></p><div class='dip'>{D('NIOSH 94-110 (Waters ve ark., 1994). Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/niosh-kaldirma-denklemi', 'NIOSH 94-110 (Waters et al., 1994). Worked example and calculator: ysfdurak.com/en/guides/niosh-lifting-equation')}</div>"
def fk_html():
    tr = lambda x: str(x).replace('.', ',')
    p = lambda ad, l: f'<div><h2>{ad}</h2>' + sk([], [[tr(v), m] for v, m in l], '') + '</div>'
    s = '<table><tr>' + ''.join(f'<th>{x}</th>' for x in ('No', 'Bölüm / faaliyet', 'Tehlike ve olası sonuç', 'O', 'F', 'Ş', 'Risk', 'Önlem', 'Sorumlu / termin', 'Kalan risk')) + '</tr>' + ''.join(f'<tr class="kb"><td>{i}</td><td style="width:32mm"></td><td style="width:62mm"></td><td style="width:11mm"></td><td style="width:11mm"></td><td style="width:11mm"></td><td style="width:15mm"></td><td style="width:60mm"></td><td style="width:30mm"></td><td></td></tr>' for i in range(1, 9)) + '</table>'
    return f"<h1>Fine-Kinney risk değerlendirme tablosu</h1><div class='ust'><div>İşyeri / bölüm</div><div>Değerlendirme ekibi</div><div>Tarih</div></div>{s}<div style='display:grid;grid-template-columns:1fr 1fr 1fr 1.3fr;gap:3mm'>{p('Olasılık (O)', OLAS)}{p('Frekans (F)', FREK)}{p('Şiddet (Ş)', SIDD)}<div><h2>Risk = O × F × Ş</h2>{sk([], [[a, b, c] for a, b, c in SINIF], '')}</div></div><div class='dip'>Fine (1971), Kinney ve Wiruth (1976). Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/fine-kinney-risk-analizi</div>"
def pdfler():
    tr, en = (lambda t, e: t), (lambda t, e: e)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); s = b.new_page()
        for ad, h, dil, yatay in (('reba-formu', reba_html(tr), 'tr', 0), ('reba-worksheet', reba_html(en), 'en', 0), ('niosh-formu', niosh_html(tr), 'tr', 0), ('niosh-worksheet', niosh_html(en), 'en', 0), ('fine-kinney-tablosu', fk_html(), 'tr', 1)):
            baslik = h.split('<h1>')[1].split('</h1>')[0]
            s.set_content(f"<!doctype html><html lang='{dil}'><head><title>{baslik} | Yusuf Durak</title><style>{CSS.replace('size:A4', 'size:A4 landscape') if yatay else CSS}</style></head><body>{h}</body></html>")
            s.pdf(path=str(CIKTI / f'{ad}.pdf'), prefer_css_page_size=True, print_background=True, tagged=True)
        b.close()

if __name__ == '__main__':
    CIKTI.mkdir(parents=True, exist_ok=True)
    for d in ('tr', 'en'): reba_xlsx(d); niosh_xlsx(d)
    fk_xlsx(); pdfler()
    for f in sorted(CIKTI.iterdir()): print(f.name, f.stat().st_size)
