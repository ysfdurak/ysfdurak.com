---
layout: ../../../layouts/Guide.astro
title: "NIOSH kaldırma denklemi: hesaplayıcı, tablolar ve Excel formu"
description: "NIOSH kaldırma denklemi hesaplayıcı: önerilen ağırlık sınırı (RWL), kaldırma indeksi (LI), altı çarpan, sıklık tablosu, ücretsiz Excel ve PDF form, depo örneği."
updated: "2026-12-26"
image: "/img/durus/og.jpg"
alt: "/en/guides/niosh-lifting-equation/"
tool:
  name: "Duruş – Ergonomi Analizi"
  cta: "NIOSH kaldırma denklemini ölçüleri girerek hesaplayın; hangi çarpanın riski artırdığını görün."
  url: "https://durus.ysfdurak.com/"
  project: "/tr/projeler/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh.webp"
---

**Kısa cevap:** NIOSH kaldırma denklemi, iki elle yapılan bir kaldırma işi için **önerilen ağırlık sınırını (RWL)** hesaplar. 23 kg'lık bir sabit, kaldırmanın koşullarını yansıtan altı çarpanla küçültülür. Kaldırılan yükün RWL'ye oranı **kaldırma indeksidir (LI)**. LI 1'in altındaysa iş çoğu çalışan için güvenli kabul edilir. 1'in üstündeki her değer riskin arttığını gösterir.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/niosh/koli-tasiyan-calisan.webp" width="1200" height="800" alt="Depo koridorunda koli taşıyan bir çalışan" loading="lazy" decoding="async" />
  <figcaption>Aynı 12 kg, koşullara göre güvenli de olabilir riskli de: NIOSH ağırlığı koşullarıyla birlikte değerlendirir.</figcaption>
</figure>

> RWL = 23 kg × HM × VM × DM × AM × FM × CM
>
> LI = Yük ÷ RWL

## NIOSH hesaplayıcı

<div class="ka" data-hesap="niosh"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki adımlar yol gösterir.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Ücretsiz form:</strong> ölçü çizimli, tek sayfalık NIOSH formu ve aynı formun hesaplayan Excel’i. Ölçüleri yaz; çarpanlar, RWL ve LI kendiliğinden gelsin. <a class="btn kucuk" href="/dosya/niosh-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/niosh-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## Ne zaman kullanılır?

- İki elle, gövdenin önünde, düzgün ve dengeli yapılan kaldırma ve indirme işlerinde.
- Bir kaldırma işinin "çok mu ağır?" sorusunu ağırlık tek başına değil, koşullarıyla birlikte cevaplamak için.

Tek elle kaldırma, oturarak kaldırma, itme-çekme ve taşıma (yürüyerek uzun mesafe) için uygun değildir. Bu durumlarda [KIM](/tr/rehber/kim-yontemi-kaldirma-tasima/) veya Liberty Mutual (Snook) tabloları kullanılır.

## Altı çarpan

Her çarpan 0 ile 1 arasındadır. Koşul ideal olduğunda 1'dir; koşul kötüleştikçe küçülür.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Çarpan | Ölçü | Hesap (cm) | İdeal değer |
| --- | --- | --- | --- |
| HM · Yatay | Ayak bileklerinin ortası ile ellerin ortası arası yatay mesafe (H) | 25 ÷ H | H ≤ 25 cm |
| VM · Dikey | Ellerin yerden yüksekliği (V) | 1 − 0,003 × \|V − 75\| | V = 75 cm (bel hizası) |
| DM · Mesafe | Başlangıç ile varış yüksekliği arasındaki fark (D) | 0,82 + 4,5 ÷ D | D ≤ 25 cm |
| AM · Dönme | Gövdenin dönme açısı (A, derece) | 1 − 0,0032 × A | 0° |
| FM · Sıklık | Dakikadaki kaldırma sayısı ve toplam iş süresi | NIOSH sıklık tablosundan | Seyrek, kısa süreli |
| CM · Kavrama | Tutamak ve nesnenin şekli | İyi 1,00 · Orta 0,95 (V ≥ 75 cm ise 1,00) · Kötü 0,90 | Tutamaklı kasa |

