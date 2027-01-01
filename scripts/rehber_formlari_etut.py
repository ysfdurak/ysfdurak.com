#!/usr/bin/env python3
"""İş etüdü rehberlerinin formları (TR, EN; İngilizcesi en_ceviri.py sözlüğünden): zaman etüdü, iş örneklemesi, hat dengeleme, balık kılçığı + 5 Neden.

Her formun boş hâli ve dikim hattı vakasıyla doldurulmuş örneği vardır. Ölçümler scripts/veri/dikim-hatti.json'dan gelir.
Çalıştırma: python3 scripts/rehber_formlari_etut.py   (openpyxl, playwright + Chromium, LibreOffice ister)
"""
import io, json, re
from openpyxl import Workbook
from openpyxl.formatting.rule import DataBarRule, FormulaRule
from openpyxl.styles import PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from PIL import Image
from playwright.sync_api import sync_playwright

from rehber_formlari import ACIK, CIKTI, CSS, KOK, KOYU, RISK, H, baski, sonuclu_kaydet, ust, yaz
from en_ceviri import cevir_isaretleme, cevir_kitap
from rehber_vaka_grafigi import kilcik

V = json.loads((KOK / 'scripts/veri/dikim-hatti.json').read_text(encoding='utf-8'))
IKI = sum(V['iki_makine']) / 20 * 1.08 * 1.15
STD = [sum(a['olcum']) / 20 * 1.08 * 1.15 for a in V['adim']]
KAYNAK = 'Form ve anlatım: ysfdurak.com/tr/rehber/'


def bas(ws, r, basliklar):
    for i, x in enumerate(basliklar): yaz(ws, f'{H(i + 1)}{r}', x, True, KOYU, renk='FFFFFF', orta=True, boy=10)
def en(ws, g):
    for i, x in enumerate(g): ws.column_dimensions[H(i + 1)].width = x
def renk(ws, aralik, f, k): ws.conditional_formatting.add(aralik, FormulaRule(formula=[f], fill=PatternFill('solid', bgColor=RISK[k]), stopIfTrue=True))
def liste(ws, aralik, f, ileti='Listeden seç.'):
    dv = DataValidation(type='list', formula1=f, allow_blank=True, showErrorMessage=True, error=ileti); ws.add_data_validation(dv); dv.add(aralik)
def etiket(ws, h, ad, hv, v, bicim=None):
    yaz(ws, h, ad, True, ACIK, boy=10); yaz(ws, hv, v, girdi=True, orta=True, bicim=bicim)
def tek(ws): baski(ws, True); ws.page_setup.fitToHeight = 1
def dip(ws, r, son, m):
    yaz(ws, f'A{r}', m, renk='5A6772', boy=9, cerceve=False); ws.merge_cells(f'A{r}:{son}{r}'); ws.row_dimensions[r].height = 30


EN_AD = {'zaman-etudu': 'time-study', 'is-orneklemesi': 'work-sampling', 'hat-dengeleme': 'line-balancing', 'balik-kilcigi': 'fishbone'}
def kaydet(wb, ad):
    sonuclu_kaydet(wb, CIKTI / f'{ad}-formu.xlsx'); cevir_kitap(wb); sonuclu_kaydet(wb, CIKTI / f'{EN_AD[ad]}-worksheet.xlsx')


