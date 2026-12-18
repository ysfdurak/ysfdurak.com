---
layout: ../../../layouts/Guide.astro
title: "DÜŞEYARA nasıl yapılır? Excel formülü, örnekler ve #YOK hatasının çözümü"
description: "Excel DÜŞEYARA (VLOOKUP) adım adım: dört bağımsız değişken, tam ve yaklaşık eşleşme, $ ile sabitleme, #YOK, #BAŞV! ve yanlış sonuç hataları, EĞERYOKSA, sınırları ve ÇAPRAZARA ile İNDİS+KAÇINCI farkı; depo örnekleriyle."
updated: "2026-12-06"
tool:
  name: "Kesit Excel – Tarayıcıda Excel alıştırmaları"
  cta: "DÜŞEYARA'yı tarayıcıdaki Excel ızgarasında yaz; her alıştırma anında denetlenir, hatanın nedeni söylenir. Kurulum ve hesap yok."
  url: "https://kesit.ysfdurak.com/excel/#ders/m5-d1"
  project: "/tr/projeler/kesit/"
  shot: "/img/kesit/excel-duseyara.webp"
---

**Kısa cevap:** DÜŞEYARA, bir değeri tablonun **ilk sütununda** arar ve bulduğu satırdan istediğin sütundaki değeri getirir. Yazımı `=DÜŞEYARA(aranan; tablo; sütun_no; YANLIŞ)` şeklindedir. Son bağımsız değişken **YANLIŞ** (ya da 0) tam eşleşme demektir ve çoğu iş için doğru olan budur. Formülü aşağı kopyalayacaksan tabloyu `$` ile sabitle: `Ürünler!$A$2:$D$500`. İngilizce Excel'de adı **VLOOKUP**, ayırıcı `;` yerine `,`'dir.

<figure class="rehber-gorsel">
  <a href="/img/rehber/duseyara/kesit-duseyara.webp" title="Büyük boyutta aç"><img src="/img/rehber/duseyara/kesit-duseyara.webp" width="960" height="1136" alt="Kesit Excel'de DÜŞEYARA örneği: L2 hücresinde =DÜŞEYARA(G2;Ürünler!$B$2:$E$41;4;YANLIŞ) formülü ürünün birim maliyetini getiriyor" loading="lazy" decoding="async" /></a>
  <figcaption>Kesit Excel'de canlı örnek: L2'deki formül, G sütunundaki ürün adını Ürünler sayfasında arıyor ve 4. sütundaki maliyeti getiriyor. Formüle bakan hücreler renklenir.</figcaption>
</figure>

## DÜŞEYARA'nın dört parçası

<div class="table-wrap" role="region" aria-label="DÜŞEYARA bağımsız değişkenleri" tabindex="0">

| Bağımsız değişken | Ne yazılır? | Depo örneği |
| --- | --- | --- |
| **aranan_değer** | Aradığın şey; genellikle aynı satırdaki bir hücre | `A2` (sipariş satırındaki stok kodu) |
| **tablo_dizisi** | Arama tablosu. Aranan değer **bu aralığın ilk sütununda** olmalı | `Stok!$A$2:$E$800` (stok kodu, ad, lokasyon, birim, ağırlık) |
| **sütun_indis_sayısı** | Sonucun alınacağı sütun, tablonun **kendi içinde** kaçıncı sütun | `3` → lokasyon |
| **aralık_bak** | `YANLIŞ`/`0`: tam eşleşme · `DOĞRU`/`1`: yaklaşık eşleşme | `YANLIŞ` |

</div>

Sütun numarası sayfadaki sütun harfi değildir. Tablo C'den başlıyorsa C sütunu 1, D sütunu 2'dir.

## Adım adım: sipariş listesine lokasyon getirmek

Elinde bir sipariş listesi var (A sütununda stok kodu) ve toplayıcıya vermeden önce her satırın yanına raf lokasyonunu yazmak istiyorsun. Lokasyonlar **Stok** sayfasında, A sütununda stok kodu, C sütununda lokasyon olacak şekilde duruyor.

