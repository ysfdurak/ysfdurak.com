"""Rehberlerden indirilen formlar: public/dosya/*.xlsx ve *.pdf (NIOSH ve Fine-Kinney, TR/EN).

REBA, RULA, OWAS ve ROSA Duruş'un kendi formudur (rehber_formlari_durus.py); gürültü ve WBGT rehber_formlari_ergo.py'de.

Tablolar public/js/hesaplayicilar.js'teki çekirdekten okunur; form, sayfa hesaplayıcısı ve rehber aynı tabloyu kullanır.
Formül sonuçları LibreOffice ile hesaplanıp dosyaya yazılır: yeniden hesaplamayan görüntüleyicide (telefon, önizleme) de görünür.
Çalıştırma: python3 scripts/rehber_formlari.py   (openpyxl, playwright + Chromium, node, LibreOffice ister)
"""
import json, re, subprocess, tempfile, zipfile
from xml.sax.saxutils import escape, unescape
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter as H
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright

KOK = Path(__file__).resolve().parent.parent
CIKTI = KOK / 'public/dosya'
T = json.loads(subprocess.check_output(['node', '-e', "require('vm').runInThisContext(require('fs').readFileSync('public/js/hesaplayicilar.js','utf8'));const{NIOSH_FM}=YsfHesap;console.log(JSON.stringify({FM:NIOSH_FM}))"], cwd=KOK))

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
    wb.save(yol); sonucla(yol)
def sonucla(yol):
    """Kaydet, LibreOffice ile hesaplat, sonuçları aynı dosyanın formül hücrelerine <v> olarak yaz (biçim openpyxl'inki kalır)."""
    with tempfile.TemporaryDirectory() as g:
        subprocess.run(['soffice', f'-env:UserInstallation=file://{g}/profil', '--headless', '--convert-to', 'xlsx', '--outdir', f'{g}/c', str(yol)], check=True, capture_output=True, timeout=180)
        deger = load_workbook(f'{g}/c/{yol.name}', data_only=True)
    with zipfile.ZipFile(yol) as z:
        parca = [(i, z.read(i)) for i in z.infolist()]
        # Dosya numarası sayfa sırası değildir (sonradan eklenen sayfa öne alınmış olabilir): ad, ilişki kaydından bulunur
        hedef = {m[1]: m[2] for x in re.findall(r'<Relationship [^>]*>', z.read('xl/_rels/workbook.xml.rels').decode()) for m in [(0, re.search(r' Id="([^"]+)"', x)[1], re.search(r' Target="([^"]+)"', x)[1].split('/')[-1])]}
        adlar = {hedef[re.search(r'r:id="([^"]+)"', x)[1]]: unescape(re.search(r' name="([^"]+)"', x)[1]) for x in re.findall(r'<sheet [^>]*>', z.read('xl/workbook.xml').decode())}
    for k, (i, veri) in enumerate(parca):
        m = re.fullmatch(r'xl/worksheets/sheet(\d+)\.xml', i.filename)
        if not m: continue
        ws = deger[adlar[i.filename.split('/')[-1]]]
        def isle(x):
            v = ws[x[1]].value; oz = re.sub(r' t="\w+"', '', x[2])
            if isinstance(v, str) and v.startswith('#'): raise ValueError(f'{yol.name} {ws.title}!{x[1]}: {v}')
            return f'<c r="{x[1]}"{oz} t="str">{x[3]}<v>{escape(v or "")}</v></c>' if v is None or isinstance(v, str) else f'<c r="{x[1]}"{oz}>{x[3]}<v>{v!r}</v></c>'
        parca[k] = (i, re.sub(r'<c r="([A-Z]+\d+)"([^>]*)>(<f>[^<]*</f>)(?:<v\s*/>|<v>[^<]*</v>)?</c>', isle, veri.decode('utf-8')).encode('utf-8'))
    with zipfile.ZipFile(yol, 'w', zipfile.ZIP_DEFLATED) as z:
        for i, veri in parca: z.writestr(i, veri)
