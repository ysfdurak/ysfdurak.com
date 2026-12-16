"""OWAS gözlem çizelgesi (TR/EN): Excel sayfaları ve PDF'in ikinci sayfası.

OWAS tablosu Duruş'tan alınmıştır (scripts/veri/ergo-tablolar.json); örnekler rehber yazılarındaki örneklerdir.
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

# ---------- PDF (elle doldurmak için) ----------
EK = '.goz td,.goz th{text-align:center;height:5.4mm;padding:.4mm 1mm;font-size:8pt}.goz td:nth-child(3){text-align:left;width:62mm}.sik td{padding:.65mm 1.6mm;font-size:7.9pt}'
dip = lambda x: f"<div class='dip'>{x}</div>"
def owas_html(D):
    OW, KAT = D(OW_TR, OW_EN), D(KAT_TR, KAT_EN)
    g = "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in D(('No', 'Saat', 'Ne yapıyor?', 'Sırt', 'Kollar', 'Bacak', 'Yük', 'Kategori'), ('No.', 'Time', 'Activity', 'Back', 'Arms', 'Legs', 'Load', 'Category'))) + '</tr>' + ''.join(f'<tr><td>{i}</td>' + '<td></td>' * 7 + '</tr>' for i in range(1, 17)) + '</table>'
    k = "<div class='iki' style='grid-template-columns:1fr 1fr 1.25fr .8fr;gap:2mm'>" + ''.join(f'<div><h2>{ad}</h2>' + sk([], [[i + 1, m] for i, m in enumerate(l)], 'sik') + '</div>' for ad, l in OW) + '</div>'
    t = sk([(D('Sırt / kol', 'Back / arms'), '')] + [(f"{D('Bacak', 'Legs')} {b}", ' colspan=3') for b in range(1, 8)], [[D('Yük', 'Load')] + [1, 2, 3] * 7] + [[f'{s+1} / {c+1}'] + [V['OWAS_T'][s][c][b][y] for b in range(7) for y in range(3)] for s in range(4) for c in range(3)])
    return f"<h1>{D('OWAS gözlem çizelgesi', 'OWAS observation sheet')}</h1>{ust_h(D)}{k}<h2>{D('Gözlemler (belirli aralıklarla bak, kodu yaz)', 'Observations (look at fixed intervals, enter the code)')}</h2>{g}<h2>{D('Eylem kategorisi', 'Action category')}</h2>{t}<p style='margin:1.5mm 0 0'><b>{' · '.join(f'{i+1} {m[0].lower() + m[1:]}' for i, m in enumerate(KAT))}</b></p>{dip(D('Karhu, Kansi ve Kuorinka (1977). Örnek ve Excel: ysfdurak.com/tr/rehber/owas-nedir', 'Karhu, Kansi and Kuorinka (1977). Examples and Excel: ysfdurak.com/en/guides/owas-method'))}"
def pdfler(liste):
    with sync_playwright() as pw:
        b = pw.chromium.launch(); s = b.new_page()
        for yol, h, dil in liste:
            baslik = h.split('<h1>')[1].split('</h1>')[0]
            s.set_content(f"<!doctype html><html lang='{dil}'><head><title>{baslik} | Yusuf Durak</title><style>{CSS}{EK}</style></head><body>{h}</body></html>")
            s.pdf(path=str(yol), prefer_css_page_size=True, print_background=True, tagged=True)
        b.close()