</div>

Sınırlar: H 63 cm'yi, V 175 cm'yi, D 175 cm'yi veya A 135°'yi aşarsa ilgili çarpan sıfır olur. Bu, işin denklemin kabul ettiği sınırların dışında olduğu anlamına gelir.

### Sıklık çarpanı (FM) tablosu

FM, dakikadaki kaldırma sayısı, toplam iş süresi ve ellerin yüksekliğiyle (V, cm) tablodan okunur. Dakikada 15’ten fazla kaldırmada FM sıfırdır.

Süre sınıfı yalnız kaldırma süresine değil, ardından gelen **toparlanmaya** da bağlıdır. Toparlanma, kaldırmadan sonra yapılan hafif iş ya da dinlenmedir:

- **1 saate kadar:** kaldırma süresinin en az 1,2 katı toparlanma gerekir (45 dakika kaldırmadan sonra 54 dakika).
- **1–2 saat:** en az 0,3 katı (2 saatten sonra 36 dakika).
- **2–8 saat:** vardiyadaki olağan molalar dışında ek koşul yoktur.

Toparlanma daha kısaysa kaldırma dönemleri toplanır ve uzun sınıf seçilir. Bütün gün kısa aralarla kaldıran biri için 1 saatlik sınıf kullanılmaz: dakikada 4 kaldırmada FM 0,84 yerine 0,45'tir.

<div class="table-wrap" role="region" aria-label="NIOSH sıklık çarpanı" tabindex="0">

| Kaldırma/dk | ≤ 1 sa, V < 75 | ≤ 1 sa, V ≥ 75 | 1–2 sa, V < 75 | 1–2 sa, V ≥ 75 | 2–8 sa, V < 75 | 2–8 sa, V ≥ 75 |
| --- | --- | --- | --- | --- | --- | --- |
| ≤ 0,2 | 1,00 | 1,00 | 0,95 | 0,95 | 0,85 | 0,85 |
| 0,5 | 0,97 | 0,97 | 0,92 | 0,92 | 0,81 | 0,81 |
| 1 | 0,94 | 0,94 | 0,88 | 0,88 | 0,75 | 0,75 |
| 2 | 0,91 | 0,91 | 0,84 | 0,84 | 0,65 | 0,65 |
| 3 | 0,88 | 0,88 | 0,79 | 0,79 | 0,55 | 0,55 |
| 4 | 0,84 | 0,84 | **0,72** | 0,72 | 0,45 | 0,45 |
| 5 | 0,80 | 0,80 | 0,60 | 0,60 | 0,35 | 0,35 |
| 6 | 0,75 | 0,75 | 0,50 | 0,50 | 0,27 | 0,27 |
| 7 | 0,70 | 0,70 | 0,42 | 0,42 | 0,22 | 0,22 |
| 8 | 0,60 | 0,60 | 0,35 | 0,35 | 0,18 | 0,18 |
| 9 | 0,52 | 0,52 | 0,30 | 0,30 | 0,00 | 0,15 |
| 10 | 0,45 | 0,45 | 0,26 | 0,26 | 0,00 | 0,13 |
| 11 | 0,41 | 0,41 | 0,00 | 0,23 | 0,00 | 0,00 |
| 12 | 0,37 | 0,37 | 0,00 | 0,21 | 0,00 | 0,00 |
| 13 | 0,00 | 0,34 | 0,00 | 0,00 | 0,00 | 0,00 |
| 14 | 0,00 | 0,31 | 0,00 | 0,00 | 0,00 | 0,00 |
| 15 | 0,00 | 0,28 | 0,00 | 0,00 | 0,00 | 0,00 |

</div>

## Örnek: alçak paletten konveyöre koli