# ---------- Zaman etüdü ----------
def zaman_xlsx():
    wb = Workbook()
    def sayfa(ws, dolu):
        ust(ws, 'ZAMAN ETÜDÜ GÖZLEM FORMU', 'Sarı hücreleri doldur: her satır bir adım, her sütun bir ölçüm (saniye). Ortalama, gereken ölçüm sayısı ve standart süre hesaplanır.', 'AD')
        etiket(ws, 'A3', 'İş / hat', 'B3', 'Elbise dikim hattı (vaka)' if dolu else None)
        for h, ad, hv, v, b in (('C3', 'Hedef hata', 'F3', .05, '0%'), ('H3', 'Güven', 'J3', .95, '0%'), ('L3', 'Tolerans', 'N3', .15 if dolu else None, '0%'), ('P3', 'Tolerans nasıl eklenir?', 'T3', 'Normal × (1 + tolerans)', None)):
            etiket(ws, h, ad, hv, v, b)
        for a in ('C3:E3', 'F3:G3', 'H3:I3', 'J3:K3', 'L3:M3', 'N3:O3', 'P3:S3', 'T3:Y3'): ws.merge_cells(a)
        liste(ws, 'T3', '"Normal × (1 + tolerans),Normal ÷ (1 − tolerans)"'); ws.row_dimensions[3].height = 22
        bas(ws, 4, ['No', 'Adım (başlangıç → bitiş anı)', *range(1, 21), 'Adet', 'Ortalama', 'Std. sapma', 'Hata', 'Gereken ölçüm', 'Yeter mi?', 'Tempo', 'Standart süre']); ws.row_dimensions[4].height = 30
        for i in range(15):
            r = 5 + i; a = V['adim'][i] if dolu and i < 13 else None; g = f'C{r}:V{r}'
            yaz(ws, f'A{r}', i + 1, orta=True); yaz(ws, f'B{r}', a and a['ad'], girdi=True, boy=10)
            for k in range(20): yaz(ws, f'{H(3 + k)}{r}', a and a['olcum'][k], girdi=True, orta=True, boy=9)
            yaz(ws, f'AC{r}', 1.08 if a else None, girdi=True, orta=True, bicim='0%')
            for h, f, b in (('W', f'=IF(COUNT({g})=0,"",COUNT({g}))', '0'), ('X', f'=IF(COUNT({g})=0,"",AVERAGE({g}))', '0.0'), ('Y', f'=IF(COUNT({g})<2,"",STDEV({g}))', '0.0'),
                            ('Z', f'=IF(OR(COUNT({g})<2,N(X{r})=0),"",TINV(1-$J$3,W{r}-1)*Y{r}/SQRT(W{r})/X{r})', '0.0%'),
                            ('AA', f'=IF(OR(COUNT({g})<2,N(X{r})=0),"",IF(Y{r}=0,2,SUMPRODUCT(--(Hesap!$B$4:$B$502*Y{r}/X{r}>$F$3))+2))', '0'),
                            ('AB', f'=IF(AA{r}="","",IF(Z{r}<=$F$3,"Evet","Hayır"))', None),
                            ('AD', f'=IF(OR(X{r}="",AC{r}="",$N$3=""),"",IF(LEFT($T$3,8)="Normal ÷",X{r}*AC{r}/(1-$N$3),X{r}*AC{r}*(1+$N$3)))', '0.0')):
                yaz(ws, f'{h}{r}', f, h == 'AD', ACIK, bicim=b, orta=True, boy=10)
            ws.row_dimensions[r].height = 24
        renk(ws, 'AB5:AB19', '$AB5="Hayır"', 'y'); renk(ws, 'AB5:AB19', '$AB5="Evet"', 'd')
        yaz(ws, 'A20', 'Toplam iş içeriği (sn)', True, ACIK); ws.merge_cells('A20:AC20'); yaz(ws, 'AD20', '=IF(COUNT(AD5:AD19)=0,"",SUM(AD5:AD19))', True, ACIK, bicim='0', orta=True)
        dip(ws, 21, 'AD', 'Bekleme, arıza ve işle ilgisiz süreleri ortalamaya yazma, ayrıca not et. ' + KAYNAK + 'zaman-etudu-nasil-yapilir')
        en(ws, [5, 30, *[5] * 20, 7, 9, 8, 7, 9, 8, 8, 10]); ws.freeze_panes = 'C5'; tek(ws)
    a = wb.active; a.title = 'Form'; sayfa(a, False); sayfa(wb.create_sheet('Örnek'), True)
    h = wb.create_sheet('Hesap'); yaz(h, 'A1', 'Gereken ölçüm için yardımcı tablo: t ÷ √n', True, cerceve=False); yaz(h, 'A2', 'Güven düzeyi formdan gelir. Bu sayfaya dokunma.', cerceve=False, boy=9); bas(h, 3, ['n', 't ÷ √n'])
    for n in range(2, 501): h[f'A{n + 2}'] = n; h[f'B{n + 2}'] = f'=TINV(1-Form!$J$3,A{n + 2}-1)/SQRT(A{n + 2})'
    en(h, [12, 14]); h.sheet_state = 'hidden'; kaydet(wb, 'zaman-etudu')


