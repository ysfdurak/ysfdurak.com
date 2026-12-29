---
layout: ../../../layouts/Guide.astro
title: "Aydınlatma ölçümü nasıl yapılır? Lüks değerleri tablosu, hesaplayıcı ve Excel formu"
description: "Lüksmetreyle aydınlatma ölçümü adım adım: EN 12464-1 lüks değerleri, düzgünlük (U₀) hesabı, dikiş atölyesi örneği, sık yapılan ölçüm hataları ve önlemler."
updated: "2026-12-18"
image: "/img/durus/og.jpg"
alt: "/en/guides/workplace-lighting-measurement/"
tool:
  name: "Duruş – Ergonomi Analizi"
  cta: "Alanı seçin, ortalama ve en düşük ölçümü girin; referansla karşılaştırma ve önlem önerisi otomatik gelsin."
  url: "https://durus.ysfdurak.com/"
  project: "/tr/projeler/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh.webp"
---

**Kısa cevap:** Aydınlatma, işin yapıldığı düzlemde lüksmetreyle birkaç noktada ölçülür. Noktaların **ortalaması (Ē)** işe göre verilen referans değerle, **en düşük değerin ortalamaya oranı (düzgünlük, U₀)** de referans düzgünlükle karşılaştırılır. Referanslar **EN 12464-1** (Türkiye'de TS EN 12464-1) standardındandır. Örneğin depo stok alanı için 100 lx, paketleme ve sevkiyat için 300 lx, ofiste yazma ve bilgisayar işi için 500 lx, dikiş gibi ince işler için 750 lx.

## Aydınlatma hesaplayıcı

<div class="ka" data-hesap="isik"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki adımlar yol gösterir.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Ücretsiz form:</strong> tek sayfalık aydınlatma ölçüm formu (alan ve referans, ölçüm koşulları, 12 ölçüm noktası, sonuç ve önlemler) ve aynı formun ortalamayı, en düşük değeri, U₀'ı ve sonucu kendisi hesaplayan Excel'i. Excel'de dikiş atölyesi örneği de dolu gelir. <a class="btn kucuk" href="/dosya/aydinlatma-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/aydinlatma-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## Lüks değerleri tablosu

Tablodaki **Ē** bakım aydınlık düzeyidir: aydınlatma eskiyip kirlendiğinde bile çalışma alanında ortalama olarak sağlanması gereken en düşük değer. **U₀** düzgünlüktür: en düşük ölçüm ortalamanın en az bu oranı kadar olmalı.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Alan / iş | Ē (lx) | U₀ |
| --- | --- | --- |
| Koridor, geçiş alanı | 100 | 0,40 |
| Depo odası, stok odası (sürekli çalışılmayan) | 100 | 0,40 |
| Raflı depo: raf arası koridor, yerde | 150 | 0,50 |
| Açık stok alanı, rafsız | 200 | 0,40 |
| Depo: toplama, paketleme, sevkiyat | 300 | 0,50 |
| Yükleme rampası, yükleme-boşaltma | 200 | 0,40 |
| Kaba montaj | 200 | 0,60 |
| Orta hassasiyetli montaj, makine başı | 300 | 0,60 |
| Ofis: yazma, okuma, bilgisayar | 500 | 0,60 |
| İnce montaj, dikiş, kalite kontrol | 750 | 0,70 |
| Çok hassas montaj, renk kontrolü | 1000 | 0,70 |

</div>

Depo satırları standardın 2021 baskısındandır. Önceki baskı yükleme rampasına 150 lx, paketlemeye 0,60 düzgünlük veriyordu; eski bir raporla karşılaştırırken hangi baskının kullanıldığına bak.

Depoda sürekli çalışılan bir istasyon varsa (ör. stok alanındaki sayım masası) 100 lx yetmez; standart bu durumda daha yüksek değer ister. Standart ayrıca kamaşma (UGR) ve renk sunumu (Ra) için de sınır verir. Bunlar lüksmetreyle ölçülmez, armatür seçiminde bakılır.

## Ölçüm nasıl yapılır?

1. **Alanı ve işi belirle.** Tablodan referans satırı seç. Bir alanda farklı işler varsa (ör. dikiş makinesi ve ara stok rafı) her birini ayrı değerlendir.
2. **Ölçüm düzlemini seç.** İşin yapıldığı yükseklikte ölç: dikişte makine tablası, ofiste masa üstü, koridorda zemin.
3. **Noktaları dağıt.** Çalışma alanına eşit aralıklı bir ızgara koy. İş noktasının kendisini (ör. iğne bölgesi) ve hemen çevresini mutlaka ölç. Küçük bir istasyonda 4–9 nokta, bir atölyede makine sayısı kadar nokta genellikle yeterlidir.
4. **En kötü koşulda ölç.** Gün ışığı ölçümü yükseltir. Akşam ya da perdeler kapalıyken ölç; gündüz ölçtüysen bunu sonuca yaz.
5. **Sensörü doğru tut.** Lüksmetrenin algılayıcısı ölçüm düzlemine paralel olsun. Kendi gövdenle ya da elinle gölge yapma; uzun kablolu ya da ayrı algılayıcılı cihaz bu yüzden kullanışlıdır.
6. **Hesapla.** Ortalamayı (Ē) ve en düşük değeri bul, U₀ = en düşük ÷ ortalama. İkisini referansla karşılaştır.

> Ē = ölçümlerin toplamı ÷ nokta sayısı
>
> U₀ = en düşük ölçüm ÷ Ē

**Telefon uygulaması yeter mi?** Telefonun ışık algılayıcısı ekran parlaklığı için yapılmıştır; modele göre okuma ciddi biçimde sapabilir. Hangi noktanın karanlık kaldığını bulmak için işe yarar, ama karar ve rapor için kalibre bir lüksmetre kullan. Telefonla ölçtüysen bunu sonuca açıkça yaz.

## Örnek: dikiş atölyesi

Bir dikiş atölyesinde akşam vardiyası, gün ışığı yok. Tavanda düzenli aralıklı armatürler var, bazı makinelerin üstünde ayrıca makine lambası bulunuyor. Sekiz makinenin iğne bölgesinde, makine tablası yüksekliğinde şu değerler okunsun:

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Makine | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Önce (lx) | 820 | 760 | 690 | 540 | 610 | 720 | 480 | 660 |
| Sonra (lx) | 860 | 820 | 780 | 740 | 800 | 840 | 590 | 890 |

</div>

Dikiş "İnce montaj, dikiş, kalite kontrol" satırına girer: **Ē = 750 lx, U₀ = 0,70**.

> Ē = 5280 ÷ 8 = **660 lx** → referansın **%88**'i
>
> U₀ = 480 ÷ 660 = **0,73** → 0,70'in üstünde

Ortalama referansın biraz altında, düzgünlük yeterli. Sonuç **biraz yetersiz**. Düşük değerler 4 ve 7 numaralı makinelerde toplanıyor: ikisinin üstündeki tavan armatürlerinde birer lamba yanmıyor, armatürler de tozlu.

**Önlemler:**
- Tavan armatürlerini temizle, yanmayan lambaları değiştir.
- Makine lambası olmayan 4 ve 7 numaralı makinelere makine lambası tak.

> Yeni Ē = 6320 ÷ 8 = **790 lx** → referansın **%105**'i
>
> Yeni U₀ = 590 ÷ 790 = **0,75**

Sonuç **yeterli**. Bu örnek bir senaryodur; hesaplayıcıdaki "Rehberdeki örneği yükle" düğmesi aynı değerleri doldurur.

## Sonuç düzeyleri

Hesaplayıcı, Excel formu ve Duruş aynı eşikleri kullanır:

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Ortalama / referans | Sonuç | İlk önlem |
| --- | --- | --- |
| %100 ve üstü | Yeterli | Düzgünlük de tutuyorsa sürdür |
| %80–99 | Biraz yetersiz | Armatür temizliği, arızalı lambalar |
| %50–79 | Yetersiz | Armatür ekleme, iş noktasına lokal aydınlatma |
| %50'nin altı | Çok yetersiz | Aydınlatmanın yeniden tasarlanması |

</div>

Ortalama yeterli olsa bile **düzgünlük referansın altındaysa** sonuç en az "biraz yetersiz" sayılır: göz, aydınlık ve karanlık noktalar arasında sürekli uyum sağlamak zorunda kalır.

**İlişkili yöntemler:** Aynı ortam ölçümü turunda [gürültü maruziyetini](/tr/rehber/gurultu-maruziyeti-hesaplama/) ve [ısı stresini (WBGT)](/tr/rehber/isi-stresi-wbgt/) de ölçün; sonuçlar [Fine-Kinney](/tr/rehber/fine-kinney-risk-analizi/) risk değerlendirmesinde olasılık ve şiddet puanına dayanak olur.

## Sık yapılan hatalar

- **Gündüz ölçüp yeterli demek.** Gün ışığı kış akşamında yoktur. En kötü koşulu ölç.
- **Yalnız ortalamaya bakmak.** Ortalaması yeterli bir alanda, raf gölgesindeki bir masa çok karanlık kalabilir. En düşük değeri ve U₀'ı her zaman hesapla.
- **Yanlış yükseklikte ölçmek.** Yerde ölçülen değer masa üstündekinden farklıdır. İşin yapıldığı düzlemde ölç.
- **Kendi gölgende ölçmek.** Algılayıcının üstüne eğilmek okumayı düşürür.
- **Yeni lambayla ölçüp rahatlamak.** Lambalar zamanla zayıflar, armatürler kirlenir. Yeni tesisatta referansın hemen üstünde çıkan değer, bir yıl sonra altına düşebilir; bu yüzden ölçümü düzenli tekrarla.

## Hesabı uygulamada yapmak

[Duruş](https://durus.ysfdurak.com/) ortalama ve en düşük ölçümü alanın referansıyla karşılaştırır, düzgünlüğü hesaplar ve önlem önerir. Isı stresi (WBGT), gürültü ve [titreşim](/tr/rehber/titresim-maruziyeti-hesaplama/) de aynı yerde. Tablodaki satırlar, hesaplayıcı, Excel formu ve Duruş aynı listeyi kullanır; dikiş için "İnce montaj, dikiş, kalite kontrol" satırını seç.

İlgili rehberler: [Isı stresi ve WBGT](/tr/rehber/isi-stresi-wbgt/) · [Gürültü maruziyeti](/tr/rehber/gurultu-maruziyeti-hesaplama/)

## Kaynaklar

- EN 12464-1:2021. *Light and lighting: Lighting of work places, Part 1: Indoor work places* (Türkiye'de TS EN 12464-1).