def eksik(aralik, n, dolu, en):
    """Form yarım doluysa boş bırakma: kaç hücrenin eksik olduğunu yaz. dolu: formla 0 olarak gelen hücre sayısı."""
    return f'IF(COUNT({aralik})={dolu},"",{'"empty cells: "' if en else '"boş hücre: "'}&({n}-COUNT({aralik})))'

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
FK_EN = {
    'OLAS': [(0.2, 'Practically impossible'), (0.5, 'Conceivable but very unlikely'), (1, 'Very unlikely'), (3, 'Unusual but possible'), (6, 'Quite possible'), (10, 'Almost certain, to be expected')],
    'FREK': [(0.5, 'Once a year or less'), (1, 'A few times a year'), (2, 'Monthly'), (3, 'Weekly'), (6, 'Once or a few times a day'), (10, 'Continuous, more than hourly')],
    'SIDD': [(1, 'Minor, first aid'), (3, 'Slight, no lost days'), (7, 'Serious, lost days'), (15, 'Very serious, long treatment'), (40, 'One death'), (100, 'Several deaths')],
    'SINIF': [('Under 20', 'Acceptable', 'Keep the existing controls'), ('20 to under 70', 'Possible', 'Watch it and plan controls'), ('70 to under 200', 'Substantial', 'Take planned action'), ('200 to under 400', 'High', 'Act soon'), ('400 or more', 'Very high', 'Act now; stop the work if needed')],
    'ORNEK': [['Main aisle', 'Forklifts and pedestrians share the aisle', 'Collision, death', 3, 6, 40, 'Walkway with a physical barrier, mirrors, blue lights', 'Shift supervisor', None, 0.5, 6, 40], ['Picking', 'Lifting 12 kg cartons from a low pallet', 'Back injury', 6, 10, 7, 'Pallet raiser, hourly rotation', 'Process owner', None, 1, 6, 7]]}