# ---------- İş örneklemesi ----------
EN_AZ = 30   # daha az gözlemde pay rastlantıdır: gereken sayı p = 0,5 ile (en kötü durum) hesaplanır, aralık yazılmaz
def ornekleme_xlsx():
    wb = Workbook(); D = ['Çalışıyor', 'Ayar', 'Operatör yok', 'Malzeme yok', 'Tamir']
    def sayfa(ws, dolu):
        ust(ws, 'İŞ ÖRNEKLEMESİ GÖZLEM FORMU', 'Önce kategorileri yaz, sonra her gözlemde saati ve kategoriyi gir. Pay, güven aralığı ve gereken gözlem hesaplanır.', 'J')
        etiket(ws, 'A3', 'Kişi / makine', 'C3', 'Birinci omuz dikişi' if dolu else None); ws.merge_cells('A3:B3'); ws.merge_cells('C3:D3')
        etiket(ws, 'F3', 'Hedef hata (± puan)', 'G3', .05, '0%')
        bas(ws, 4, ['No', 'Saat', 'Ne görüldü?', 'Not']); n = 120; son = 4 + n
        for i, x in enumerate(['Kategori', 'Gözlem', 'Pay', '%95 alt', '%95 üst']): yaz(ws, f'{H(6 + i)}4', x, True, KOYU, renk='FFFFFF', orta=True, boy=10)
        for i in range(8):
            r = 5 + i; yaz(ws, f'F{r}', D[i] if dolu and i < 5 else None, girdi=True)
            p, t = f'H{r}', '$G$13'
            yaz(ws, f'G{r}', f'=IF(F{r}="","",COUNTIF($C$5:$C${son},F{r}))', dolgu=ACIK, orta=True)
            yaz(ws, p, f'=IF(OR(F{r}="",{t}=0),"",G{r}/{t})', True, ACIK, bicim='0.0%', orta=True)
            # İlk 30 gözlemde aralık yazılmaz; pay %0 ya da %100 iken üçler kuralı (3 ÷ n), yoksa aralık sıfır genişlikte çıkar
            for h, s, uc in (('I', '-', f'IF({p}=1,1-3/{t},0)'), ('J', '+', f'IF({p}=0,3/{t},1)')): yaz(ws, f'{h}{r}', f'=IF({p}="","",IF({t}<{EN_AZ},"",IF({p}*(1-{p})=0,{uc},M{"AX" if s == "-" else "IN"}({0 if s == "-" else 1},{p}{s}1.96*SQRT({p}*(1-{p})/{t})))))', dolgu=ACIK, bicim='0.0%', orta=True)
        yaz(ws, 'F13', 'Toplam gözlem', True, ACIK); yaz(ws, 'G13', '=SUM(G5:G12)', True, ACIK, orta=True)
        yaz(ws, 'F14', 'Gereken gözlem', True, ACIK); yaz(ws, 'G14', f'=IF(OR(G13=0,N(G3)<=0),"",ROUNDUP(1.96^2*IF(OR(G13<{EN_AZ},I14=0),0.25,I14)/G3^2,0))', True, ACIK, orta=True)
        yaz(ws, 'H14', 'En geniş p×(1−p)', dolgu=ACIK, boy=9); yaz(ws, 'I14', '=IF(G13=0,"",MAX(K5:K12))', dolgu=ACIK, bicim='0.000', orta=True)
        for r in range(5, 13): ws[f'K{r}'] = f'=IF(H{r}="",0,H{r}*(1-H{r}))'
        ws.column_dimensions['K'].hidden = True
        yaz(ws, 'F15', 'Durum', True, ACIK); yaz(ws, 'G15', f'=IF(G14="","",IF(G13<{EN_AZ},"Henüz erken: en az {EN_AZ} gözlem topla",IF(G13>=G14,"Gözlem yeterli",(G14-G13)&" gözlem daha gerekli")))', True, ACIK, orta=True); ws.merge_cells('G15:J15')
        yaz(ws, 'F16', 'Okunamayan', True, ACIK); yaz(ws, 'G16', f'=IF(COUNTA(C5:C{son})=G13,"Yok",(COUNTA(C5:C{son})-G13)&" gözlemin kategorisi listede yok")', dolgu=ACIK, orta=True); ws.merge_cells('G16:J16')
        renk(ws, 'G15:J15', 'LEFT($G$15,6)="Gözlem"', 'd'); renk(ws, 'G15:J15', '$G$15<>""', 'o')
        liste(ws, f'C5:C{son}', '$F$5:$F$12', 'Kategoriyi sağdaki listeden seç.')
        for i in range(n):
            r = 5 + i; g = V['gozlem'][i] if dolu and i < 70 else (None, None); yaz(ws, f'A{r}', i + 1, orta=True)
            for h, x in zip('BCD', (*g, None)): yaz(ws, f'{h}{r}', x, girdi=True, orta=h == 'B', boy=10)
            if i < 12: ws.row_dimensions[r].height = 20
        yaz(ws, 'F18', 'Gözlem anlarını önceden rastgele seç. Gördüğün ilk anı yaz, düzeltme. Nota nedenini yaz.', renk='5A6772', boy=9, cerceve=False); ws.merge_cells('F18:J20')
        yaz(ws, 'F21', KAYNAK + 'is-orneklemesi-nedir', renk='5A6772', boy=9, cerceve=False); ws.merge_cells('F21:J22')
        en(ws, [6, 9, 20, 26, 3, 20, 10, 16, 10, 10]); ws.freeze_panes = 'A5'; ws.print_title_rows = '4:4'; baski(ws)
    a = wb.active; a.title = 'Form'; sayfa(a, False); sayfa(wb.create_sheet('Örnek'), True); kaydet(wb, 'is-orneklemesi')


