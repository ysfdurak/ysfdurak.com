#!/usr/bin/env python3
"""İş etüdü rehberlerinin İngilizce çizimleri ve formları: Türkçesi üretildikten sonra metinler buradaki sözlükle çevrilir.

Sözlükte olmayan ya da Türkçe harf kalan metin hata verir; Türkçe çizim değişince İngilizcesi sessizce eski kalmaz.
Çizimler: python3 scripts/en_ceviri.py   Formlar: scripts/rehber_formlari_etut.py bu modülü kullanır.
"""
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
AD = {
    # dikim adımları
    'Tünel kırma (ütü)': 'Press waist casing', 'Ön tünel çizimi': 'Mark casing line', 'Etiket ve kart takma': 'Attach label and tag', 'Birinci omuz çakma': 'Tack first shoulder', 'Yaka biyesi': 'Neck binding',
    'İkinci omuz çakma': 'Tack second shoulder', 'Kol biyeleri': 'Sleeve binding', 'Yan kapama': 'Close side seams', 'Etek reçme': 'Coverstitch hem', 'Tünel dikişi birleştirme': 'Join casing ends',
    'Beden tünel takma': 'Attach waist casing', 'Kol ileri geri dikişi': 'Backtack sleeves', 'Arma dikişi': 'Sew on badge', 'Beden tünel takma (iki makinede ölçülen iş)': 'Attach waist casing (two-machine reading)',
    'Ütü ×2': 'Pressing ×2', 'Çizim': 'Marking', 'Etiket, birinci omuz': 'Label, first shoulder', 'Yaka biyesi, ikinci omuz, kol biyeleri ×2': 'Neck, second shoulder, sleeve binding ×2',
    'Yan kapama, etek reçme ×3': 'Side seams, hem ×3', 'Tünel birleştirme': 'Join casing ends', 'Beden tünel ×4': 'Waist casing ×4', 'Kol ileri geri': 'Backtack sleeves', 'Arma ×2': 'Badge ×2', 'Omuz dikişi': 'Shoulder tack', 'Birinci omuz dikişi': 'First shoulder tack',
    # çizimler
    'İlk darboğaz': 'First bottleneck', 'İkinci makineden sonraki darboğaz': 'Bottleneck after the second machine', 'Diğer istasyonlar': 'Other stations', '2 makine: 207': '2 machines: 207', 'Beden tünel adımı': 'Waist casing step', 'Bütün hat': 'Whole line',
    'takt 123 sn': 'takt 123 s', 'İş': 'Step', 'sn': 's', 'Toplam': 'Total', 'Makine durdu': 'The machine stopped', 'Aşırı yük, sigorta attı': 'Overload blew the fuse', 'Yatak yeterince yağlanmıyor': 'Bearing short of lubrication', 'Yağ pompası yeterince basmıyor': 'Oil pump not drawing enough',
    'Pompa mili aşınmış': 'Pump shaft worn', 'Süzgeç yok, metal talaşı giriyor': 'No strainer, metal scrap gets in', 'neden?': 'why?', 'belirti': 'symptom', 'kök neden': 'root cause', 'Ara stok': 'Work piles', 'yığılması': 'up',
    'Yerleşim': 'Layout', 'Makine': 'Machine', 'Operatör': 'Operator', 'Metot': 'Method', 'Bakım': 'Maintenance', 'Yönetim': 'Management', 'kötü yerleşim': 'poor layout', 'gereksiz taşıma': 'extra transport', 'malzeme eksik': 'parts missing', 'sık arıza': 'breakdowns', 'eski teknoloji': 'old technology',
    'bilgisizlik': 'lack of skill', 'yorgunluk': 'fatigue', 'iş tanımı eksik': 'unclear job', 'standart yok': 'no standard', 'yanlış metot': 'wrong method', 'bakım periyodu': 'service interval', 'kötü planlama': 'poor planning', 'yanlış karar': 'wrong decision',
    'Günün başı': 'Start of day', 'Günün sonu': 'End of day', 'Çalışıyor: 48': 'Running: 48', 'Ayar: 8 (A)': 'Set-up: 8 (S)', 'Operatör yok: 7 (O)': 'No operator: 7 (O)', 'Malzeme yok: 4 (M)': 'No material: 4 (M)', 'Tamir: 3 (T)': 'Repair: 3 (R)', 'A': 'S', 'T': 'R', 'O': 'O', 'M': 'M',
    '70 gözlem': '70 observations', '332 gözlem': '332 observations', 'ortalama': 'mean', '9 ölçüm gerekli': '9 readings needed', '27 ölçüm gerekli': '27 readings needed', '39 ölçüm gerekli': '39 readings needed',
    'Ortalama süre': 'Mean time', 'Normal süre (tempo %105)': 'Normal time (rating 105%)', 'Standart süre (tolerans %12)': 'Standard time (allowance 12%)', 'ölçülen': 'measured', 'tempo farkı': 'rating', 'tolerans': 'allowance',
    # formlar
    'ZAMAN ETÜDÜ GÖZLEM FORMU': 'TIME STUDY OBSERVATION SHEET', 'İŞ ÖRNEKLEMESİ GÖZLEM FORMU': 'WORK SAMPLING OBSERVATION SHEET', 'HAT DENGELEME FORMU': 'LINE BALANCING WORKSHEET', 'BALIK KILÇIĞI': 'FISHBONE DIAGRAM', 'BALIK KILÇIĞI VE KÖK NEDEN FORMU': 'FISHBONE AND ROOT CAUSE WORKSHEET',
    'Form': 'Form', 'Örnek': 'Example', 'Örnek önce': 'Example before', 'Örnek sonra': 'Example after', 'Form çizim': 'Form diagram', 'Örnek çizim': 'Example diagram', 'Hesap': 'Calc',
    'Sarı hücreleri doldur: her satır bir adım, her sütun bir ölçüm (saniye). Ortalama, gereken ölçüm sayısı ve standart süre hesaplanır.': 'Fill in the yellow cells: one row per step, one column per reading (seconds). The mean, the number of readings needed and the standard time are calculated.',
    'İş / hat': 'Job / line', 'Elbise dikim hattı (vaka)': 'Dress sewing line (case)', 'Elbise dikim hattı': 'Dress sewing line', 'Hedef hata': 'Target error', 'Güven': 'Confidence', 'Tolerans': 'Allowance', 'Tolerans nasıl eklenir?': 'How is it added?', 'Normal × (1 + tolerans)': 'Normal × (1 + allowance)', 'Normal ÷ (1 − tolerans)': 'Normal ÷ (1 − allowance)', 'Normal ÷': 'Normal ÷',
    'No': 'No.', 'Adım (başlangıç → bitiş anı)': 'Step (start → end point)', 'Ölçüm': 'Measurement', 'Adet': 'Count', 'Ortalama': 'Mean', 'Std. sapma': 'Std. dev.', 'Hata': 'Error', 'Gereken ölçüm': 'Readings needed', 'Yeter mi?': 'Enough?', 'Tempo': 'Rating', 'Standart süre': 'Standard time', 'Toplam iş içeriği (sn)': 'Total work content (s)', 'Evet': 'Yes', 'Hayır': 'No',
    'Bekleme, arıza ve işle ilgisiz süreleri ortalamaya yazma, ayrıca not et. Form ve anlatım: ysfdurak.com/tr/rehber/zaman-etudu-nasil-yapilir': 'Keep waiting, breakdowns and unrelated time out of the mean and note them separately. Guide: ysfdurak.com/en/guides/time-study',
    'Gereken ölçüm için yardımcı tablo: t ÷ √n': 'Helper table for the readings needed: t ÷ √n', 'Güven düzeyi formdan gelir. Bu sayfaya dokunma.': 'The confidence level comes from the form. Do not edit this sheet.', 'n': 'n', 't ÷ √n': 't ÷ √n', 'Listeden seç.': 'Pick from the list.',
    'Önce kategorileri yaz, sonra her gözlemde saati ve kategoriyi gir. Pay, güven aralığı ve gereken gözlem hesaplanır.': 'Write the categories first, then enter the time and category of each observation. Shares, confidence intervals and the observations needed are calculated.',
    'Kişi / makine': 'Person / machine', 'Hedef hata (± puan)': 'Target error (± points)', 'Saat': 'Time', 'Ne görüldü?': 'What was seen?', 'Not': 'Note', 'Kategori': 'Category', 'Gözlem': 'Count', 'Pay': 'Share', '%95 alt': '95% low', '%95 üst': '95% high', 'Toplam gözlem': 'Total observations', 'Gereken gözlem': 'Observations needed', 'En geniş p×(1−p)': 'Largest p×(1−p)',
    'Durum': 'Status', 'Gözlem yeterli': 'Enough observations', 'Henüz erken: en az 30 gözlem topla': 'Too early: collect at least 30 observations', ' gözlem daha gerekli': ' more observations needed', 'Okunamayan': 'Not matched', 'Yok': 'None', ' gözlemin kategorisi listede yok': ' observations with a category not in the list', 'Kategoriyi sağdaki listeden seç.': 'Pick a category from the list on the right.',
    'Çalışıyor': 'Running', 'Ayar': 'Set-up', 'Operatör yok': 'No operator', 'Malzeme yok': 'No material', 'Tamir': 'Repair', 'Gözlem anlarını önceden rastgele seç. Gördüğün ilk anı yaz, düzeltme. Nota nedenini yaz.': 'Pick random observation times in advance. Record the first thing you see and do not correct it. Put the reason in the note.', 'Form ve anlatım: ysfdurak.com/tr/rehber/is-orneklemesi-nedir': 'Guide: ysfdurak.com/en/guides/work-sampling',
    'Sarı hücreleri doldur: adımları iş sırasıyla yaz, her adıma istasyon numarası ver. Taktın üstünde kalan istasyonda kişi sayısını artır. Yük ve denge verimi yenilenir.': 'Fill in the yellow cells: list the steps in work order and give each a station number. Add people to any station over takt. Loads and balance efficiency update.',
    'Vardiya (dk)': 'Shift (min)', 'Mola ve duruş (dk)': 'Breaks and stops (min)', 'Günlük talep (adet)': 'Daily demand (units)', 'Takt (sn)': 'Takt (s)', 'Adım': 'Step', 'Süre (sn)': 'Time (s)', 'İstasyon': 'Station', 'Yük (sn)': 'Load (s)', 'Kişi': 'People', 'Kişi başına yük': 'Load per person', 'Takta göre': 'Against takt', 'Grafik': 'Chart',
    'kişi yaz': 'add people', 'Taktın üstünde': 'Over takt', 'Tamam': 'OK', 'En yüklü (darboğaz)': 'Busiest (bottleneck)', 'En az istasyon': 'Minimum stations', 'Denge verimi': 'Balance efficiency', 'Günlük çıktı': 'Daily output', 'İstasyon numarası eksik adım var': 'A step has no station number',
    'Aynı kişi iki işi yapabiliyorsa ikisine aynı istasyon numarasını ver. İş sırasını bozma: bir adım, kendinden önceki işin istasyonundan daha küçük numaralı istasyona verilemez. Form ve anlatım: ysfdurak.com/tr/rehber/hat-dengeleme-yamazumi': 'If one person can do two jobs, give both the same station number. Keep the work order: a step cannot go to a lower-numbered station than the step before it. Guide: ysfdurak.com/en/guides/yamazumi-line-balancing',
    'Sorunu ve nedenleri yaz; yandaki "çizim" sayfasında balık kılçığı kendiliğinden dolar. Dal adlarını işine göre değiştir.': 'Write the problem and the causes; the fishbone on the "diagram" sheet fills itself. Rename the branches to suit your work.',
    'Sorun': 'Problem', 'Ara stok yığılması': 'Work piles up', 'Dal': 'Branch', 'Olası neden': 'Possible cause', 'Dayanak': 'Basis', 'Eldeki kanıt': 'Evidence so far', 'Sıradaki iş': 'Next step', 'Sorumlu / tarih': 'Owner / date', 'Ölçtük': 'Measured', 'Gördük': 'Seen', 'Tahmin': 'Guess',
    'İnsan': 'People', 'Yöntem': 'Method', 'Malzeme': 'Material', 'Çevre': 'Environment', '5 Neden': '5 Whys', 'Cevap (bir öncekinin nedeni)': 'Answer (the cause of the line above)', 'Nasıl doğrulandı?': 'How was it verified?', **{f'{i}. Neden?': f'Why {i}?' for i in range(1, 6)}, 'Kök neden': 'Root cause', 'Önlem': 'Countermeasure',
    'Beyin fırtınasından çıkan neden bir hipotezdir; ölçmeden kök neden yazma. Form ve anlatım: ysfdurak.com/tr/rehber/5-neden-balik-kilcigi': 'A cause from brainstorming is a hypothesis; do not call it the root cause before you measure. Guide: ysfdurak.com/en/guides/fishbone-5-whys',
    'Bu sayfa "Form" sayfasından dolar.': 'This sheet fills from the "Form" sheet.', 'Bu sayfa "Örnek" sayfasından dolar.': 'This sheet fills from the "Example" sheet.',
    'Art arda gelen bazı istasyonlar uzak': 'Some consecutive stations are far apart', 'Parçanın yolunu ölç': 'Measure the route of the part', 'Parçalar sayılmadan yığın halinde taşınıyor': 'Parts are moved in uncounted piles', 'Taşıma adedini belirle': 'Set a transfer quantity',
    'Operatörler o anki duruma göre yer değiştiriyor': 'Operators move wherever the pile is', 'Kim, ne zaman, nereye: yaz': 'Write down who moves, when and where', 'Bir makinede 70 gözlemin 3’ü tamir (%4)': 'Repair in 3 of 70 observations on one machine (4%)', 'O makinede öncelik değil': 'Not a priority on that machine',
    # yazdırılan form
    'Doldurulmuş örnek: dikim hattı': 'Completed example: sewing line', 'Operatör sayısı': 'Operators', 'Tarih': 'Date', 'Ort.': 'Mean', 'Standart': 'Standard', 'Gözlemci': 'Observer', '±5 puan': '±5 points', 'Mola (dk)': 'Breaks (min)', 'Talep / gün': 'Demand / day', '30 (varsayım)': '30 (assumed)', '220 (varsayım)': '220 (assumed)',
    'Adım (iş sırasıyla)': 'Step (in work order)', 'Kişi başına': 'Per person', 'Sonuç': 'Result', 'En yüklü kişi': 'Busiest person', 'Katılanlar': 'Taking part', 'Ölçtük / gördük / tahmin': 'Measured / seen / guess',
    'Takt = (vardiya − mola) × 60 ÷ talep': 'Takt = (shift − breaks) × 60 ÷ demand', 'Denge verimi = yüklerin toplamı ÷ (kişi × en büyük kişi başına yük)': 'Balance efficiency = total load ÷ (people × largest load per person)',
    'Standart süre = ortalama × tempo × (1 + tolerans). Bekleme ve arızayı ortalamaya yazma, aşağıya not et.': 'Standard time = mean × rating × (1 + allowance). Keep waiting and breakdowns out of the mean; note them below.',
    'Form ve anlatım: ysfdurak.com/tr/rehber/zaman-etudu-nasil-yapilir': 'Guide: ysfdurak.com/en/guides/time-study', 'Form ve anlatım: ysfdurak.com/tr/rehber/hat-dengeleme-yamazumi': 'Guide: ysfdurak.com/en/guides/yamazumi-line-balancing', 'Form ve anlatım: ysfdurak.com/tr/rehber/5-neden-balik-kilcigi': 'Guide: ysfdurak.com/en/guides/fishbone-5-whys',
}
AD['Sarı hücreleri doldur: adımları iş sırasıyla yaz, her adıma istasyon numarası ver. Taktın üstünde kalan istasyonda kişi sayısını artır. Yük ve denge verimi yenilenir. Mola ve talep örnek için varsayıldı.'] = AD['Sarı hücreleri doldur: adımları iş sırasıyla yaz, her adıma istasyon numarası ver. Taktın üstünde kalan istasyonda kişi sayısını artır. Yük ve denge verimi yenilenir.'] + ' Breaks and demand are assumed for the example.'
TURKCE = re.compile('[çğışöüÇĞİŞÖÜ]')


