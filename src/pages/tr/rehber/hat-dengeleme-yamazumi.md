---
layout: ../../../layouts/Guide.astro
title: "Hat dengeleme nedir? Yamazumi grafiği ve denge verimi (örnekli)"
description: "Hat dengeleme adım adım: takt zamanı, en az istasyon sayısı, denge verimi ve Yamazumi grafiği. 13 adımlı bir dikim hattında gerçek ölçümlerle örnek ve ücretsiz Excel formu."
updated: "2026-12-17"
image: "/img/video-zaman-etudu/og.jpg"
alt: "/en/guides/yamazumi-line-balancing/"
tool:
  name: "Video İş Etüdü"
  cta: "Adım sürelerini videodan ölçün, Yamazumi grafiğini görün ve işi takta göre otomatik dağıtın."
  url: "https://zaman-etudu.ysfdurak.com/"
  project: "/tr/projeler/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/analiz.webp"
---

**Kısa cevap:** Hat dengeleme, bir işin adımlarını istasyonlara ya da kişilere, her birinin yükü [takt zamanını](/tr/rehber/takt-zamani-nedir/) aşmayacak ve yükler birbirine olabildiğince yakın olacak şekilde dağıtmaktır. Hattın hızını en yüklü istasyon belirler. Yükü takttan fazla olan istasyon **darboğazdır**: talebe yetişilemez. Yükleri takttan çok düşük olan istasyonlarda ise bekleme oluşur.

## Hat dengeleme hesaplayıcı

<div class="ka" data-hesap="hat"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki adımlar yol gösterir.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Ücretsiz form:</strong> taktı, kişi başına yükü ve denge verimini hesaplayan Excel ve elle doldurulan PDF. İkisinde de bu rehberdeki vakayla doldurulmuş örnek var. <a class="btn kucuk" href="/dosya/hat-dengeleme-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/hat-dengeleme-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## Temel hesaplar

> Takt = Kullanılabilir süre ÷ Talep

> En az istasyon sayısı = ⌈ Toplam iş içeriği ÷ Takt ⌉

> Denge verimi = Yüklerin toplamı ÷ (Kişi sayısı × En büyük yük)

Denge verimi %100 olduğunda herkes eşit yüklüdür. Verim düştükçe bekleme artar. Kalan paya **denge kaybı** denir.

| Terim | Neyi söyler? | Kim belirler? |
| --- | --- | --- |
| **Takt zamanı** | Müşteri kaç saniyede bir ürün istiyor? | Talep |
| **Çevrim zamanı** | Hat kaç saniyede bir ürün çıkarıyor? | En yüklü istasyon |
| **İş içeriği** | Bir ürün için toplam kaç saniye çalışılıyor? | Yöntem |

Çevrim takttan uzunsa talebe yetişilemez. Takttan çok kısaysa ya fazla üretilir ya da beklenir.

## Gerçek vaka örneği: 13 adımlı dikim hattı

Bir tekstil atölyesinde elbise 13 adımda dikiliyor. Rehberin geri kalanı bu hattı adım adım dengeliyor. Hangi sayının nereden geldiği:

| Veri | Değer | Kaynak |
| --- | --- | --- |
| Adım süreleri | Her adımda 20 ölçüm | Ölçüldü |
| Standart süre | Ortalama × 1,08 × 1,15 (tempo %108, tolerans %15) | Ölçümden hesaplandı |
| Mesai | 09.00–17.00 | Etüt kaydı |
| Mola | 30 dakika | **Örnek için varsayıldı** |
| Günlük talep | 220 elbise | **Örnek için varsayıldı**; modele göre değişir |
| Kişi sayısı | Her adımda 1 | Etüt kaydı (standart süre hesabı) |

### 1. Taktı ve en az kişiyi bulun

Net süre 450 dakika, yani 27.000 saniye:

> Takt = 27.000 ÷ 220 ≈ **123 saniye**

13 adımın süreleri toplamı 1.770 saniye:

> En az kişi = ⌈ 1.770 ÷ 123 ⌉ = ⌈ 14,4 ⌉ = **15**