# ---------- Hat dengeleme ----------
GRUP = [1, 2, 3, 3, 4, 4, 4, 5, 5, 6, 7, 8, 9]; KISI = [2, 1, 1, 2, 3, 1, 4, 1, 2]
def hat_satir(sonra): return [(a['ad'] + (' (iki makinede ölçülen iş)' if sonra and i == 10 else ''), round(2 * IKI if sonra and i == 10 else STD[i], 1), GRUP[i] if sonra else i + 1) for i, a in enumerate(V['adim'])]
def hat_xlsx():
    wb = Workbook()
    def sayfa(ws, veri, kisi):
        ust(ws, 'HAT DENGELEME FORMU', 'Sarı hücreleri doldur: adımları iş sırasıyla yaz, her adıma istasyon numarası ver. Taktın üstünde kalan istasyonda kişi sayısını artır. Yük ve denge verimi yenilenir.' + (' Mola ve talep örnek için varsayıldı.' if veri else ''), 'K')
        for c, ad, v in (('A', 'Vardiya (dk)', 480), ('D', 'Mola ve duruş (dk)', 30), ('G', 'Günlük talep (adet)', 220)):
            hv = H(ord(c) - 64 + 2); etiket(ws, f'{c}3', ad, f'{hv}3', v if veri else None); ws.merge_cells(f'{c}3:{H(ord(c) - 64 + 1)}3')
        yaz(ws, 'J3', 'Takt (sn)', True, ACIK, orta=True); yaz(ws, 'K3', '=IF(OR(C3="",I3="",I3=0),"",(C3-F3)*60/I3)', True, ACIK, bicim='0.0', orta=True); ws.row_dimensions[3].height = 24
        for h, x in zip('ABCDFGHIJK', ('No', 'Adım', 'Süre (sn)', 'İstasyon', 'İstasyon', 'Yük (sn)', 'Kişi', 'Kişi başına yük', 'Takta göre', 'Grafik')): yaz(ws, f'{h}5', x, True, KOYU, renk='FFFFFF', orta=True, boy=10)
        for i in range(20):
            r = 6 + i; s = veri[i] if veri and i < len(veri) else (None,) * 3; yaz(ws, f'A{r}', i + 1, orta=True)
            for h, x in zip('BCD', s): yaz(ws, f'{h}{r}', x, girdi=True, orta=h != 'B', bicim='0.0' if h == 'C' else None, boy=10)
            ws.row_dimensions[r].height = 20
            if i >= 15: continue
            yaz(ws, f'F{r}', i + 1, orta=True); yaz(ws, f'G{r}', f'=IF(SUMIF($D$6:$D$25,F{r},$C$6:$C$25)=0,"",SUMIF($D$6:$D$25,F{r},$C$6:$C$25))', dolgu=ACIK, bicim='0.0', orta=True)
            yaz(ws, f'H{r}', kisi[i] if kisi and i < len(kisi) else None, girdi=True, orta=True)
            yaz(ws, f'I{r}', f'=IF(G{r}="","",IF(N(H{r})<=0,"kişi yaz",G{r}/H{r}))', True, ACIK, bicim='0.0', orta=True)
            yaz(ws, f'J{r}', f'=IF(OR(NOT(ISNUMBER(I{r})),$K$3=""),"",IF(I{r}>$K$3,"Taktın üstünde","Tamam"))', dolgu=ACIK, orta=True, boy=10); yaz(ws, f'K{r}', f'=I{r}', boy=9, renk='5A6772', bicim='0')
        renk(ws, 'J6:J20', '$J6="Taktın üstünde"', 'y'); renk(ws, 'J6:J20', '$J6="Tamam"', 'd')
        ws.conditional_formatting.add('K6:K20', DataBarRule(start_type='num', start_value=0, end_type='max', color='1F5F8B', showValue=False))
        for r, ad, f, b in ((22, 'En yüklü (darboğaz)', '=IF(COUNT(I6:I20)=0,"",MAX(I6:I20))', '0.0" sn"'), (23, 'En az istasyon', '=IF(OR(K3="",SUM(C6:C25)=0),"",ROUNDUP(SUM(C6:C25)/K3-0.000000001,0))', '0'),
                            (24, 'Denge verimi', '=IF(OR(I22="",COUNTIF(I6:I20,"kişi yaz")>0),"",SUM(G6:G20)/(SUMIF(G6:G20,">0",H6:H20)*I22))', '0%'), (25, 'Günlük çıktı', '=IF(OR(I22="",C3=""),"",ROUNDDOWN((C3-F3)*60/I22,0))', '0')):
            yaz(ws, f'F{r}', ad, True, ACIK); ws.merge_cells(f'F{r}:H{r}'); yaz(ws, f'I{r}', f, True, ACIK, bicim=b, orta=True)
        yaz(ws, 'J22', '=IF(SUM(G6:G20)<>SUM(C6:C25),"İstasyon numarası eksik adım var","")', renk='B42318', boy=10, cerceve=False); ws.merge_cells('J22:K25')
        dip(ws, 27, 'K', 'Aynı kişi iki işi yapabiliyorsa ikisine aynı istasyon numarasını ver. İş sırasını bozma: bir adım, kendinden önceki işin istasyonundan daha küçük numaralı istasyona verilemez. ' + KAYNAK + 'hat-dengeleme-yamazumi')
        en(ws, [5, 34, 10, 10, 3, 10, 10, 8, 12, 16, 24]); tek(ws)
    a = wb.active; a.title = 'Form'; sayfa(a, None, None); sayfa(wb.create_sheet('Örnek önce'), hat_satir(False), [1] * 13); sayfa(wb.create_sheet('Örnek sonra'), hat_satir(True), KISI); kaydet(wb, 'hat-dengeleme')