Çalışan, yerden 15 cm yükseklikteki paletten 12 kg'lık tutamaksız koliyi alıp 75 cm yükseklikteki konveyöre koyuyor. Koli gövdesinden 40 cm uzakta, alırken 30° dönüyor. Dakikada 4 kaldırma, işin toplam süresi 1–2 saat.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/niosh/durus-niosh-sonuc.webp" title="Büyük boyutta aç"><img src="/img/rehber/niosh/durus-niosh-sonuc.webp" width="1400" height="467" alt="Duruş NIOSH sonucu: kaldırma indeksi 1,84, artmış risk; HM 0,63, VM 0,82, DM 0,89, AM 0,90, FM 0,72, CM 0,95; RWL 6,52 kilogram" loading="lazy" decoding="async" /></a>
  <figcaption>Aynı ölçüler Duruş'a girilince (H 40 cm, V 15 cm, D 60 cm, A 30°, dakikada 4 kaldırma, 1–2 saat): önerilen sınır 6,52 kg, kaldırma indeksi 1,84. Çarpanlar aşağıdaki tabloyla aynı.</figcaption>
</figure>

| Çarpan | Hesap | Değer |
| --- | --- | --- |
| HM | 25 ÷ 40 | 0,63 |
| VM | 1 − 0,003 × \|15 − 75\| | 0,82 |
| DM | 0,82 + 4,5 ÷ 60 | 0,89 |
| AM | 1 − 0,0032 × 30 | 0,90 |
| FM | 4/dk, 1–2 saat, V < 75 | 0,72 |
| CM | Orta kavrama, V < 75 | 0,95 |

> RWL = 23 × 0,63 × 0,82 × 0,89 × 0,90 × 0,72 × 0,95 ≈ **6,5 kg**
>
> LI = 12 ÷ 6,5 ≈ **1,84**

Bu koşullarda önerilen sınır 6,5 kg, kaldırılan yük bunun yaklaşık iki katı. **Risk artmış durumda, iyileştirme önerilir.**

## LI nasıl yorumlanır?

| Kaldırma indeksi | Yorum |
| --- | --- |
| LI ≤ 1 | Çoğu çalışan için güvenli kabul edilir |
| 1 < LI ≤ 2 | Risk artmış; iyileştirme önerilir |
| 2 < LI ≤ 3 | Risk artmış; iyileştirme gerekli |
| LI > 3 | Yüksek risk; iş yeniden tasarlanmalı |

NIOSH yalnız LI 1'in üstünde riskin arttığını söyler. Yukarıdaki bantlar öncelik vermek için yaygın kullanılan pratik bir okumadır.

## Hangi çarpanı düzeltmeli?

En küçük çarpan, riski en çok artıran koşuldur. Örnekte en düşük değerler **HM (0,63)**, **FM (0,72)** ve **VM (0,82)**. Paletin yükseltici üzerine konması dört çarpanı birden iyileştirir. FM değişmez (0,72), çünkü sıklık ve süre aynı kalır:

- Koli bel hizasına yakın bir yüksekliğe (72 cm) gelir → VM 0,99
- Çalışan yüke yaklaşır (H = 30 cm) → HM 0,83
- Başlangıç ve varış yükseklikleri yaklaşır (D ≤ 25 cm) → DM 1,00
- Dönme ortadan kalkar → AM 1,00

> Yeni RWL ≈ **13,0 kg**, LI = 12 ÷ 13,0 ≈ **0,92**

Tek bir önlemle iş "kabul edilebilir" sınırın altına iner. Tutamaklı kasaya geçilirse LI 0,88'e düşer.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/niosh/durus-niosh-senaryo.webp" title="Büyük boyutta aç"><img src="/img/rehber/niosh/durus-niosh-senaryo.webp" width="1095" height="705" alt="Duruş senaryo karşılaştırması: yatay mesafe 40ten 30a, el yüksekliği 15ten 72ye, dikey mesafe 60tan 25e, dönme 30dan 0a; NIOSH 1,84ten 0,92ye" loading="lazy" decoding="async" /></a>
  <figcaption>Aynı iş, palet yükseltici ve yaklaşma ile Duruş'un senaryo ekranında: kaldırma indeksi 1,84'ten 0,92'ye iniyor. Kaydedilmeden önce farklı önlemler yan yana denenebilir.</figcaption>
