---
layout: ../../../layouts/Guide.astro
title: "Pivot tablo (özet tablo) nasıl yapılır? Excel'de adım adım örnek"
description: "Excel özet tablo (PivotTable) adım adım: veriyi hazırlama, satır, sütun, değer ve filtre alanları, Toplam ve Say farkı, tarihi aya gruplama, yüzde gösterimi, dilimleyici, yenileme ve sık yapılan hatalar; depo sevkiyat örneğiyle."
updated: "2026-12-06"
tool:
  name: "Kesit Excel – Özet tablo atölyesi"
  cta: "Tarayıcıda özet tablo kur; her pivot hücresine tıklayınca aynı sonucu veren ÇOKETOPLA formülünü gör. Alıştırmalar anında denetlenir."
  url: "https://kesit.ysfdurak.com/excel/#ders/m10-d1"
  project: "/tr/projeler/kesit/"
  shot: "/img/kesit/excel-ozet-tablo.webp"
---

**Kısa cevap:** Pivot tablo (Türkçe Excel'de **Özet Tablo**), yüzlerce satırlık bir listeyi formül yazmadan özetler: "hangi müşteriye kaç koli gitti?", "hangi ay ne kadar sattık?" gibi soruların cevabını birkaç sürükle-bırakla verir. Listenin içinde bir hücreyi seç, **Ekle > Özet Tablo**'ya tıkla. Sağdaki alan listesinde özetlemek istediğin sütunu **Satırlar**'a, toplanacak sayıyı **Değerler**'e sürükle. Veri değişince özet tablo kendiliğinden güncellenmez: **Özet Tablo Analizi > Yenile**'ye basman gerekir.

<figure class="rehber-gorsel">
  <a href="/img/rehber/pivot-tablo/kesit-ozet-tablo.webp" title="Büyük boyutta aç"><img src="/img/rehber/pivot-tablo/kesit-ozet-tablo.webp" width="960" height="1410" alt="Kesit Excel özet tablo atölyesi: Satırlar Kategori, Değerler Adet toplamı; Kitap hücresi seçili ve altında eşdeğer ÇOKETOPLA formülü görünüyor" loading="lazy" decoding="async" /></a>
  <figcaption>Kesit Excel'in özet tablo atölyesi: satırlarda kategori, değerlerde toplam adet. Bir hücreye tıklayınca o sayıyı veren formül görünür; Kitap satırındaki 118, Satışlar'da kategorisi "Kitap" olan satırların Adet toplamıdır.</figcaption>
</figure>

## Önce veriyi hazırla

Özet tablonun sorunlarının çoğu kaynak listeden gelir. Başlamadan önce listeyi şu kurallara göre kontrol et:

- **Tek satır başlık.** Her sütunun bir adı olmalı ve ad tek hücrede durmalı. Birleştirilmiş başlık hücresi olmamalı.
- **Boş satır ve boş sütun yok.** Excel listenin sınırını boşluklara göre bulur. Araya giren boş satır, listenin geri kalanını dışarıda bırakır.
- **Her sütunda tek tür veri.** Adet sütununda "yok", "-" gibi metinler varsa Excel o sütunu toplamak yerine sayar.
- **Ara toplam satırı yok.** Listenin içine elle yazılmış "Toplam" satırları özetin iki kez saymasına yol açar. Toplamları özet tablo zaten üretir.
- **Listeyi Tablo yap (Ctrl+T).** Liste Excel Tablosu olursa sonradan eklenen satırlar yenilemede kendiliğinden özete girer. Düz aralık seçersen yeni satırlar dışarıda kalır.

## Adım adım: müşteriye göre gönderilen koli

Elinde sevkiyat kayıtları var: tarih, alıcı, kanal ve koli sayısı.

<div class="table-wrap" role="region" aria-label="Örnek sevkiyat listesi" tabindex="0">

| Tarih | Alıcı | Kanal | Koli |
| --- | --- | --- | --- |
| 02.12 | Ankara Şube | Web | 42 |
| 02.12 | İzmir Bayi | Bayi | 18 |
| 03.12 | Ankara Şube | Web | 35 |
| 03.12 | Bursa Mağaza | Mağaza | 27 |
| 04.12 | İzmir Bayi | Bayi | 22 |
| 04.12 | Ankara Şube | Mağaza | 16 |
| 05.12 | Bursa Mağaza | Mağaza | 31 |
| 05.12 | İzmir Bayi | Web | 9 |

</div>

1. Listenin içinde herhangi bir hücreyi seç ve **Ekle > Özet Tablo**'ya tıkla. Excel aralığı kendisi önerir; **Yeni Çalışma Sayfası**'nı seçip Tamam de.
2. Sağda **Özet Tablo Alanları** listesi açılır. **Alıcı**'yı **Satırlar** kutusuna sürükle.
3. **Koli**'yi **Değerler** kutusuna sürükle. Başlık "Toplam Koli" olur.
4. Sonuç:

<div class="table-wrap" role="region" aria-label="Alıcıya göre toplam koli" tabindex="0">

| Alıcı | Toplam Koli |
| --- | --- |
| Ankara Şube | 93 |
| Bursa Mağaza | 58 |
| İzmir Bayi | 49 |
| **Genel Toplam** | **200** |

</div>

5. Kanal kırılımını görmek için **Kanal**'ı **Sütunlar** kutusuna sürükle:

<div class="table-wrap" role="region" aria-label="Alıcı ve kanala göre özet" tabindex="0">

| Alıcı | Bayi | Mağaza | Web | Genel Toplam |
| --- | --- | --- | --- | --- |
| Ankara Şube | | 16 | 77 | 93 |
| Bursa Mağaza | | 58 | | 58 |
| İzmir Bayi | 40 | | 9 | 49 |
| **Genel Toplam** | **40** | **74** | **86** | **200** |

</div>

Boş hücreler "bu alıcıya bu kanaldan sevkiyat yok" demektir. Boşların yerine 0 görmek istersen **Özet Tablo Seçenekleri > Boş hücreler için göster: 0** ayarını kullan.

## Dört alan ne işe yarar?

<div class="table-wrap" role="region" aria-label="Özet tablo alanları" tabindex="0">

| Alan | Ne yapar? | Örnek |
| --- | --- | --- |
| **Satırlar** | Her farklı değer için bir satır açar | Alıcı, ürün, vardiya |
| **Sütunlar** | Her farklı değer için bir sütun açar; az sayıda değeri olan alanlar için uygundur | Kanal, ay, vardiya |
| **Değerler** | Hesaplanacak sayıdır: toplam, sayı, ortalama, en büyük… | Koli, adet, tutar |
| **Filtreler** | Bütün tabloyu bir koşula göre süzer | Yalnız "Web" kanalı, yalnız bir depo |

</div>

## Toplam mı, Say mı?

Değerler'e sürüklenen sütun sayıysa Excel **Toplam** alır, metinse **Say** alır. Aynı sütunu ikinci kez sürükleyip **Değer Alanı Ayarları**'ndan **Say**'ı seçersen kaç sevkiyat yapıldığını görürsün: Ankara Şube 3, İzmir Bayi 3, Bursa Mağaza 2.

Koli sütunu toplanması gerekirken "Say" görünüyorsa, sütunda en az bir hücre metin ya da boştur. Kaynağı düzeltip yenile; özet tablodan metni "sayıya çevirmek" mümkün değildir.

## Tarihe göre gruplama ve yüzde gösterimi

**Tarihi aya gruplamak.** Tarih sütununu Satırlar'a koy, bir tarihe sağ tıkla ve **Grupla**'yı seç. **Aylar** ile **Yıllar**'ı birlikte işaretle; yalnız Aylar seçilirse farklı yılların Ocak ayları tek satırda toplanır. Excel 365, tarih alanını sürükleyince çoğu zaman kendisi gruplar.

**Yüzde göstermek.** Değerler'deki alana sağ tıkla, **Değerleri Farklı Göster > Genel Toplamın %'si**'ni seç. Örnekte Ankara Şube %46,5, Bursa Mağaza %29,0, İzmir Bayi %24,5 olur. Aynı menüde "Fark", "% Fark" ve "Değişen Toplam" seçenekleri de vardır: bu ay ile geçen ay arasındaki farkı formülsüz gösterirler.

## Dilimleyici ve yenileme

**Dilimleyici**, filtrenin düğmeli halidir: **Özet Tablo Analizi > Dilimleyici Ekle** ile Kanal'ı seçersen ekranda Bayi, Mağaza, Web düğmeleri çıkar. Panoya bakan biri filtre menüsünü bilmeden düğmeye basarak süzebilir. Aynı dilimleyici birden çok özet tabloya bağlanabilir (**Rapor Bağlantıları**).

**Yenileme.** Kaynak listeye satır eklemek ya da bir sayıyı düzeltmek özet tabloyu değiştirmez. **Özet Tablo Analizi > Yenile** (Windows'ta Alt+F5) ya da **Tümünü Yenile** (Ctrl+Alt+F5) gerekir. Dosya her açıldığında yenilenmesini istiyorsan **Özet Tablo Seçenekleri > Veri > Dosyayı açarken verileri yenile**'yi işaretle.

**İlişkili yöntemler:** Özetlemeden önce iki tabloyu eşleştirmeniz gerekiyorsa [DÜŞEYARA](/tr/rehber/duseyara-nasil-yapilir/) kullanın. Duruş kayıtlarından [OEE](/tr/rehber/makine-durus-analizi-oee/) ve [MTBF/MTTR](/tr/rehber/mtbf-mttr-hesaplama/) hesaplamak özet tablonun tipik kullanımıdır. Aynı hesapları Power BI'da ölçüyle yapmak için [DAX CALCULATE](/tr/rehber/dax-calculate-nasil-kullanilir/) rehberine bakın.

## Sık yapılan hatalar

- **Kaynağı düz aralık olarak seçmek.** Ay sonunda eklenen satırlar özete girmez ve rakamlar eksik çıkar; kimse fark etmez. Kaynağı Excel Tablosu yap.
- **Yenilemeyi unutmak.** Özet tablo, son yenilemedeki halini gösterir. Önemli bir rapordan önce mutlaka yenile.
- **Özet tablo hücresini formülde elle başvurmak.** `=B5` gibi bir başvuru, tablo yeniden düzenlenince başka hücreyi gösterir. Özet tablodan değer çekmek için **ÖZETVERİAL** kullan; Excel, özet tablo hücresine tıklayınca bu formülü kendisi yazar.
- **Hesaplanmış alanda oranı yanlış kurmak.** "Kâr / Satış" gibi bir hesaplanmış alan, satır satır oranları değil **toplamların oranını** verir. Çoğu zaman istenen budur, ama satır ortalaması bekliyorsan sonuç farklı çıkar.
- **Aynı veriyi birden fazla yerde tutmak.** Her rapor için listeyi kopyalayıp ayrı özet kurmak yerine tek kaynak tablodan birden çok özet tablo kur.

## Formülle özet: ÇOKETOPLA ve ÖZETÖLÇÜT

Bir özet tablo hücresi aslında bir koşullu toplamdır. "Ankara Şube'ye Web kanalından giden koli" sorusunun formülü:

`=ÇOKETOPLA(D:D;B:B;"Ankara Şube";C:C;"Web")` → 77

Raporun düzeni sabitse ve yenilemeyi unutma riski istemiyorsan formül iyi bir alternatiftir. Microsoft 365'te **ÖZETÖLÇÜT** (PIVOTBY) işlevi özet tablonun aynısını tek formülle, kendiliğinden güncellenen bir dizi olarak üretir: `=ÖZETÖLÇÜT(B2:B9;C2:C9;D2:D9;TOPLA)`.

## Sık sorulanlar

**Pivot tablo ile özet tablo aynı şey mi?** Evet. İngilizce Excel'de PivotTable, Türkçe Excel'de Özet Tablo adını taşır.

**İki farklı listeyi tek özet tabloda kullanabilir miyim?** Listeler ortak bir sütunla bağlıysa (ör. ürün kodu), ikisini **Veri Modeli**ne ekleyip ilişki kurarsın. Özet tablo oluştururken "Bu veriyi Veri Modeline ekle" kutusunu işaretlemek yeterlidir. Listeleri [DÜŞEYARA](/tr/rehber/duseyara-nasil-yapilir/) ile birleştirmek de olur ama sütun sayısı arttıkça dosya ağırlaşır.

**Özet tabloyu bozmadan başkasına nasıl gönderirim?** Sayfayı korurken koruma penceresinde "Özet Tablo ve Özet Grafik kullan" iznini açık bırakırsan alıcı dilimleyiciyi kullanabilir ama formülleri değiştiremez.

Özet tablonun bütün özellikleri (sütun alanı ve filtre, tarih gruplama, yüzde, fark ve değişen toplam, İlk 10 filtresi, hesaplanmış alan) alıştırmalarıyla birlikte [Kesit Excel'in 10. modülünde](https://kesit.ysfdurak.com/excel/#dersler/m10). Her alıştırmayı gerçek Excel'de çözmek için .xlsx kitabı da indirebilirsin.