# ---------- Balık kılçığı ----------
DAL = [('Yerleşim', ['kötü yerleşim', 'gereksiz taşıma']), ('Makine', ['malzeme eksik', 'sık arıza', 'eski teknoloji']), ('Operatör', ['bilgisizlik', 'yorgunluk']),
       ('Metot', ['iş tanımı eksik', 'standart yok', 'yanlış metot']), ('Bakım', ['bilgisizlik', 'bakım periyodu']), ('Yönetim', ['kötü planlama', 'yanlış karar'])]
KANIT = {'gereksiz taşıma': ('Gördük', 'Art arda gelen bazı istasyonlar uzak', 'Parçanın yolunu ölç'), 'standart yok': ('Gördük', 'Parçalar sayılmadan yığın halinde taşınıyor', 'Taşıma adedini belirle'),
         'kötü planlama': ('Gördük', 'Operatörler o anki duruma göre yer değiştiriyor', 'Kim, ne zaman, nereye: yaz'), 'sık arıza': ('Ölçtük', 'Bir makinede 70 gözlemin 3’ü tamir (%4)', 'O makinede öncelik değil')}
BOS6M = ['İnsan', 'Makine', 'Yöntem', 'Malzeme', 'Ölçüm', 'Çevre']
RENK = ['1F5F8B', '0F766E', '7A5195', '9A5B00', '475569', '3F6212']
def kilcik_xlsx():
    wb = Workbook()
    def sayfa(ws, dolu):
        ad = ws.title; dallar = DAL if dolu else [(x, []) for x in BOS6M]
        ust(ws, 'BALIK KILÇIĞI VE KÖK NEDEN FORMU', 'Sorunu ve nedenleri yaz; yandaki "çizim" sayfasında balık kılçığı kendiliğinden dolar. Dal adlarını işine göre değiştir.', 'F')
        etiket(ws, 'A3', 'Sorun', 'B3', 'Ara stok yığılması' if dolu else None); ws.merge_cells('B3:F3'); ws.row_dimensions[3].height = 26
        bas(ws, 4, ['Dal', 'Olası neden', 'Dayanak', 'Eldeki kanıt', 'Sıradaki iş', 'Sorumlu / tarih'])
        for k, (d, ned) in enumerate(dallar):
            for n in range(4):
                r = 5 + k * 4 + n; x = ned[n] if n < len(ned) else None; kn = KANIT.get(x, (None,) * 3) if dolu else (None,) * 3
                for h, v in zip('BCDEF', (x, *kn, None)): yaz(ws, f'{h}{r}', v, girdi=True, boy=10)
                yaz(ws, f'A{r}', d if n == 0 else None, True, girdi=True, orta=True); ws.row_dimensions[r].height = 20
            ws.merge_cells(f'A{5 + k * 4}:A{8 + k * 4}')
        liste(ws, 'C5:C28', '"Ölçtük,Gördük,Tahmin"'); renk(ws, 'C5:C28', '$C5="Ölçtük"', 'd'); renk(ws, 'C5:C28', '$C5="Gördük"', 'o'); renk(ws, 'C5:C28', '$C5="Tahmin"', 'y')
        yaz(ws, 'A30', '5 Neden', True, KOYU, renk='FFFFFF', orta=True); yaz(ws, 'B30', 'Cevap (bir öncekinin nedeni)', True, KOYU, renk='FFFFFF'); ws.merge_cells('B30:D30'); yaz(ws, 'E30', 'Nasıl doğrulandı?', True, KOYU, renk='FFFFFF'); ws.merge_cells('E30:F30')
        for i, x in enumerate(['1. Neden?', '2. Neden?', '3. Neden?', '4. Neden?', '5. Neden?', 'Kök neden', 'Önlem']):
            r = 31 + i; yaz(ws, f'A{r}', x, True, ACIK); yaz(ws, f'B{r}', None, girdi=True); ws.merge_cells(f'B{r}:D{r}'); yaz(ws, f'E{r}', None, girdi=True); ws.merge_cells(f'E{r}:F{r}'); ws.row_dimensions[r].height = 24
        dip(ws, 39, 'F', 'Beyin fırtınasından çıkan neden bir hipotezdir; ölçmeden kök neden yazma. ' + KAYNAK + '5-neden-balik-kilcigi')
        en(ws, [15, 28, 12, 38, 28, 18]); tek(ws)
        c = wb.create_sheet(ad + ' çizim'); q = f"'{ad}'!"
        yaz(c, 'A1', 'BALIK KILÇIĞI', True, boy=15, orta=True, cerceve=False); c.merge_cells('A1:G1'); yaz(c, 'A2', f'Bu sayfa "{ad}" sayfasından dolar.', renk='5A6772', boy=9, orta=True, cerceve=False); c.merge_cells('A2:G2')
        for k in range(6):
            s, ustte = H(1 + (k % 3) * 2), k < 3; b = 4 if ustte else 15
            yaz(c, f'{s}{b}', f'=IF({q}A{5 + k * 4}="","",{q}A{5 + k * 4})', True, PatternFill('solid', fgColor=RENK[k]), renk='FFFFFF', orta=True, boy=12)
            for n in range(4):
                r = (5 if ustte else 11) + n; yaz(c, f'{s}{r}', f'=IF({q}B{5 + k * 4 + n}="","",{q}B{5 + k * 4 + n})', orta=True, cerceve=False)
        for i in range(1, 7): c[f'{H(i)}9'].fill = c[f'{H(i)}10'].fill = KOYU
        yaz(c, 'G7', f'=IF({q}B3="","Sorun",{q}B3)', True, KOYU, renk='FFFFFF', orta=True, boy=15); c.merge_cells('G7:G12')
        en(c, [26, 4, 26, 4, 26, 4, 30])
        for r in range(4, 16): c.row_dimensions[r].height = 5 if r in (9, 10) else 24
        tek(c)
    a = wb.active; a.title = 'Form'; sayfa(a, False); sayfa(wb.create_sheet('Örnek'), True); kaydet(wb, 'balik-kilcigi')