Bu bir alt sınırdır: herkesin her işi yapabildiğini varsayar. Gerçekte kişi sayısı çoğu zaman daha yüksek çıkar; nedenini 5. adımda göreceksiniz.

### 2. İş sırasını çıkarın

Her iş için "bundan önce ne bitmiş olmalı?" diye sorun ve parçanın yolunu **işlem akış şemasına** dökün. Şema yalnız işleri değil, işlerin arasında olanı da gösterir:

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <a href="/img/rehber/hat-dengeleme/vaka-akis.svg" title="Büyük boyutta aç"><img src="/img/rehber/hat-dengeleme/vaka-akis.svg" width="560" height="698" alt="Dikim hattının işlem akış şeması: ütüden armaya 13 işlem, her iki işlem arasında bir taşıma, sonda bir kontrol; bekleme ve depolama kaydedilmemiş" loading="lazy" decoding="async" /></a>
  <figcaption>Daire işlem, ok taşıma, kare kontrol, D bekleme, ters üçgen depolama. Çizgi parçanın yolu.</figcaption>
</figure>

- **Sıra tek bir zincir.** Her iş bir öncekini bekliyor.
- **13 işlem için 12 taşıma var.** Parça her işten sonra elle bir sonraki istasyona götürülüyor. Taşımaların süresi ölçülmemiş.
- **Kalite tek yerde, en sonda kontrol ediliyor.** Operatörler kendi dikişine gözle bakıyor, ama ayrı kontrol adımı yok. Baştaki bir hata 13. adımda fark edilebilir.
- **Bekleme sütununda "?" var.** İstasyonlar arasında yığılma görülmüş, ama nerede kaç parça beklediği sayılmamış. Sahaya çıkınca ilk doldurulacak yer burası.

Sonra ikinci soruyu sorun: **hangi işleri aynı kişi yapabilir?** Bu hatta üç ayrı iş türü var:

| İş türü | Adımlar | Birleşir mi? |
| --- | --- | --- |
| Ütü | 1. adım | Hayır |
| Çizim | 2. adım | Hayır |
| Dikim | 3–13. adımlar | Kendi içinde dağılabilir |

Ütücü dikiş dikmez, dikişçi çizim yapmaz. Dikim işleri ise dikişçiler arasında paylaşılabilir.

### 3. Darboğazı görün

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/hat-dengeleme/vaka-dikim-hatti.svg" width="560" height="566" alt="13 istasyonun standart süreleri: beden tünel takma 389 saniyeyle en uzun; ikinci makineyle 207 saniyeye inince en uzun adım 263 saniyeyle yan kapama oluyor" loading="lazy" decoding="async" />
  <figcaption>İstasyonların standart süresi (saniye). Kırmızı çubuk kısalınca hattın hızını mavi çubuk belirler.</figcaption>
</figure>

Dört adım taktın üstünde: beden tünel (389 sn), yan kapama (263 sn), arma (219 sn) ve ütü (199 sn). Hattın hızını en yavaşı belirler: 389 saniyede bir elbise, **günde 69 adet**. Talep 220.

**Kapasite ile talebi karıştırmayın.** 69, sürelerden ve kişi sayısından çıkar: hattın yapabildiği. 220 ise siparişten gelir: müşterinin istediği. Takt da talepten hesaplanır, bu yüzden talep bilinmeden takt bulunamaz.

> Denge verimi = 1.770 ÷ (13 × 389) ≈ **%35**

Yani 13 kişinin zamanının üçte ikisi beklemeye gidiyor.

### 4. İkinci makine yeter mi?

İlk akla gelen çözüm, beden tünele ikinci bir makine koymak. Bu denendi ve ölçüldü: parça 389 yerine 207 saniyede bir çıktı, yani adım yaklaşık %88 hızlandı. **Peki hat da %88 hızlanır mı?**

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/hat-dengeleme/vaka-kazanc.svg" width="560" height="206" alt="İkinci makineyle beden tünel adımı yüzde 88, bütün hat yüzde 48 hızlanıyor" loading="lazy" decoding="async" />
  <figcaption>Aynı yatırım, iki ayrı kazanç: karar ikinci çubuğa bakılarak verilir.</figcaption>
