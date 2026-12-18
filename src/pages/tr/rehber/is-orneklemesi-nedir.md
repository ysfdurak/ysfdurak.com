---
layout: ../../../layouts/Guide.astro
title: "İş örneklemesi nedir? Gözlem sayısı ve güven aralığı (örnekli)"
description: "İş örneklemesi (work sampling) adım adım: rastgele anlarda gözlem, kategori payları, güven aralığı ve gereken gözlem sayısı. Forklift operatörü örneğiyle hesap."
updated: "2026-12-17"
image: "/img/video-zaman-etudu/og.jpg"
alt: "/en/guides/work-sampling/"
tool:
  name: "Video İş Etüdü"
  cta: "İş örneklemesini videodan yapın: rastgele anlar, kategori payları ve gereken gözlem sayısı otomatik."
  url: "https://zaman-etudu.ysfdurak.com/"
  project: "/tr/projeler/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/olcum.webp"
---

**Kısa cevap:** İş örneklemesi, bir kişinin ya da makinenin zamanını **nelere harcadığını** bulmak için kullanılır. Gün boyunca **rastgele anlarda** kısa gözlemler yapılır ve her gözlemde ne yapıldığı bir kategoriye yazılır. Bir kategorinin gözlemlerdeki payı, o işe ayrılan zamanın payının tahminidir. Gözlem sayısı arttıkça tahmin daralır. Kaç gözlem gerektiği önceden hesaplanabilir.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/is-orneklemesi/forklift-depo.webp" width="1200" height="900" alt="Büyük bir depoda sarı forklift" loading="lazy" decoding="async" />
  <figcaption>Forklift operatörü gibi işi her an değişen rollerde zamanın nereye gittiğini iş örneklemesi gösterir.</figcaption>
</figure>

## Zaman etüdünden farkı

| | Zaman etüdü | İş örneklemesi |
| --- | --- | --- |
| Soru | "Bu iş kaç saniye sürüyor?" | "Zamanın yüzde kaçı neye gidiyor?" |
| Uygun iş | Tekrarlı, kısa çevrimli işler | Düzensiz, uzun ya da çok çeşitli işler |
| Gözlem | Her çevrimi baştan sona ölçmek | Rastgele anlarda kısa bakış |
| Sonuç | Standart süre | Kategori payları ve güven aralığı |

Forklift operatörü, bakım teknisyeni, sevkiyat sorumlusu gibi işi her an değişen roller için zaman etüdü pratik değildir. İş örneklemesi bu işlerde bekleme ve boşta geçen zamanı görünür kılar.

## 1. Kategorileri tanımlayın

Kategoriler net, birbirini dışlayan ve her anı kapsayan bir liste olmalı. Örnek, forklift operatörü:

- Yükleme ve boşaltma (katma değerli iş)
- Boş sürüş ve yürüme
- Bekleme (rampa, sipariş, onay)
- Diğer (mola, sohbet, şarj vb.)

## 2. Gözlem anlarını rastgele seçin

Gözlem anları önceden bilinmemelidir. Her saat başı gözlem yaparsanız çalışan bunu fark eder ve davranışı değişebilir. Ayrıca düzenli aralıklar işin kendi döngüsüyle çakışırsa (ör. her saat başı gelen kamyon) sonuç sistematik olarak yanlı çıkar.

Excel'de 08.00–17.00 arası rastgele bir an üretmek için hücreye `=ZAMAN(8;0;0)+S_SAYI_ÜRET()*ZAMAN(9;0;0)` yazın, hücreyi saat biçimine alın ve günlük tur sayısı kadar kopyalayın. Sonra değerleri yapıştırıp sıralayın, molalara denk gelenleri atıp yerine yenisini üretin.

Gözlem formu sade olmalı. Her satır bir an, her an tek kategori:

| Saat | Ne görüldü? | Not |
| --- | --- | --- |
| 08.17 | Yükleme | |
| 08.52 | Bekleme | Rampa 3 dolu |
| 09.04 | Boş sürüş | |
| 09.41 | Bekleme | Sipariş onayı |

