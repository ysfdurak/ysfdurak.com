---
layout: ../../../layouts/Guide.astro
title: "MTBF ve MTTR nasıl hesaplanır? Arıza sıklığı, onarım süresi ve bakım aralığı"
description: "MTBF ve MTTR formülleri, forklift filosu örneğiyle adım adım hesap, filo değerinde yapılan ortalama hatası, MTTR'yi parçalara ayırma ve bakım aralığını arıza davranışına göre seçme."
updated: "2026-12-04"
image: "/img/rehber/mtbf-mttr/og.jpg"
tool:
  name: "Nabız – TPM ve Bakım"
  cta: "Arızaları kaydedin; ekipman başına MTBF ve MTTR, arıza türlerinin davranışı ve önerilen bakım aralığı kendiliğinden hesaplansın."
  url: "https://nabiz.ysfdurak.com/"
  shot: "/img/rehber/mtbf-mttr/nabiz-bakim.webp"
---

**Kısa cevap:** **MTBF** (Mean Time Between Failures, arızalar arası ortalama süre) bir ekipmanın iki arıza arasında ortalama ne kadar çalıştığını gösterir: **MTBF = Toplam çalışma süresi ÷ Arıza sayısı.** **MTTR** (Mean Time To Repair, ortalama onarım süresi) bir arızanın ortalama ne kadar sürdüğünü gösterir: **MTTR = Toplam onarım süresi ÷ Arıza sayısı.** MTBF'nin büyümesi, MTTR'nin küçülmesi iyidir. İkisi birlikte arıza kaynaklı kullanılabilirliği verir: **MTBF ÷ (MTBF + MTTR).**

## MTBF ve MTTR neyi gösterir?

İki gösterge farklı sorulara cevap verir ve farklı ekipleri ilgilendirir:

| | MTBF | MTTR |
| --- | --- | --- |
| Soru | Arıza ne sıklıkla geliyor? | Arıza ne kadar sürüyor? |
| İyi yön | Büyümesi | Küçülmesi |
| Sorumlu alan | Önleyici ve otonom bakım, kullanım | Bakım organizasyonu, yedek parça, teşhis |
| Ne yapılır | Tekrarlayan arızanın kök nedeni, kontrol listesi, bakım aralığı | Parça stoğu, teknisyenin ulaşma süresi, arıza tarifi |

Bu iki gösterge, [duruş analizi ve OEE](/tr/rehber/makine-durus-analizi-oee/) hesabındaki **kullanılabilirlik** kaybının arıza kısmını ikiye böler. OEE "ne kadar kaybettik?" sorusuna cevap verir. MTBF ve MTTR ise bu kaybın sık arızadan mı yoksa uzun onarımdan mı geldiğini söyler.

**MTTF ile farkı:** Onarılmayıp değiştirilen parçalar (ampul, sensör, sigorta) için MTTF (Mean Time To Failure, arızaya kadar ortalama süre) kullanılır. Forklift, reach truck ve konveyör onarılarak kullanılmaya devam ettiği için ekipman düzeyinde MTBF doğru göstergedir.

## Örnek: forklift filosu, 30 gün

Dört forkliftin bir aylık kaydı. Her biri 26 iş gününde tek vardiya çalışıyor: 26 × 450 dk = **11.700 dk planlı süre**.

| Ekipman | Arıza | Onarım | MTBF | MTTR |
| --- | --- | --- | --- | --- |
| FL-01 | 3 | 120 dk | **64,3 sa** | **40 dk** |
| FL-02 | 1 | 45 dk | **194,3 sa** | **45 dk** |
| FL-03 | 6 | 330 dk | **31,6 sa** | **55 dk** |
| FL-04 | 2 | 75 dk | **96,9 sa** | **37,5 dk** |
| **Filo** | **12** | **570 dk** | **64,2 sa** | **47,5 dk** |

Adım adım FL-03:

1. Çalışma süresi = 11.700 − 330 = 11.370 dk
2. MTBF = 11.370 ÷ 6 = 1.895 dk ≈ **31,6 saat**
3. MTTR = 330 ÷ 6 = **55 dk**
4. Arıza kaynaklı kullanılabilirlik = 1.895 ÷ (1.895 + 55) = **%97,2**

FL-03 hem en sık arızalanan hem de en uzun onarılan ekipman. İlk bakılacak yer burası.