</figure>

Hayır. Beden tünel hızlanınca en yavaş adım yan kapama olur:

| Durum | Darboğaz | Günde |
| --- | --- | --- |
| Bugün | Beden tünel, 389 sn | 69 |
| Beden tünele ikinci makine | Yan kapama, 263 sn | 102 |
| Ayrıca yan kapamaya ikinci kişi | Arma, 219 sn | 123 |

Bir darboğazı çözünce sıradaki ortaya çıkıyor ve 220 hâlâ uzak. Darboğazları tek tek kovalamak yerine bütün hatta birlikte bakmak gerekir. Yatırım kararında adımın değil, **hattın** kazancına bakılır.

### 5. Önce birleştirin, sonra kişi ekleyin

1. Ütü ve çizimi ayrı tutun.
2. Dikimde art arda gelen kısa işleri birleştirin. Birleşince kişi kazandırmıyorsa dokunmayın.
3. Her istasyona taktı tutacak kadar kişi verin:

> Gereken kişi = ⌈ İstasyonun süresi ÷ Takt ⌉

| İstasyon | Süre (sn) | Kişi | Kişi başına (sn) |
| --- | --- | --- | --- |
| Ütü | 199 | 2 | 99 |
| Çizim | 113 | 1 | 113 |
| **Etiket + birinci omuz** | 99 | 1 | 99 |
| **Yaka biyesi + ikinci omuz + kol biyeleri** | 237 | 2 | 118 |
| **Yan kapama + etek reçme** | 324 | 3 | 108 |
| Tünel birleştirme | 97 | 1 | 97 |
| Beden tünel | 413 | 4 | 103 |
| Kol ileri geri | 93 | 1 | 93 |
| Arma | 219 | 2 | 110 |

**Ölçüm birleştirilmez, iş birleştirilir.** 13 adımın her biri ayrı ölçüldü. Birleşen istasyonun süresi, bu ayrı sürelerin toplamıdır: yan kapama 263 + etek reçme 61 = 324 saniye. Yeni düzen sahada kurulunca yine adım adım ölçün; bir işten ötekine geçiş ek süre getirebilir.

Beden tünelde 413 saniye yazıyor, çünkü iki makineyle ölçülen çıkış 207 saniyeydi: parça başına iş 2 × 207. İkinci makine süreyi tam yarıya indirmemiş; hesap iyimser tahminle değil, ölçülen değerle yapılır.

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/hat-dengeleme/vaka-yamazumi.svg" width="560" height="602" alt="Dikim işleri dağıtıldıktan sonra hattın yamazumi grafiği: dokuz istasyonun kişi başına yükü 93 ile 118 saniye arasında, hepsi 123 saniyelik taktın altında" loading="lazy" decoding="async" />
  <figcaption>Yamazumi grafiği, kişi başına yük. Mavi çubuklar birleştirilen dikim işleri; ×3 üç kişi demek. Hiçbir çubuk takt çizgisini aşmıyor.</figcaption>
</figure>

| Ölçü | Önce | Sonra |
| --- | --- | --- |
| Hatta çalışan | 13 kişi | 17 kişi |
| En yüklü kişi | 389 sn | 118 sn |
| Günlük çıktı | 69 | 228 |
| Kişi başına çıktı | 5,3 | 13,4 |
| Denge verimi | %35 | %89 |

Dört kişi ekleniyor, çıktı 3,3 katına çıkıyor. Çünkü kişiler hattı bekleten işlere gidiyor, boş bekleyenlerin de ikinci bir işi oluyor.

<figure class="rehber-gorsel">
  <a href="/img/rehber/formlar/hat-dengeleme-formu.webp" title="Büyük boyutta aç"><img src="/img/rehber/formlar/hat-dengeleme-formu.webp" width="1060" height="700" alt="Doldurulmuş hat dengeleme formu: 13 adımın istasyonu, 9 istasyonun kişi sayısı ve kişi başına yükü" loading="lazy" decoding="async" /></a>
  <figcaption>Aynı planın formdaki hâli. Excel’de talebi, istasyonu ya da kişi sayısını değiştirince yük ve denge verimi yenilenir.</figcaption>
