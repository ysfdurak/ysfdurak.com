---
layout: ../../../layouts/Guide.astro
title: "Monte Carlo ile proje süresi tahmini: PERT'ten farkı, adım adım örnek"
description: "Proje bitiş tarihini tek tarih yerine olasılıkla vermek: üç noktalı tahmin, PERT, Monte Carlo simülasyonu, %50 ve %85 tarihleri; adım adım örnek ve yayımlanmış bir ERP projesinin sonuçları."
updated: "2026-12-18"
image: "/img/termin-olasiligi/og.jpg"
alt: "/en/guides/monte-carlo-project-schedule/"
tool:
  name: "Termin Olasılığı"
  cta: "İşleri ve üç tahmini girin; %50, %85 ve %95 bitiş tarihleri, söz verilen tarihin tutma olasılığı ve termini en çok oynatan işler hesaplansın."
  url: "https://termin.ysfdurak.com/"
  project: "/tr/projeler/termin-olasiligi/"
  shot: "/img/termin-olasiligi/sonuc.webp"
---

**Kısa cevap:** Her işin süresi için tek sayı yerine üç tahmin alınır: **iyimser, en olası ve kötümser**. Monte Carlo simülasyonu bu aralıklardan binlerce kez rastgele süre çeker, her seferinde iş sırasına göre projenin bitişini hesaplar. Sonuç tek bir tarih değil, bir olasılık eğrisidir: "**%50 ihtimalle** 24 iş gününde, **%85 ihtimalle** 26 iş gününde biter." Planı en olası sürelerle yapmak, çoğu zaman tutma şansı düşük bir tarih verir.

## Neden tek tarih tutmaz?

Proje planı genellikle her işin en olası süresiyle yapılır. Bu üç nedenle iyimser kalır:

1. **Süreler simetrik değildir.** Bir iş planladığınızdan biraz erken bitebilir ama çok daha geç bitebilir. Tedarikçi gecikir, test hata çıkarır, onay bekler.
2. **Paralel işler birbirini bekler.** İki iş aynı anda yürüyüp bir sonraki işi birlikte besliyorsa, sonraki iş ikisinden **geç bitenini** bekler. Her biri tek başına zamanında bitse bile, ikisinden birinin gecikme olasılığı daha yüksektir.
3. **Kritik yol değişir.** Plandaki kritik yol, simülasyonun bazı turlarında kritik olmaktan çıkar, başka bir yol öne geçer.

## Üç noktalı tahmin ve PERT

Her iş için üç sayı istenir:

- **a: iyimser**, her şey yolunda giderse;
- **m: en olası**, en sık karşılaşılan durum;
- **b: kötümser**, bilinen sorunlar çıkarsa (felaket senaryosu değil).

Klasik PERT, her işin ortalamasını ve yayılımını şöyle hesaplar:

> Ortalama = (a + 4m + b) ÷ 6  Standart sapma = (b − a) ÷ 6

Sonra **tek bir kritik yol** üzerindeki ortalamaları toplar, sapmaları karelerle birleştirir ve normal dağılım varsayar. Hızlıdır, elle yapılır. Zayıf yanı, ikinci maddedeki paralel yolların etkisini hiç görmemesidir.

## Monte Carlo adım adım

1. İşleri, öncüllerini ve üç tahminini listeleyin.
2. Her iş için, tahminlerin oluşturduğu dağılımdan rastgele bir süre çekin (genellikle PERT ya da üçgen dağılım).
3. Bu sürelerle ağı hesaplayın: her iş, öncüllerinin en geç bitenini bekler. Projenin bitişini kaydedin.
4. Süre çekme ve ağı hesaplama adımlarını binlerce kez tekrarlayın (10.000 tur yaygındır).
5. Bitişleri sıralayın: ortadaki değer %50 tarihi, %85'teki değer %85 tarihidir. "Bu tarihe kadar bitme olasılığı" ise o tarihten önce biten turların oranıdır.

## Örnek: beş işli bir proje

Bu örnekteki işler ve tahminler kurgusaldır; yöntemi göstermek için Termin Olasılığı'ndaki "Yöntem örneği" ile aynıdır. Süreler iş günüdür.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| İş | Öncül | İyimser | En olası | Kötümser | PERT ortalaması |
| --- | --- | --- | --- | --- | --- |
| A. Gereksinim analizi | – | 2 | 3 | 6 | 3,33 |
| B. Tasarım | A | 3 | 5 | 10 | 5,50 |
| C. Veri hazırlığı | A | 4 | 6 | 8 | 6,00 |
| D. Geliştirme | B ve C | 8 | 10 | 16 | 10,67 |
| E. Test ve canlıya alma | D | 2 | 3 | 7 | 3,50 |

</div>

B ve C, A'dan sonra paralel yürür; D ikisini de bekler.

**En olası sürelerle plan:** 3 + max(5, 6) + 10 + 3 = **22 iş günü**.

**Klasik PERT:** Kritik yol A–C–D–E (C'nin ortalaması B'ninkinden uzun). Ortalama 3,33 + 6 + 10,67 + 3,5 = **23,5 gün**, standart sapma 1,83 gün; %85 tarihi 23,5 + 1,04 × 1,83 ≈ **25,4 gün**.

