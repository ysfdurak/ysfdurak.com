---
layout: ../../../layouts/Guide.astro
title: "DAX CALCULATE nasıl kullanılır? Filtre bağlamı, ALL, KEEPFILTERS ve örnekler"
description: "Power BI'da CALCULATE fonksiyonu Türkçe ve örnekli: filtre eklemek, değiştirmek ve kaldırmak, REMOVEFILTERS ile pay hesabı, KEEPFILTERS, bağlam geçişi ve sık yapılan hatalar."
updated: "2026-12-18"
image: "/img/kesit/og.jpg"
tool:
  name: "Kesit Power BI"
  cta: "CALCULATE'i tarayıcıda, kurulum olmadan alıştırmalarla deneyin; yazdığınız ölçünün sonucu her hücrede hemen görünür."
  url: "https://kesit.ysfdurak.com/powerbi/ders/calculate/"
  project: "/tr/projeler/kesit/"
  shot: "/img/kesit/powerbi-rapor.webp"
---

**Kısa cevap:** `CALCULATE(ifade, filtre1, filtre2, …)`, bir ölçüyü **değiştirilmiş bir filtre bağlamında** hesaplar. Rapordaki satır, sütun, dilimleyici ve sayfa filtreleri ölçünün normalde gördüğü bağlamdır. CALCULATE'e verdiğiniz her filtre bu bağlama eklenir, aynı sütunda bir filtre varsa onun yerine geçer. `ALL` ve `REMOVEFILTERS` filtre kaldırır, `KEEPFILTERS` var olanı korur. DAX'taki hesapların çoğu bu üç hareketten biridir.

> CALCULATE( &lt;ifade&gt; [, &lt;filtre1&gt; [, &lt;filtre2&gt; [, …]]] )

## Örnek tablo

Bu yazıdaki örnekler aşağıdaki küçük, kurgusal sevkiyat tablosuyla yapıldı; her sonucu elle kontrol edebilirsiniz.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Depo | Kanal | Ay | Koli |
| --- | --- | --- | --- |
| Gebze | Mağaza | Ocak | 1.200 |
| Gebze | Web | Ocak | 800 |
| Gebze | Mağaza | Şubat | 1.100 |
| Gebze | Web | Şubat | 900 |
| İzmir | Mağaza | Ocak | 600 |
| İzmir | Web | Ocak | 300 |
| İzmir | Mağaza | Şubat | 700 |
| İzmir | Web | Şubat | 400 |

</div>

Temel ölçü:

```
Toplam Koli = SUM(Sevkiyat[Koli])
```

Gebze 4.000, İzmir 2.000, toplam 6.000 koli.

## 1. Filtre eklemek

```
Web Koli = CALCULATE([Toplam Koli], Sevkiyat[Kanal] = "Web")
```

Depoları satıra koyduğunuz bir matriste:

| Depo | Toplam Koli | Web Koli |
| --- | --- | --- |
| Gebze | 4.000 | 1.700 |
| İzmir | 2.000 | 700 |
| Toplam | 6.000 | 2.400 |

Depo filtresi korunur, kanal filtresi eklenir.

## 2. Aynı sütundaki filtrenin yerine geçmek

Şimdi matrise depo yerine **kanalı** koyun:

| Kanal | Toplam Koli | Web Koli |
| --- | --- | --- |
| Mağaza | 3.600 | **2.400** |
| Web | 2.400 | 2.400 |

Mağaza satırında da 2.400 görünür. Bu hata değildir: `Sevkiyat[Kanal] = "Web"` yazımı aslında `FILTER(ALL(Sevkiyat[Kanal]), Sevkiyat[Kanal] = "Web")` demektir. İçteki `ALL`, satırdan gelen "Mağaza" filtresini kaldırır ve yerine "Web" koyar.

Satırdaki filtreyle **kesişmesini** istiyorsanız `KEEPFILTERS` kullanın:

```
Web Koli (kesişim) = CALCULATE([Toplam Koli], KEEPFILTERS(Sevkiyat[Kanal] = "Web"))
```

Bu ölçü Mağaza satırında boş, Web satırında 2.400 döner. Dilimleyicide "Mağaza" seçiliyken de boş kalır.

## 3. Birden çok koşul

```
Gebze Web = CALCULATE([Toplam Koli], Sevkiyat[Depo] = "Gebze", Sevkiyat[Kanal] = "Web")   -- 1.700
Ocak veya Şubat = CALCULATE([Toplam Koli], Sevkiyat[Ay] IN {"Ocak", "Şubat"})             -- 6.000
```

Ayrı yazılan filtreler **VE** ile birleşir. Aynı sütunda **VEYA** için `IN { }` ya da `||` kullanılır. Farklı sütunlar arasında VEYA gerekiyorsa koşulu tek bir `FILTER` içine yazmanız gerekir.

## 4. Filtre kaldırmak: pay hesabı

Her deponun toplam içindeki payı:

```
Depo Payı =
DIVIDE(
    [Toplam Koli],
    CALCULATE([Toplam Koli], REMOVEFILTERS(Sevkiyat[Depo]))
)
```

Payda yalnız **depo** filtresini kaldırır. Sonuç: Gebze %66,7, İzmir %33,3.