FK_TR = {'OLAS': OLAS, 'FREK': FREK, 'SIDD': SIDD, 'SINIF': SINIF, 'ORNEK': FK_ORNEK}
def fk_xlsx(dil):
    en = dil == 'en'; D = lambda t, e: e if en else t; V = FK_EN if en else FK_TR; puan = D('Puanlar', 'Scales')
    wb = Workbook()
    def sayfa(ws, veri, n):
        ust(ws, D('Fine-Kinney risk değerlendirme tablosu', 'Fine-Kinney risk assessment table'), D('Sarı hücreleri doldur; O, F ve Ş puanını listeden seç. Risk puanı ve sınıfı hesaplanır. Örnekler ve eşikler işyerine göre gözden geçirilmelidir.', 'Fill in the yellow cells and pick P, F and S from the lists. The risk score and class are calculated. Review the examples and limits for your own workplace.'), 'Q')
        b = D(['No', 'Bölüm / faaliyet', 'Tehlike', 'Olası sonuç', 'O', 'F', 'Ş', 'Risk', 'Sınıf', 'Önlem', 'Sorumlu', 'Termin', 'O', 'F', 'Ş', 'Kalan risk', 'Kalan sınıf'], ['No.', 'Area / activity', 'Hazard', 'Possible outcome', 'P', 'F', 'S', 'Risk', 'Class', 'Control', 'Owner', 'Due', 'P', 'F', 'S', 'Residual risk', 'Residual class'])
        for h, g in (('E3', D('Önlemden önce', 'Before controls')), ('M3', D('Önlemden sonra', 'After controls'))): yaz(ws, h, g, True, ACIK, orta=True)
        ws.merge_cells('E3:I3'); ws.merge_cells('M3:Q3')
        yaz(ws, 'A3', D('İşyeri / ekip / tarih', 'Site / team / date'), True, ACIK, boy=10); ws.merge_cells('A3:B3'); yaz(ws, 'C3', None, girdi=True); ws.merge_cells('C3:D3'); ws.row_dimensions[3].height = 20
        for i, x in enumerate(b): yaz(ws, f'{H(i+1)}4', x, True, KOYU, renk='FFFFFF', orta=True)
        son = 4 + n
        for h, a in (('E', 'A'), ('F', 'D'), ('G', 'G')):
            dv = DataValidation(type='list', formula1=f'{puan}!${a}$4:${a}$9', allow_blank=True, showErrorMessage=True, error=D('Puanı listeden seç.', 'Pick a score from the list.')); ws.add_data_validation(dv)
            dv.add(f'{h}5:{h}{son}'); dv.add(f'{chr(ord(h)+8)}5:{chr(ord(h)+8)}{son}')
        for i in range(n):
            r = 5 + i; v = veri[i] if i < len(veri) else [None] * 12
            yaz(ws, f'A{r}', i + 1, orta=True)
            for h, x in zip('BCDEFGJKLMNO', v): yaz(ws, f'{h}{r}', x, girdi=True, orta=h in 'EFGLMNO', bicim='dd.mm.yyyy' if h == 'L' else None, boy=10)
            yaz(ws, f'H{r}', f'=IF(COUNT(E{r}:G{r})<3,"",E{r}*F{r}*G{r})', True, ACIK, orta=True)
            for h, rs, ilk, sn in (('I', 'H', 'E', 'G'), ('Q', 'P', 'M', 'O')): yaz(ws, f'{h}{r}', f'=IF({rs}{r}="",IF(COUNT({ilk}{r}:{sn}{r})=0,"","{D("puan eksik", "score missing")}"),IF({rs}{r}<20,"{V["SINIF"][0][1]}",IF({rs}{r}<70,"{V["SINIF"][1][1]}",IF({rs}{r}<200,"{V["SINIF"][2][1]}",IF({rs}{r}<400,"{V["SINIF"][3][1]}","{V["SINIF"][4][1]}")))))', dolgu=ACIK, orta=True, boy=10)
            yaz(ws, f'P{r}', f'=IF(COUNT(M{r}:O{r})<3,"",M{r}*N{r}*O{r})', True, ACIK, orta=True); ws.row_dimensions[r].height = 34
        for a, ilk in ((f'H5:I{son}', '$H5'), (f'P5:Q{son}', '$P5')): risk_rengi(ws, a, ilk, [('d', 'AND(ISNUMBER(#),#<70)'), ('o', 'AND(ISNUMBER(#),#<200)'), ('y', 'ISNUMBER(#)')])
        for h, g in zip('ABCDEFGHIJKLMNOPQ', (5, 18, 32, 22, 6, 6, 6, 9, 15, 34, 16, 12, 6, 6, 6, 9, 15)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'C5'; ws.print_title_rows = '3:4'; baski(ws, True)
    a = wb.active; a.title = D('Risk tablosu', 'Risk table'); sayfa(a, [], 40); sayfa(wb.create_sheet(D('Örnek', 'Example')), V['ORNEK'], 2)
    p = wb.create_sheet(puan); p['A1'] = D('Puan tabloları ve risk sınıfları', 'Scales and risk classes'); p['A1'].font = Font(bold=True, size=13)
    for h, ad, l in (('A', D('Olasılık (O)', 'Probability (P)'), V['OLAS']), ('D', D('Frekans (F)', 'Frequency (F)'), V['FREK']), ('G', D('Şiddet (Ş)', 'Severity (S)'), V['SIDD'])):
        h2 = chr(ord(h) + 1); yaz(p, f'{h}3', ad, True, KOYU, renk='FFFFFF'); yaz(p, f'{h2}3', D('Anlamı', 'Meaning'), True, KOYU, renk='FFFFFF')
        for i, (v, m) in enumerate(l): yaz(p, f'{h}{4+i}', v, True, orta=True); yaz(p, f'{h2}{4+i}', m)
        p.column_dimensions[h].width = 24 if h == 'A' else 14; p.column_dimensions[h2].width = 30
    for i, x in enumerate(D(('Risk puanı', 'Sınıf', None, 'Ne yapılmalı?'), ('Risk score', 'Class', None, 'What to do'))):
        if x: yaz(p, f'{"ABCD"[i]}12', x, True, KOYU, renk='FFFFFF')
    for i, (a1, b1, c1) in enumerate(V['SINIF']): yaz(p, f'A{13+i}', a1, True); yaz(p, f'B{13+i}', b1); yaz(p, f'D{13+i}', c1); p.merge_cells(f'D{13+i}:E{13+i}')
    p['A20'] = D('Yöntem: Fine (1971), Kinney ve Wiruth (1976). Form: ysfdurak.com/tr/rehber/fine-kinney-risk-analizi', 'Method: Fine (1971), Kinney and Wiruth (1976). Form: ysfdurak.com/en/guides/fine-kinney-risk-assessment'); baski(p, True)
    sonuclu_kaydet(wb, CIKTI / D('fine-kinney-tablosu.xlsx', 'fine-kinney-worksheet.xlsx'))

# ---------- PDF (elle doldurmak için) ----------
CSS = """@page{size:A4;margin:11mm 12mm}*{box-sizing:border-box}body{font:9.6pt/1.3 'DejaVu Sans','Liberation Sans',sans-serif;color:#14212c;margin:0}h1{font-size:15pt;margin:0 0 2mm}h2{font-size:10.5pt;margin:3mm 0 1mm;color:#12304a}
.ust{display:grid;grid-template-columns:2fr 1fr 1fr;gap:3mm;margin-bottom:2mm}.ust div{border-bottom:1px solid #8796a3;height:8mm;font-size:8pt;color:#51606c}table{border-collapse:collapse;width:100%}td,th{border:1px solid #9fb0bd;padding:1mm 1.6mm;font-size:8.4pt;text-align:left}th{background:#e8f1f8}
.k{width:14mm;background:#fff9e3}.s td,.s th{text-align:center;padding:.55mm;font-size:7.8pt}.iki{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.formul{border:1.5px solid #12304a;padding:2mm 3mm;margin:2mm 0;font-size:10pt}.dip{margin-top:3mm;font-size:7.6pt;color:#51606c}.kb{height:9.5mm}"""
def sk(bas, satir, sinif='s'): return f'<table class="{sinif}">' + (('<tr>' + ''.join(f'<th{o}>{x}</th>' for x, o in bas) + '</tr>') if bas else '') + ''.join('<tr>' + ''.join(f'<{"th" if i == 0 else "td"}>{x}</{"th" if i == 0 else "td"}>' for i, x in enumerate(r)) + '</tr>' for r in satir) + '</table>'
def ust_h(D): return '<div class="ust">' + ''.join(f'<div>{x}</div>' for x in (D('İş / istasyon', 'Job / station'), D('Değerlendiren', 'Assessor'), D('Tarih', 'Date'))) + '</div>'
def giris(D, l, b=None, ad=None): return '<table><tr><th>' + (ad or D('Bölge', 'Item')) + '</th><th>' + (b or D('Puan seçenekleri', 'Score options')) + '</th><th class="k">' + (D('Değer', 'Value') if b else D('Puan', 'Score')) + '</th></tr>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="k"></td></tr>' for a, b in l) + '</table>'
def niosh_html(D):
    v = lambda x: f'{x:.2f}' if not D('1', '') else f'{x:.2f}'.replace('.', ',')
    n = lambda x: str(x) if not D('1', '') else str(x).replace('.', ',')
    G = giris(D, [(D('Yük', 'Load'), 'kg'), ('H', D('Yatay mesafe, cm: ayak bileklerinin ortasından ellere', 'Horizontal distance, cm: midpoint of the ankles to the hands')), ('V', D('Ellerin yerden yüksekliği, cm', 'Hand height above the floor, cm')), ('D', D('Başlangıç ile varış yüksekliği farkı, cm', 'Vertical travel, cm')), ('A', D('Gövdenin dönme açısı, °', 'Trunk twist angle, °')), ('F', D('Dakikadaki kaldırma ve toplam süre. 1 saate kadar sınıfı ardından sürenin 1,2 katı, 1–2 saat sınıfı 0,3 katı toparlanma ister; yoksa 2–8 saat', 'Lifts per minute and total duration. The up-to-1-hour class needs recovery of 1.2 × that time afterwards, the 1–2 hour class 0.3 ×; otherwise use 2–8 hours')), (D('Kavrama', 'Coupling'), D('iyi / orta / kötü', 'good / fair / poor'))], D('Nasıl alınır?', 'How to take it'), D('Ölçü', 'Measurement'))
    C = giris(D, [('HM', D('25 ÷ H (H 25’ten azsa 1; 63’ten fazlaysa 0)', '25 ÷ H (1 if H is under 25; 0 if over 63)')), ('VM', D('1 − 0,003 × |V − 75| (V 175’ten fazlaysa 0)', '1 − 0.003 × |V − 75| (0 if V is over 175)')), ('DM', D('0,82 + 4,5 ÷ D (D 25’ten azsa 1; 175’ten fazlaysa 0)', '0.82 + 4.5 ÷ D (1 if D is under 25; 0 if over 175)')), ('AM', D('1 − 0,0032 × A (A 135’ten fazlaysa 0)', '1 − 0.0032 × A (0 if A is over 135)')), ('FM', D('aşağıdaki tablodan', 'from the table below')), ('CM', D('iyi 1 · orta 0,95 (V ≥ 75 ise 1) · kötü 0,90', 'good 1 · fair 0.95 (1 if V ≥ 75) · poor 0.90'))], D('Hesap', 'Calculation'), D('Çarpan', 'Multiplier'))
    F = sk([(D('Kaldırma/dk', 'Lifts/min'), ' rowspan=2')] + [(x, ' colspan=2') for x in D(['1 saate kadar', '1–2 saat', '2–8 saat'], ['Up to 1 hour', '1–2 hours', '2–8 hours'])], []).replace('</table>', '<tr>' + '<th>V &lt; 75</th><th>V ≥ 75</th>' * 3 + '</tr>' + ''.join('<tr><th>' + (D('≤ ', '≤ ') if r[0] == 0.2 else '') + n(r[0]) + '</th>' + ''.join(f'<td>{v(x)}</td>' for x in r[1:]) + '</tr>' for r in T['FM']) + '</table>')
    return f"<h1>{D('NIOSH kaldırma denklemi formu', 'NIOSH lifting equation worksheet')}</h1>{ust_h(D)}<h2>{D('1. Ölçüler (kaldırmanın başladığı noktada)', '1. Measurements (at the origin of the lift)')}</h2>{G}<h2>{D('2. Çarpanlar', '2. Multipliers')}</h2>{C}<div class='formul'>RWL = 23 × HM ____ × VM ____ × DM ____ × AM ____ × FM ____ × CM ____ = <b>____ kg</b><br>LI = {D('Yük', 'Load')} ____ ÷ RWL ____ = <b>____</b></div><h2>{D('Sıklık çarpanı (FM)', 'Frequency multiplier (FM)')}</h2>{F}<p><b>{D('LI 1 ve altı: çoğu çalışan için kabul edilebilir · 1–2: iyileştirme önerilir · 2–3: iyileştirme gerekli · 3 üstü: işi yeniden tasarla', 'LI 1 or less: acceptable for most workers · 1–2: improvement recommended · 2–3: improvement needed · over 3: redesign the task')}</b></p><div class='dip'>{D('NIOSH 94-110 (Waters ve ark., 1994). Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/niosh-kaldirma-denklemi', 'NIOSH 94-110 (Waters et al., 1994). Worked example and calculator: ysfdurak.com/en/guides/niosh-lifting-equation')}</div>"