**Not sütununu boş bırakmayın.** Pay size "ne kadar" olduğunu, not "neden" olduğunu söyler. Gördüğünüz ilk anı yazın; "birazdan başlayacaktı" diye düzeltmeyin.

<p class="form-indir"><strong>Ücretsiz form:</strong> 75 gözlemlik yazdırılabilir çizelge ve payları, güven aralığını, kalan gözlem sayısını hesaplayan Excel. Rehberdeki vakanın 70 gözlemi örnek olarak dolu. <a class="btn kucuk" href="/dosya/is-orneklemesi-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/is-orneklemesi-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## 3. Payları ve güven aralığını hesaplayın

Bir vardiya boyunca 400 rastgele anda gözlem yapıldı:

| Kategori | Gözlem | Pay | %95 güven aralığı |
| --- | --- | --- | --- |
| Yükleme ve boşaltma | 172 | %43,0 | %38,1 – %47,9 |
| Boş sürüş ve yürüme | 108 | %27,0 | %22,6 – %31,4 |
| Bekleme | 76 | %19,0 | %15,2 – %22,8 |
| Diğer | 44 | %11,0 | %7,9 – %14,1 |

Pay basit bir orandır: `p = gözlem ÷ toplam gözlem`. Güven aralığı ise şu formülle bulunur:

> p ± z × √( p × (1 − p) ÷ n )

%95 güven için z ≈ 1,96. Bekleme için:

> 0,19 ± 1,96 × √( 0,19 × 0,81 ÷ 400 ) = 0,19 ± 0,038 → **%15,2 – %22,8**

Yorum: operatörün zamanının yaklaşık beşte biri beklemeyle geçiyor. Bu oran büyük olasılıkla %15 ile %23 arasında.

<figure class="rehber-gorsel">
  <a href="/img/video-zaman-etudu/is-orneklemesi.webp" title="Büyük boyutta aç"><img src="/img/video-zaman-etudu/is-orneklemesi.webp" width="1440" height="900" alt="Video İş Etüdü iş örneklemesi ekranı: gözlem kategorileri, payları ve güven aralıkları" loading="lazy" decoding="async" /></a>
  <figcaption>Video İş Etüdü'nde iş örneklemesi: rastgele anlarda yapılan gözlemler kategorilere ayrılır, her payın güven aralığı gözlem sayısıyla birlikte daralır. Tekstil kontrol masasındaki bu kayıtta 40 gözlem var; ±5 puanlık hedef için 350 gerekiyor.</figcaption>
</figure>

## 4. Kaç gözlem gerekir?

Hedef hata payını önceden belirleyin, örneğin **±5 puan**. Gereken gözlem sayısı:

> n = z² × p × (1 − p) ÷ e²

En kalabalık kategori olan yükleme ve boşaltma için (p = 0,43, e = 0,05):

> 1,96² × 0,43 × 0,57 ÷ 0,05² ≈ **377 gözlem**

400 gözlem bütün kategoriler için ±5 puan hedefini karşılıyor. Hedef ±3 puan olsaydı yaklaşık **1.047 gözlem** gerekirdi. Hassasiyeti iki katına çıkarmak gözlem sayısını yaklaşık dört katına çıkarır.

İlk payı bilmiyorsanız p = 0,5 alın. Bu en kötü durumdur ve gereken en fazla gözlem sayısını verir (±5 puan için 385).

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/is-orneklemesi/gozlem-ve-hata.svg" width="560" height="242" alt="Hata payına göre gereken gözlem sayısı: ±10 puan 97, ±5 puan 385, ±3 puan 1.068, ±2 puan 2.401" loading="lazy" decoding="async" />
  <figcaption>p = 0,5 ve %95 güven için gereken gözlem. Çoğu saha kararı için ±5 puan yeterlidir.</figcaption>
</figure>

