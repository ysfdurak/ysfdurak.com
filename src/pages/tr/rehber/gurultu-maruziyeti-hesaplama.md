---
layout: ../../../layouts/Guide.astro
title: "Gürültü maruziyeti nasıl hesaplanır? LEX,8h örneği ve Excel formu"
description: "Günlük gürültü maruziyeti LEX,8h hesabı, Gürültü Yönetmeliği'ndeki 80, 85 ve 87 dB(A) değerleri, 3 dB kuralı ve gerçek ölçüm verisiyle (NIOSH) önlem etkisi."
updated: "2026-12-18"
image: "/img/durus/og.jpg"
alt: "/en/guides/noise-exposure-calculation/"
tool:
  name: "Duruş – Ergonomi Analizi"
  cta: "Gün içindeki ses düzeylerini ve süreleri girin; LEX,8h, eylem değerleri ve en büyük katkı otomatik hesaplansın."
  url: "https://durus.ysfdurak.com/"
  project: "/tr/projeler/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh.webp"
---

**Kısa cevap:** Bir çalışanın gün içinde farklı gürültü düzeylerinde geçirdiği süreler tek bir sayıya çevrilir: **günlük kişisel gürültü maruziyeti, LEX,8h**. Bu değer, 8 saat boyunca aynı enerjiyi verecek sabit ses düzeyidir. Gürültü Yönetmeliği'ndeki değerlerle karşılaştırılır: **80 dB(A) alt eylem değeri, 85 dB(A) üst eylem değeri, 87 dB(A) maruziyet sınır değeri**.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/gurultu/kulak-koruyucu.webp" width="1200" height="800" alt="Koruyucu gözlük ve kulaklık takmış bir çalışan" loading="lazy" decoding="async" />
  <figcaption>Kulak koruyucu son çaredir; önce kaynakta azaltma gelir.</figcaption>
</figure>

> LEX,8h = 10 × log₁₀ [ Σ (Tᵢ ÷ 8) × 10^(Lᵢ ÷ 10) ]

Lᵢ her ortamda ölçülen eşdeğer ses düzeyi (LAeq, dB(A)), Tᵢ o ortamda geçen süredir (saat).

<p class="form-indir"><strong>Ücretsiz form:</strong> tek sayfalık gürültü formu ve LEX,8h’yi, her ortamın payını ve eylem düzeyini hesaplayan Excel’i. <a class="btn kucuk" href="/dosya/gurultu-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/gurultu-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## Desibel neden toplanmaz?

Desibel logaritmik bir ölçektir. **Her 3 dB'lik artış, ses enerjisinin iki katına çıkması demektir.** Bu yüzden:

- 85 dB(A)'da 8 saat ≈ 88 dB(A)'da 4 saat ≈ 91 dB(A)'da 2 saat. Üçü de aynı günlük maruziyeti verir.
- Gürültülü bir alandaki süreyi yarıya indirmek, o kaynağın katkısını 3 dB azaltır.
- Gürültünün büyük kısmı genellikle en yüksek düzeydeki kısa süreden gelir.

## Yönetmelikteki değerler

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Değer | LEX,8h | Tepe (LpC,peak) | Ne gerekir? |
| --- | --- | --- | --- |
| Alt eylem değeri | 80 dB(A) | 135 dB(C) | Kulak koruyucu sağlanır; bilgilendirme ve eğitim, isteyene işitme testi |
| Üst eylem değeri | 85 dB(A) | 137 dB(C) | Teknik ve organizasyonel önlem programı; kulak koruyucu kullanımı zorunlu, alan işaretlenir |
| Maruziyet sınır değeri | 87 dB(A) | 140 dB(C) | Kulak koruyucunun etkisiyle birlikte bile aşılmamalı; hemen önlem |

</div>

Tepe değer; pres, çekiç, havalı alet gibi ani ve darbeli gürültüler için ayrıca ölçülür.

## Gerçek ölçüm: şişeleme hattı

Bu örnekteki ses düzeyleri uydurma değil. ABD İş Sağlığı ve Güvenliği Enstitüsü NIOSH, Kasım 2022'de bir ilaç üretim tesisinin ambalaj bölümünde ölçüm yaptı ve sonuçları kamuya açık bir raporda yayımladı ([HHE 2021-0111-3391, 2023](https://www.cdc.gov/niosh/hhe/reports/pdfs/2021-0111-3391.pdf)). Ölçümler kalibre, 1. sınıf ses düzeyi ölçerle (Larson Davis 831) ve kişisel dozimetrelerle alındı.

Şişeleme odasında ölçülen düzeylerden bazıları:

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Nokta | LAeq |
| --- | --- |
| Şişe yerleştirme istasyonu | 83,9 dB(A) |
| Kapakları yönlendiren titreşimli kasenin yanı | 88,0 dB(A) |
| Parçayı basınçlı havayla kurutma | 99,7 dB(A) |
| Yalnız konveyör çalışırken arka plan | 72,2 dB(A) |

</div>

Aynı odada çalışan iki operatörün tam vardiya dozimetre sonucu **82,1 ve 82,8 dB(A)**. NIOSH bu değerleri bu rehberdeki gibi 3 dB kuralıyla, 8 saate göre hesaplıyor. Yönetmeliğimize göre ikisi de **alt eylem değerini aşıyor, üst eylem değerinin altında kalıyor**.

## Hesap: 15 dakika basınçlı hava ne değiştirir?