def fk_html(D):
    V = D(FK_TR, FK_EN); n = lambda x: D(str(x).replace('.', ','), str(x))
    p = lambda ad, l: f'<div><h2>{ad}</h2>' + sk([], [[n(v), m] for v, m in l], '') + '</div>'
    s = '<table><tr>' + ''.join(f'<th>{x}</th>' for x in D(('No', 'Bölüm / faaliyet', 'Tehlike ve olası sonuç', 'O', 'F', 'Ş', 'Risk', 'Önlem', 'Sorumlu / termin', 'Kalan risk'), ('No.', 'Area / activity', 'Hazard and possible outcome', 'P', 'F', 'S', 'Risk', 'Control', 'Owner / due', 'Residual risk'))) + '</tr>' + ''.join(f'<tr class="kb"><td>{i}</td><td style="width:32mm"></td><td style="width:62mm"></td><td style="width:11mm"></td><td style="width:11mm"></td><td style="width:11mm"></td><td style="width:15mm"></td><td style="width:60mm"></td><td style="width:30mm"></td><td></td></tr>' for i in range(1, 9)) + '</table>'
    return f"<h1>{D('Fine-Kinney risk değerlendirme tablosu', 'Fine-Kinney risk assessment table')}</h1><div class='ust'>{''.join(f'<div>{x}</div>' for x in D(('İşyeri / bölüm', 'Değerlendirme ekibi', 'Tarih'), ('Site / department', 'Assessment team', 'Date')))}</div>{s}<div style='display:grid;grid-template-columns:1fr 1fr 1fr 1.3fr;gap:3mm'>{p(D('Olasılık (O)', 'Probability (P)'), V['OLAS'])}{p(D('Frekans (F)', 'Frequency (F)'), V['FREK'])}{p(D('Şiddet (Ş)', 'Severity (S)'), V['SIDD'])}<div><h2>{D('Risk = O × F × Ş', 'Risk = P × F × S')}</h2>{sk([], [[a, b, c] for a, b, c in V['SINIF']], '')}</div></div><div class='dip'>{D('Fine (1971), Kinney ve Wiruth (1976). Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/fine-kinney-risk-analizi', 'Fine (1971), Kinney and Wiruth (1976). Worked examples: ysfdurak.com/en/guides/fine-kinney-risk-assessment')}</div>"
def pdfler():
    tr, en = (lambda t, e: t), (lambda t, e: e)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); s = b.new_page()
        for ad, h, dil, yatay in (('niosh-formu', niosh_html(tr), 'tr', 0), ('niosh-worksheet', niosh_html(en), 'en', 0), ('fine-kinney-tablosu', fk_html(tr), 'tr', 1), ('fine-kinney-worksheet', fk_html(en), 'en', 1)):
            baslik = h.split('<h1>')[1].split('</h1>')[0]
            s.set_content(f"<!doctype html><html lang='{dil}'><head><title>{baslik} | Yusuf Durak</title><style>{CSS.replace('size:A4', 'size:A4 landscape') if yatay else CSS}</style></head><body>{h}</body></html>")
            s.pdf(path=str(CIKTI / f'{ad}.pdf'), prefer_css_page_size=True, print_background=True, tagged=True)
        b.close()

if __name__ == '__main__':
    CIKTI.mkdir(parents=True, exist_ok=True)
    for d in ('tr', 'en'): niosh_xlsx(d); fk_xlsx(d)
    pdfler()
    for f in sorted(CIKTI.iterdir()): print(f.name, f.stat().st_size)
