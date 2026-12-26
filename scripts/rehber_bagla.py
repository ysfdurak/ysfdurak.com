#!/usr/bin/env python3
"""Rehberler arası metin içi bağlantı.

Her rehberde, başka bir rehberin konusu (REBA, takt zamanı, gürültü...) metinde ilk geçtiği yerde o rehbere bağlanır.
Yalnız düz paragraf ve liste satırları; başlık, tablo, HTML, alıntı, kod ve zaten bağlantılı metin atlanır.
Sayfa başına en çok YENI_SINIR yeni bağlantı; bir hedef sayfada zaten bağlıysa yeniden bağlanmaz.

Çalıştırma: python3 scripts/rehber_bagla.py [--yaz]   (yazmadan önce değişecek satırları gösterir)
Denetim: scripts/iddialar.test.mjs "her rehbere en az 2 rehberden metin içi bağlantı" testi.
"""
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
YENI_SINIR = 4
H = 'A-Za-zÇĞİÖŞÜçğıöşü0-9'

# (kalıp, hedef) — kalıp büyük/küçük harf duyarsız; ilk uyan kalıp kazanır. Uzun ifadeler önce.
TR = [
    (r'REBA', 'reba-nasil-hesaplanir'), (r'RULA', 'rula-nedir-reba-farki'), (r'OWAS', 'owas-nedir'),
    (r'ROSA', 'ofis-ergonomisi-rosa'), (r'NIOSH kaldırma denklemi|NIOSH denklemi', 'niosh-kaldirma-denklemi'),
    (r'KIM itme[- ]çekme|itme ve çekme', 'kim-itme-cekme'), (r'KIM (?:kaldırma|yöntemi)|KIM-LHC', 'kim-yontemi-kaldirma-tasima'),
    (r'WBGT|ısı stresi', 'isi-stresi-wbgt'), (r'gürültü maruziyeti|LEX,8h', 'gurultu-maruziyeti-hesaplama'),
    (r'aydınlatma ölçümü|lüksmetre', 'aydinlatma-olcumu-nasil-yapilir'), (r'titreşim', 'titresim-maruziyeti-hesaplama'), (r'Fine[- ]Kinney', 'fine-kinney-risk-analizi'),
    (r'takt zamanı', 'takt-zamani-nedir'), (r'Yamazumi|hat dengeleme', 'hat-dengeleme-yamazumi'),
    (r'standart iş kombinasyon tablosu', 'standart-is-kombinasyon-tablosu'), (r'iş örneklemesi', 'is-orneklemesi-nedir'),
    (r'zaman etüdü', 'zaman-etudu-nasil-yapilir'), (r'5S', '5s-nedir'), (r'7 israf|yedi israf', '7-israf-nedir'),
    (r'öneri sistemi|kaizen önerisi', 'kaizen-oneri-sistemi-nasil-kurulur'), (r'STAR tekniği', 'star-teknigi-yetkinlik-mulakati'),
    (r'OEE', 'makine-durus-analizi-oee'), (r'MTBF|MTTR', 'mtbf-mttr-hesaplama'), (r'FMEA', 'fmea-nedir'), (r'8D', '8d-nedir'),
    (r'balık kılçığı|5 Neden', '5-neden-balik-kilcigi'), (r'toplantı tutanağı', 'toplanti-tutanagi-nasil-yazilir'),
    (r'DÜŞEYARA|VLOOKUP', 'duseyara-nasil-yapilir'), (r'özet tablo|pivot tablo', 'pivot-tablo-nasil-yapilir'),
]
EN = [
    (r'REBA', 'reba-assessment'), (r'RULA', 'rula-assessment'), (r'OWAS', 'owas-method'), (r'ROSA', 'rosa-office-ergonomics'),
    (r'NIOSH lifting equation', 'niosh-lifting-equation'), (r'KIM pushing and pulling|KIM-PP', 'kim-pushing-pulling'),
    (r'KIM lifting|KIM-LHC|Key Indicator Method', 'kim-lifting-holding-carrying'), (r'WBGT|heat stress', 'wbgt-heat-stress'),
    (r'noise exposure|LEX,8h', 'noise-exposure-calculation'), (r'lux meter|lighting measurement', 'workplace-lighting-measurement'), (r'vibration', 'vibration-exposure-calculation'),
    (r'Fine[- ]Kinney', 'fine-kinney-risk-assessment'), (r'Yamazumi|line balancing', 'yamazumi-line-balancing'),
    (r'work sampling', 'work-sampling'), (r'time study', 'time-study'), (r'fishbone|5 Whys', 'fishbone-5-whys'),
    (r'8D', '8d-problem-solving'),
]
DIZIN = {'tr': ('src/pages/tr/rehber', '/tr/rehber/', TR), 'en': ('src/pages/en/guides', '/en/guides/', EN)}