</figure>

**Birleştirmenin kazancı ne?** Hiçbir iş birleşmeseydi aynı talep için 20 kişi gerekirdi. Birinci omuz çakma 38 saniye sürüyor; operatörü tek başına kalsa taktın üçte ikisinde boş beklerdi. Üç birleştirme, üç kişilik işi karşılıyor.

### 6. Talep değişirse ne olur?

Günlük adet modele göre değişir. Aynı istasyonlarla üç ayrı talep:

| Talep | Takt | Kişi | Çıktı | Denge verimi |
| --- | --- | --- | --- | --- |
| 110 | 245 sn | 11 | 114 | %69 |
| **220** | **123 sn** | **17** | **228** | **%89** |
| 330 | 82 sn | 27 | 332 | %82 |

Talep üç katına çıkınca kişi sayısı üç katına çıkmıyor, ama her talepte en iyi birleşim de aynı olmayabilir. Model değişince hattı yeniden hesaplayın; Excel formunda talebi değiştirmek yeter.

**Hesabın sınırları:**

- Sonuç hesapla bulundu, **sahada denenmedi**.
- Beden tünelde iki makine ölçüldü; üç ve dört makinenin aynı hızda çalışacağı varsayıldı. Diğer istasyonlarda eklenen kişinin de aynı hızda çalıştığı kabul edildi.
- İki işi birleştirilen dikişçinin ikisini de bilmesi ve makinelerin yan yana olması gerekir. Dikim işleri farklı makine istiyorsa birleştirme buna göre seçilir.
- Eklenen her kişi bir makine ve yer demektir. Parçayı istasyonlara taşıyan çalışan bugün bile yetişemiyordu; çıktı artınca taşıma yeni darboğaz olabilir.

## Yamazumi grafiği nasıl okunur?

Yamazumi (Japonca "üst üste yığmak"), her kişinin ya da istasyonun adımlarını blok blok dizer ve üstüne **takt çizgisini** koyar:

- **Çizgiyi aşan çubuk** darboğazdır.
- **Çizginin çok altında kalan çubuk** boş kapasitedir.
- **Blokların boyu** hangi adımın kaydırılabileceğini gösterir. Kaydırmak için işi öteki kişinin de yapabilmesi gerekir.

Adımlar katma değerli (VA), gerekli ama katma değersiz (SVA) ve israf (NVA) diye renklendirilirse grafik iyileştirme fırsatlarını da gösterir.

## İş çoksa: sıralı pozisyon ağırlığı

On bir dikim işini gözle gruplamak kolaydı. İşler çoksa ve birbirini beklemeyenler varsa hangisini önce vereceğinizi bu yöntem söyler (Helgeson ve Birnie):

1. Her işin ağırlığını bulun: kendi süresi + ondan sonra gelmek zorunda olan bütün işlerin süresi.
2. İşleri ağırlığa göre büyükten küçüğe sıralayın.
3. Sıradaki işi, öncelikleri tamamsa ve takta sığıyorsa açık istasyona verin. Sığmıyorsa listedeki sonraki uygun işe bakın.
4. Sığan iş kalmayınca yeni istasyon açın.

Yöntem hızlı ve iyi bir başlangıç verir, ama her zaman en iyi çözümü garanti etmez. Çıkan dağılımı işi yapanlarla konuşun.

## Sahada önce neye bakmalı?