# ---------- PDF: 1. sayfa boş, 2. sayfa dolu örnek ----------
EK = CSS.replace('size:A4', 'size:A4 landscape') + """.say{break-after:page}.say:last-child{break-after:auto}.say td,.say th{font-size:7.6pt;padding:.6mm 1mm}.say td{height:8mm}.orta td,.orta th{text-align:center}.ad td:nth-child(2){text-align:left}.rozet{float:right;font-size:8pt;border:1px solid #8a928c;border-radius:3mm;padding:.5mm 3mm}.ikili{display:grid;grid-template-columns:1.25fr 1fr;gap:5mm;align-items:start}.say svg{display:block;margin:0 auto;height:92mm;width:auto}.uclu{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm}"""
n1 = lambda x, b=1: f'{x + 1e-9:.{b}f}'.replace('.', ',')
def tablo(b, s, sinif='orta'): return f'<table class="{sinif}"><tr>' + ''.join(f'<th>{x}</th>' for x in b) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{"" if x is None else x}</td>' for x in r) + '</tr>' for r in s) + '</table>'
def kunye(*c): return '<table class="bas"><tr>' + ''.join(f'<th style="width:auto">{a}</th><td style="min-width:26mm">{b}</td>' for a, b in c) + '</tr></table>'
def sayfa_h(ad, dolu, govde, yol): return f'<section class="say"><h1>{"<span class=rozet>Doldurulmuş örnek: dikim hattı</span>" if dolu else ""}{ad}</h1>{govde}<div class="dip">{KAYNAK}{yol}</div></section>'
def zaman_h(d):
    s = [[i + 1, f'<div style="width:40mm">{V["adim"][i]["ad"] if d else ""}</div>', *(V['adim'][i]['olcum'] if d else [None] * 20), n1(sum(V['adim'][i]['olcum']) / 20) if d else None, '%108' if d else None, n1(STD[i]) if d else None] for i in range(13)]
    return sayfa_h('ZAMAN ETÜDÜ GÖZLEM FORMU', d, kunye(('İş / hat', 'Elbise dikim hattı' if d else ''), ('Operatör sayısı', ''), ('Tarih', ''), ('Tolerans', '%15' if d else '')) + tablo(['No', 'Adım', *[f'<div style="width:6.4mm">{k}</div>' for k in range(1, 21)], 'Ort.', 'Tempo', 'Standart'], s, 'orta ad') + '<div class="dip">Standart süre = ortalama × tempo × (1 + tolerans). Bekleme ve arızayı ortalamaya yazma, aşağıya not et.<br><br>Notlar: ______________________________________________________________________________________</div>', 'zaman-etudu-nasil-yapilir')