def govde(metin):
    """Ön bilgi (frontmatter) ile gövdeyi ayırır."""
    m = re.match(r'---\n.*?\n---\n', metin, re.S)
    return metin[:m.end()], metin[m.end():]


def bagli_hedefler(metin, onek):
    return set(re.findall(re.escape(onek) + r'([a-z0-9-]+)', metin))


def uygun_satir(s):
    t = s.lstrip()
    return bool(t) and not re.match(r'(#|\||<|>|`|!\[|\*\*Kısa cevap|\*\*Short answer)', t)


def bagla(dil, yaz=False):
    kok, onek, kurallar = DIZIN[dil]
    rapor = []
    for f in sorted((KOK / kok).glob('*.md')):
        ben = f.stem
        on, g = govde(f.read_text(encoding='utf-8'))
        var = bagli_hedefler(g, onek) | {ben}
        satirlar, yeni, kod = g.split('\n'), 0, False
        for i, s in enumerate(satirlar):
            if s.lstrip().startswith('```'):
                kod = not kod
            if kod or not uygun_satir(s) or yeni >= YENI_SINIR:
                continue
            for kalip, hedef in kurallar:
                if hedef in var or yeni >= YENI_SINIR:
                    continue
                # Bağlantı içindeki ya da kalın yazının içindeki metne dokunma
                korunan = [m.span() for m in re.finditer(r'\[[^\]]*\]\([^)]*\)|`[^`]*`|\*\*[^*]*\*\*', s)]
                for m in re.finditer(rf'(?<![{H}])(?:{kalip})(?![{H}])', s, re.I):
                    if any(a <= m.start() < b for a, b in korunan):
                        continue
                    s = s[:m.start()] + f'[{m.group(0)}]({onek}{hedef}/)' + s[m.end():]
                    satirlar[i] = s; var.add(hedef); yeni += 1
                    rapor.append(f'{f.name}: [{m.group(0)}] → {hedef}')
                    break
        if yeni and yaz:
            f.write_text(on + '\n'.join(satirlar), encoding='utf-8')
    return rapor


if __name__ == '__main__':
    yaz = '--yaz' in sys.argv
    for dil in DIZIN:
        for r in bagla(dil, yaz):
            print(r)


# Elle yazılmış bağlam cümleleri: rehbere, "sık yapılan hatalar / sık sorulanlar" başlığından (yoksa son başlıktan)
# hemen önce eklenir. Bağlantılar R('slug') ile yazılır; dile göre önek eklenir. Cümle zaten varsa tekrar eklenmez.
def R(dil, slug):
    return ('/tr/rehber/' if dil == 'tr' else '/en/guides/') + slug + '/'


