---
layout: ../../../layouts/Guide.astro
title: "Fine-Kinney risk analizi: hesaplayıcı, puan tabloları ve Excel örneği"
description: "Fine-Kinney risk analizi nasıl yapılır? Hesaplayıcı, puan tabloları, ücretsiz Excel ve PDF form, altı satırlık risk analizi örneği ve L tipi (5×5) matris."
updated: "2026-12-26"
image: "/img/durus/og.jpg"
alt: "/en/guides/fine-kinney-risk-assessment/"
tool:
  name: "Duruş – Ergonomi Analizi"
  cta: "Ergonomi analizlerinizi Fine-Kinney veya 5×5 risk tablosuna dönüştürün, önlemleri takip edin."
  url: "https://durus.ysfdurak.com/"
  project: "/tr/projeler/durus-ergonomi-analizi/"
  shot: "/img/durus/baslangic.webp"
---

**Kısa cevap:** Fine-Kinney, bir tehlikenin riskini üç puanın çarpımıyla hesaplar:

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/fine-kinney/forklift-raflar.webp" width="1200" height="900" alt="Yüksek raflar arasında forklift kullanan bir çalışan" loading="lazy" decoding="async" />
  <figcaption>Forkliftle yayanın aynı koridoru kullanması, Fine-Kinney ile puanlanan tipik bir depo tehlikesidir.</figcaption>
</figure>

> Risk = Olasılık × Frekans × Şiddet

Olasılık zararın ne kadar muhtemel olduğunu, frekans çalışanın tehlikeye ne sıklıkla maruz kaldığını, şiddet zarar gerçekleşirse sonucun ne kadar ağır olacağını gösterir. Sonuç 20'nin altındaysa risk kabul edilebilir, **400 ve üzerindeyse tolerans gösterilemez**: önlem hemen alınmalıdır, gerekirse iş durdurulur. Türkiye'de iş sağlığı ve güvenliği risk değerlendirmesinde en yaygın kullanılan yöntemlerden biridir.

## Fine-Kinney hesaplayıcı

<div class="ka" data-hesap="fk"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki adımlar yol gösterir.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Ücretsiz form:</strong> risk puanını ve sınıfını hesaplayan 40 satırlık Excel formu ve yazdırılabilir PDF. <a class="btn kucuk" href="/dosya/fine-kinney-tablosu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/fine-kinney-tablosu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## Puan tabloları

**Olasılık (O)**

| Puan | Anlamı |
| --- | --- |
| 0,2 | Hemen hemen imkânsız |
| 0,5 | Zayıf ihtimal |
| 1 | Oldukça düşük ihtimal |
| 3 | Nadir ama olabilir |
| 6 | Kuvvetle muhtemel |
| 10 | Çok kuvvetli ihtimal, beklenir |

**Frekans (F)**

| Puan | Anlamı |
| --- | --- |
| 0,5 | Çok nadir (yılda bir veya daha az) |
| 1 | Oldukça nadir (yılda birkaç kez) |
| 2 | Nadir (ayda bir) |
| 3 | Ara sıra (haftada bir) |
| 6 | Sıklıkla (günde bir veya birkaç kez) |
| 10 | Sürekli (saatte birden fazla) |

**Şiddet (Ş)**

| Puan | Anlamı |
| --- | --- |
| 1 | Önemsiz: ilk yardım, iş saati kaybı yok |
| 3 | Hafif: ilk yardım, iş günü kaybı yok |
| 7 | Önemli: iş günü kaybı, ayakta tedavi |
| 15 | Ciddi: uzun tedavi, meslek hastalığı |
| 40 | Çok ciddi: ölüm |
| 100 | Felaket: birden fazla ölüm |

## Risk sınıfları

| Risk puanı | Sınıf | Ne yapılmalı? |
| --- | --- | --- |
| 20'den az | Önemsiz | Önlem öncelikli değil; mevcut kontroller sürdürülür |
| 20 ve üzeri, 70'ten az | Olası | Gözetim altında tutulmalı, önlemler planlanmalı |
| 70 ve üzeri, 200'den az | Önemli | Planlı önlem alınmalı |
| 200 ve üzeri, 400'den az | Yüksek | Kısa sürede önlem alınmalı |
| 400 ve üzeri | Tolerans gösterilemez | Hemen önlem alınmalı, gerekirse iş durdurulmalı |