1. **İş akışı doğru mu?** Önce bu adım kaldırılabilir, başka bir adımla birleştirilebilir ya da sırası değişebilir mi diye bakın. Sonra parçanın yolunu izleyin. Bu atölyede art arda gelen bazı istasyonlar birbirinden uzaktı. Akış bozukken eklenen makine, bozuk akışı hızlandırır.
2. **İstasyon başına kaç kişi ve makine var?** Darboğazı adımın süresi değil, parçanın o istasyondan kaç saniyede bir çıktığı belirler.
3. **İkinci işi bilen kim var?** Boş kalan operatör yandaki işi de yapabiliyorsa kişi eklemeden hızlanırsınız. Bilmiyorsa önce eğitim planlayın.
4. **Ara stok nerede, kaç adet?** Bu atölyede parçalar sayılmadan yığın halinde taşınıyordu. 38 saniyelik hızlı bir adımda bile yığılma vardı; nedeni istasyonun hızı değil, taşıma biçimi olabilir ([balık kılçığıyla incelemesi](/tr/rehber/5-neden-balik-kilcigi/#gerçek-vaka-örneği-hatta-neden-ara-stok-yığılıyor)). Böyle bir durumda makine almadan önce küçük partileri ve ara stok sınırını deneyin.
5. **Ölçüm sayısı yeterli mi?** 13 adımın 10’unda 20 ölçüm yetti, 3’ünde yetmedi. Nedeni [zaman etüdü rehberinde](/tr/rehber/zaman-etudu-nasil-yapilir/#gerçek-vaka-örneği-20-ölçüm-yeter-mi).

**İlişkili yöntemler:** Adım sürelerini [zaman etüdüyle](/tr/rehber/zaman-etudu-nasil-yapilir/) ölçün, hedef hızı [takt zamanından](/tr/rehber/takt-zamani-nedir/) alın; operatörün makineyle birlikte çalıştığı istasyonlarda [standart iş kombinasyon tablosu](/tr/rehber/standart-is-kombinasyon-tablosu/) çizin.

## Sık yapılan hatalar

- **Süreleri tahminle dağıtmak.** Dengeleme ancak ölçülmüş sürelerle doğru yapılır.
- **Seyrek işleri unutmak.** Her 10 elbisede bir yapılan iplik değişimi, süresinin 1/10’u kadar yüke eklenir.
- **Yalnızca ortalama yüke bakmak.** Hattın hızını ortalama değil, en yüklü istasyon belirler.

## Sık sorulanlar

**Denge verimi yüzde kaç olmalı?** Tek bir doğru değer yok. %100 hedeflemek de riskli: bütün istasyonlar tam doluysa küçük bir gecikme hemen bütün hattı durdurur. Önce taktı tutturun, sonra verimi yükseltin.

**Darboğaz ile kısıt aynı şey mi?** Hat içinde en yavaş istasyon darboğazdır. Ama bütün sistemi bazen malzeme, sipariş ya da onay gibi hattın dışındaki bir şey sınırlar. O durumda hattı dengelemek çıktıyı artırmaz.

**Hat ne zaman yeniden dengelenmeli?** Talep (yani takt), ürün karması, yöntem ya da kişi sayısı değişince.

**Kişi azaltmak için mi yapılır?** Amaç yükü adil dağıtmak ve beklemeyi görmektir. Açığa çıkan süre malzeme besleme, kalite kontrolü ya da iyileştirme için kullanılabilir.

## Yamazumi'yi uygulamada çizmek

[Video İş Etüdü](https://zaman-etudu.ysfdurak.com/) adım sürelerini videodan ölçer, seyrek işlerin çevrim başına katkısını hesaplar, Yamazumi grafiğini takt çizgisiyle çizer ve işi takta göre otomatik dağıtır. Denge verimini ve gereken en az kişi sayısını da gösterir.

<figure class="rehber-gorsel">
  <a href="/img/rehber/hat-dengeleme/vze-yamazumi.webp" title="Büyük boyutta aç"><img src="/img/rehber/hat-dengeleme/vze-yamazumi.webp" width="1400" height="642" alt="Video İş Etüdü yamazumi grafiği: üç istasyon, takt 6 saniye; toplama adımının bulunduğu ikinci istasyon 6,9 saniyeyle taktı aşıyor, denge verimi yüzde 69" loading="lazy" decoding="async" /></a>
  <figcaption>Video İş Etüdü'nün hat dengeleme ekranı (demo etüdü, sentetik veri): kesikli çizgi takt. Taktı aşan istasyon darboğazdır; iş bölünmeden ya da kısaltılmadan hat taktı tutamaz. Tarama, toplama sırasında yapıldığı (eşzamanlı) için yüke ayrıca eklenmez.</figcaption>
</figure>