ILISKI = {
    'tr': {
        '5-neden-balik-kilcigi': 'Kök neden bulunduktan sonra kalıcı çözümü ve takibini [8D adımlarıyla]({8d-nedir}) yürütün; aynı hatanın başka yerde çıkma olasılığını önceden puanlamak için [FMEA]({fmea-nedir}) yapın.',
        '5s-nedir': '5S denetiminde görülen arama, yürüme ve bekleme kayıplarını [7 israf]({7-israf-nedir}) içinde sınıflandırın; düzen bozulmadan önce ölçmek için alanın [aydınlatma ölçümünü]({aydinlatma-olcumu-nasil-yapilir}) de yapın. Denetim bulgularını ve sorumlularını [toplantı tutanağına]({toplanti-tutanagi-nasil-yazilir}) yazın.',
        '7-israf-nedir': 'İsrafı saniyeyle göstermek için adımları [zaman etüdüyle]({zaman-etudu-nasil-yapilir}) ölçün; hareket israfının bir kısmı aynı zamanda ergonomik risktir ve [REBA]({reba-nasil-hesaplanir}) ile puanlanabilir. Bulunan israfı kaldırma fikirleri [öneri sistemine]({kaizen-oneri-sistemi-nasil-kurulur}) girer.',
        '8d-nedir': 'D4 adımında kök nedeni [balık kılçığı ve 5 Neden]({5-neden-balik-kilcigi}) ile bulun; D7\'de benzer hataları baştan önlemek için [FMEA]({fmea-nedir}) tablosunu güncelleyin. Ekip toplantılarının kararlarını [toplantı tutanağıyla]({toplanti-tutanagi-nasil-yazilir}) takip edin. Yürüttüğünüz bir 8D, mülakatta [STAR tekniğiyle]({star-teknigi-yetkinlik-mulakati}) anlatılacak güçlü bir örnektir. Kalıcı çözümün ne zaman biteceğini söz verirken tarihi [Monte Carlo ile olasılıkla]({monte-carlo-proje-suresi-tahmini}) hesaplayın.',
        'aydinlatma-olcumu-nasil-yapilir': 'Aynı ortam ölçümü turunda [gürültü maruziyetini]({gurultu-maruziyeti-hesaplama}) ve [ısı stresini (WBGT)]({isi-stresi-wbgt}) de ölçün; sonuçlar [Fine-Kinney]({fine-kinney-risk-analizi}) risk değerlendirmesinde olasılık ve şiddet puanına dayanak olur.',
        'duseyara-nasil-yapilir': 'Eşleştirdiğiniz verileri satır satır incelemek yerine özetlemek için [özet tablo (pivot)]({pivot-tablo-nasil-yapilir}) kullanın; duruş kayıtlarını birleştirip [OEE]({makine-durus-analizi-oee}) hesaplamak tipik bir örnektir. Power BI\'da tablolar ilişkiyle bağlanır; filtreli hesaplar [DAX CALCULATE]({dax-calculate-nasil-kullanilir}) ile yazılır.',
        'fine-kinney-risk-analizi': 'Gürültü, ısı ve aydınlatma tehlikelerinde olasılık ve şiddeti tahmin yerine ölçümle destekleyin: [gürültü maruziyeti]({gurultu-maruziyeti-hesaplama}), [WBGT]({isi-stresi-wbgt}) ve [aydınlatma ölçümü]({aydinlatma-olcumu-nasil-yapilir}). Kas-iskelet risklerinde [REBA]({reba-nasil-hesaplanir}) daha ayrıntılı sonuç verir.',
        'fmea-nedir': 'Hata gerçekleştikten sonra sorunu kapatmak için [8D]({8d-nedir}), kök nedeni bulmak için [balık kılçığı ve 5 Neden]({5-neden-balik-kilcigi}) kullanın. Ekipman hatalarında [MTBF ve MTTR]({mtbf-mttr-hesaplama}) verisi olasılık puanını gerçekçi yapar.',
        'gurultu-maruziyeti-hesaplama': 'Aynı ölçüm turunda [aydınlatmayı]({aydinlatma-olcumu-nasil-yapilir}) da ölçebilirsiniz; bulunan LEX,8h değeri [Fine-Kinney]({fine-kinney-risk-analizi}) risk değerlendirmesinde şiddet ve olasılığı belirler.',
        'hat-dengeleme-yamazumi': 'Adım sürelerini [zaman etüdüyle]({zaman-etudu-nasil-yapilir}) ölçün, hedef hızı [takt zamanından]({takt-zamani-nedir}) alın; operatörün makineyle birlikte çalıştığı istasyonlarda [standart iş kombinasyon tablosu]({standart-is-kombinasyon-tablosu}) çizin.',
        'is-orneklemesi-nedir': 'Kısa ve tekrarlı çevrimlerde [zaman etüdü]({zaman-etudu-nasil-yapilir}) daha uygundur; örneklemede çıkan bekleme ve arama paylarını [7 israf]({7-israf-nedir}) içinde sınıflandırın. Aynı gözlem mantığıyla duruşlar [OWAS]({owas-nedir}) ile kodlanır. Gözlemi videodan yapacaksanız önce [çalışanı bilgilendirin]({zaman-etudu-video-cekimi-calisan-bilgilendirme}).',
        'isi-stresi-wbgt': 'Aynı ölçüm turunda [gürültü maruziyetini]({gurultu-maruziyeti-hesaplama}) ve [aydınlatmayı]({aydinlatma-olcumu-nasil-yapilir}) da ölçün; sonuçları [Fine-Kinney]({fine-kinney-risk-analizi}) risk değerlendirmesine taşıyın.',
        'kaizen-oneri-sistemi-nasil-kurulur': 'Önerilerin büyük kısmı [7 israf]({7-israf-nedir}) ve 5S konularından gelir; öneri formuna kök nedeni [5 Neden]({5-neden-balik-kilcigi}) ile yazdırmak kaliteyi artırır. Öneri sahiplerinin hikâyesi mülakatta [STAR tekniğiyle]({star-teknigi-yetkinlik-mulakati}) anlatılabilir.',
        'kim-itme-cekme': 'Yük elle kaldırılıp taşınıyorsa [KIM kaldırma ve taşıma]({kim-yontemi-kaldirma-tasima}), tek ve tanımlı bir kaldırma için [NIOSH kaldırma denklemi]({niosh-kaldirma-denklemi}) kullanılır; itme sırasındaki duruşu [REBA]({reba-nasil-hesaplanir}) ile puanlayın.',
        'kim-yontemi-kaldirma-tasima': 'Tek ve tanımlı bir kaldırma için [NIOSH kaldırma denklemi]({niosh-kaldirma-denklemi}), araba ve transpalet için [KIM itme-çekme]({kim-itme-cekme}) kullanılır; kaldırma anındaki duruşu [REBA]({reba-nasil-hesaplanir}) ile puanlayın.',
        'makine-durus-analizi-oee': 'Arıza sıklığını ve onarım süresini [MTBF ve MTTR]({mtbf-mttr-hesaplama}) ile izleyin; hız kaybı istasyonlar arası dengesizlikten geliyorsa [hat dengeleme]({hat-dengeleme-yamazumi}) yapın. Duruş kayıtlarını [özet tabloyla]({pivot-tablo-nasil-yapilir}) Pareto\'ya çevirin. OEE ve kayıp paylarını Power BI\'da ölçü olarak yazmak için [DAX CALCULATE]({dax-calculate-nasil-kullanilir}) rehberine bakın.',
        'mtbf-mttr-hesaplama': 'Duruşların toplam etkisini [OEE]({makine-durus-analizi-oee}) ile görün; tekrarlayan arızanın kök nedenini [balık kılçığı ve 5 Neden]({5-neden-balik-kilcigi}) ile bulun, riski önceden [FMEA]({fmea-nedir}) ile puanlayın.',
        'niosh-kaldirma-denklemi': 'Vardiya boyunca çok sayıda kaldırma ve taşıma varsa [KIM kaldırma ve taşıma]({kim-yontemi-kaldirma-tasima}), araba ve transpalet için [KIM itme-çekme]({kim-itme-cekme}) daha uygundur; kaldırma anındaki duruşu [REBA]({reba-nasil-hesaplanir}) ile puanlayın.',
        'ofis-ergonomisi-rosa': 'Ofis dışındaki işlerde üst vücut için [RULA]({rula-nedir-reba-farki}), tüm vücut için [REBA]({reba-nasil-hesaplanir}) kullanılır. Ekran yansıması ve göz yorgunluğu şikâyetlerinde ofisin [aydınlatma ölçümünü]({aydinlatma-olcumu-nasil-yapilir}) de yapın.',
        'owas-nedir': 'Tek bir duruşu ayrıntılı puanlamak için [REBA]({reba-nasil-hesaplanir}) ve [RULA]({rula-nedir-reba-farki}) kullanın; OWAS gözlemlerinin örneklem büyüklüğü [iş örneklemesi]({is-orneklemesi-nedir}) ile aynı mantıkla hesaplanır.',
        'pivot-tablo-nasil-yapilir': 'Özetlemeden önce iki tabloyu eşleştirmeniz gerekiyorsa [DÜŞEYARA]({duseyara-nasil-yapilir}) kullanın. Duruş kayıtlarından [OEE]({makine-durus-analizi-oee}) ve [MTBF/MTTR]({mtbf-mttr-hesaplama}) hesaplamak özet tablonun tipik kullanımıdır. Aynı hesapları Power BI\'da ölçüyle yapmak için [DAX CALCULATE]({dax-calculate-nasil-kullanilir}) rehberine bakın.',
        'reba-nasil-hesaplanir': 'Ofis işlerinde REBA yerine [ROSA]({ofis-ergonomisi-rosa}) kullanılır; yükün kendisini değerlendirmek için [KIM kaldırma ve taşıma]({kim-yontemi-kaldirma-tasima}) daha uygundur.',
        'rula-nedir-reba-farki': 'Vardiya boyunca duruş dağılımını görmek için [OWAS]({owas-nedir}), ofis işlerinde [ROSA]({ofis-ergonomisi-rosa}) kullanın; tekrarlı işin süresini ve çevrimini [zaman etüdüyle]({zaman-etudu-nasil-yapilir}) ölçün.',
        'standart-is-kombinasyon-tablosu': 'Adım sürelerini [zaman etüdüyle]({zaman-etudu-nasil-yapilir}) ölçün, hedef çevrimi [takt zamanından]({takt-zamani-nedir}) alın; işin istasyonlar arası dağılımını [Yamazumi grafiğiyle]({hat-dengeleme-yamazumi}) görün.',
        'star-teknigi-yetkinlik-mulakati': 'Sonuç adımında ölçülebilir bir değişim istenir. Bunun için iyi malzeme, sizin yürüttüğünüz bir [8D]({8d-nedir}) çalışması ya da hayata geçen bir [kaizen önerisidir]({kaizen-oneri-sistemi-nasil-kurulur}); değişimi sayıyla göstermek için [zaman etüdü]({zaman-etudu-nasil-yapilir}) gibi ölçümleri kullanın.',
        'takt-zamani-nedir': 'Adım sürelerini [zaman etüdüyle]({zaman-etudu-nasil-yapilir}) ölçün; insan ve makinenin birlikte çalıştığı istasyonlarda [standart iş kombinasyon tablosu]({standart-is-kombinasyon-tablosu}) taktı aşan adımı gösterir.',
        'toplanti-tutanagi-nasil-yazilir': 'Toplantıda konuşulan sorunun kök nedenini [5 Neden]({5-neden-balik-kilcigi}) ile, kalıcı çözümünü [8D]({8d-nedir}) ile yürütün; açık aksiyonları sorumlu listesiyle [DÜŞEYARA]({duseyara-nasil-yapilir}) ile eşleştirip [özet tabloyla]({pivot-tablo-nasil-yapilir}) sorumluya göre sayın. Toplantıda proje termini konuşuluyorsa tek tarih yerine [Monte Carlo ile olasılıklı tarih]({monte-carlo-proje-suresi-tahmini}) verin.',
        'zaman-etudu-nasil-yapilir': 'Uzun ve değişken işlerde [iş örneklemesi]({is-orneklemesi-nedir}) daha az emekle sonuç verir; ölçtüğünüz süreleri [takt zamanıyla]({takt-zamani-nedir}) karşılaştırın. Video çekmeden önce [çalışanı bilgilendirme]({zaman-etudu-video-cekimi-calisan-bilgilendirme}) adımlarına bakın.',
        'zaman-etudu-video-cekimi-calisan-bilgilendirme': 'Aynı videodan süre dışında duruş riski de çıkar: [REBA]({reba-nasil-hesaplanir}) ile puanlanabilir. Uzun işlerde tüm vardiyayı çekmek yerine [iş örneklemesi]({is-orneklemesi-nedir}) yapın.',
    },
    'en': {
        'fine-kinney-risk-assessment': 'Back the likelihood and severity of physical hazards with measurements rather than guesses: [noise exposure]({noise-exposure-calculation}), [WBGT heat stress]({wbgt-heat-stress}) and [lighting measurement]({workplace-lighting-measurement}). For musculoskeletal risks, [REBA]({reba-assessment}) gives a more detailed answer.',
        '8d-problem-solving': 'In D4, find the root cause with a [fishbone diagram and 5 Whys]({fishbone-5-whys}). When you promise a date for the permanent fix, work it out [as a probability with Monte Carlo]({monte-carlo-project-schedule}) rather than as a single date.',
        'fishbone-5-whys': 'To put numbers on a suspected cause, measure it: [time study]({time-study}) for step times, [work sampling]({work-sampling}) for how often waiting or searching happens.',
        'kim-lifting-holding-carrying': 'For a single, well-defined lift use the [NIOSH lifting equation]({niosh-lifting-equation}); for carts and pallet trucks use [KIM pushing and pulling]({kim-pushing-pulling}); score the posture during the lift with [REBA]({reba-assessment}).',
        'kim-pushing-pulling': 'If the load is lifted and carried by hand, use [KIM lifting, holding and carrying]({kim-lifting-holding-carrying}); for a single lift use the [NIOSH lifting equation]({niosh-lifting-equation}).',
        'niosh-lifting-equation': 'With many lifts and carries over a shift, [KIM lifting, holding and carrying]({kim-lifting-holding-carrying}) fits better; for carts and pallet trucks use [KIM pushing and pulling]({kim-pushing-pulling}); score the posture during the lift with [REBA]({reba-assessment}).',
        'noise-exposure-calculation': 'Measure [lighting]({workplace-lighting-measurement}) and [heat stress (WBGT)]({wbgt-heat-stress}) on the same walk round; the LEX,8h you find sets severity and likelihood in a [Fine-Kinney]({fine-kinney-risk-assessment}) risk assessment.',
        'owas-method': 'To score a single posture in detail, use [REBA]({reba-assessment}) or [RULA]({rula-assessment}); the number of OWAS observations follows the same logic as [work sampling]({work-sampling}).',
        'reba-assessment': 'Use [RULA]({rula-assessment}) when the work is mainly upper-body, [ROSA]({rosa-office-ergonomics}) for office work, and the [NIOSH lifting equation]({niosh-lifting-equation}) to judge the load itself.',
        'rosa-office-ergonomics': 'Outside the office, use [RULA]({rula-assessment}) for upper-body work and [REBA]({reba-assessment}) for the whole body. For glare and eye-strain complaints, also do a [lighting measurement]({workplace-lighting-measurement}).',
        'rula-assessment': 'Use [OWAS]({owas-method}) to see postures across a whole shift and [ROSA]({rosa-office-ergonomics}) for office work; measure the cycle of repetitive work with a [time study]({time-study}).',
        'time-study': 'For long, varied jobs, [work sampling]({work-sampling}) gives an answer with less effort; use the step times to build a [Yamazumi chart]({yamazumi-line-balancing}); when one step keeps running long, look for the cause with a [fishbone and 5 Whys]({fishbone-5-whys}). For one-off project tasks rather than repeated steps, estimate with three points and run a [Monte Carlo schedule analysis]({monte-carlo-project-schedule}).',
        'wbgt-heat-stress': 'Measure [lighting]({workplace-lighting-measurement}) on the same walk round, and take the results into a [Fine-Kinney]({fine-kinney-risk-assessment}) risk assessment.',
        'work-sampling': 'For short, repetitive cycles a [time study]({time-study}) fits better; postures can be coded with [OWAS]({owas-method}) using the same sampling logic; when waiting dominates, look for the cause with a [fishbone and 5 Whys]({fishbone-5-whys}).',
        'workplace-lighting-measurement': 'Measure [noise exposure]({noise-exposure-calculation}) and [heat stress (WBGT)]({wbgt-heat-stress}) on the same walk round; the results support the likelihood and severity scores of a [Fine-Kinney]({fine-kinney-risk-assessment}) risk assessment.',
        'yamazumi-line-balancing': 'Measure the step times with a [time study]({time-study}) first; when the bottleneck has an unclear cause, work through it with a [fishbone and 5 Whys]({fishbone-5-whys}). To plan the line change itself as a project with uncertain task durations, see [Monte Carlo schedule risk]({monte-carlo-project-schedule}).',
    },
}
BASLIK = {'tr': '**İlişkili yöntemler:**', 'en': '**Related methods:**'}
DURAK = r'^## (Sık yapılan hatalar|Sık sorulanlar|Sık sorulan sorular|Common mistakes|Frequently asked)'


def iliskiler(yaz=False):
    rapor = []
    for dil, (kok, onek, _) in DIZIN.items():
        for slug, cumle in ILISKI[dil].items():
            f = KOK / kok / f'{slug}.md'
            metin = f.read_text(encoding='utf-8')
            if BASLIK[dil] in metin:
                continue
            paragraf = BASLIK[dil] + ' ' + re.sub(r'\{([a-z0-9-]+)\}', lambda m: R(dil, m.group(1)), cumle)
            for hedef in re.findall(r'\{([a-z0-9-]+)\}', cumle):
                assert (KOK / kok / f'{hedef}.md').exists(), (slug, hedef)
            m = re.search(DURAK, metin, re.M) or list(re.finditer(r'^## ', metin, re.M))[-1]
            metin = metin[:m.start()] + paragraf + '\n\n' + metin[m.start():]
            rapor.append(f'{dil}/{slug}')
            if yaz:
                f.write_text(metin, encoding='utf-8')
    return rapor


if __name__ == '__main__' and '--iliski' in sys.argv:
    print('\n'.join(iliskiler('--yaz' in sys.argv)))
