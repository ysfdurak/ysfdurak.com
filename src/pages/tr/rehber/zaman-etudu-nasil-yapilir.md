---
layout: ../../../layouts/Guide.astro
title: "Zaman etüdü nasıl yapılır? Standart süre hesaplayıcı ve örnek"
description: "Zaman etüdü adım adım: gözlemleri yapıştır, ortalama, gözlem yeterliliği (t dağılımı), normal ve standart süre hesaplansın. Tempo, tolerans ve depo örneği."
updated: "2026-12-17"
image: "/img/video-zaman-etudu/og.jpg"
alt: "/en/guides/time-study/"
tool:
  name: "Video İş Etüdü"
  cta: "Bu yazıdaki hesapları videodan, kurulumsuz yapın. Video cihazınızdan çıkmaz."
  url: "https://zaman-etudu.ysfdurak.com/"
  project: "/tr/projeler/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/olcum.webp"
---

**Kısa cevap:** İşi başlangıç ve bitiş noktası belli adımlara bölün. Her adımı yeterli sayıda gözlemleyin ve ortalama süreyi bulun. Ortalamayı tempo puanıyla çarparak **normal süreyi**, normal süreye tolerans ekleyerek **standart süreyi** hesaplayın. Kaç gözlemin yeterli olduğunu tahminle değil, t dağılımıyla belirleyin.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/zaman-etudu/kronometre.webp" width="1200" height="900" alt="Siyah zemin üzerinde mekanik bir kronometre" loading="lazy" decoding="async" />
  <figcaption>Kronometreyle kaçan an geri gelmez; videoyla ölçüm adım sınırlarını kare kare bulmayı sağlar.</figcaption>
</figure>

## Standart süre hesaplayıcı

<div class="ka" data-hesap="sure"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki adımlar yol gösterir.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Ücretsiz form:</strong> 20 ölçümlük gözlem formu; Excel’i gereken ölçüm sayısını ve standart süreyi her adım için ayrı hesaplar. Dikim hattının 260 ölçümüyle doldurulmuş örnek de içinde. <a class="btn kucuk" href="/dosya/zaman-etudu-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/zaman-etudu-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

Aşağıda her adımı, bir depo işi üzerinden sayılarla anlatıyorum.

## Zaman etüdü ne işe yarar?

Zaman etüdü, eğitimli bir çalışanın bir işi normal temposunda, kabul edilen yöntemle ne kadar sürede yaptığını ölçer. Çıkan **standart süre** şunların temelidir:

- Kapasite: "Bir kişi saatte kaç koli hazırlar?"
- Personel planı: "Bu hacim için kaç kişi gerekir?"
- [Hat dengeleme](/tr/rehber/hat-dengeleme-yamazumi/): "İstasyonlar arasında iş eşit dağılmış mı?"
- İyileştirme: "Yeni yöntem süreyi gerçekten kısalttı mı?"

## 1. İşi adımlara bölün

Ölçmeden önce işi, her birinin **net bir başlangıç ve bitiş anı** olan adımlara ayırın. Örnek, koli hazırlama istasyonu:

| Adım | Başlangıç anı | Bitiş anı |
| --- | --- | --- |
| Koli kurma | Kartonu eline aldığı an | Kartonu masaya bıraktığı an |
| Ürün yerleştirme | İlk ürüne uzandığı an | Son ürünü koliye koyduğu an |
| Koli bantlama | Bandı eline aldığı an | Bandı kestiği an |
| Etiketleme | Etikete uzandığı an | Koliyi bantlı alana ittiği an |

Sınırlar net değilse iki ölçüm aynı adımı farklı yerden başlatır ve sonuçlar karşılaştırılamaz. Bekleme, arıza veya başka bir işe geçiş gibi anları ayrı işaretleyin ve standart süreye katmayın; ama kaydını tutun, çünkü kaybın nerede olduğunu bunlar gösterir.

## 2. Gözlem yapın ve ortalamayı bulun

Her adımı birçok çevrim boyunca ölçün. Örnekte "Koli bantlama" adımı için 10 gözlem yapıldı (saniye):

`12,4 · 11,8 · 13,1 · 12,0 · 12,7 · 11,5 · 12,9 · 13,4 · 12,2 · 11,9`

- Ortalama: **12,39 sn**
- Standart sapma: **0,62 sn**

### Hangi ölçüm ortalamaya girer?