</figure>

## İkinci örnek: üst rafa yerleştirme

İlk örnekte zorluk kaldırmanın başındaydı. Rafa yerleştirmede zorluk çoğu zaman sonundadır: çalışan yükü rafa oturturken uzanır ve yükü denetleyerek bırakır. Bu durumda hesap **hem başlangıç hem varış için** yapılır ve büyük olan LI geçerli sayılır.

Senaryo: çalışan 75 cm yükseklikteki arabadan 8 kg'lık tutamaklı kasayı alıp 145 cm'deki rafa koyuyor. Arabada kasa gövdeye 30 cm, rafta 50 cm uzakta. Dönme yok, dakikada 2 kaldırma, toplam süre 1 saatten kısa.

| | Başlangıç (araba) | Varış (raf) |
| --- | --- | --- |
| HM | 25 ÷ 30 = 0,83 | 25 ÷ 50 = 0,50 |
| VM | V = 75 → 1,00 | 1 − 0,003 × \|145 − 75\| = 0,79 |
| DM | 0,82 + 4,5 ÷ 70 = 0,88 | 0,88 |
| AM | 1,00 | 1,00 |
| FM | 2/dk, 1 saatten kısa → 0,91 | 0,91 |
| CM | İyi kavrama → 1,00 | 1,00 |
| **RWL** | **15,4 kg** | **7,3 kg** |
| **LI** | 8 ÷ 15,4 = **0,52** | 8 ÷ 7,3 = **1,09** |

Yalnız başlangıca bakılsaydı iş güvenli görünürdü. Varışta sınır 7,3 kg'a düşüyor, çünkü kasa hem omuz hizasının üstüne çıkıyor hem gövdeden uzaklaşıyor.

Önlem: kasanın konduğu göz 105 cm'ye indirilir ve rafın önü boşaltılarak çalışan 35 cm'ye yaklaşır. Varışta HM 0,71, VM 0,91, DM 0,97 olur; RWL 13,2 kg'a çıkar ve **LI 0,61**'e iner.

**İlişkili yöntemler:** Vardiya boyunca çok sayıda kaldırma ve taşıma varsa [KIM kaldırma ve taşıma](/tr/rehber/kim-yontemi-kaldirma-tasima/), araba ve transpalet için [KIM itme-çekme](/tr/rehber/kim-itme-cekme/) daha uygundur; kaldırma anındaki duruşu [REBA](/tr/rehber/reba-nasil-hesaplanir/) ile puanlayın.

## Sık yapılan hatalar

- **Ölçüleri varış noktasında almak.** Ölçüler kaldırmanın başlangıcında alınır. İndirme sırasında da kontrol gerekiyorsa varış noktası ayrıca hesaplanır.
- **Farklı ağırlık ve yükseklikleri tek hesaba sıkıştırmak.** Bir kişi farklı yükleri farklı yüksekliklerden alıyorsa her görev ayrı hesaplanıp bileşik indeks (CLI) bulunur.
- **LI'yı "kişi bu yükü kaldıramaz" diye okumak.** LI bir risk göstergesidir. LI 1'in üstündeki işlerde zaman içinde bel yaralanması riski artar.

## Sık sorulanlar

**Kaldırma indeksi (LI) kaç olmalı?** 1 ya da altında olmalı. LI 1'in altındaysa iş çoğu çalışan için güvenli kabul edilir; 1'in üstünde risk artar. Yaygın pratik okumada 3'ün üstü yüksek risk sayılır ve iş yeniden tasarlanır.