1. Sipariş sayfasında boş bir sütunun ilk satırına (ör. `D2`) yaz: `=DÜŞEYARA(A2;Stok!$A$2:$E$800;3;YANLIŞ)`
2. Enter'a bas. A2'deki kod Stok sayfasında bulunursa lokasyonu gelir.
3. Hücrenin sağ alt köşesindeki tutamaca çift tıkla; formül listenin sonuna kadar kopyalanır. `A2` her satırda `A3`, `A4` diye değişir, `$` ile sabitlediğin tablo değişmez.
4. `#YOK` gelen satırlara bak: bunlar stok listesinde olmayan kodlardır. Hatanın nedeni çoğu zaman aşağıdaki tablodadır.

Formülü yazarken tabloyu fareyle seçip **F4**'e basarsan Excel `$` işaretlerini kendisi ekler.

## Tam eşleşme ve yaklaşık eşleşme

**Tam eşleşme (`YANLIŞ`)** kod, isim, sicil numarası gibi kimlik aramalarında kullanılır. Değer yoksa `#YOK` döner; bu iyidir, çünkü eksik kaydı gösterir.

**Yaklaşık eşleşme (`DOĞRU`)** bir değerin hangi **aralığa** düştüğünü bulmak içindir: kargo ücret kademesi, prim oranı, not baremi. Tablo ilk sütuna göre **küçükten büyüğe sıralı** olmalı ve her satır o kademenin alt sınırını göstermelidir:

<div class="table-wrap" role="region" aria-label="Kargo ücret kademesi" tabindex="0">

| Ağırlık (kg, alt sınır) | Kargo bedeli |
| --- | --- |
| 0 | 90 TL |
| 5 | 140 TL |
| 15 | 220 TL |
| 30 | 350 TL |

</div>

`=DÜŞEYARA(12,4;$G$2:$H$5;2;DOĞRU)` → 12,4 kg, 5 ile 15 arasındadır; formül 5'in satırını bulur ve **140 TL** getirir. Liste sıralı değilse DOĞRU sessizce yanlış sonuç verir. Bu yüzden son bağımsız değişkeni boş bırakma: boş bırakılınca Excel DOĞRU kabul eder.

## Hatalar ve çözümleri

<div class="table-wrap" role="region" aria-label="DÜŞEYARA hataları ve çözümleri" tabindex="0">

| Ne görüyorsun? | Neden? | Çözüm |
| --- | --- | --- |
| `#YOK` | Değer tabloda yok **ya da** öyle görünmüyor: sonda boşluk, sayı metin olarak saklanmış (`1050` ile `"1050"` farklıdır), farklı yazım | `KIRP` ile boşlukları temizle; metne dönmüş sayıları sayıya çevir (`=SAYIYAÇEVİR(A2)` ya da Veri > Metni Sütunlara > Son) |
| `#YOK` (aşağı kopyalayınca) | Tablo `$` ile sabitlenmemiş, aralık aşağı kaymış | Tabloyu `$A$2:$E$800` yap |
| `#BAŞV!` | Sütun numarası tablonun sütun sayısından büyük | Tabloyu genişlet ya da numarayı düzelt |
| `#DEĞER!` | Sütun numarası 1'den küçük | Numarayı düzelt |
| Hata yok ama sonuç yanlış | `DOĞRU` yazılmış ya da boş bırakılmış, liste sırasız | `YANLIŞ` yaz |
| Sonuç yanlış sütundan | Tabloya sonradan sütun eklendi, sabit `3` artık başka sütunu gösteriyor | ÇAPRAZARA ya da İNDİS+KAÇINCI kullan (aşağıda) |

</div>

`#YOK`'u görünmez yapmak istiyorsan **EĞERYOKSA** kullan: `=EĞERYOKSA(DÜŞEYARA(A2;Stok!$A$2:$E$800;3;0);"Listede yok")`. **EĞERHATA** yerine EĞERYOKSA tercih edilir. EĞERHATA formül bozulduğunda çıkan `#BAŞV!` ve `#AD?` hatalarını da gizler ve bütün sütun sessizce "yok" olur.

## DÜŞEYARA'nın sınırları