Ortalamayı en çok bozan şey, aynı listeye farklı türden sürelerin yazılmasıdır. Her uzun ölçümde önce bunun ne olduğuna karar verin:

| Durum | Örnek | Ne yapılır? |
| --- | --- | --- |
| İşin parçası, her çevrimde | Bandı kesme | Ortalamaya girer |
| İşin parçası ama seyrek | Her 20 kolide palet değişimi | Ayrı ölçülür, payı eklenir |
| Kaçınılmaz küçük gecikme | Bant rulosu takıldı, düzeltildi | Toleransta karşılanır |
| Kişisel ihtiyaç, yorgunluk | Su içme | Toleransta karşılanır |
| İşle ilgisiz | Telefon, sohbet | Çıkarılır, not edilir |
| Arıza, malzeme bekleme | Koli bitti, 4 dakika beklendi | Çıkarılır, ayrı sorun olarak izlenir |

**Gecikme ne zaman tolerans, ne zaman ayrı sorun?** Kısa ve işin doğasında varsa toleranstır: çalışan kendisi düzeltir ve devam eder. Birini çağırmak gerekiyorsa ya da iş duruyorsa ayrı sorundur; süresini ve nedenini ayrıca yazın.

**Seyrek işin payı nasıl eklenir?** Palet değişimi 60 saniye sürüyor ve 20 kolide bir yapılıyorsa koli başına 60 ÷ 20 = **3 saniye** eklenir. Unutulursa hedef her koli için 3 saniye eksik çıkar. Ortalamaya olduğu gibi yazılırsa bu kez süre şişer.

## 3. Gözlem sayısı yeterli mi? (t dağılımıyla)

"10 gözlem yeter" gibi sabit kurallar işin değişkenliğini hesaba katmaz. Değişken bir işte 10 gözlem az, çok düzenli bir işte fazla olabilir. Doğru soru şudur: **Bu gözlemlerle bulduğum ortalama, gerçek ortalamadan en fazla yüzde kaç sapabilir?**

Bağıl hata şöyle hesaplanır:

> Bağıl hata (%) = t × s ÷ (√n × ortalama) × 100

Burada `t`, seçilen güven düzeyi ve `n − 1` serbestlik derecesi için Student-t değeridir. `s` standart sapma, `n` gözlem sayısıdır.

Örnekte %95 güven ve 9 serbestlik derecesi için t ≈ 2,262:

> 2,262 × 0,62 ÷ (√10 × 12,39) × 100 ≈ **%3,6**

Hedef hata ±%5 ise 10 gözlem **yeterli**. Hedef ±%2 olsaydı yaklaşık **27 gözlem** gerekirdi.

Değişken bir işte tablo bambaşka olur. Aynı adımın yalnızca 4 gözlemle ölçüldüğünü ve sürelerin 12,4, 15,8, 10,1 ve 13,0 saniye olduğunu düşünün. Bağıl hata **%29**'a çıkar. ±%5 hedefi için yaklaşık **54 gözlem** gerekir. Önce sürelerin neden bu kadar dağıldığını (yöntem farkı, malzeme sorunu, kesintiler) anlamak, sonra ölçmeye devam etmek gerekir.

### Gerçek vaka örneği: 20 ölçüm yeter mi?

Bir tekstil atölyesinde, aynı dikim hattının 13 adımı **ayrı ayrı** ölçüldü; her adımda 20 ölçüm alındı. Aynı kişi iki işi yapsa bile süreler tek ölçümde birleştirilmez, yoksa hangi işin uzadığı görünmez. Hedef %95 güvenle ±%5. Üç adımda 20 ölçümle ulaşılan hata ve gerekli ölçüm sayısı (süreler ortalama ± standart sapma):

| Adım | Hata | Gerekli ölçüm |
| --- | --- | --- |
| Yaka biyesi<br>68,0 ± 4,3 sn | %2,9 | **9** |
| Omuz dikişi<br>30,8 ± 3,9 sn | %5,9 | **27** |
| Tünel birleştirme<br>78,5 ± 12,0 sn | %7,2 | **39** |

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/zaman-etudu/vaka-dagilim.svg" width="560" height="384" alt="Üç adımda 20 ölçümün ortalamaya göre dağılımı: yaka biyesi dar, omuz dikişi ve tünel birleştirme geniş dağılıyor" loading="lazy" decoding="async" />
  <figcaption>Her nokta bir ölçüm. Noktalar ortalamadan ne kadar uzağa yayılırsa o kadar çok ölçüm gerekir.</figcaption>
