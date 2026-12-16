"""OWAS gözlem çizelgesi, gürültü ve WBGT formları (TR/EN): public/dosya/*.xlsx ve *.pdf.

OWAS tablosu Duruş'tan alınmıştır (scripts/veri/ergo-tablolar.json); örnekler rehber yazılarındaki örneklerdir.
Çalıştırma: python3 scripts/rehber_formlari_ergo.py   (rehber_formlari.py ile aynı gerekenler)
OWAS'ın tek duruşluk formu Duruş'tandır; gözlem çizelgesiyle rehber_formlari_durus.py birleştirir.
"""
import json
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as H
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright
from rehber_formlari import ACIK, CIKTI, CSS, KOK, KOYU, baski, risk_rengi, sk, sonuclu_kaydet, ust, ust_h, yaz

V = json.loads((KOK / 'scripts/veri/ergo-tablolar.json').read_text(encoding='utf-8'))
tr, en = (lambda t, e: t), (lambda t, e: e)

def dogrula(ws, hucre, en_az, en_cok, tur='whole', D=tr):
    dv = DataValidation(type=tur, operator='between', formula1=str(en_az), formula2=str(en_cok), allow_blank=True, showErrorMessage=True, errorTitle=D('Değer', 'Value'), error=D(f'{en_az} ile {en_cok} arasında bir değer yaz.', f'Enter a value from {en_az} to {en_cok}.'))
    ws.add_data_validation(dv); dv.add(hucre)

def tablo(t, r, baslik, sutun, satir, ilk=1):
    """Tablolar sayfasına başlıklı puan tablosu yazar; ilk veri satırını döndürür."""
    t[f'A{r}'] = baslik; t[f'A{r}'].font = Font(bold=True)
    for i, x in enumerate(sutun): yaz(t, f'{H(2 + i)}{r + 1}', x, True, ACIK, boy=9, orta=True)
    for i, s in enumerate(satir):
        yaz(t, f'A{r + 2 + i}', s[0], True, ACIK, boy=9, orta=True)
        for k, x in enumerate(s[1]): yaz(t, f'{H(2 + k)}{r + 2 + i}', x, orta=True)
    return r + 2