def ornekleme_h(d):
    g = [(i + 1, *(V['gozlem'][i] if d and i < 70 else (None, None)), None) for i in range(75)]
    blok = '<div class="uclu">' + ''.join(tablo(['No', 'Saat', 'Ne görüldü?', 'Not'], g[k:k + 25]) for k in (0, 25, 50)) + '</div>'
    from collections import Counter
    c = Counter(x for _, x in V['gozlem']).most_common() if d else [(None, None)] * 5
    oz = tablo(['Kategori', *[a or '&nbsp;' for a, _ in c], 'Toplam'], [['Gözlem', *[b for _, b in c], 70 if d else None], ['Pay', *[('%' + n1(b / .7)) if d else None for _, b in c], '%100' if d else None]])
    return sayfa_h('İŞ ÖRNEKLEMESİ GÖZLEM FORMU', d, '<style>.uclu td{height:4.6mm!important;padding:.1mm 1mm!important}</style>' + kunye(('Kişi / makine', 'Birinci omuz dikişi' if d else ''), ('Gözlemci', ''), ('Tarih', ''), ('Hedef hata', '±5 puan' if d else '')) + blok + '<div style="height:2mm"></div>' + oz, 'is-orneklemesi-nedir')
def hat_h(d):
    v = hat_satir(True) if d else [(None,) * 3] * 15; adim = [(i + 1, a, n1(s) if s else None, k) for i, (a, s, k) in enumerate(v)]; ist = []
    for i in range(13):
        if d and i < 9: y = sum(s for _, s, k in v if k == i + 1); ist.append((i + 1, n1(y), KISI[i], n1(y / KISI[i]), 'Tamam'))
        else: ist.append((i + 1, None, None, None, None))
    oz = [('En yüklü kişi', '118,3 sn'), ('Denge verimi', '%89'), ('Günlük çıktı', '228')]
    return sayfa_h('HAT DENGELEME FORMU', d, kunye(('Vardiya (dk)', 480 if d else ''), ('Mola (dk)', '30 (varsayım)' if d else ''), ('Talep / gün', '220 (varsayım)' if d else ''), ('Takt (sn)', '122,7' if d else '')) + '<div class="ikili">' + tablo(['No', 'Adım (iş sırasıyla)', 'Süre (sn)', 'İstasyon'], adim, 'orta ad') + '<div>' + tablo(['İstasyon', 'Yük (sn)', 'Kişi', 'Kişi başına', 'Takta göre'], ist) + '<div style="height:3mm"></div>' + tablo(['Sonuç', ''], [(a, b if d else None) for a, b in oz]) + '<div class="dip">Takt = (vardiya − mola) × 60 ÷ talep<br>Denge verimi = yüklerin toplamı ÷ (kişi × en büyük kişi başına yük)</div></div></div>', 'hat-dengeleme-yamazumi')