def cevir(m):
    """Tek metin: sözlük, yoksa sayı biçimi (1.770 → 1,770; %88 → 88%; 12,39 sn → 12.39 s)."""
    k = m.strip()
    if not k or k == '&nbsp;': return m
    if m in AD: return AD[m]
    if k in AD: return m.replace(k, AD[k])
    if k.startswith('Notlar:'): return m.replace('Notlar:', 'Notes:')
    s = re.sub(r'([+−±]?)%(\d+(?:,\d+)?)', r'\1\2%', k)
    s = re.sub(r'(\d)([.,])(\d)', lambda x: x[1] + {'.': ',', ',': '.'}[x[2]] + x[3], s)
    s = re.sub(r'(?<=\d) sn$', ' s', s); s = re.sub(r'(?<=\d) puan$', ' points', s)
    if not re.fullmatch(r'[+−±]?[\d.,:]+(%| s| points)?|[?–-]', s): raise ValueError(f'İngilizcesi yok: {m!r} (scripts/en_ceviri.py → AD)')
    return s


def cevir_isaretleme(x): return re.sub(r'>([^<>]+)<', lambda m: '>' + cevir(m[1]) + '<', x)


def cevir_formul(f):
    """Formül ve kurallardaki metin parçaları ile sayfa adları; başvurular ve işlev adları değişmez."""
    f = re.sub(r"'(Form|Örnek|Örnek önce|Örnek sonra)'!", lambda m: f"'{AD[m[1]]}'!", f).replace('Hesap!', 'Calc!')
    return re.sub(r'"([^"]*)"', lambda m: '"' + ','.join(AD.get(p, p) for p in m[1].split(',')) + '"' if m[1] not in AD else f'"{AD[m[1]]}"', f)