### Bu kadar gözlem kaç günde biter?

Aynı turda birden çok kişiye ya da makineye bakarsanız her bakış bir gözlemdir. 385 gözlem için:

| Plan | Günlük gözlem | Süre |
| --- | --- | --- |
| 1 operatör, günde 20 tur | 20 | 20 gün |
| 4 operatör, günde 20 tur | 80 | 5 gün |
| 8 operatör, günde 10 tur | 80 | 5 gün |

Kısa sürede çok tur yerine birkaç güne yayılmış tur daha güvenilirdir, çünkü günler birbirine benzemez. Aynı anda bakılan kişiler aynı nedenle bekliyorsa (ör. kamyon gelmedi) gözlemler bağımsız sayılmaz; gerçek hata hesaplanandan büyük olur.

## 5. Sonucu kullanın

Örnekte **zamanın %46'sı** boş sürüş (%27) ve beklemeyle (%19) geçiyor. Mola, şarj gibi “Diğer” işler (%11) de eklenince katma değerli iş dışındaki pay %57 oluyor. Sıradaki sorular:

- Bekleme en çok hangi saatlerde? Rampa planı ya da sipariş akışı mı neden oluyor?
- Boş sürüş, depo yerleşimi veya görev atama yöntemiyle mi ilgili?
- Bu oranlar vardiyalar ve günler arasında aynı mı?

İyileştirmeden sonra aynı kategorilerle yeniden örnekleme yaparak farkı ölçün.

## Gerçek vaka örneği: makine neden duruyor?

Bir tekstil atölyesinde omuz dikişi istasyonunda iş yığılıyor. Buradaki makine bir gün boyunca 70 kez gözlendi:

| Durum | Gözlem | Pay |
| --- | --- | --- |
| Çalışıyor | 48 | %68,6 |
| Ayar yapılıyor | 8 | %11,4 |
| Operatör yok | 7 | %10,0 |
| Malzeme yok | 4 | %5,7 |
| Tamir | 3 | %4,3 |

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/is-orneklemesi/vaka-70-gozlem.svg" width="560" height="506" alt="70 gözlem zaman sırasıyla: 48 çalışıyor, 8 ayar, 7 operatör yok, 4 malzeme yok, 3 tamir" loading="lazy" decoding="async" />
  <figcaption>Her kare bir gözlem, soldan sağa zaman sırasıyla. Tablo payları verir, sıralama ise duruşların ne zaman toplandığını gösterir: ayar hep art arda geliyor.</figcaption>
</figure>

<figure class="rehber-gorsel">
  <a href="/img/rehber/formlar/is-orneklemesi-formu.webp" title="Büyük boyutta aç"><img src="/img/rehber/formlar/is-orneklemesi-formu.webp" width="1060" height="700" alt="Doldurulmuş iş örneklemesi formu: 70 gözlemin saati ve durumu, altta kategori payları" loading="lazy" decoding="async" /></a>
  <figcaption>70 gözlemin formdaki hâli. Not sütunu bu etütte boş kalmış: payları biliyoruz ama nedenlerini bilmiyoruz.</figcaption>
</figure>

Makine zamanın **%31,4’ünde** duruyor. Duruşların üçte ikisinden fazlası ayar ve operatör yokluğundan; tamir en küçük pay. Yalnız "makine sık bozuluyor" denseydi yanlış yere bakılacaktı.

**Sonuç ne kadar kesin?** 70 gözlemle duruş payının %95 güven aralığı **%20,6 – %42,3**. Duruş olduğu kesin, ama "üçte biri duruyor" demek için erken. ±5 puan için gereken gözlem:

> 1,96² × 0,314 × 0,686 ÷ 0,05² ≈ **332 gözlem**

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/is-orneklemesi/vaka-guven-araligi.svg" width="560" height="236" alt="Duruş payının yüzde 95 güven aralığı: 70 gözlemle yüzde 20,6 ile 42,3, 332 gözlemle yüzde 26,4 ile 36,4" loading="lazy" decoding="async" />
  <figcaption>Beyaz nokta ölçülen pay (%31,4), çubuk gerçek payın bulunabileceği aralık. Alttaki çubuk, pay aynı kalırsa 332 gözlemin vereceği aralıktır.</figcaption>