- **Sola bakamaz.** Aranan değer tablonun ilk sütununda olmak zorundadır. Kod C sütununda, istediğin bilgi A'daysa DÜŞEYARA bulamaz.
- **Sütun numarası sabittir.** Tabloya araya bir sütun eklendiğinde formül sessizce başka sütunu getirir.
- **İlk eşleşmeyi getirir.** Aynı kod birden çok kez varsa yalnız ilki gelir. Son kaydı ya da hepsini istiyorsan başka yol gerekir.
- **Büyük/küçük harfe duyarlı değildir.** `ab12` ile `AB12` aynı sayılır.

## ÇAPRAZARA ve İNDİS+KAÇINCI

Excel 2021 ve Microsoft 365'te **ÇAPRAZARA** (XLOOKUP) bu sınırları kaldırır:

`=ÇAPRAZARA(A2;Stok!$A$2:$A$800;Stok!$C$2:$C$800;"Listede yok")`

Arama sütunu ile sonuç sütunu ayrı verilir. Bu yüzden sola da bakar ve sütun eklenince bozulmaz. Varsayılan olarak tam eşleşme yapar, bulamayınca ne yazılacağı formülün içindedir. Altıncı bağımsız değişken (arama modu) `-1` yapılırsa listeyi sondan başa tarar, yani aynı koddan son kaydı getirir.

Eski Excel sürümlerinde aynı esnekliği **İNDİS+KAÇINCI** verir:

`=İNDİS(Stok!$C$2:$C$800;KAÇINCI(A2;Stok!$A$2:$A$800;0))`

KAÇINCI satır numarasını bulur, İNDİS o satırdaki değeri getirir. Dosyayı eski Excel kullanan biriyle paylaşacaksan bu yol en güvenlisidir.

**İlişkili yöntemler:** Eşleştirdiğiniz verileri satır satır incelemek yerine özetlemek için [özet tablo (pivot)](/tr/rehber/pivot-tablo-nasil-yapilir/) kullanın; duruş kayıtlarını birleştirip [OEE](/tr/rehber/makine-durus-analizi-oee/) hesaplamak tipik bir örnektir. Power BI'da tablolar ilişkiyle bağlanır; filtreli hesaplar [DAX CALCULATE](/tr/rehber/dax-calculate-nasil-kullanilir/) ile yazılır.

## Sık sorulanlar

**DÜŞEYARA ile YATAYARA farkı nedir?** YATAYARA (HLOOKUP) aynı işi yatay tabloda yapar: değeri ilk **satırda** arar ve kaçıncı satırdan sonuç alacağını sorar. Başlıkları sütun olarak duran tablolar daha yaygın olduğundan DÜŞEYARA çok daha sık kullanılır.

**İki sayfada değil, iki dosyada DÜŞEYARA yapılır mı?** Yapılır; formül diğer dosyanın yolunu içerir. Ama kaynak dosya taşınır ya da adı değişirse bağlantı kopar. Düzenli yapılan bir işse iki tabloyu Power Query ile birleştirmek daha sağlamdır.

**Formülde neden `;` yerine `,` görüyorum?** Ayırıcı, Windows bölge ayarına bağlıdır. Türkçe ayarlarda `;`, İngilizce ayarlarda `,` kullanılır. İşlev adı da dile göre değişir: DÜŞEYARA = VLOOKUP.

**Birden fazla koşulla arama nasıl yapılır?** DÜŞEYARA tek koşulla arar. Koşulları bir yardımcı sütunda birleştirebilirsin (`=A2&"|"&B2`). Daha temiz yol, ÇAPRAZARA'da koşulları çarpmaktır: `=ÇAPRAZARA(1;(A:A=X)*(B:B=Y);C:C)`.

DÜŞEYARA ile sütun sütun getirdiğin bilgiyi özetlemek istiyorsan sıradaki adım [özet tablo (pivot)](/tr/rehber/pivot-tablo-nasil-yapilir/). Arama ve eşleştirme konusunun tamamı, alıştırmalarıyla birlikte [Kesit Excel'in 5. modülünde](https://kesit.ysfdurak.com/excel/#dersler/m5): DÜŞEYARA, kademe tablosu, İNDİS+KAÇINCI ve ÇAPRAZARA. Her dersin alıştırmaları gerçek Excel'de çözmek için .xlsx olarak da iner.