def cevir_kitap(wb):
    for ws in wb.worksheets:
        for satir in ws.iter_rows():
            for c in satir:
                if isinstance(c.value, str) and type(c).__name__ != 'MergedCell':
                    v = c.value; c.value = cevir_formul(v) if v.startswith('=') else AD[v] if v in AD else cevir(v)
                    assert not TURKCE.search(c.value), c.value
                c.number_format = c.number_format.replace('" sn"', '" s"')
        for dv in ws.data_validations.dataValidation: dv.formula1 = cevir_formul(dv.formula1); dv.error = AD[dv.error]
        for a in ws.conditional_formatting:
            for k in a.rules: k.formula = [x.replace('LEFT($G$15,6)="Gözlem"', 'LEFT($G$15,6)="Enough"') if 'LEFT(' in x else cevir_formul(x) for x in k.formula]
    for ws in wb.worksheets: ws.title = AD[ws.title]


CIZIM = {'5-neden/neden-zinciri': 'why-chain', '5-neden/vaka-balik-kilcigi': 'case-fishbone', 'hat-dengeleme/vaka-akis': 'case-flow', 'hat-dengeleme/vaka-dikim-hatti': 'case-stations', 'hat-dengeleme/vaka-kazanc': 'case-gain', 'hat-dengeleme/vaka-yamazumi': 'case-yamazumi',
         'is-orneklemesi/gozlem-ve-hata': 'observations-error', 'is-orneklemesi/vaka-70-gozlem': 'case-70-observations', 'is-orneklemesi/vaka-guven-araligi': 'case-interval', 'zaman-etudu/sure-basamaklari': 'time-steps', 'zaman-etudu/vaka-dagilim': 'case-spread'}
if __name__ == '__main__':
    kok = KOK / 'public/img/rehber'; (kok / 'en').mkdir(exist_ok=True)
    for tr, en in CIZIM.items():
        (kok / f'en/{en}.svg').write_text(cevir_isaretleme((kok / f'{tr}.svg').read_text(encoding='utf-8')), encoding='utf-8'); print(en)
