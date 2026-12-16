"""RULA, OWAS, ROSA, gürültü (TR) ve WBGT (TR/EN) formları: public/dosya/*.xlsx ve *.pdf.

Puan tabloları ve açı çizimleri Duruş'tan alınmıştır (scripts/veri/ergo-tablolar.json); örnekler rehber yazılarındaki örneklerdir.
Çalıştırma: python3 scripts/rehber_formlari_ergo.py   (rehber_formlari.py ile aynı gerekenler)
"""
import json
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as H
from openpyxl.worksheet.datavalidation import DataValidation
from playwright.sync_api import sync_playwright
from rehber_formlari import ACIK, CIKTI, CSS, KOK, KOYU, baski, giris, risk_rengi, sk, sonuclu_kaydet, ust, ust_h, yaz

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

def puan_formu(dosya, ad, alt, adres, alanlar, ornek, hesap, tablolar, kurallar, kaynak):
    """Önce/Sonra sütunlu puan formu. alanlar: (bölüm | None, ad, seçenekler, en az, en çok, varsayılan)."""
    wb = Workbook(); t = wb.create_sheet('Tablolar'); yer = tablolar(t); n = len(alanlar); r0 = 6 + n; hazir = sum(a[5] is not None for a in alanlar)
    def sayfa(ws, dolu):
        ust(ws, f'{ad} değerlendirme formu', alt, 'D')
        for i, (e, v) in enumerate([('İş / istasyon', ornek[0]), ('Değerlendiren / tarih', '')]):
            yaz(ws, f'A{3+i}', e, True, ACIK); yaz(ws, f'B{3+i}', v if dolu else None, girdi=True); ws.merge_cells(f'B{3+i}:D{3+i}')
        for h, b in zip('ABCD', ['Ne puanlanıyor?', 'Puan seçenekleri', 'Önce', 'Sonra']): yaz(ws, f'{h}5', b, True, KOYU, renk='FFFFFF', orta=h in 'CD')
        for i, (_, e, sec, az, cok, var) in enumerate(alanlar):
            r = 6 + i; yaz(ws, f'A{r}', e, True); yaz(ws, f'B{r}', sec, boy=10); ws.row_dimensions[r].height = 30 if len(sec) > 62 or len(e) > 30 else 18
            for h, v in (('C', ornek[1][i]), ('D', ornek[2][i])): yaz(ws, f'{h}{r}', v if dolu else var, girdi=True, orta=True); dogrula(ws, f'{h}{r}', az, cok)
        S = {a[0]: f'{6+i}' for i, a in enumerate(alanlar)}
        for i, (e, acik, f) in enumerate(hesap):
            r = r0 + i; son = i == len(hesap) - 1; yaz(ws, f'A{r}', e, True, ACIK); yaz(ws, f'B{r}', acik, dolgu=ACIK, boy=10, renk='5A6772')
            for h in 'CD':
                bos = f'COUNT({h}6:{h}{5+n})<{n}'; uyar = f'IF(COUNT({h}6:{h}{5+n})={hazir},"","boş hücre: "&({n}-COUNT({h}6:{h}{5+n})))' if son else '""'
                yaz(ws, f'{h}{r}', f'=IF({bos},{uyar},{f(lambda k: h + S[k], lambda k: f"{h}{r0 + k}", yer)})', i >= len(hesap) - 2, ACIK, orta=True)
            if son: ws.row_dimensions[r].height = 46
        k = r0 + len(hesap) - 2; risk_rengi(ws, f'C{k}:D{k+1}', f'C${k}', kurallar)
        r = r0 + len(hesap) + 1; yaz(ws, f'A{r}', f'Kaynak: {kaynak}. Form: {adres}', boy=9, renk='5A6772', cerceve=False); ws.merge_cells(f'A{r}:D{r}'); ws.row_dimensions[r].height = 26
        for h, g in zip('ABCD', (32, 64, 19, 19)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'A6'; baski(ws); ws.page_setup.fitToHeight = 1
    a = wb.worksheets[0]; a.title = f'{ad} formu'; sayfa(a, False); o = wb.create_sheet('Örnek', 1); sayfa(o, True)
    t.column_dimensions['A'].width = 18; baski(t, True); sonuclu_kaydet(wb, CIKTI / dosya)

EV = '0 hayır · 1 evet'
# ---------- RULA ----------
RULA = [('u', 'Üst kol', '1: ±20° · 2: 20°+ geri ya da 20–45° ileri · 3: 45–90° · 4: 90°+', 1, 4, None), ('u1', 'Omuz kalkık', EV, 0, 1, 0), ('u2', 'Kol yana açık / dönük', EV, 0, 1, 0), ('u3', 'Kol destekli / yaslanmış', EV + ' (puanı 1 azaltır)', 0, 1, 0),
        ('l', 'Ön kol', '1: 60–100° · 2: 60° altı ya da 100° üstü', 1, 2, None), ('l1', 'Ön kol orta hattı geçiyor / yana açık', EV, 0, 1, 0), ('w', 'Bilek', '1: düz (0–5°) · 2: 5–15° · 3: 15°+', 1, 3, None), ('w1', 'Bilek yana kırık', EV, 0, 1, 0), ('wt', 'Bilek dönüşü', '1: orta bölgede · 2: hareket sınırına yakın', 1, 2, None),
        ('n', 'Boyun', '1: 0–10° öne · 2: 10–20° · 3: 20°+ · 4: arkaya eğik', 1, 4, None), ('n1', 'Boyun dönük', EV, 0, 1, 0), ('n2', 'Boyun yana eğik', EV, 0, 1, 0), ('t', 'Gövde', '1: dik ya da destekli oturuyor · 2: 0–20° · 3: 20–60° · 4: 60°+', 1, 4, None), ('t1', 'Gövde dönük', EV, 0, 1, 0), ('t2', 'Gövde yana eğik', EV, 0, 1, 0), ('b', 'Bacaklar', '1: destekli ve dengeli · 2: değil', 1, 2, None),
        ('m', 'Kas kullanımı', '0: yok · 1: duruş 1 dk’dan uzun sabit ya da dakikada 4+ tekrar', 0, 1, None), ('f', 'Kuvvet / yük', '0: 2 kg altı · 1: 2–10 kg ara sıra · 2: 2–10 kg sabit/tekrarlı ya da 10 kg üstü ara sıra · 3: 10 kg üstü sabit/tekrarlı ya da ani', 0, 3, None)]
def rula_tablo(t):
    a = tablo(t, 1, 'Tablo A: satır üst kol / ön kol, sütun bilek / bilek dönüşü', [f'B{w} / D{k}' for w in (1, 2, 3, 4) for k in (1, 2)], [(f'{u+1} / {l+1}', [V['RULA_A'][u][l][w][k] for w in range(4) for k in range(2)]) for u in range(6) for l in range(3)])
    b = tablo(t, 23, 'Tablo B: satır boyun, sütun gövde / bacak', [f'G{g} / B{k}' for g in range(1, 7) for k in (1, 2)], [(n + 1, [V['RULA_B'][n][g][k] for g in range(6) for k in range(2)]) for n in range(6)])
    c = tablo(t, 33, 'Tablo C: satır Skor C (kol-bilek, 8 = 8 ve üzeri), sütun Skor D (boyun-gövde, 7 = 7 ve üzeri)', list(range(1, 8)), [(i + 1, V['RULA_C'][i]) for i in range(8)])
    return a, b, c
def rula_xlsx():
    I = lambda t, r0, r1, s, x, y: f"INDEX(Tablolar!$B${r0}:${s}${r1},{x},{y})"
    hesap = [('Tablo A', 'üst kol, ön kol, bilek, bilek dönüşü', lambda h, k, y: I(0, y[0], y[0] + 17, 'I', f"(MAX(1,MIN(6,{h('u')}+{h('u1')}+{h('u2')}-{h('u3')}))-1)*3+MIN(3,{h('l')}+{h('l1')})", f"(MIN(4,{h('w')}+{h('w1')})-1)*2+{h('wt')}")),
             ('Kol-bilek skoru', 'Tablo A + kas + kuvvet', lambda h, k, y: f"{k(0)}+{h('m')}+{h('f')}"),
             ('Tablo B', 'boyun, gövde, bacaklar', lambda h, k, y: I(0, y[1], y[1] + 5, 'M', f"MIN(6,{h('n')}+{h('n1')}+{h('n2')})", f"(MIN(6,{h('t')}+{h('t1')}+{h('t2')})-1)*2+{h('b')}")),
             ('Boyun-gövde skoru', 'Tablo B + kas + kuvvet', lambda h, k, y: f"{k(2)}+{h('m')}+{h('f')}"),
             ('RULA skoru', 'Tablo C', lambda h, k, y: I(0, y[2], y[2] + 7, 'H', f'MIN(8,{k(1)})', f'MIN(7,{k(3)})')),
             ('Ne yapılmalı?', 'eylem düzeyi', lambda h, k, y: f'IF({k(4)}<=2,"Kabul edilebilir",IF({k(4)}<=4,"İncele, değişiklik gerekebilir",IF({k(4)}<=6,"Kısa sürede değiştir","Hemen değiştir")))')]
    # Rehberdeki paketleme masası (önce RULA 5); sonra: ürün yakına ve öne alınır, bilek düzelir
    puan_formu('rula-formu.xlsx', 'RULA', 'Sarı hücrelere puanı yaz; skor kendiliğinden hesaplanır. Evet/hayır satırları 0 (hayır) ile gelir. Daha çok yüklenen kolu puanla.', 'ysfdurak.com/tr/rehber/rula-nedir-reba-farki', RULA,
               ('Paketleme masası', [2, 0, 0, 0, 1, 0, 3, 1, 1, 3, 0, 0, 2, 0, 0, 1, 1, 0], [1, 0, 0, 0, 1, 0, 1, 0, 1, 2, 0, 0, 1, 0, 0, 1, 1, 0]), hesap, rula_tablo,
               [('d', 'AND(ISNUMBER(#),#<=2)'), ('o', 'AND(ISNUMBER(#),#<=4)'), ('y', 'ISNUMBER(#)')], 'McAtamney ve Corlett (1993)')

# ---------- ROSA ----------
SURE = '−1: günde 1 saatten az · 0: 1–4 saat · 1: 4 saatten fazla'
ROSA = [('sh', 'Oturma yüksekliği', '1: dizler ~90° · 2: çok alçak ya da çok yüksek · 3: ayaklar yere basmıyor', 1, 3, None), ('sh1', 'Masa altı dar', EV, 0, 1, 0), ('sh2', 'Yükseklik ayarlanamıyor', EV, 0, 1, 0), ('dp', 'Oturma derinliği', '1: diz arkasında ~8 cm boşluk · 2: çok derin ya da çok sığ', 1, 2, None), ('dp1', 'Derinlik ayarlanamıyor', EV, 0, 1, 0),
        ('ar', 'Kolçak', '1: dirsek destekli, omuz gevşek · 2: çok yüksek, çok alçak ya da yok', 1, 2, None), ('ar1', 'Kolçak sert / hasarlı', EV, 0, 1, 0), ('ar2', 'Kolçaklar çok geniş', EV, 0, 1, 0), ('ar3', 'Kolçak ayarlanamıyor', EV, 0, 1, 0), ('bk', 'Sırt desteği', '1: bel desteği var, 95–110° · 2: bel desteği yok, açı uygun değil ya da öne eğik çalışıyor', 1, 2, None), ('bk1', 'Çalışma yüzeyi çok yüksek', EV, 0, 1, 0), ('bk2', 'Sırtlık ayarlanamıyor', EV, 0, 1, 0), ('cd', 'Sandalye kullanım süresi', SURE, -1, 1, None),
        ('mo', 'Ekran konumu', '1: göz hizasında, 40–75 cm · 2: çok alçak · 3: çok yüksek', 1, 3, None), ('mo1', 'Ekran çok uzak', EV, 0, 1, 0), ('mo2', 'Boyun 30°’den fazla dönük', EV, 0, 1, 0), ('mo3', 'Ekranda yansıma', EV, 0, 1, 0), ('mo4', 'Belge tutucu yok', EV, 0, 1, 0), ('md', 'Ekran kullanım süresi', SURE, -1, 1, None),
        ('ph', 'Telefon', '1: kulaklık ya da tek el, boyun düz · 2: uzanarak alınıyor', 1, 2, None), ('ph1', 'Ahize omuzla sıkıştırılıyor', '0 hayır · 2 evet', 0, 2, 0), ('ph2', 'Eller serbest seçeneği yok', EV, 0, 1, 0), ('pd', 'Telefon kullanım süresi', SURE, -1, 1, None),
        ('ms', 'Fare konumu', '1: omuz hizasında, yakın · 2: uzanılıyor', 1, 2, None), ('ms1', 'Fare ve klavye farklı yüzeyde', '0 hayır · 2 evet', 0, 2, 0), ('ms2', 'Parmak ucuyla kavrama', EV, 0, 1, 0), ('ms3', 'Bilek desteği bileğe basıyor', EV, 0, 1, 0), ('xd', 'Fare kullanım süresi', SURE, -1, 1, None),
        ('kb', 'Klavye', '1: bilek düz, omuz gevşek · 2: bilek geriye bükük', 1, 2, None), ('kb1', 'Bilek yana sapıyor', EV, 0, 1, 0), ('kb2', 'Klavye çok yüksek', EV, 0, 1, 0), ('kb3', 'Baş üstüne uzanılıyor', EV, 0, 1, 0), ('kb4', 'Klavye tablası ayarlanamıyor', EV, 0, 1, 0), ('kd', 'Klavye kullanım süresi', SURE, -1, 1, None)]
def rosa_tablo(t):
    a = tablo(t, 1, 'Sandalye: satır yükseklik + derinlik, sütun kolçak + sırt', list(range(2, 10)), [(i + 2, r) for i, r in enumerate(V['ROSA_CHAIR'])])
    b = tablo(t, 12, 'Ekran ve telefon: satır telefon, sütun ekran', list(range(8)), [(i, r) for i, r in enumerate(V['ROSA_B'])])
    c = tablo(t, 23, 'Fare ve klavye: satır fare, sütun klavye', list(range(8)), [(i, r) for i, r in enumerate(V['ROSA_C'])])
    return a, b, c
def rosa_xlsx():
    top = lambda h, *k: '+'.join(h(x) for x in k); sinir = lambda x, a, b: f'MAX({a},MIN({b},{x}))'
    hesap = [('Sandalye', 'tablo + kullanım süresi', lambda h, k, y: sinir(f"INDEX(Tablolar!$B${y[0]}:$I${y[0]+6},{sinir(top(h,'sh','sh1','sh2','dp','dp1'),2,8)}-1,{sinir(top(h,'ar','ar1','ar2','ar3','bk','bk1','bk2'),2,9)}-1)+{h('cd')}", 1, 10)),
             ('Ekran ve telefon', 'tablodan', lambda h, k, y: f"INDEX(Tablolar!$B${y[1]}:$I${y[1]+6},{sinir(top(h,'ph','ph1','ph2','pd'),0,6)}+1,{sinir(top(h,'mo','mo1','mo2','mo3','mo4','md'),0,7)}+1)"),
             ('Fare ve klavye', 'tablodan', lambda h, k, y: f"INDEX(Tablolar!$B${y[2]}:$I${y[2]+7},{sinir(top(h,'ms','ms1','ms2','ms3','xd'),0,7)}+1,{sinir(top(h,'kb','kb1','kb2','kb3','kb4','kd'),0,7)}+1)"),
             ('ROSA skoru', 'üç bölümün en büyüğü', lambda h, k, y: f'MAX({k(0)},{k(1)},{k(2)})'),
             ('Ne yapılmalı?', '5 ve üzeri eylem düzeyidir', lambda h, k, y: f'IF({k(3)}>=5,"Değiştir ya da ayrıntılı değerlendir","Eylem düzeyinin altında, izle")')]
    once = dict(sh=3, sh2=1, dp=1, ar=2, bk=2, cd=1, mo=2, mo4=1, md=1, ph=1, ph1=2, pd=0, ms=2, ms1=2, xd=1, kb=2, kb2=1, kd=1); sonra = dict(sh=1, dp=1, ar=1, bk=1, cd=1, mo=1, md=1, ph=1, pd=0, ms=1, xd=1, kb=1, kd=1)
    puan_formu('rosa-formu.xlsx', 'ROSA ofis ergonomisi', 'Sarı hücrelere puanı yaz; ROSA skoru hesaplanır. Ek durum satırları 0 (hayır) ile gelir. Düzenlemeden sonra aynı masayı bir daha puanla.', 'ysfdurak.com/tr/rehber/ofis-ergonomisi-rosa', ROSA,
               ('Planlama uzmanı, dizüstü bilgisayar', [once.get(a[0], 0) for a in ROSA], [sonra.get(a[0], 0) for a in ROSA]), hesap, rosa_tablo,
               [('d', 'AND(ISNUMBER(#),#<=2)'), ('o', 'AND(ISNUMBER(#),#<=4)'), ('y', 'ISNUMBER(#)')], 'Sonne, Villalta ve Andrews (2012)')

# ---------- OWAS ----------
OW = [('Sırt', ['düz', 'eğik', 'dönük ya da yana eğik', 'eğik ve dönük']), ('Kollar', ['iki kol omuz altında', 'bir kol omuzda ya da üstünde', 'iki kol omuzda ya da üstünde']), ('Bacaklar', ['oturuyor', 'ayakta, iki bacak düz', 'ağırlık tek düz bacakta', 'ayakta, iki diz bükük', 'ağırlık tek bükük bacakta', 'diz çökmüş', 'yürüyor']), ('Yük', ['10 kg’dan az', '10–20 kg', '20 kg’dan fazla'])]
KAT = ['Normal, önlem gerekmiyor', 'Hafif zararlı, yakın gelecekte düzelt', 'Belirgin zararlı, en kısa sürede düzelt', 'Çok zararlı, hemen düzelt']
OW_ORNEK = [('08:10', 'Alçak paletten 12 kg koli alma', 2, 1, 4, 2), ('08:25', 'Palet yükselticiden alma', 1, 1, 2, 2), ('08:40', 'Üst raftan 8 kg koli indirme', 4, 2, 2, 1), ('08:55', '22 kg çuvalı yerden alıp yana bırakma', 4, 1, 4, 3), ('09:10', 'Koridorda yürüme', 1, 1, 7, 1), ('09:25', 'Etiket okuma, ayakta', 1, 1, 2, 1)]
def owas_xlsx():
    wb = Workbook(); N = 50
    def sayfa(ws, veri, ozet):
        ust(ws, 'OWAS gözlem formu', 'Belirli aralıklarla (ör. 30 saniyede ya da 5 dakikada bir) duruşa bak, dört kodu yaz. Kategori ve vardiya dağılımı hesaplanır.', 'H')
        yaz(ws, 'A3', 'İş / istasyon / tarih', True, ACIK, boy=10); ws.merge_cells('A3:B3'); yaz(ws, 'C3', 'Koli toplama ve yerleştirme' if veri else None, girdi=True); ws.merge_cells('C3:H3')
        for h, b in zip('ABCDEFGH', ['No', 'Saat', 'Ne yapıyor?', 'Sırt (1–4)', 'Kollar (1–3)', 'Bacak (1–7)', 'Yük (1–3)', 'Kategori']): yaz(ws, f'{h}4', b, True, KOYU, renk='FFFFFF', orta=True, boy=10)
        for i in range(N):
            r = 5 + i; v = veri[i] if i < len(veri) else (None,) * 6; yaz(ws, f'A{r}', i + 1, orta=True, boy=10)
            for h, x in zip('BCDEFG', v): yaz(ws, f'{h}{r}', x, girdi=True, orta=h != 'C', boy=10)
            yaz(ws, f'H{r}', f'=IF(COUNT(D{r}:G{r})=0,"",IF(COUNT(D{r}:G{r})<4,"eksik",INDEX(Tablolar!$B$3:$V$14,(D{r}-1)*3+E{r},(F{r}-1)*3+G{r})))', True, ACIK, orta=True)
        for h, c in zip('DEFG', (4, 3, 7, 3)): dogrula(ws, f'{h}5:{h}{4+N}', 1, c)
        risk_rengi(ws, f'H5:H{4+N}', 'H5', [('d', '#=1'), ('o', '#=2'), ('y', 'AND(ISNUMBER(#),#>=3)')])
        for h, g in zip('ABCDEFGH', (6, 10, 40, 11, 12, 12, 11, 12)): ws.column_dimensions[h].width = g
        ws.freeze_panes = 'A5'; ws.print_title_rows = '4:4'; baski(ws)
        o = wb.create_sheet(ozet); q = f"'{ws.title}'"; say = f'COUNT({q}!$H$5:$H${4+N})'
        ust(o, 'Vardiya dağılımı', 'Gözlem sayfasından kendiliğinden hesaplanır. Önce kategori 3 ve 4’ün payına, sonra en sık görülen zorlayıcı koda bak.', 'D')
        yaz(o, 'A3', 'Gözlem sayısı', True, ACIK); yaz(o, 'B3', f'={say}', True, ACIK, orta=True)
        for h, b in zip('ABCD', ['Kategori', 'Gözlem', 'Pay', 'Ne yapılmalı?']): yaz(o, f'{h}5', b, True, KOYU, renk='FFFFFF')
        for k in range(4): r = 6 + k; yaz(o, f'A{r}', k + 1, True, orta=True); yaz(o, f'B{r}', f'=COUNTIF({q}!$H$5:$H${4+N},{k+1})', orta=True); yaz(o, f'C{r}', f'=IF($B$3=0,0,B{r}/$B$3)', True, orta=True, bicim='0%'); yaz(o, f'D{r}', KAT[k])
        r = 11
        for (ad, kod), h in zip(OW, 'DEFG'):
            for c, b in zip('ABCD', [ad, 'Gözlem', 'Pay', 'Kodun anlamı']): yaz(o, f'{c}{r}', b, True, KOYU, renk='FFFFFF')
            for k, m in enumerate(kod): x = r + 1 + k; yaz(o, f'A{x}', k + 1, True, orta=True); yaz(o, f'B{x}', f'=COUNTIF({q}!${h}$5:${h}${4+N},{k+1})', orta=True); yaz(o, f'C{x}', f'=IF($B$3=0,0,B{x}/$B$3)', orta=True, bicim='0%'); yaz(o, f'D{x}', m)
            r += len(kod) + 2
        yaz(o, f'A{r}', 'Kaynak: Karhu, Kansi ve Kuorinka (1977). Form: ysfdurak.com/tr/rehber/owas-nedir', boy=9, renk='5A6772', cerceve=False); o.merge_cells(f'A{r}:D{r}')
        for h, g in zip('ABCD', (20, 12, 12, 46)): o.column_dimensions[h].width = g
        baski(o)
    a = wb.active; a.title = 'Gözlem'; sayfa(a, [], 'Özet'); sayfa(wb.create_sheet('Örnek'), OW_ORNEK, 'Örnek özet'); t = wb.create_sheet('Tablolar')
    tablo(t, 1, 'Eylem kategorisi: satır sırt / kollar, sütun bacak / yük', [f'{b} / {y}' for b in range(1, 8) for y in (1, 2, 3)], [(f'{s+1} / {k+1}', [V['OWAS_T'][s][k][b][y] for b in range(7) for y in range(3)]) for s in range(4) for k in range(3)])
    t.column_dimensions['A'].width = 14; baski(t, True); sonuclu_kaydet(wb, CIKTI / 'owas-formu.xlsx')

# ---------- Gürültü ----------
def gurultu_xlsx():
    wb = Workbook(); N = 8
    def sayfa(ws, veri):
        ust(ws, 'Günlük gürültü maruziyeti formu (LEX,8h)', 'Her ortam için ölçülen LAeq değerini ve orada geçen süreyi yaz. Günlük maruziyet, eylem düzeyi ve en büyük katkı hesaplanır.', 'G')
        yaz(ws, 'A3', 'İş / çalışan grubu / tarih', True, ACIK); yaz(ws, 'B3', 'Sorter alanı' if veri else None, girdi=True); ws.merge_cells('B3:G3')
        yaz(ws, 'A4', '', dolgu=ACIK)
        for h, b in (('B4', 'Önce'), ('E4', 'Sonra')): yaz(ws, h, b, True, ACIK, orta=True)
        ws.merge_cells('B4:D4'); ws.merge_cells('E4:G4')
        for h, b in zip('ABCDEFG', ['Ortam / iş', 'LAeq, dB(A)', 'Süre, saat', 'Payı', 'LAeq, dB(A)', 'Süre, saat', 'Payı']): yaz(ws, f'{h}5', b, True, KOYU, renk='FFFFFF', orta=h != 'A')
        son = 5 + N
        for i in range(N):
            r = 6 + i; v = veri[i] if i < len(veri) else (None,) * 5
            for h, x in zip('ABCEF', v): yaz(ws, f'{h}{r}', x, girdi=True, orta=h != 'A')
            for p, l, s in (('D', 'B', 'C'), ('G', 'E', 'F')): yaz(ws, f'{p}{r}', f'=IF(OR({l}{r}="",{s}{r}=""),"",{s}{r}*10^({l}{r}/10)/SUMPRODUCT({s}$6:{s}${son}*10^({l}$6:{l}${son}/10)))', dolgu=ACIK, orta=True, bicim='0%')
        for h, a, b in (('B', 0, 140), ('E', 0, 140), ('C', 0, 24), ('F', 0, 24)): dogrula(ws, f'{h}6:{h}{son}', a, b, 'decimal')
        r = son + 1
        for i, (ad, f, b) in enumerate([('Toplam süre, saat', lambda l, s: f'=IF(COUNT({s}6:{s}{son})=0,"",SUM({s}6:{s}{son}))', '0.0'), ('LEX,8h, dB(A)', lambda l, s: f'=IF(COUNT({l}6:{l}{son})=0,"",IF(SUMPRODUCT(--(({l}6:{l}{son}="")<>({s}6:{s}{son}="")))>0,"eksik satır var",ROUND(10*LOG10(SUMPRODUCT({s}6:{s}{son}/8*10^({l}6:{l}{son}/10))),1)))', '0.0'),
            ('Ne yapılmalı?', lambda l, s: f'=IF(ISNUMBER({l}{r+1}),IF({l}{r+1}<80,"Eylem değerinin altında",IF({l}{r+1}<85,"Alt eylem değeri aşıldı: koruyucu sağla, bilgilendir",IF({l}{r+1}<=87,"Üst eylem değeri aşıldı: önlem programı, koruyucu zorunlu","Sınır değerin üstünde: hemen önlem"))),"")', None)]):
            x = r + i; yaz(ws, f'A{x}', ad, True, ACIK); ws.row_dimensions[x].height = 46 if i == 2 else 20
            for l, s, e in (('B', 'C', 'D'), ('E', 'F', 'G')): yaz(ws, f'{l}{x}', f(l, s), i > 0, ACIK, orta=True, bicim=b); ws.merge_cells(f'{l}{x}:{e}{x}')
        risk_rengi(ws, f'B{r+1}:G{r+1}', f'B${r+1}', [('d', 'AND(ISNUMBER(#),#<80)'), ('o', 'AND(ISNUMBER(#),#<85)'), ('y', 'ISNUMBER(#)')])
        yaz(ws, f'A{r+4}', 'Eylem değerleri: 80 ve 85 dB(A); maruziyet sınır değeri 87 dB(A) (kulak koruyucunun etkisi dahil değerlendirilir). Darbeli gürültüde tepe değer ayrıca ölçülür. Yasal değerlendirme kalibre cihaz ister.', boy=9, renk='5A6772', cerceve=False); ws.merge_cells(f'A{r+4}:G{r+4}'); ws.row_dimensions[r+4].height = 38
        yaz(ws, f'A{r+5}', 'Form: ysfdurak.com/tr/rehber/gurultu-maruziyeti-hesaplama', boy=9, renk='5A6772', cerceve=False); ws.merge_cells(f'A{r+5}:G{r+5}')
        for h, g in zip('ABCDEFG', (30, 13, 13, 10, 13, 13, 10)): ws.column_dimensions[h].width = g
        baski(ws)
    a = wb.active; a.title = 'Gürültü formu'; sayfa(a, []); sayfa(wb.create_sheet('Örnek'), [('Sorter besleme', 90, 3, 84, 1.5), ('Paketleme', 82, 3, 82, 4.5), ('Mola ve ofis', 70, 2, 70, 2)]); sonuclu_kaydet(wb, CIKTI / 'gurultu-formu.xlsx')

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
EK = '.ciz{display:grid;grid-template-columns:repeat(5,1fr);border:1px solid #9fb0bd;margin:1mm 0 2mm}.ciz>div{border-right:1px solid #9fb0bd;padding:1mm;display:grid;place-items:center}.ciz>div:last-child{border:0}.ciz svg{height:27mm;width:auto;max-width:100%}.goz td,.goz th{text-align:center;height:5.4mm;padding:.4mm 1mm;font-size:8pt}.goz td:nth-child(3){text-align:left;width:62mm}.sik td{padding:.65mm 1.6mm;font-size:7.9pt}'
dip = lambda x: f"<div class='dip'>{x}</div>"
def rula_html():
    c = ''.join(f'<div>{V["cizim"]["rula"][k]}</div>' for k in ('ua', 'la', 'wr', 'neck', 'trunk'))
    A = giris(tr, [('Üst kol', '1: ±20° · 2: 20°+ geri, 20–45° ileri · 3: 45–90° · 4: 90°+ · +1 omuz kalkık · +1 yana açık · −1 destekli'), ('Ön kol', '1: 60–100° · 2: 60° altı ya da 100° üstü · +1 orta hattı geçiyor ya da yana açık'), ('Bilek', '1: düz (0–5°) · 2: 5–15° · 3: 15°+ · +1 yana kırık'), ('Bilek dönüşü', '1: orta bölgede · 2: hareket sınırına yakın')])
    B = giris(tr, [('Boyun', '1: 0–10° · 2: 10–20° · 3: 20°+ · 4: arkaya · +1 dönük · +1 yana eğik'), ('Gövde', '1: dik ya da destekli oturuyor · 2: 0–20° · 3: 20–60° · 4: 60°+ · +1 dönük · +1 yana eğik'), ('Bacaklar', '1: destekli ve dengeli · 2: değil'), ('Kas kullanımı', '+1: 1 dk’dan uzun sabit ya da dakikada 4+ tekrar'), ('Kuvvet / yük', '0: 2 kg altı · 1: 2–10 kg ara sıra · 2: 2–10 kg sabit/tekrarlı ya da 10 kg üstü ara sıra · 3: 10 kg üstü sabit/tekrarlı ya da ani')])
    tA = sk([('Üst / ön kol', '')] + [(f'Bilek {w}', ' colspan=2') for w in (1, 2, 3, 4)], [['Dönüş'] + [1, 2] * 4] + [[f'{u+1} / {l+1}'] + [V['RULA_A'][u][l][w][k] for w in range(4) for k in range(2)] for u in range(6) for l in range(3)])
    tB = sk([('Boyun', '')] + [(f'Gövde {g}', ' colspan=2') for g in range(1, 7)], [['Bacak'] + [1, 2] * 6] + [[n + 1] + [V['RULA_B'][n][g][k] for g in range(6) for k in range(2)] for n in range(6)])
    tC = sk([('Kol-bilek \\ Boyun-gövde', '')] + [(i if i < 7 else '7+', '') for i in range(1, 8)], [[i + 1 if i < 7 else '8+'] + V['RULA_C'][i] for i in range(8)])
    return f"<h1>RULA değerlendirme formu</h1>{ust_h(tr)}<div class='ciz'>{c}</div>{A}{B}<div class='iki'><div><h2>Tablo A</h2>{tA}</div><div><h2>Tablo B</h2>{tB}<h2>Tablo C</h2>{tC}</div></div><div class='formul'>Tablo A ____ + kas ____ + kuvvet ____ = <b>Kol-bilek ____</b> &nbsp; Tablo B ____ + kas ____ + kuvvet ____ = <b>Boyun-gövde ____</b> &nbsp; Tablo C = <b>RULA ____</b></div><b>1–2 kabul edilebilir · 3–4 incele · 5–6 kısa sürede değiştir · 7 hemen değiştir</b>{dip('McAtamney ve Corlett (1993). Örnek ve Excel: ysfdurak.com/tr/rehber/rula-nedir-reba-farki')}"
def owas_html():
    g = "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in ('No', 'Saat', 'Ne yapıyor?', 'Sırt', 'Kollar', 'Bacak', 'Yük', 'Kategori')) + '</tr>' + ''.join(f'<tr><td>{i}</td>' + '<td></td>' * 7 + '</tr>' for i in range(1, 17)) + '</table>'
    k = "<div class='iki' style='grid-template-columns:1fr 1fr 1.25fr .8fr;gap:2mm'>" + ''.join(f'<div><h2>{ad}</h2>' + sk([], [[i + 1, m] for i, m in enumerate(l)], 'sik') + '</div>' for ad, l in OW) + '</div>'
    t = sk([('Sırt / kol', '')] + [(f'Bacak {b}', ' colspan=3') for b in range(1, 8)], [['Yük'] + [1, 2, 3] * 7] + [[f'{s+1} / {c+1}'] + [V['OWAS_T'][s][c][b][y] for b in range(7) for y in range(3)] for s in range(4) for c in range(3)])
    return f"<h1>OWAS gözlem formu</h1>{ust_h(tr)}{k}<h2>Gözlemler (belirli aralıklarla bak, kodu yaz)</h2>{g}<h2>Eylem kategorisi</h2>{t}<p style='margin:1.5mm 0 0'><b>1 normal · 2 yakın gelecekte düzelt · 3 en kısa sürede düzelt · 4 hemen düzelt</b></p>{dip('Karhu, Kansi ve Kuorinka (1977). Örnek ve Excel: ysfdurak.com/tr/rehber/owas-nedir')}"
def rosa_html():
    g = lambda b, l: f'<h2>{b}</h2>' + giris(tr, l).replace('<table>', "<table class='sik'>")
    s = '−1: 1 saatten az · 0: 1–4 saat · +1: 4 saatten fazla'
    tt = lambda ad, r, satir, sut: f'<div><h2>{ad}</h2>' + sk([('', '')] + [(x, '') for x in sut], [[satir[i]] + x for i, x in enumerate(r)]) + '</div>'
    return (f"<h1>ROSA ofis ergonomisi formu</h1>{ust_h(tr)}" + g('1. Sandalye', [('Yükseklik', '1: dizler ~90° · 2: çok alçak/yüksek · 3: ayak yere basmıyor · +1 masa altı dar · +1 ayar yok'), ('Derinlik', '1: diz arkasında ~8 cm · 2: çok derin/sığ · +1 ayar yok'), ('Kolçak', '1: dirsek destekli · 2: çok yüksek/alçak ya da yok · +1 sert · +1 çok geniş · +1 ayar yok'), ('Sırt', '1: bel desteği var, 95–110° · 2: destek yok, açı uygun değil, öne eğik · +1 masa çok yüksek · +1 ayar yok'), ('Süre', s)])
        + g('2. Ekran ve telefon', [('Ekran', '1: göz hizasında, 40–75 cm · 2: çok alçak · 3: çok yüksek · +1 uzak · +1 boyun dönük · +1 yansıma · +1 belge tutucu yok · süre −1/0/+1'), ('Telefon', '1: kulaklık ya da tek el · 2: uzanarak · +2 omuzla sıkıştırma · +1 eller serbest seçeneği yok · süre −1/0/+1')])
        + g('3. Fare ve klavye', [('Fare', '1: yakın · 2: uzanılıyor · +2 klavyeyle farklı yüzeyde · +1 parmak ucuyla kavrama · +1 bilek desteği bileğe basıyor · süre −1/0/+1'), ('Klavye', '1: bilek düz · 2: bilek geriye bükük · +1 yana sapma · +1 çok yüksek · +1 baş üstüne uzanma · +1 ayar yok · süre −1/0/+1')])
        + "<div class='iki' style='grid-template-columns:1fr 1fr 1fr;gap:3mm'>" + tt('Sandalye: yük.+der. \\ kolçak+sırt', V['ROSA_CHAIR'], range(2, 9), range(2, 10)) + tt('Telefon \\ ekran', V['ROSA_B'], range(7), range(8)) + tt('Fare \\ klavye', V['ROSA_C'], range(8), range(8)) + '</div>'
        + "<div class='formul'>Sandalye tablosu ____ + süre ____ = <b>____</b> &nbsp; Ekran-telefon <b>____</b> &nbsp; Fare-klavye <b>____</b><br>ROSA = üçünün en büyüğü = <b>____</b></div><b>5 ve üzeri: değiştir ya da ayrıntılı değerlendir.</b>" + dip('Sonne, Villalta ve Andrews (2012). Örnek ve Excel: ysfdurak.com/tr/rehber/ofis-ergonomisi-rosa'))
def gurultu_html():
    s = lambda n: "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in ('No', 'Saat aralığı', 'Ortam / iş', 'LAeq, dB(A)', 'Süre T, saat', 'T ÷ 8 × 10^(L÷10)')) + '</tr>' + ''.join(f'<tr style="height:8mm"><td>{i}</td>' + '<td></td>' * 5 + '</tr>' for i in range(1, n + 1)) + '<tr><th colspan=5 style="text-align:right">Toplam</th><td></td></tr></table>'
    u = sk([('L, dB(A)', '')] + [(x, '') for x in range(76, 96, 2)], [['10^(L÷10), milyon'] + [f'{10**(x/10)/1e6:.0f}' for x in range(76, 96, 2)]])
    e = sk([('Değer', ''), ('LEX,8h', ''), ('Tepe, dB(C)', ''), ('Ne gerekir?', '')], [['Alt eylem', '80 dB(A)', 135, 'Koruyucu sağla, bilgilendir ve eğit, isteyene işitme testi'], ['Üst eylem', '85 dB(A)', 137, 'Önlem programı, koruyucu zorunlu, alan işaretli'], ['Sınır değer', '87 dB(A)', 140, 'Koruyucunun etkisiyle birlikte bile aşılmaz, hemen önlem']])
    return f"<h1>Günlük gürültü maruziyeti formu</h1>{ust_h(tr)}<h2>1. Gün içindeki ortamlar</h2>{s(10)}<h2>Hazır değerler</h2>{u}<div class='formul'>LEX,8h = 10 × log₁₀ (toplam) = <b>________ dB(A)</b> &nbsp;&nbsp; Ölçüm cihazı ve kalibrasyon tarihi: ____________________</div><h2>2. Yönetmelikteki değerlerle karşılaştır</h2>{e}<h2>3. Önlem (önce kaynakta, sonra yayılmada, en son kulak koruyucu)</h2><table>" + '<tr style="height:9mm"><td></td><td style="width:40mm"></td><td style="width:30mm"></td></tr>' * 3 + f"</table><p>Sütunlar: önlem, sorumlu, termin. Önlemden sonra yeniden ölç: LEX,8h ________</p>{dip('Çalışanların Gürültü ile İlgili Risklerden Korunmalarına Dair Yönetmelik. Örnek ve Excel: ysfdurak.com/tr/rehber/gurultu-maruziyeti-hesaplama')}"
def wbgt_html(D):
    import math
    n = lambda x: f'{x:.1f}' if D(0, 1) else f'{x:.1f}'.replace('.', ',')
    s = "<table class='goz'><tr>" + ''.join(f'<th>{x}</th>' for x in D(('No', 'Saat', 'Yer / iş', 'tnw', 'tg', 'ta', 'WBGT', 'Referans', 'Fark'), ('No.', 'Time', 'Place / job', 'tnw', 'tg', 'ta', 'WBGT', 'Reference', 'Diff.'))) + '</tr>' + ''.join(f'<tr style="height:8mm"><td>{i}</td>' + '<td></td>' * 8 + '</tr>' for i in range(1, 13)) + '</table>'
    r = sk([(x, '') for x in D(('İş yükü', 'Isıya alışık', 'Alışık değil'), ('Workload', 'Acclimatised', 'Not acclimatised'))], [[D(x, y), n(56.7 - 11.5 * math.log10(m)) + ' °C', n(59.9 - 14.1 * math.log10(m)) + ' °C'] for m, x, y in IS])
    return f"<h1>{D('Isı stresi (WBGT) ölçüm formu', 'Heat stress (WBGT) measurement sheet')}</h1>{ust_h(D)}<div class='formul'>{D('İç ortam ya da gölge: <b>WBGT = 0,7 × tnw + 0,3 × tg</b><br>Güneş altında: <b>WBGT = 0,7 × tnw + 0,2 × tg + 0,1 × ta</b>', 'Indoors or shade: <b>WBGT = 0.7 × tnw + 0.3 × tg</b><br>In direct sun: <b>WBGT = 0.7 × tnw + 0.2 × tg + 0.1 × ta</b>')}</div><p>{D('tnw doğal yaş termometre · tg glob termometre (150 mm) · ta kuru termometre. Günün en sıcak saatlerini kapsa.', 'tnw natural wet-bulb · tg globe (150 mm) · ta air temperature. Cover the hottest hours of the day.')}</p>{s}<h2>{D('Referans değerler (standart iş kıyafeti)', 'Reference values (standard work clothing)')}</h2>{r}<p><b>{D('WBGT referansı aşıyorsa: iş yükünü azalt, süreyi kısalt, ortamı iyileştir, ayrıntılı değerlendir. Sınıra yakınsa: su, gölge, izleme.', 'If WBGT exceeds the reference: lighten the work, shorten it, improve the environment, assess in detail. Near the limit: water, shade, monitoring.')}</b></p>{dip(D('ISO 7243:2017. Örnek ve hesaplayıcı: ysfdurak.com/tr/rehber/isi-stresi-wbgt', 'ISO 7243:2017. Worked example and calculator: ysfdurak.com/en/guides/wbgt-heat-stress'))}"

def pdfler():
    with sync_playwright() as pw:
        b = pw.chromium.launch(); s = b.new_page()
        for ad, h, dil in (('rula-formu', rula_html(), 'tr'), ('owas-formu', owas_html(), 'tr'), ('rosa-formu', rosa_html(), 'tr'), ('gurultu-formu', gurultu_html(), 'tr'), ('wbgt-formu', wbgt_html(tr), 'tr'), ('wbgt-worksheet', wbgt_html(en), 'en')):
            baslik = h.split('<h1>')[1].split('</h1>')[0]
            s.set_content(f"<!doctype html><html lang='{dil}'><head><title>{baslik} | Yusuf Durak</title><style>{CSS}{EK}</style></head><body>{h}</body></html>")
            s.pdf(path=str(CIKTI / f'{ad}.pdf'), prefer_css_page_size=True, print_background=True, tagged=True)
        b.close()

if __name__ == '__main__':
    rula_xlsx(); owas_xlsx(); rosa_xlsx(); gurultu_xlsx(); wbgt_xlsx(tr, 'wbgt-formu.xlsx'); wbgt_xlsx(en, 'wbgt-worksheet.xlsx'); pdfler()
    for f in sorted(CIKTI.iterdir()): print(f.name, f.stat().st_size)