## Örnek 1: forklift ile yaya çarpışması

Depoda forkliftler ve yayalar aynı koridoru kullanıyor. Ayrılmış yaya yolu yok.

- Olasılık: nadir ama olabilir → **3**
- Frekans: yayalar koridordan günde birkaç kez geçiyor → **6**
- Şiddet: ölümle sonuçlanabilir → **40**

> Risk = 3 × 6 × 40 = **720 → Tolerans gösterilemez**

**Önlem:** zemine fiziksel bariyerli yaya yolu, kör noktalara ayna, forkliftlere mavi ışık ve sesli uyarı. Önlem sonrası olasılık **0,5**'e düşer:

> Risk = 0,5 × 6 × 40 = **120 → Önemli**

Risk hâlâ "önemli" sınıfında, çünkü şiddet değişmedi. Bir sonraki adım, forklift ile yayanın aynı koridorda olduğu süreyi azaltmak (frekans) olabilir: örneğin toplama saatlerinde koridoru yalnızca forkliftlere ayırmak.

## Örnek 2: ergonomik risk, alçak paletten koli alma

Çalışan vardiya boyunca alçak paletten 12 kg koli alıyor. [REBA](/tr/rehber/reba-nasil-hesaplanir/) skoru 10 (yüksek risk), [NIOSH](/tr/rehber/niosh-kaldirma-denklemi/) kaldırma indeksi 1,84.

- Olasılık: ergonomik analiz yüksek risk gösteriyor → **6**
- Frekans: iş vardiya boyunca, saatte birçok kez → **10**
- Şiddet: bel rahatsızlığı, iş günü kaybı → **7**

> Risk = 6 × 10 × 7 = **420 → Tolerans gösterilemez**

**Önlem:** palet yükseltici (REBA 10 → 5, NIOSH LI 1,84 → 0,92) ve saatlik iş rotasyonu. Olasılık **1**'e, frekans **6**'ya iner:

> Risk = 1 × 6 × 7 = **42 → Olası**

Bu örnek, ergonomik analizin (REBA, NIOSH) risk değerlendirmesine nasıl girdi olduğunu gösterir. Olasılık puanı tahminle değil, ölçülmüş bir analize dayanır.

<figure class="rehber-gorsel">
  <a href="/img/rehber/fmea/kalkan-risk-kaydi.webp" title="Büyük boyutta aç"><img src="/img/rehber/fmea/kalkan-risk-kaydi.webp" width="1200" height="645" alt="Kalkan risk kaydı: her tehlike için bölge, olasılık, frekans, şiddet ve Fine-Kinney puanı ile risk sınıfı" loading="lazy" decoding="async" /></a>
  <figcaption>Kalkan'da Fine-Kinney risk kaydı (deneme alanı, sentetik veri). Sınır puanı üst sınıfa girer. Ekrandaki “Esaslı”, bu rehberde “Yüksek” (200 ve üzeri, 400'den az) denen sınıftır.</figcaption>
</figure>

## L tipi matris (5×5) nedir?

L tipi matris, riski iki puanla hesaplar: **Risk = Olasılık (1–5) × Şiddet (1–5)**. Sonuç 1 ile 25 arasındadır. Frekans ayrı bir puan değildir.

| Puan | Olasılık | Şiddet |
| --- | --- | --- |
| 1 | Çok küçük: hemen hemen hiç | Çok hafif: iş saati kaybı yok, ilk yardım yeterli |
| 2 | Küçük: yılda bir | Hafif: iş günü kaybı yok, ayakta tedavi |
| 3 | Orta: yılda birkaç kez | Orta: hafif yaralanma, yatarak tedavi |
| 4 | Yüksek: ayda bir | Ciddi: ağır yaralanma, uzun tedavi, meslek hastalığı |
| 5 | Çok yüksek: haftada bir, her gün | Çok ciddi: ölüm, sürekli iş göremezlik |