</figure>

**Sık düşülen tuzak:** Hata payını eldeki 70 gözlemden hesaplayıp (±10,9 puan) aynı formüle geri koymak. Sonuç her zaman 70 çıkar ve "gözlem sayısı yeterli" görünür. Hedef hata, gözlemden **önce** seçilir.

**Çalışıyor olmak yetmez.** Bu adım parça başına 38 saniye, hattın en yavaş adımı ise 389 saniye sürüyor. Her istasyonda bir kişi varsa makinenin hatta yetişmek için zamanın yaklaşık %10’unda çalışması yeterli. %69 çalışıyorsa ya başka bir işe de bakıyor ya da sonraki adımların tüketemeyeceği kadar üretip [ara stok](/tr/rehber/7-israf-nedir/) yığıyor. İş örneklemesi bunu ayırt etmez; "çalışıyor" yanına **ne için çalıştığını** da yazmak gerekir.

**İlişkili yöntemler:** Kısa ve tekrarlı çevrimlerde [zaman etüdü](/tr/rehber/zaman-etudu-nasil-yapilir/) daha uygundur; örneklemede çıkan bekleme ve arama paylarını [7 israf](/tr/rehber/7-israf-nedir/) içinde sınıflandırın. Aynı gözlem mantığıyla duruşlar [OWAS](/tr/rehber/owas-nedir/) ile kodlanır. Gözlemi videodan yapacaksanız önce [çalışanı bilgilendirin](/tr/rehber/zaman-etudu-video-cekimi-calisan-bilgilendirme/).

## Sık yapılan hatalar

- **Düzenli aralıklarla gözlem yapmak.** İşin döngüsüyle çakışabilir ve sonuç yanlı çıkar.
- **Kategorileri belirsiz bırakmak.** "Çalışıyor" ile "bekliyor" arasındaki çizgi gözlemciye göre değişirse oranlar da değişir.
- **Tek bir günden genellemek.** Haftanın farklı günlerini ve vardiyalarını kapsayın.
- **Az gözlemle küçük farkları yorumlamak.** %19 ile %22 arasındaki fark, güven aralığı ±4 puansa anlamlı değildir.

## Sık sorulanlar

**Kaç gözlem yeter?** Hedef hataya bağlı. Payı hiç bilmiyorsanız ±5 puan için 385 gözlemle başlayın.

**Çalışanlara haber verilmeli mi?** Evet. Amacın kişileri değil işin akışını görmek olduğunu baştan söyleyin, formda isim tutmayın. Gizli gözlem güveni bozar ve kişisel veri açısından da risklidir.

**İş örneklemesinden standart süre çıkar mı?** Çıkabilir ama dolaylıdır: çalışma süresi, çalışma payı, tempo ve üretilen adet birlikte gerekir. Kısa ve tekrarlı işlerde [zaman etüdü](/tr/rehber/zaman-etudu-nasil-yapilir/) daha doğru sonuç verir.

**Boşta görünen her an israf mı?** Hayır. Makine operatörü beklerken makineyi izliyor olabilir. Kategorileri bu ayrımı gösterecek biçimde kurun.

## Videodan iş örneklemesi

Sahada gün boyunca rastgele anlarda bulunmak zordur. Videodan yapılan iş örneklemesinde gözlem anları videonun içinden rastgele seçilir ve her an bir tuşla sınıflandırılır. [Video İş Etüdü](https://zaman-etudu.ysfdurak.com/) payları, güven aralıklarını ve hedef hata için gereken gözlem sayısını otomatik hesaplar. Bu yazıdaki örnek de uygulamanın iş örneklemesi hesabıyla doğrulandı.