</figure>

Aynı hat, aynı gözlem sayısı; birinde fazla, ikisinde az. 13 adımın 10’unda 20 ölçüm yetti, 3’ünde yetmedi. "Standart 20 ölçüm" alışkanlığı bu yüzden yanıltır: önce 10–20 ölçüm alın, gereken sayıyı **her adım için ayrı** hesaplayın, yalnız eksik kalan adımları ölçmeye devam edin.

<figure class="rehber-gorsel">
  <a href="/img/rehber/formlar/zaman-etudu-formu.webp" title="Büyük boyutta aç"><img src="/img/rehber/formlar/zaman-etudu-formu.webp" width="1060" height="700" alt="Doldurulmuş zaman etüdü formu: 13 adımın her biri için 20 ölçüm, ortalama, tempo ve standart süre" loading="lazy" decoding="async" /></a>
  <figcaption>Formun dikim hattıyla doldurulmuş hâli: her satır bir adım, her sütun bir ölçüm.</figcaption>
</figure>

Ek ölçümler aynı çalışan ve aynı yöntemle alınmalı. Yeni ölçümler öncekilerden belirgin biçimde daha dar ya da geniş dağılıyorsa birleştirmeden önce neyin değiştiğine bakın.

## 4. Tempo puanı ile normal süre

Gözlemlenen kişi her zaman "normal" tempoda çalışmaz. Gözlemci, kişinin hızını normal tempoya göre puanlar. %100 normal tempo demektir, %110 normalden %10 hızlı demektir.

> Normal süre = Ortalama süre × Tempo puanı ÷ 100

Örnekte çalışanın temposu %105 puanlandı:

> 12,39 × 1,05 ≈ **13,01 sn**

Tempo puanı öznel bir değerlendirmedir. Aynı işi iki gözlemcinin bağımsız puanlaması ve farkları konuşması, hatayı belirgin biçimde azaltır.

## 5. Tolerans ile standart süre

Kimse 8 saat boyunca kesintisiz çalışamaz. Kişisel ihtiyaçlar, yorgunluk ve kaçınılmaz küçük gecikmeler için süreye tolerans eklenir. Örnekte tolerans **%12** (kişisel ihtiyaç %5, yorgunluk %4, kaçınılmaz gecikme %3).

> Standart süre = Normal süre ÷ (1 − Tolerans)

> 13,01 ÷ (1 − 0,12) ≈ **14,78 sn**

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/zaman-etudu/sure-basamaklari.svg" width="560" height="278" alt="Ortalama süre 12,39 saniye, normal süre 13,01, standart süre 14,78 saniye" loading="lazy" decoding="async" />
  <figcaption>Ortalama süreyi hedef yapmak, tempo ve toleransı yok saymak demektir.</figcaption>
</figure>

**Ortalama, standart süre değildir.** Ortalama hedef alınırsa saatlik beklenti 3.600 ÷ 12,39 ≈ 291 koli olur. Standart süreyle 243 koli. Aradaki 48 kolilik fark gerçekte mümkün olmayan hedeftir; tutmayınca da "personel yavaş" denir.

Bazı kaynaklar toleransı `Normal × (1 + Tolerans)` biçiminde ekler. Bu yöntem aynı oranla biraz daha kısa süre verir (örnekte 14,57 sn). İkisi de kullanılır. Önemli olan, şirket içinde tek bir yöntemde anlaşıp hep onu kullanmaktır.

## 6. Sonucu kullanın

| | Değer |
| --- | --- |
| Ortalama gözlem süresi | 12,39 sn |
| Normal süre (tempo %105) | 13,01 sn |
| Standart süre (tolerans %12) | 14,78 sn |
| Saatlik kapasite (3.600 ÷ 14,78) | yaklaşık 243 koli |

Bu yalnızca bantlama adımıdır. İstasyonun toplam standart süresi, adımların standart sürelerinin toplamıdır. Takt süresiyle (müsait çalışma süresi ÷ talep) karşılaştırarak kaç kişiye ihtiyaç olduğunu bulabilirsiniz.