# ---------- OWAS ----------
OW_TR = [('Sırt', ['düz', 'eğik', 'dönük ya da yana eğik', 'eğik ve dönük']), ('Kollar', ['iki kol omuz altında', 'bir kol omuzda ya da üstünde', 'iki kol omuzda ya da üstünde']), ('Bacaklar', ['oturuyor', 'ayakta, iki bacak düz', 'ağırlık tek düz bacakta', 'ayakta, iki diz bükük', 'ağırlık tek bükük bacakta', 'diz çökmüş', 'yürüyor']), ('Yük', ['10 kg’dan az', '10–20 kg', '20 kg’dan fazla'])]
KAT_TR = ['Normal, önlem gerekmiyor', 'Hafif zararlı, yakın gelecekte düzelt', 'Belirgin zararlı, en kısa sürede düzelt', 'Çok zararlı, hemen düzelt']
OW_ORNEK_TR = [('08:10', 'Alçak paletten 12 kg koli alma', 2, 1, 4, 2), ('08:25', 'Palet yükselticiden alma', 1, 1, 2, 2), ('08:40', 'Üst raftan 8 kg koli indirme', 4, 2, 2, 1), ('08:55', '22 kg çuvalı yerden alıp yana bırakma', 4, 1, 4, 3), ('09:10', 'Koridorda yürüme', 1, 1, 7, 1), ('09:25', 'Etiket okuma, ayakta', 1, 1, 2, 1)]
OW_EN = [('Back', ['straight', 'bent', 'twisted or side-bent', 'bent and twisted']), ('Arms', ['both arms below shoulder level', 'one arm at or above shoulder level', 'both arms at or above shoulder level']), ('Legs', ['sitting', 'standing, both legs straight', 'weight on one straight leg', 'standing, both knees bent', 'weight on one bent leg', 'kneeling', 'walking']), ('Load', ['under 10 kg', '10–20 kg', 'over 20 kg'])]
KAT_EN = ['Normal, no action needed', 'Slightly harmful, correct in the near future', 'Distinctly harmful, correct as soon as possible', 'Extremely harmful, correct now']
OW_ORNEK_EN = [(s, a, *k) for (s, _, *k), a in zip(OW_ORNEK_TR, ['Lifting a 12 kg carton from a low pallet', 'Lifting from a pallet raiser', 'Taking an 8 kg carton from the top shelf', 'Lifting a 22 kg sack and putting it aside', 'Walking in the aisle', 'Reading a label, standing'])]
def owas_taban(D, yol):
    """Gözlem çizelgesi ve özet; Duruş'un tek duruşluk formu önüne eklenir."""
    OW, KAT, OW_ORNEK, TAB = D(OW_TR, OW_EN), D(KAT_TR, KAT_EN), D(OW_ORNEK_TR, OW_ORNEK_EN), D('Tablolar', 'Tables')
    wb = Workbook(); N = 50
    def sayfa(ws, veri, ozet):
        ust(ws, D('OWAS gözlem çizelgesi', 'OWAS observation sheet'), D('Belirli aralıklarla (ör. 30 saniyede ya da 5 dakikada bir) duruşa bak, dört kodu yaz. Kategori ve vardiya dağılımı hesaplanır.', 'Look at the posture at fixed intervals (e.g. every 30 seconds or 5 minutes) and enter the four codes. The category and the shift distribution are calculated.'), 'H')
        yaz(ws, 'A3', D('İş / istasyon / tarih', 'Job / station / date'), True, ACIK, boy=10); ws.merge_cells('A3:B3'); yaz(ws, 'C3', D('Koli toplama ve yerleştirme', 'Carton picking and putaway') if veri else None, girdi=True); ws.merge_cells('C3:H3')
        for h, b in zip('ABCDEFGH', D(['No', 'Saat', 'Ne yapıyor?', 'Sırt (1–4)', 'Kollar (1–3)', 'Bacak (1–7)', 'Yük (1–3)', 'Kategori'], ['No.', 'Time', 'Activity', 'Back (1–4)', 'Arms (1–3)', 'Legs (1–7)', 'Load (1–3)', 'Category'])): yaz(ws, f'{h}4', b, True, KOYU, renk='FFFFFF', orta=True, boy=10)
        for i in range(N):
            r = 5 + i; v = veri[i] if i < len(veri) else (None,) * 6; yaz(ws, f'A{r}', i + 1, orta=True, boy=10)
            for h, x in zip('BCDEFG', v): yaz(ws, f'{h}{r}', x, girdi=True, orta=h != 'C', boy=10)
            yaz(ws, f'H{r}', f'=IF(COUNT(D{r}:G{r})=0,"",IF(COUNT(D{r}:G{r})<4,"{D("eksik", "missing")}",INDEX({TAB}!$B$3:$V$14,(D{r}-1)*3+E{r},(F{r}-1)*3+G{r})))', True, ACIK, orta=True)
        for h, c in zip('DEFG', (4, 3, 7, 3)): dogrula(ws, f'{h}5:{h}{4+N}', 1, c, D=D)
        risk_rengi(ws, f'H5:H{4+N}', 'H5', [('d', '#=1'), ('o', '#=2'), ('y', 'AND(ISNUMBER(#),#>=3)')])
        for h, g in zip('ABCDEFGH', (6, 10, 40, 11, 12, 12, 11, 12)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'A5'; ws.print_title_rows = '4:4'; baski(ws)
        o = wb.create_sheet(ozet); q = f"'{ws.title}'"; say = f'COUNT({q}!$H$5:$H${4+N})'
        ust(o, D('Vardiya dağılımı', 'Shift distribution'), D('Gözlem sayfasından kendiliğinden hesaplanır. Önce kategori 3 ve 4’ün payına, sonra en sık görülen zorlayıcı koda bak.', 'Calculated from the observation sheet. Look first at the share of categories 3 and 4, then at the most frequent demanding code.'), 'D')
        yaz(o, 'A3', D('Gözlem sayısı', 'Observations'), True, ACIK); yaz(o, 'B3', f'={say}', True, ACIK, orta=True)
        for h, b in zip('ABCD', D(['Kategori', 'Gözlem', 'Pay', 'Ne yapılmalı?'], ['Category', 'Observations', 'Share', 'What to do'])): yaz(o, f'{h}5', b, True, KOYU, renk='FFFFFF')
        for k in range(4): r = 6 + k; yaz(o, f'A{r}', k + 1, True, orta=True); yaz(o, f'B{r}', f'=COUNTIF({q}!$H$5:$H${4+N},{k+1})', orta=True); yaz(o, f'C{r}', f'=IF($B$3=0,0,B{r}/$B$3)', True, orta=True, bicim='0%'); yaz(o, f'D{r}', KAT[k])
        r = 11
        for (ad, kod), h in zip(OW, 'DEFG'):
            for c, b in zip('ABCD', [ad, *D(('Gözlem', 'Pay', 'Kodun anlamı'), ('Observations', 'Share', 'Meaning'))]): yaz(o, f'{c}{r}', b, True, KOYU, renk='FFFFFF')
            for k, m in enumerate(kod): x = r + 1 + k; yaz(o, f'A{x}', k + 1, True, orta=True); yaz(o, f'B{x}', f'=COUNTIF({q}!${h}$5:${h}${4+N},{k+1})', orta=True); yaz(o, f'C{x}', f'=IF($B$3=0,0,B{x}/$B$3)', orta=True, bicim='0%'); yaz(o, f'D{x}', m)
            r += len(kod) + 2
        yaz(o, f'A{r}', D('Kaynak: Karhu, Kansi ve Kuorinka (1977). Form: ysfdurak.com/tr/rehber/owas-nedir', 'Source: Karhu, Kansi and Kuorinka (1977). Form: ysfdurak.com/en/guides/owas-method'), boy=9, renk='5A6772', cerceve=False); o.merge_cells(f'A{r}:D{r}')
        for h, g in zip('ABCD', (20, 12, 12, 46)): o.column_dimensions[h].width = g
        baski(o)
    a = wb.active; a.title = D('Gözlem', 'Observations'); sayfa(a, [], D('Özet', 'Summary')); sayfa(wb.create_sheet(D('Örnek gözlem', 'Example observations')), OW_ORNEK, D('Örnek özet', 'Example summary')); t = wb.create_sheet(TAB)
    tablo(t, 1, D('Eylem kategorisi: satır sırt / kollar, sütun bacak / yük', 'Action category: rows back / arms, columns legs / load'), [f'{b} / {y}' for b in range(1, 8) for y in (1, 2, 3)], [(f'{s+1} / {k+1}', [V['OWAS_T'][s][k][b][y] for b in range(7) for y in range(3)]) for s in range(4) for k in range(3)])
    t.column_dimensions['A'].width = 14; baski(t, True); wb.save(yol)

# ---------- Gürültü ----------
def gurultu_xlsx(D):
    wb = Workbook(); N = 8
    def sayfa(ws, veri):
        ust(ws, D('Günlük gürültü maruziyeti formu (LEX,8h)', 'Daily noise exposure worksheet (LEX,8h)'), D('Her ortam için ölçülen LAeq değerini ve orada geçen süreyi yaz. Günlük maruziyet, eylem düzeyi ve en büyük katkı hesaplanır.', 'Enter the measured LAeq for each area and the time spent there. The daily exposure, the action level and the largest contribution are calculated.'), 'G')
        yaz(ws, 'A3', D('İş / çalışan grubu / tarih', 'Job / group / date'), True, ACIK); yaz(ws, 'B3', D('Sorter alanı', 'Sorter area') if veri else None, girdi=True); ws.merge_cells('B3:G3')
        yaz(ws, 'A4', '', dolgu=ACIK)
        for h, b in (('B4', D('Önce', 'Before')), ('E4', D('Sonra', 'After'))): yaz(ws, h, b, True, ACIK, orta=True)
        ws.merge_cells('B4:D4'); ws.merge_cells('E4:G4')
        for h, b in zip('ABCDEFG', D(['Ortam / iş', 'LAeq, dB(A)', 'Süre, saat', 'Payı', 'LAeq, dB(A)', 'Süre, saat', 'Payı'], ['Area / task', 'LAeq, dB(A)', 'Time, h', 'Share', 'LAeq, dB(A)', 'Time, h', 'Share'])): yaz(ws, f'{h}5', b, True, KOYU, renk='FFFFFF', orta=h != 'A')
        son = 5 + N
        for i in range(N):
            r = 6 + i; v = veri[i] if i < len(veri) else (None,) * 5
            for h, x in zip('ABCEF', v): yaz(ws, f'{h}{r}', x, girdi=True, orta=h != 'A')
            for p, l, s in (('D', 'B', 'C'), ('G', 'E', 'F')): yaz(ws, f'{p}{r}', f'=IF(OR({l}{r}="",{s}{r}=""),"",{s}{r}*10^({l}{r}/10)/SUMPRODUCT({s}$6:{s}${son}*10^({l}$6:{l}${son}/10)))', dolgu=ACIK, orta=True, bicim='0%')
        for h, a, b in (('B', 0, 140), ('E', 0, 140), ('C', 0, 24), ('F', 0, 24)): dogrula(ws, f'{h}6:{h}{son}', a, b, 'decimal', D)
        r = son + 1
        for i, (ad, f, b) in enumerate([(D('Toplam süre, saat', 'Total time, h'), lambda l, s: f'=IF(COUNT({s}6:{s}{son})=0,"",SUM({s}6:{s}{son}))', '0.0'), ('LEX,8h, dB(A)', lambda l, s: f'=IF(COUNT({l}6:{l}{son})=0,"",IF(SUMPRODUCT(--(({l}6:{l}{son}="")<>({s}6:{s}{son}="")))>0,"{D("eksik satır var", "incomplete row")}",ROUND(10*LOG10(SUMPRODUCT({s}6:{s}{son}/8*10^({l}6:{l}{son}/10))),1)))', '0.0'),
            (D('Ne yapılmalı?', 'What to do'), lambda l, s: f'=IF(ISNUMBER({l}{r+1}),IF({l}{r+1}<80,"{D("Eylem değerinin altında", "Below the action values")}",IF({l}{r+1}<85,"{D("Alt eylem değeri aşıldı: koruyucu sağla, bilgilendir", "Lower action value exceeded: provide protection, inform")}",IF({l}{r+1}<=87,"{D("Üst eylem değeri aşıldı: önlem programı, koruyucu zorunlu", "Upper action value exceeded: control programme, protection mandatory")}","{D("Sınır değerin üstünde: hemen önlem", "Above the limit value: act now")}"))),"")', None)]):
            x = r + i; yaz(ws, f'A{x}', ad, True, ACIK); ws.row_dimensions[x].height = 46 if i == 2 else 20
            for l, s, e in (('B', 'C', 'D'), ('E', 'F', 'G')): yaz(ws, f'{l}{x}', f(l, s), i > 0, ACIK, orta=True, bicim=b); ws.merge_cells(f'{l}{x}:{e}{x}')
        risk_rengi(ws, f'B{r+1}:G{r+1}', f'B${r+1}', [('d', 'AND(ISNUMBER(#),#<80)'), ('o', 'AND(ISNUMBER(#),#<85)'), ('y', 'ISNUMBER(#)')])
        yaz(ws, f'A{r+4}', D('Eylem değerleri: 80 ve 85 dB(A); maruziyet sınır değeri 87 dB(A) (kulak koruyucunun etkisi dahil değerlendirilir). Darbeli gürültüde tepe değer ayrıca ölçülür. Yasal değerlendirme kalibre cihaz ister.', 'Action values 80 and 85 dB(A), exposure limit value 87 dB(A) including hearing protection (EU Directive 2003/10/EC). Check your own country’s limits. Measure the peak level separately for impulsive noise. Use a calibrated instrument.'), boy=9, renk='5A6772', cerceve=False); ws.merge_cells(f'A{r+4}:G{r+4}'); ws.row_dimensions[r+4].height = 38
        yaz(ws, f'A{r+5}', D('Form: ysfdurak.com/tr/rehber/gurultu-maruziyeti-hesaplama', 'Form: ysfdurak.com/en/guides/noise-exposure-calculation'), boy=9, renk='5A6772', cerceve=False); ws.merge_cells(f'A{r+5}:G{r+5}')
        for h, g in zip('ABCDEFG', (30, 13, 13, 10, 13, 13, 10)): ws.column_dimensions[h].width = g
        baski(ws)
    a = wb.active; a.title = D('Gürültü formu', 'Noise form'); sayfa(a, []); sayfa(wb.create_sheet(D('Örnek', 'Example')), [(D('Sorter besleme', 'Sorter induction'), 90, 3, 84, 1.5), (D('Paketleme', 'Packing'), 82, 3, 82, 4.5), (D('Mola ve ofis', 'Breaks and office'), 70, 2, 70, 2)]); sonuclu_kaydet(wb, CIKTI / D('gurultu-formu.xlsx', 'noise-worksheet.xlsx'))

# ---------- WBGT ----------
IS = [(115, 'Dinlenme: oturarak', 'Resting: sitting'), (180, 'Hafif: oturarak el işi, yavaş yürüme', 'Light: seated hand work, slow walking'), (300, 'Orta: sürekli kol-bacak işi, el arabası', 'Moderate: sustained arm and leg work, hand cart'), (415, 'Ağır: yoğun kol-gövde işi, ağır taşıma', 'Heavy: intense arm and trunk work, carrying'), (520, 'Çok ağır: merdiven, en yükseğe yakın tempo', 'Very heavy: stairs, near-maximum pace')]
def wbgt_xlsx(D, dosya):
    wb = Workbook()
    al = [('tnw', D('Doğal yaş termometre (°C)', 'Natural wet-bulb (°C)'), D('ıslak fitilli, doğal hava akımında', 'wetted wick, natural air flow'), 0, 60, 26, 26), ('tg', D('Glob termometre (°C)', 'Globe temperature (°C)'), D('150 mm siyah küre', '150 mm black globe'), 0, 120, 38, 32), ('g', D('Güneş altında mı?', 'In direct sun?'), D('0: iç ortam ya da gölge · 1: güneş altında', '0: indoors or shade · 1: in the sun'), 0, 1, 0, 0), ('ta', D('Kuru termometre (°C)', 'Air temperature (°C)'), D('yalnız güneş altında gerekir', 'needed only in the sun'), 0, 60, None, None),
          ('m', D('İş yükü', 'Workload'), D('1 dinlenme · 2 hafif · 3 orta · 4 ağır · 5 çok ağır', '1 resting · 2 light · 3 moderate · 4 heavy · 5 very heavy'), 1, 5, 4, 3), ('a', D('Isıya alışık mı?', 'Acclimatised?'), D('1 evet · 0 hayır (yeni başlayan, izinden dönen)', '1 yes · 0 no (new starters, back from leave)'), 0, 1, 1, 1)]
    def sayfa(ws, dolu):
        ust(ws, D('Isı stresi (WBGT) formu', 'Heat stress (WBGT) worksheet'), D('Sarı hücreleri doldur; WBGT, referans değer ve fark hesaplanır. ISO 7243 tarama yöntemi; standart iş kıyafeti içindir.', 'Fill in the yellow cells; WBGT, the reference value and the difference are calculated. ISO 7243 screening, for standard work clothing.'), 'D')
        yaz(ws, 'A3', D('İş / istasyon / saat', 'Job / station / time'), True, ACIK); yaz(ws, 'B3', D('Kapalı rampada elle yükleme', 'Manual loading at an enclosed dock') if dolu else None, girdi=True); ws.merge_cells('B3:D3')
        for h, b in zip('ABCD', [D('Ölçü', 'Measurement'), D('Açıklama', 'Note'), D('Önce', 'Before'), D('Sonra', 'After')]): yaz(ws, f'{h}4', b, True, KOYU, renk='FFFFFF', orta=h in 'CD')
        for i, (_, ad, n, az, cok, o, s) in enumerate(al):
            r = 5 + i; yaz(ws, f'A{r}', ad, True); yaz(ws, f'B{r}', n, boy=10)
            for h, v in (('C', o), ('D', s)): yaz(ws, f'{h}{r}', v if dolu else None, girdi=True, orta=True); dogrula(ws, f'{h}{r}', az, cok, 'decimal' if cok > 5 else 'whole', D)
        tam = lambda h: f'OR({h}5="",{h}6="",{h}7="",{h}9="",{h}10="",AND({h}7=1,{h}8=""))'
        W = D('Referans', 'Reference'); f = [('WBGT (°C)', D('içeride 0,7·tnw + 0,3·tg; güneşte 0,7·tnw + 0,2·tg + 0,1·ta', 'indoors 0.7·tnw + 0.3·tg; in the sun 0.7·tnw + 0.2·tg + 0.1·ta'), lambda h: f'IF({h}7=1,0.7*{h}5+0.2*{h}6+0.1*{h}8,0.7*{h}5+0.3*{h}6)'), (D('Referans değer (°C)', 'Reference value (°C)'), D('iş yükü ve alışmaya göre', 'by workload and acclimatisation'), lambda h: f"ROUND(INDEX('{W}'!$C$4:$D$8,{h}9,IF({h}10=1,1,2)),1)"), (D('Fark (°C)', 'Difference (°C)'), D('artı: referans aşıldı', 'plus: reference exceeded'), lambda h: f'ROUND({h}11-{h}12,1)'),
             (D('Ne yapılmalı?', 'What to do'), '', lambda h: 'IF({0}>0,"{1}",IF({0}>-1,"{2}","{3}"))'.format(f'{h}13', *D(['Aşıldı: işi hafiflet, süreyi kısalt, ayrıntılı değerlendir', 'Sınırda: su, gölge, izleme', 'Referansın altında'], ['Exceeded: lighten the work, shorten it, assess in detail', 'Borderline: water, shade, monitoring', 'Below the reference'])))]
        for i, (ad, n, x) in enumerate(f):
            r = 11 + i; yaz(ws, f'A{r}', ad, True, ACIK); yaz(ws, f'B{r}', n, dolgu=ACIK, boy=10); ws.row_dimensions[r].height = 46 if i == 3 else 20
            for h in 'CD': yaz(ws, f'{h}{r}', f'=IF({tam(h)},"",{x(h)})', True, ACIK, orta=True, bicim='0.0' if i < 2 else '+0.0;-0.0;0.0' if i == 2 else None)
        risk_rengi(ws, 'C13:D14', 'C$13', [('y', 'AND(ISNUMBER(#),#>0)'), ('o', 'AND(ISNUMBER(#),#>-1)'), ('d', 'ISNUMBER(#)')])
        yaz(ws, 'A16', D('Kaynak: ISO 7243:2017. Form: ysfdurak.com/tr/rehber/isi-stresi-wbgt', 'Source: ISO 7243:2017. Form: ysfdurak.com/en/guides/wbgt-heat-stress'), boy=9, renk='5A6772', cerceve=False); ws.merge_cells('A16:D16')
        for h, g in zip('ABCD', (30, 52, 24, 24)): ws.column_dimensions[h].width = g
        baski(ws)
    a = wb.active; a.title = D('WBGT formu', 'WBGT form'); sayfa(a, False); sayfa(wb.create_sheet(D('Örnek', 'Example')), True); t = wb.create_sheet(D('Referans', 'Reference')); t['A1'] = D('Referans WBGT değerleri (°C)', 'Reference WBGT values (°C)'); t['A1'].font = Font(bold=True)
    for h, b in zip('ABCD', [D('No', 'No.'), D('İş yükü', 'Workload'), D('Isıya alışık', 'Acclimatised'), D('Alışık değil', 'Not acclimatised')]): yaz(t, f'{h}3', b, True, KOYU, renk='FFFFFF')
    for i, (m, x, y) in enumerate(IS): yaz(t, f'A{4+i}', i + 1, True, orta=True); yaz(t, f'B{4+i}', D(x, y)); yaz(t, f'C{4+i}', f'=56.7-11.5*LOG10({m})', orta=True, bicim='0.0'); yaz(t, f'D{4+i}', f'=59.9-14.1*LOG10({m})', orta=True, bicim='0.0')
    for h, g in zip('ABCD', (6, 48, 16, 18)): t.column_dimensions[h].width = g
    baski(t); sonuclu_kaydet(wb, CIKTI / dosya)

# ---------- PDF (elle doldurmak için) ----------
EK = '.goz td,.goz th{text-align:center;height:5.4mm;padding:.4mm 1mm;font-size:8pt}.goz td:nth-child(3){text-align:left;width:62mm}.sik td{padding:.65mm 1.6mm;font-size:7.9pt}'
dip = lambda x: f"<div class='dip'>{x}</div>"
def owas_html(D):
    OW, KAT = D(OW_TR, OW_EN), D(KAT_TR, KAT_EN)
    g = "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in D(('No', 'Saat', 'Ne yapıyor?', 'Sırt', 'Kollar', 'Bacak', 'Yük', 'Kategori'), ('No.', 'Time', 'Activity', 'Back', 'Arms', 'Legs', 'Load', 'Category'))) + '</tr>' + ''.join(f'<tr><td>{i}</td>' + '<td></td>' * 7 + '</tr>' for i in range(1, 17)) + '</table>'
    k = "<div class='iki' style='grid-template-columns:1fr 1fr 1.25fr .8fr;gap:2mm'>" + ''.join(f'<div><h2>{ad}</h2>' + sk([], [[i + 1, m] for i, m in enumerate(l)], 'sik') + '</div>' for ad, l in OW) + '</div>'
    t = sk([(D('Sırt / kol', 'Back / arms'), '')] + [(f"{D('Bacak', 'Legs')} {b}", ' colspan=3') for b in range(1, 8)], [[D('Yük', 'Load')] + [1, 2, 3] * 7] + [[f'{s+1} / {c+1}'] + [V['OWAS_T'][s][c][b][y] for b in range(7) for y in range(3)] for s in range(4) for c in range(3)])
    return f"<h1>{D('OWAS gözlem çizelgesi', 'OWAS observation sheet')}</h1>{ust_h(D)}{k}<h2>{D('Gözlemler (belirli aralıklarla bak, kodu yaz)', 'Observations (look at fixed intervals, enter the code)')}</h2>{g}<h2>{D('Eylem kategorisi', 'Action category')}</h2>{t}<p style='margin:1.5mm 0 0'><b>{' · '.join(f'{i+1} {m[0].lower() + m[1:]}' for i, m in enumerate(KAT))}</b></p>{dip(D('Karhu, Kansi ve Kuorinka (1977). Örnek ve Excel: ysfdurak.com/tr/rehber/owas-nedir', 'Karhu, Kansi and Kuorinka (1977). Examples and Excel: ysfdurak.com/en/guides/owas-method'))}"
def gurultu_html(D):
    s = "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in D(('No', 'Saat aralığı', 'Ortam / iş', 'LAeq, dB(A)', 'Süre T, saat', 'T ÷ 8 × 10^(L÷10)'), ('No.', 'Period', 'Area / task', 'LAeq, dB(A)', 'Time T, h', 'T ÷ 8 × 10^(L÷10)'))) + '</tr>' + ''.join(f'<tr style="height:8mm"><td>{i}</td>' + '<td></td>' * 5 + '</tr>' for i in range(1, 11)) + f'<tr><th colspan=5 style="text-align:right">{D("Toplam", "Total")}</th><td></td></tr></table>'
    u = sk([('L, dB(A)', '')] + [(x, '') for x in range(76, 96, 2)], [[D('10^(L÷10), milyon', '10^(L÷10), million')] + [f'{10**(x/10)/1e6:.0f}' for x in range(76, 96, 2)]])
    e = sk([(x, '') for x in D(('Değer', 'LEX,8h', 'Tepe, dB(C)', 'Ne gerekir?'), ('Value', 'LEX,8h', 'Peak, dB(C)', 'What is required?'))], D([['Alt eylem', '80 dB(A)', 135, 'Koruyucu sağla, bilgilendir ve eğit, isteyene işitme testi'], ['Üst eylem', '85 dB(A)', 137, 'Önlem programı, koruyucu zorunlu, alan işaretli'], ['Sınır değer', '87 dB(A)', 140, 'Koruyucunun etkisiyle birlikte bile aşılmaz, hemen önlem']], [['Lower action', '80 dB(A)', 135, 'Make hearing protection available, inform and train'], ['Upper action', '85 dB(A)', 137, 'Noise-control programme, protection mandatory, areas marked'], ['Limit value', '87 dB(A)', 140, 'Not to be exceeded even with protection; act now']]))
    return f"<h1>{D('Günlük gürültü maruziyeti formu', 'Daily noise exposure sheet')}</h1>{ust_h(D)}<h2>{D('1. Gün içindeki ortamlar', '1. Areas during the day')}</h2>{s}<h2>{D('Hazır değerler', 'Ready-made values')}</h2>{u}<div class='formul'>LEX,8h = 10 × log₁₀ ({D('toplam', 'total')}) = <b>________ dB(A)</b><br>{D('Ölçüm cihazı ve kalibrasyon tarihi', 'Instrument and calibration date')}: ______________________________</div><h2>{D('2. Yönetmelikteki değerlerle karşılaştır', '2. Compare with the action values (EU Directive 2003/10/EC)')}</h2>{e}<h2>{D('3. Önlem (önce kaynakta, sonra yayılmada, en son kulak koruyucu)', '3. Controls (source first, then path, hearing protection last)')}</h2><table><tr>{''.join(f'<th>{x}</th>' for x in D(('Önlem', 'Sorumlu', 'Termin'), ('Control', 'Owner', 'Due')))}</tr>" + '<tr style="height:9mm"><td></td><td style="width:40mm"></td><td style="width:30mm"></td></tr>' * 3 + f"</table><p>{D('Önlemden sonra yeniden ölç', 'Measure again after the controls')}: LEX,8h ________</p>{dip(D('Çalışanların Gürültü ile İlgili Risklerden Korunmalarına Dair Yönetmelik. Örnek ve Excel: ysfdurak.com/tr/rehber/gurultu-maruziyeti-hesaplama', 'Limits differ by country; check your own regulation. Example and Excel: ysfdurak.com/en/guides/noise-exposure-calculation'))}"
def wbgt_html(D):
    import math
    n = lambda x: f'{x:.1f}' if D(0, 1) else f'{x:.1f}'.replace('.', ',')
    s = "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in D(('No', 'Saat', 'Yer / iş', 'tnw', 'tg', 'ta', 'WBGT', 'Referans', 'Fark'), ('No.', 'Time', 'Place / job', 'tnw', 'tg', 'ta', 'WBGT', 'Reference', 'Diff.'))) + '</tr>' + ''.join(f'<tr style="height:8mm"><td>{i}</td>' + '<td></td>' * 8 + '</tr>' for i in range(1, 13)) + '</table>'
    r = sk([(x, '') for x in D(('İş yükü', 'Isıya alışık', 'Alışık değil'), ('Workload', 'Acclimatised', 'Not acclimatised'))], [[D(x, y), n(56.7 - 11.5 * math.log10(m)) + ' °C', n(59.9 - 14.1 * math.log10(m)) + ' °C'] for m, x, y in IS])
    return f"<h1>{D('Isı stresi (WBGT) ölçüm formu', 'Heat stress (WBGT) measurement sheet')}</h1>{ust_h(D)}<div class='formul'>{D('İç ortam ya da gölge: <b>WBGT = 0,7 × tnw + 0,3 × tg</b><br>Güneş altında: <b>WBGT = 0,7 × tnw + 0,2 × tg + 0,1 × ta</b>', 'Indoors or shade: <b>WBGT = 0.7 × tnw + 0.3 × tg</b><br>In direct sun: <b>WBGT = 0.7 × tnw + 0.2 × tg + 0.1 × ta</b>')}</div><p>{D('tnw doğal yaş termometre · tg glob termometre (150 mm) · ta kuru termometre. Günün en sıcak saatlerini kapsa.', 'tnw natural wet-bulb · tg globe (150 mm) · ta air temperature. Cover the hottest hours of the day.')}</p>{s}<h2>{D('Referans değerler (standart iş kıyafeti)', 'Reference values (standard work clothing)')}</h2>{r}<p><b>{D('WBGT referansı aşıyorsa: iş yükünü azalt, süreyi kısalt, ortamı iyileştir, ayrıntılı değerlendir. Sınıra yakınsa: su, gölge, izleme.', 'If WBGT exceeds the reference: lighten the work, shorten it, improve the environment, assess in detail. Near the limit: water, shade, monitoring.')}</b></p>{dip(D('ISO 7243:2017. Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/isi-stresi-wbgt', 'ISO 7243:2017. Worked example and calculator: ysfdurak.com/en/guides/wbgt-heat-stress'))}"

def pdfler(liste):
    with sync_playwright() as pw:
        b = pw.chromium.launch(); s = b.new_page()
        for yol, h, dil in liste:
            baslik = h.split('<h1>')[1].split('</h1>')[0]
            s.set_content(f"<!doctype html><html lang='{dil}'><head><title>{baslik} | Yusuf Durak</title><style>{CSS}{EK}</style></head><body>{h}</body></html>")
            s.pdf(path=str(yol), prefer_css_page_size=True, print_background=True, tagged=True)
        b.close()

if __name__ == '__main__':
    gurultu_xlsx(tr); gurultu_xlsx(en); wbgt_xlsx(tr, 'wbgt-formu.xlsx'); wbgt_xlsx(en, 'wbgt-worksheet.xlsx')
    pdfler([(CIKTI / 'gurultu-formu.pdf', gurultu_html(tr), 'tr'), (CIKTI / 'noise-worksheet.pdf', gurultu_html(en), 'en'), (CIKTI / 'wbgt-formu.pdf', wbgt_html(tr), 'tr'), (CIKTI / 'wbgt-worksheet.pdf', wbgt_html(en), 'en')])
    for f in sorted(CIKTI.iterdir()): print(f.name, f.stat().st_size)