Dilimleyicide kanal olarak **Web** seçilince ne olur? Kanal filtresi paydada korunduğu için pay Web içinde hesaplanır: Gebze 1.700 / 2.400 = **%70,8**, İzmir **%29,2**.

Paydaya `ALL(Sevkiyat)` yazılsaydı **bütün** filtreler kalkardı: Gebze 1.700 / 6.000 = %28,3 çıkardı. Bu, Web'deki payı değil, Gebze-Web'in tüm sevkiyattaki payını verir. "Payım neden dilimleyiciyle değişmiyor?" sorusunun cevabı çoğu zaman budur: yalnız kaldırmak istediğiniz sütunu kaldırın.

`REMOVEFILTERS`, `CALCULATE` içinde `ALL` ile aynı işi yapar; adı ne yaptığını söylediği için okunması kolaydır.

## 5. Bağlam geçişi: ölçünün iteratör içinde davranışı

Her deponun **aylık ortalama** kolisini isteyelim:

```
Aylık Ortalama = AVERAGEX(VALUES(Sevkiyat[Ay]), [Toplam Koli])
```

Gebze: Ocak 2.000, Şubat 2.000 → **2.000**. İzmir: 900 ve 1.100 → **1.000**. Toplam satırı: 2.900 ve 3.100 → **3.000**.

Burada bir ölçüyü (`[Toplam Koli]`) bir iteratörün içinde çağırdık. DAX, ölçüyü her satır için gizli bir `CALCULATE` ile sarar ve **satır bağlamını filtre bağlamına çevirir**: her turda "Ay = Ocak" filtresi eklenir. Buna **bağlam geçişi** denir.

Aynı formülü ölçü yerine doğrudan `SUM` ile yazarsanız:

```
Yanlış Ortalama = AVERAGEX(VALUES(Sevkiyat[Ay]), SUM(Sevkiyat[Koli]))
```

`SUM` bir ölçü değildir ve etrafında `CALCULATE` yoktur; satır bağlamı onu filtrelemez. Her turda deponun bütün aylarının toplamını görür: Gebze için 4.000. İstediğiniz sonuç için ya ölçüyü çağırın ya da `CALCULATE(SUM(Sevkiyat[Koli]))` yazın.

## 6. Zaman karşılaştırmaları

Geçen yılın aynı dönemi, yılbaşından bugüne gibi hesaplar da CALCULATE'in filtre değiştirmesidir:

```
Geçen Yıl Koli = CALCULATE([Toplam Koli], SAMEPERIODLASTYEAR('Tarih'[Tarih]))
YBB Koli = CALCULATE([Toplam Koli], DATESYTD('Tarih'[Tarih]))
```

Bu fonksiyonların doğru çalışması için modelde boşluksuz, tarih tablosu olarak işaretlenmiş ayrı bir tarih tablosu olmalı.

## Sık yapılan hatalar

- **Payda için `ALL(Tablo)` yazmak.** Dilimleyiciler dahil her şeyi kaldırır; çoğu zaman yalnız bir sütunun filtresini kaldırmak gerekir.
- **Boolean filtrenin üzerine yazdığını unutmak.** Satırda ya da dilimleyicide aynı sütun varsa sonuç her yerde aynı çıkar; kesişim isteniyorsa `KEEPFILTERS`.
- **Filtre argümanında ölçü kullanmak.** `Sevkiyat[Koli] > [Ortalama]` gibi bir koşul doğrudan yazılamaz; `FILTER` ile tablo üzerinden ya da ölçüyü bir değişkene alarak yazılır.
- **Tablonun tamamını filtrelemek.** `FILTER(Sevkiyat, …)` bütün tabloyu filtre olarak verir, yavaştır ve diğer sütunları da sabitler. Önce sütun filtresi deneyin.
- **Hesaplanmış sütunda ölçü çağırmanın bağlam geçişi yaptığını unutmak.** Her satır, o satırın bütün sütun değerleriyle filtrelenir; büyük tablolarda yavaşlatır ve aynı değerli satırlarda şaşırtıcı sonuç verebilir.

**İlişkili yöntemler:** Aynı özetleri Excel'de formülsüz yapmak için [özet tablo (pivot)](/tr/rehber/pivot-tablo-nasil-yapilir/) rehberine bakın; tabloları birleştirmenin Excel'deki karşılığı [DÜŞEYARA](/tr/rehber/duseyara-nasil-yapilir/). Duruş kayıtlarından [OEE](/tr/rehber/makine-durus-analizi-oee/) hesaplamak, CALCULATE ile pay ve oran ölçülerinin tipik bir kullanımıdır.

## Alıştırmalarla öğrenmek

[Kesit Power BI](https://kesit.ysfdurak.com/powerbi/ders/calculate/) tarayıcıda çalışan bir DAX motoruyla CALCULATE'i alıştırmalarla öğretir: filtre eklemek, değiştirmek ve kaldırmak, [pratik örnekler](https://kesit.ysfdurak.com/powerbi/ders/calculate-pratik/) ve [bağlam geçişi](https://kesit.ysfdurak.com/powerbi/ders/baglam-gecisi/). Kurulum ya da hesap gerekmez; yazdığınız ölçünün sonucu tablonun her hücresinde hemen görünür.