Rapor operatörün gününü nokta nokta vermiyor. Aşağıdaki **süreler bizim varsayımımız**; ses düzeyleri ise yukarıdaki gerçek ölçümler.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Nokta | LAeq | Süre | Günlük enerjideki payı |
| --- | --- | --- | --- |
| Şişe yerleştirme istasyonu | 83,9 dB(A) | 6 saat | %36 |
| Titreşimli kasenin yanı | 88,0 dB(A) | 30 dakika | %8 |
| Basınçlı havayla kurutma | 99,7 dB(A) | 15 dakika | %56 |
| Mola, yalnız konveyör | 72,2 dB(A) | 1 saat 15 dakika | %0,5 |

</div>

> LEX,8h = 10 × log₁₀ [ (6/8)·10^8,39 + (0,5/8)·10^8,8 + (0,25/8)·10^9,97 + (1,25/8)·10^7,22 ] ≈ **87,1 dB(A)**

Sonuç **maruziyet sınır değerinin (87 dB(A)) üzerinde**. Günün yalnızca 15 dakikası, günlük ses enerjisinin yarısından fazlasını veriyor. Basınçlı hava tek başına 5 dakika kullanılsa bile katkısı yaklaşık 80 dB(A), yani alt eylem değeri kadar olur.

Basınçlı havasız aynı gün **83,6 dB(A)** çıkar. Bu, dozimetrelerin ölçtüğü 82,1–82,8 dB(A) ile aynı aralıktadır. Hesabımız gerçeğe yakın ama ölçümün yerini tutmaz. Gerçek günü dozimetre ölçer.

## Önlemlerin etkisi

Aşağıdaki önce ve sonra değerlerinin hepsi aynı NIOSH raporundaki ölçümlerden geliyor; yalnız ilk satır yukarıdaki varsayımlı günle hesaplandı.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Önlem | Önce | Sonra |
| --- | --- | --- |
| Basınçlı hava yerine başka kurutma yöntemi (hesap) | LEX,8h 87,1 dB(A) | LEX,8h 83,6 dB(A) |
| Makinenin hava çıkışının üstüne kutu (ölçüm) | 67,3 dB(A) | 63,6 dB(A) |
| Azot tankını boşaltırken uzaklaşmak (ölçüm) | Tankın yanında 112,3 dB(A) | 9 m'de 85,8, 37 m'de 79,2 dB(A) |

</div>

NIOSH'un bu tesis için ilk önerisi de bu yönde: basınçlı havayı kaldırmak, olmuyorsa düşük gürültülü hava tabancası kullanmak. Kulak koruyucu, yüksek gürültülü işlerde önlemlere ek olarak sürer.

Önlem sırası genel olarak şöyledir:

1. **Kaynakta azaltma:** kapsül, susturucu, titreşim yalıtımı, bakım, daha sessiz ekipman.
2. **Yayılmayı engelleme:** bariyer, mesafe, ses yutucu yüzeyler.
3. **Organizasyon:** rotasyon, sessiz dinlenme alanı, gürültülü işleri ayrı saatlere toplama.
4. **Kulak koruyucu:** diğer önlemlerden sonra, son çare olarak. Doğru takılması ve sürekli kullanılması şarttır.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/gurultu/durus-gurultu.webp" title="Büyük boyutta aç"><img src="/img/rehber/gurultu/durus-gurultu.webp" width="1143" height="543" alt="Duruş gürültü sonucu: 83,9 dB(A) 6 saat, 88,0 dB(A) 0,5 saat, 99,7 dB(A) 0,25 saat, 72,2 dB(A) 1,25 saat; LEX,8h 87,1 dB(A), sınır değer aşıldı" loading="lazy" decoding="async" /></a>
  <figcaption>Aynı gün Duruş'un gürültü formunda: LEX,8h 87,1 dB(A). Dökümde en büyük payın 15 dakikalık basınçlı havadan geldiği görülüyor.</figcaption>
</figure>

**İlişkili yöntemler:** Aynı ölçüm turunda [aydınlatmayı](/tr/rehber/aydinlatma-olcumu-nasil-yapilir/) da ölçebilirsiniz; bulunan LEX,8h değeri [Fine-Kinney](/tr/rehber/fine-kinney-risk-analizi/) risk değerlendirmesinde şiddet ve olasılığı belirler.

## Sık yapılan hatalar

- **Desibelleri aritmetik ortalamak.** 90 ve 70 dB(A)'nın ortalaması 80 değildir; enerji ortalaması 87'ye yakındır.
- **Telefon uygulamasıyla yasal değerlendirme yapmak.** Yasal değerlendirme için kalibre ölçüm cihazı gerekir.
- **Yalnızca en gürültülü noktayı ölçmek.** Maruziyet, kişinin gün içinde bulunduğu tüm ortamlardan oluşur.
- **Kulak koruyucuyu ilk çözüm saymak.** Koruyucu, kaynak azaltılmadan önce başvurulacak bir önlem değildir.

## Hesabı uygulamada yapmak

[Duruş](https://durus.ysfdurak.com/) gün içindeki maruziyetleri satır satır girmenizi sağlar, LEX,8h'yi hesaplar, yönetmelik değerleriyle karşılaştırır ve en büyük katkıyı yapan ortamı gösterir. Darbeli gürültü için tepe değerini de değerlendirir. [Titreşim](/tr/rehber/titresim-maruziyeti-hesaplama/), [ısı stresi](/tr/rehber/isi-stresi-wbgt/) ve aydınlatma için de ayrı hesaplayıcılar vardır. Bu yazıdaki hesaplar Duruş'un gürültü hesabıyla aynı formülle yapıldı.