<figure class="rehber-gorsel">
  <a href="/img/rehber/mtbf-mttr/filo-mtbf.svg" title="Büyük boyutta aç"><img src="/img/rehber/mtbf-mttr/filo-mtbf.svg" width="680" height="390" alt="Çubuk grafik: FL-01 64,3 saat, FL-02 194,3 saat, FL-03 31,6 saat, FL-04 96,9 saat. Filo MTBF çizgisi 64,2 saatte, dört değerin ortalaması 96,8 saatte." loading="lazy" /></a>
  <figcaption>Filo MTBF'si 64,2 saattir. Dört MTBF'nin ortalaması (96,8 saat) tek arızalı FL-02 yüzünden filoyu olduğundan iyi gösterir.</figcaption>
</figure>

### Filo değeri: ortalama alınmaz

Filonun MTBF'si dört ekipmanın MTBF'lerinin ortalaması **değildir.** Doğrusu toplam çalışmayı toplam arızaya bölmektir: 46.230 ÷ 12 = 3.852 dk = **64,2 saat.** Ortalama alınsaydı 96,8 saat çıkardı, çünkü ayda tek arıza yapan FL-02'nin yüksek değeri sonucu şişirir. MTTR için de aynı kural geçerlidir: 570 ÷ 12 = **47,5 dk.**

## Hangi zaman tabanı: takvim mi, çalışma saati mi?

MTBF'deki "süre" üç şekilde ölçülebilir ve sonuç ciddi biçimde değişir:

- **Takvim süresi:** 30 gün × 24 saat. Ekipman gece boş dursa da sayılır, MTBF'yi olduğundan iyi gösterir. Kullanılmamalı.
- **Planlı süre:** Vardiya süresi eksi planlı bakım. Vardiya düzeni sabit depolarda pratik ve yeterlidir (örnekteki yöntem).
- **Sayaç (çalışma saati):** Ekipmanın saat sayacı. Yoğun sezonda ekipman daha çok çalışır, sayaç bunu yakalar. Aşınan parçalar için en doğru tabandır.

Hangisini seçerseniz seçin, ekipmanlar ve aylar arasında aynı tabanı kullanın.

## MTTR'yi parçalarına ayırmak

MTTR tek bir sayı olarak "teknisyen yavaş" gibi okunmaya açıktır. Oysa onarım süresinin büyük kısmı çoğu zaman anahtar elde çalışmak değil, beklemektir. Örneğin parça gerektiren arızalarda ortalama 95 dakikalık bir onarım şöyle dağılabilir:

<figure class="rehber-gorsel">
  <a href="/img/rehber/mtbf-mttr/mttr-parcalari.svg" title="Büyük boyutta aç"><img src="/img/rehber/mtbf-mttr/mttr-parcalari.svg" width="680" height="330" alt="Yatay yığılmış çubuk: haber verme 10, teknisyenin gelmesi 15, teşhis 20, parça bekleme 30, onarım 15, test 5 dakika; toplam 95 dakika." loading="lazy" /></a>
  <figcaption>95 dakikanın yalnız 15'i gerçek onarım. En büyük parça yedek parça beklemesi.</figcaption>
</figure>

Her parça farklı bir iyileştirmeye götürür:

| Parça | Nasıl kısalır |
| --- | --- |
| Haber verme | Operatörün arızayı telefondan, ekipmanın QR koduyla anında bildirmesi |
| Teknisyenin gelmesi | Vardiyada nöbetçi teknisyen, arızanın önceliğe göre sıralanması |
| Teşhis | Arıza tarifinin net olması (neden kodu, fotoğraf), geçmiş onarım notları |
| Parça bekleme | Sık arızalanan parçalar için kritik yedek parça stoğu |
| Onarım ve test | Standart onarım talimatı, doğru takım |

Bunu ölçmek için arıza kaydında yalnız başlangıç ve bitiş değil, **teknisyenin geldiği** ve **parçanın geldiği** saatler de tutulmalıdır.

## Arızanın davranışı ve bakım aralığı

MTBF düşük çıktığında ilk akla gelen "bakımı sıklaştıralım" olur. Bu yalnız bir arıza davranışında işe yarar. Arıza kayıtları bakım tarihleriyle birlikte incelenince her arıza türü üç davranıştan birine girer:

<figure class="rehber-gorsel">
  <a href="/img/rehber/mtbf-mttr/ariza-davranisi.svg" title="Büyük boyutta aç"><img src="/img/rehber/mtbf-mttr/ariza-davranisi.svg" width="680" height="384" alt="Üç panel. Erken dönem: arıza olasılığı bakımdan hemen sonra yüksek ve azalıyor. Rastgele: zamanla değişmiyor. Aşınma: bakımdan uzaklaştıkça artıyor." loading="lazy" /></a>
  <figcaption>Planlı bakım yalnız aşınan arızaları önler. Rastgele arızada bakımı sıklaştırmak sadece duruş ekler.</figcaption>
</figure>

| Davranış | Depoda örnek | Ne yapılır |
| --- | --- | --- |
| **Aşınma** (β > 1) | Hidrolik hortum, lastik, mast zinciri | Planlı bakım ya da değişim işe yarar. Aralık veriye göre kısaltılır ya da uzatılır. |
| **Rastgele** (β ≈ 1) | Sensör hatası, koli sıkışması, akü soketi | Bakımı sıklaştırmak arızayı azaltmaz. Kontrol listesi, yedek parça ve kök neden analizi. |
| **Erken dönem** (β < 1) | Bakımdan sonra bozulan gerginlik ayarı | Bakım işinin kendisinde sorun var: talimat, tork değeri, montaj kontrolü. |

β (şekil parametresi), arıza zamanlarının bakımdan beri geçen süreye göre dağılımından istatistiksel olarak tahmin edilir. Elle hesaplanmaz. Önemli olan iki kuraldır:

- **Az veriyle karar verilmez.** Bir arıza türü için 8'den az kayıt varsa davranış güvenilir biçimde ayırt edilemez. "Veri yetersiz" demek yanlış bir sınıf vermekten iyidir.
- **Planlı bakımın da maliyeti vardır.** Bakım aralığı, plansız arıza duruşu ile planlı bakım duruşunun toplamını en aza indirecek şekilde seçilir. Aşınma çok yavaşsa aralığı uzatmak toplam duruşu azaltabilir.

## Sık yapılan hatalar

- **Filo değerini ortalamayla bulmak.** Süreler ve arıza sayıları toplanır, oran sonra hesaplanır.
- **Takvim süresini kullanmak.** Gece boş duran ekipman da "çalışmış" sayılır ve MTBF olduğundan iyi görünür.
- **Planlı bakımı arıza saymak.** Planlı bakım arıza değildir. Sayılırsa MTBF düşer ve bakım yapmak cezalandırılmış olur.
- **Küçük arızaları kaydetmemek.** Yalnız büyük arızalar kaydedilirse MTBF yüksek, MTTR uzun görünür. İki gösterge de gerçeği yansıtmaz.
- **MTBF'yi garanti ömür sanmak.** 64 saatlik MTBF, ekipmanın 64. saatte arızalanacağı anlamına gelmez. Bu yalnızca bir ortalamadır. Rastgele arızalarda bir sonraki arıza her an gelebilir.
- **Az arızayla yorum yapmak.** Ayda 1 arızası olan ekipmanın MTBF'si bir ay sonra yarıya inebilir. Eğilim için en az birkaç aylık veri gerekir.

## Arıza kaydından bakım kararına

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/mtbf-mttr/nabiz-bakim.webp" width="1440" height="900" alt="Nabız uygulamasının Bakım ekranı: ekipman tipi başına önerilen bakım aralığı (forklift 30 günden 74 güne, reach truck 30 günden 33 güne) ve arıza türlerinin aşınma ya da rastgele sınıfı." loading="lazy" decoding="async" />
  <figcaption>Arıza kayıtlarından hesaplanan bakım aralığı önerisi ve arıza türlerinin davranışı (Nabız, sentetik veri).</figcaption>
</figure>

[Nabız](https://nabiz.ysfdurak.com/) depo ekipmanı için bir TPM uygulamasıdır. Arızalar telefondan, ekipmanın QR koduyla kaydedilir. Bakım ekranında her arıza türünün aşınma, rastgele ya da erken dönem olduğu β değeriyle gösterilir. Ekipman tipi başına toplam duruşu en aza indiren bakım aralığı önerilir ve takvim ile sayaç tabanı karşılaştırılır. Demo sentetik veriyle çalışır; ücretsizdir ve kurulum gerektirmez.