**NIOSH'a göre en fazla kaç kilo kaldırılabilir?** En iyi koşullarda 23 kg: yük gövdeye yakın, bel hizasında, dönmeden, seyrek ve iyi tutamakla kaldırılıyorsa. Koşullar kötüleştikçe sınır düşer; yukarıdaki örnekte 12 kg'lık koli için önerilen sınır 6,5 kg çıktı.

**RWL ile LI arasındaki fark nedir?** RWL o koşullarda önerilen ağırlık sınırıdır ve kilogramla ifade edilir. LI, kaldırılan yükün RWL'ye oranıdır ve birimi yoktur. RWL "bu işte en fazla ne kaldırılmalı" sorusuna, LI "mevcut yük sınırın kaç katı" sorusuna cevap verir.

**LI 1'in üstündeyse önce neyi düzeltmeli?** En küçük çarpanı; riski en çok o koşul artırır. Örnekte bu yatay mesafeydi (HM 0,63): palet yükseltici çalışanı yüke yaklaştırıp koliyi bel hizasına getirince LI 1,84'ten 0,92'ye indi.

**NIOSH denklemi hangi işlerde kullanılmaz?** Tek elle ya da oturarak kaldırmada, itme-çekmede ve yükün yürüyerek uzun mesafe taşındığı işlerde. Bunlar için [KIM](/tr/rehber/kim-yontemi-kaldirma-tasima/) ya da Liberty Mutual (Snook) tabloları kullanılır.

## Hesabı uygulamada yapmak

[Duruş](https://durus.ysfdurak.com/) NIOSH kaldırma denklemini ve karışık görevler için bileşik indeksi (CLI) hesaplar. Yük, mesafe ve sıklık adım adım girilir; her ölçünün nereden alınacağı çizimle gösterilir. En düşük çarpanları sıralayıp her biri için önlem önerir, sonucu tek sayfalık Excel ya da PDF form olarak verir. Bu yazıdaki örnek, Duruş'un NIOSH hesabıyla doğrulandı.

## Mevzuat ne istiyor?

Türkiye'de elle kaldırma ve taşıma işlerini **Elle Taşıma İşleri Yönetmeliği** düzenler (Resmî Gazete 24.07.2013, sayı 28717). Yönetmelik kilogram cinsinden bir ağırlık sınırı vermez; yükün "çok ağır" olmasını risk etkeni sayar ama sayı yazmaz. İşverenden istedikleri:

- **Madde 5:** Önce yükün elle taşınmasına gerek kalmayacak düzeni kurmak, yükü mekanik sistemlerle taşımak.
- **Madde 6:** Elle taşıma kaçınılmazsa işi ve çalışma yerini düzenlerken yükün özelliklerini ve Ek-1'deki risk etkenlerini göz önüne almak. Ek-1 dört başlıkta toplar: yükün özellikleri, fiziksel güç gereksinimi, çalışma ortamının özellikleri, işin gerekleri.
- **Madde 8:** Çalışanı yükün ağırlığı, ağırlık merkezi ve doğru taşıma yöntemi konusunda bilgilendirmek ve eğitmek.

NIOSH denklemi yönetmelikte adıyla geçmez. Ek-1'de sözle sayılan etkenleri (uzaklık, yükseklik, dönme, sıklık, kavrama) sayıya döken yöntemlerden biridir; "bu iş için hangi önlem öncelikli?" sorusuna gerekçe üretir. Bu bölüm bilgilendirme içindir, hukuki görüş değildir; yönetmeliğin güncel metnine mevzuat.gov.tr üzerinden bakın.

## Kaynaklar

- Waters, T. R., Putz-Anderson, V. ve Garg, A. (1994). *Applications Manual for the Revised NIOSH Lifting Equation*. DHHS (NIOSH) Yayın No. 94-110.
- Waters, T. R. ve ark. (1993). Revised NIOSH equation for the design and evaluation of manual lifting tasks. *Ergonomics*, 36(7), 749–776.
- Elle Taşıma İşleri Yönetmeliği. *Resmî Gazete*, 24 Temmuz 2013, sayı 28717.