**Monte Carlo (10.000 tur, PERT dağılımı):**

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Sonuç | Değer |
| --- | --- |
| 22 günlük planın tutma olasılığı | **%18** |
| %50 tarihi | 23,8 gün |
| %85 tarihi | **26,0 gün** |
| %95 tarihi | 27,3 gün |
| En kısa / en uzun tur | 17,5 / 32,0 gün |

</div>

Üç ders çıkıyor:

- **En olası sürelerle yapılan plan, beşte bir bile tutmuyor.** 22 gün söz verilirse proje on seferin sekizinde gecikir.
- **Klasik PERT %85 tarihini yarım gün erken veriyor.** Nedeni paralel B ve C: B, turların **%35'inde** C'den geç biter ve kritik yola girer. PERT yalnızca A–C–D–E yolunu gördüğü için bu turları hesaba katmaz.
- **Termini en çok D oynatıyor.** D'nin süresiyle projenin bitişi arasındaki ilişki en güçlü olanı (korelasyon 0,72). Riski azaltmak için ilk bakılacak iş D: kapsamı bölmek, kötümser tahmini neyin büyüttüğünü konuşmak.

## Gerçek bir proje: ERP kurulumu

Yayımlanmış bir çalışmada bir ERP kurulum projesinin süresi aynı yöntemle tahmin edildi ([Yıldırım ve ark., 2026](https://dergipark.org.tr/tr/pub/ybs/article/1758708)). Faaliyetlerin üç tahmini uzman görüşüyle alındı, simülasyon 10.000 turla üç farklı dağılım varsayımıyla çalıştırıldı:

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Yöntem | Ortalama süre | %90 süresi |
| --- | --- | --- |
| Klasik PERT | yaklaşık 605 gün | – |
| Monte Carlo, normal dağılım | 609 gün | 639 gün |
| Monte Carlo, üçgen dağılım | 614 gün | 629 gün |
| Monte Carlo, düzgün dağılım | 624 gün | 645 gün |

</div>

İki şey dikkat çekiyor. Simülasyonların hepsi klasik PERT'ten daha uzun ortalama veriyor. Dağılım varsayımı da sonucu değiştiriyor: ortalamalar arasında 15 gün, %90 süreleri arasında 16 gün fark var. Yani hangi dağılımı seçtiğinizi raporda yazmak gerekir. Makale faaliyet bazındaki tahminleri yayımlamadığı için bu sonuçları adım adım yeniden hesaplamak mümkün değil; tablo makaledeki sonuçların özetidir. Makalenin kendi içinde PERT süresi 605 ile 607 gün arasında farklı yerlerde farklı geçiyor.

## Hangi tarihi söz vermeli?

- **%50 tarihi** iç planlama içindir: ekip bu tarihi hedefler, ama yarı yarıya kaçabilir.
- **%85 tarihi** müşteriye, yönetime ya da başka bir ekibe verilen söz içindir.
- **%95 tarihi**, gecikmenin cezası ağırsa (sözleşme, sezon açılışı) kullanılır.

Fark ne kadar büyükse belirsizlik o kadar yüksektir. %50 ile %85 arasındaki fark, projenin "tampon" ihtiyacını gösterir; bu tamponu her işe ayrı ayrı eklemek yerine proje sonunda tutmak daha verimlidir.

**İlişkili yöntemler:** Toplantıda verilen her aksiyon terminini [toplantı tutanağıyla](/tr/rehber/toplanti-tutanagi-nasil-yazilir/) takip edin; gecikmenin kök nedenini [balık kılçığı ve 5 Neden](/tr/rehber/5-neden-balik-kilcigi/) ile arayın. Tekrar eden işlerin süresini tahmin yerine [zaman etüdüyle](/tr/rehber/zaman-etudu-nasil-yapilir/) ölçmek, üç tahmini daha gerçekçi yapar.

## Sık yapılan hatalar

- **Kötümser tahmini felaket senaryosu yapmak.** "Bina yanarsa" süreyi değil, bilinen ve olası sorunları yansıtmalı; yoksa bütün tarihler anlamsız uzar.
- **Üç tahmini aynı sayıdan türetmek.** "En olası ±%20" gibi simetrik aralıklar, gecikmenin asıl nedeni olan uzun kuyruğu siler.
- **Paralel işleri tek yola indirgemek.** Asıl gecikme, paralel kolların birbirini beklediği birleşme noktalarında oluşur.
- **Bağımlı riskleri bağımsız saymak.** Aynı tedarikçi iki işi birden geciktiriyorsa, iki iş birlikte uzar; bunu ayrı bir risk olarak modellemek gerekir.
- **Simülasyonu bir kez çalıştırıp bırakmak.** Biten işlerin gerçek süreleri girildikçe tahmin daralır; haftalık güncelleyin.

## Hesabı uygulamada yapmak

[Termin Olasılığı](https://termin.ysfdurak.com/) işleri, öncülleri ve üç tahmini girmenizi sağlar; 10.000 turluk simülasyonla %50, %85 ve %95 tarihlerini, söz verilen tarihin tutma olasılığını ve termini en çok oynatan işleri gösterir. Klasik PERT sonucunu yan yana koyup farkın nedenini söyler. Bu yazıdaki örnek, uygulamadaki "Yöntem örneği" projesidir; sayılar aynı hesaptan gelir.