<figure class="rehber-gorsel">
  <a href="/img/rehber/zaman-etudu/vze-adim-tablosu.webp" title="Büyük boyutta aç"><img src="/img/rehber/zaman-etudu/vze-adim-tablosu.webp" width="1400" height="493" alt="Video İş Etüdü adım tablosu: her adım için gözlem sayısı, ortalama, tempo, normal süre, standart süre ve istatistiksel yeterlilik" loading="lazy" decoding="async" /></a>
  <figcaption>Video İş Etüdü'nün adım tablosu (demo etüdü, sentetik veri): ortalama × tempo = normal süre, normal ÷ (1 − tolerans) = standart süre (demo bu yöntemle kayıtlı; yeni etütte uygulama normal × (1 + tolerans) ile başlar, yöntem ayarlardan değişir). Yeterlilik sütunu, gözlem sayısının yetip yetmediğini söyler.</figcaption>
</figure>

**İlişkili yöntemler:** Uzun ve değişken işlerde [iş örneklemesi](/tr/rehber/is-orneklemesi-nedir/) daha az emekle sonuç verir; ölçtüğünüz süreleri [takt zamanıyla](/tr/rehber/takt-zamani-nedir/) karşılaştırın. Video çekmeden önce [çalışanı bilgilendirme](/tr/rehber/zaman-etudu-video-cekimi-calisan-bilgilendirme/) adımlarına bakın.

## Sık yapılan hatalar

- **Beklemeleri ortalamaya katmak.** Forklift beklemesi bir iş adımı değildir. Ayrı kaydedin ve kendi sorunu olarak ele alın.
- **Aykırı değerleri sessizce silmek.** Uzun bir gözlemin nedeni gerçek bir sorun olabilir. Silmek yerine nedenini not edip hesap dışı bırakın.
- **Gözlem sayısını tahminle belirlemek.** Değişkenliği yüksek bir işte az gözlem, ortalamayı yanıltıcı yapar.
- **Kronometreyle ölçüp anı kaçırmak.** Kaçan bir an geri gelmez. Videoyla ölçüm, adım sınırını kare kare bulup tekrar izlemeye izin verir.
- **Sonucu tek kişiden genellemek.** Mümkünse farklı kişileri ve vardiyaları gözlemleyin.

## Sık sorulanlar

**Kaç ölçüm yapmalıyım?** 10 ölçümle başlayın, bağıl hatayı hesaplayın, yetmezse devam edin. Sabit bir sayı her işe uymaz.

**En iyi çalışanı mı ölçmeliyim?** Hayır. İşi bilen, standart yöntemi uygulayan ve normale yakın tempoda çalışan birini seçin. Çok hızlı ya da çok yavaş birini tempo puanıyla düzeltmek hatayı büyütür.

**Çalışan ölçüldüğünü bilince yavaşlarsa?** Amacı baştan anlatın, ilk birkaç çevrimi hesaba katmayın ve ölçümü farklı saatlere yayın. [Çalışan bilgilendirme şablonu](/tr/rehber/zaman-etudu-video-cekimi-calisan-bilgilendirme/) işinizi kolaylaştırır.

**Standart süre ne zaman yenilenir?** Yöntem, alet, yerleşim ya da ürün değişince. Değişiklik yoksa yılda bir örnek ölçümle kontrol edin.

## Videodan zaman etüdü

Kronometreyle yapılan etütte gözlemci aynı anda izler, ölçer ve not alır. Videoyla yapılan etütte ise işi bir kez kaydedip istediğiniz kadar izleyebilirsiniz:

- Duraklatma ve yavaş oynatma süreyi bozmaz.
- Adım sınırlarını kare kare bulursunuz.
- Paralel işleri ve beklemeleri ayırabilirsiniz.
- Sonucu, videoyla birlikte ekibe gösterebilirsiniz.

Yukarıdaki hesapların hepsini (gözlem yeterliliği, tempo, tolerans, standart süre, Excel çıktısı) [Video İş Etüdü](https://zaman-etudu.ysfdurak.com/) ile tarayıcıda yapabilirsiniz. Tolerans oranınızı bilmiyorsanız birkaç soruyla bir başlangıç oranı önerir; ölçüm sayısı yetmiyorsa sonucu "Ön sonuç" diye işaretler. Uygulama ücretsiz, kurulum ve hesap gerektirmiyor; video bilgisayarınızdan çıkmıyor.

## Kaynaklar

- Kanawaty, G. (ed.) (1992). *Introduction to Work Study* (4. baskı). Uluslararası Çalışma Örgütü (ILO).