def kilcik_h(d):
    dal = DAL if d else [(a, [' '] * 3) for a in BOS6M]; cizim = kilcik(['Ara stok', 'yığılması'] if d else ['Sorun'], dal[:3], dal[3:])
    kan = [(a, *k) for a, k in KANIT.items()] if d else [(None,) * 4] * 4
    return sayfa_h('BALIK KILÇIĞI VE KÖK NEDEN FORMU', d, kunye(('Sorun', 'Ara stok yığılması' if d else ''), ('Katılanlar', ''), ('Tarih', '')) + cizim + tablo(['Olası neden', 'Ölçtük / gördük / tahmin', 'Eldeki kanıt', 'Sıradaki iş'], kan, '') + ('' if d else '<div style="height:2mm"></div>' + tablo(['1. Neden?', '2. Neden?', '3. Neden?', '4. Neden?', 'Kök neden'], [(None,) * 5]).replace('<td>', '<td style="height:13mm;width:20%">')), '5-neden-balik-kilcigi')
def pdfler():
    gorsel = KOK / 'public/img/rehber/formlar'; gorsel.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); s = b.new_page()
        for ad, f in (('zaman-etudu', zaman_h), ('is-orneklemesi', ornekleme_h), ('hat-dengeleme', hat_h), ('balik-kilcigi', kilcik_h)):
            for dil in ('tr', 'en'):
                ce = (lambda x: x) if dil == 'tr' else en_html
                yol = f'{ad}-formu' if dil == 'tr' else f'{EN_AD[ad]}-worksheet'; h = ce(f(False) + f(True)); baslik = h.split('<h1>')[1].split('</h1>')[0]
                s.set_content(f"<!doctype html><html lang='{dil}'><head><title>{baslik}</title><style>{EK}</style></head><body>{h}</body></html>")
                s.pdf(path=str(CIKTI / f'{yol}.pdf'), prefer_css_page_size=True, print_background=True, tagged=True)
                if ad != 'balik-kilcigi':
                    s.set_viewport_size({'width': 1060, 'height': 600}); s.set_content(f"<!doctype html><html lang='{dil}'><head><style>{EK}body{{padding:16px}}</style></head><body>{ce(f(True))}</body></html>")
                    im = Image.open(io.BytesIO(s.screenshot(full_page=True))); im.save(gorsel / f'{yol}.webp', 'WEBP', quality=82); print(yol, im.size)
        b.close()
def en_html(x):
    stil = re.findall(r'<style>.*?</style>', x); x = re.sub(r'<style>.*?</style>', '<style></style>', x); x = cevir_isaretleme('>' + x + '<')[1:-1]
    for k in stil: x = x.replace('<style></style>', k, 1)
    return x


if __name__ == '__main__':
    for f in (zaman_xlsx, ornekleme_xlsx, hat_xlsx, kilcik_xlsx, pdfler): f()
    import pdf_baglanti; pdf_baglanti.hepsi()   # rehber adresi tıklanır, belge bilgisi tek biçim (scripts/pdf_baglanti.py)
    for ad, en in EN_AD.items(): print(ad, *[(CIKTI / x).stat().st_size for x in (f'{ad}-formu.xlsx', f'{ad}-formu.pdf', f'{en}-worksheet.xlsx', f'{en}-worksheet.pdf')])