| Puan | Sınıf | Ne yapılmalı? |
| --- | --- | --- |
| 1–6 | Katlanılabilir | Mevcut kontroller sürdürülür |
| 8, 9, 10, 12 | Orta | Riski düşürecek önlem planlanır ve başlatılır |
| 15, 16, 20 | Önemli | Acil önlem alınır, işin sürmesine önlemden sonra karar verilir |
| 25 | Katlanılamaz | Risk düşmeden iş başlatılmaz, sürüyorsa durdurulur |

<figure class="rehber-gorsel">
  <img src="/img/rehber/fine-kinney/l-tipi-matris.svg" width="560" height="440" alt="L tipi 5×5 risk matrisi: satırlarda olasılık, sütunlarda şiddet; aşağıdaki örnek tablonun altı tehlikesi harflerle işaretli" loading="lazy" decoding="async" />
  <figcaption>Harfler aşağıdaki örnek tablonun satırlarıdır. Altı tehlikenin dördü aynı renge düşüyor.</figcaption>
</figure>

Sınıf sınırları kaynaktan kaynağa değişir; bazıları 15 ve üzerini tek sınıfta toplar. İşyerinde bir tablo seçip hep onu kullanın.

## Risk analizi örneği: aynı depo, iki yöntem

Aşağıdaki altı tehlike bir depodan. Her satır iki yöntemle de puanlandı. Puanlar örnektir, kendi işyerinize göre değişir.

| Tehlike | Fine-Kinney | L tipi (5×5) |
| --- | --- | --- |
| **A.** Forklift ile yaya aynı koridorda | 3 × 6 × 40 = **720** Tolerans gösterilemez | 3 × 5 = **15** Önemli |
| **B.** Alçak paletten sürekli koli alma | 6 × 10 × 7 = **420** Tolerans gösterilemez | 4 × 3 = **12** Orta |
| **C.** Üst raftan koli düşmesi | 3 × 6 × 15 = **270** Yüksek | 3 × 4 = **12** Orta |
| **D.** Akü şarj alanında hidrojen birikmesi | 3 × 6 × 40 = **720** Tolerans gösterilemez | 3 × 5 = **15** Önemli |
| **E.** Maket bıçağıyla koli açarken el kesilmesi | 6 × 6 × 3 = **108** Önemli | 4 × 2 = **8** Orta |
| **F.** Islak rampada kayma | 3 × 6 × 7 = **126** Önemli | 3 × 3 = **9** Orta |

Aynı tehlikeler için önlemler ve önlem sonrası Fine-Kinney puanı:

| Tehlike | Önlem | Önlem sonrası |
| --- | --- | --- |
| **A** | Bariyerli yaya yolu, kör noktaya ayna, mavi ışık | 0,5 × 6 × 40 = **120** Önemli |
| **B** | Palet yükseltici, saatlik iş rotasyonu | 1 × 6 × 7 = **42** Olası |
| **C** | Raf arkasına file, üst gözde streçli palet kuralı | 0,5 × 6 × 15 = **45** Olası |
| **D** | Havalandırma, gaz dedektörü, ateş kaynağı yasağı | 0,5 × 6 × 40 = **120** Önemli |
| **E** | Kendiliğinden kapanan bıçak, kesilmeye dayanıklı eldiven | 1 × 6 × 3 = **18** Önemsiz |
| **F** | Saçak, kaymaz kaplama, yağışta paspas | 1 × 6 × 7 = **42** Olası |

**Tablo ne söylüyor?** İlk sıra iki yöntemde de aynı: forklift ve akü şarj alanı. Fark ortada çıkıyor. L tipi matriste kalan dört satırın hepsi "Orta": hangisinden başlanacağı belli değil. Fine-Kinney aynı dört satırı üç ayrı sınıfa ayırıyor ve B'yi forkliftle aynı en üst sınıfa koyuyor. Sizce B neden 420'ye çıktı? Çünkü iş vardiya boyunca tekrarlanıyor ve frekans puanı 10. L tipi matriste bu bilginin yazılacağı bir yer yok.

**A ve D neden hâlâ "Önemli"?** Önlem olasılığı düşürdü, ama sonuç hâlâ ölüm olabilir. Bu satırlar kapatılmaz, önlemin çalıştığı düzenli kontrol edilir.

## Fine-Kinney mi, L tipi matris mi?

| | Fine-Kinney | L tipi (5×5) matris |
| --- | --- | --- |
| Puanlar | Olasılık, frekans, şiddet | Olasılık, şiddet |
| Ölçek | 0,1 – 10.000 | 1 – 25 |
| Güçlü yanı | Maruziyet sıklığını ayrıca hesaba katar, sınıflar arası ayrım daha ince | Basit ve hızlı, anlatması kolay |
| Zayıf yanı | Puan seçimi daha fazla yargı ister | Sık ve nadir maruziyeti ayırmaz |
| Ne zaman? | Çok tehlike var ve sıralamak gerekiyor; sık tekrarlanan işler | İlk tarama, az tehlikeli küçük işyeri |

**İlişkili yöntemler:** Gürültü, ısı ve aydınlatma tehlikelerinde olasılık ve şiddeti tahmin yerine ölçümle destekleyin: [gürültü maruziyeti](/tr/rehber/gurultu-maruziyeti-hesaplama/), [WBGT](/tr/rehber/isi-stresi-wbgt/) ve [aydınlatma ölçümü](/tr/rehber/aydinlatma-olcumu-nasil-yapilir/). Kas-iskelet risklerinde [REBA](/tr/rehber/reba-nasil-hesaplanir/) daha ayrıntılı sonuç verir.

## Sık yapılan hatalar

- **Önlem sonrası puanı iyimser vermek.** Önlem yalnızca uygulandığında ve etkisi kontrol edildiğinde puan düşürülür.
- **Şiddeti düşürmeye çalışmak.** Önlemlerin çoğu olasılığı ve frekansı düşürür. Şiddet ancak tehlikenin kendisi değişirse düşer (ör. daha hafif yük, daha düşük hız).
- **Puanları tek kişinin seçmesi.** Risk değerlendirmesi, işi yapan çalışanların da katıldığı bir ekip işidir.
- **Tabloyu bir kez yapıp bırakmak.** Süreç, ekipman veya yerleşim değiştiğinde değerlendirme güncellenmelidir.

## Sık sorulanlar

**Fine-Kinney'de risk puanı kaç olursa önlem şart?** 70 ve üzerinde planlı önlem, 200 ve üzerinde kısa sürede önlem, 400 ve üzerinde hemen önlem gerekir ve iş durdurulabilir. 20 ile 70 arası gözetim altında tutulur.

**Fine-Kinney ile L tipi matris arasındaki fark nedir?** Fine-Kinney üç puanı çarpar: olasılık, frekans ve şiddet. L tipi matris frekansı ayrı saymaz, yalnız olasılık ile şiddeti çarpar. Bu yüzden Fine-Kinney sık ve nadir maruziyeti ayırır, L tipi matris daha hızlıdır.

**Önlemden sonra hangi puan düşer?** Çoğunlukla olasılık ve frekans. Şiddet ancak tehlikenin kendisi değişirse düşer: daha hafif yük, daha düşük hız gibi.

**Risk değerlendirmesi ne zaman yenilenir?** Süreç, ekipman ya da yerleşim değiştiğinde. Önlem sonrası puan da önlem uygulanıp etkisi kontrol edildikten sonra yazılır.

## Ergonomik riskleri tabloya dönüştürmek

[Duruş](https://durus.ysfdurak.com/), istasyonlarda yaptığınız ergonomi analizlerinden (REBA, [RULA](/tr/rehber/rula-nedir-reba-farki/), NIOSH, OCRA ve diğerleri) Fine-Kinney ya da 5×5 risk tablosu oluşturur. Olasılık analiz sonucundan, frekans görev süresinden, şiddet tehlike türünden başlangıç değeri olarak önerilir; uzman her satırı işyerine göre düzeltir. Önlemleri ve önlem sonrası yeniden ölçümü takip eder, tabloyu PDF rapora ekler.

## Kaynaklar

- Fine, W. T. (1971). Mathematical evaluations for controlling hazards. *Journal of Safety Research*, 3(4), 157–166.
- Kinney, G. F. ve Wiruth, A. D. (1976). *Practical Risk Analysis for Safety Management*. NWC TP 5865.
