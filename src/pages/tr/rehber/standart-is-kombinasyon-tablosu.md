---
layout: ../../../layouts/Guide.astro
title: "Standart iş kombinasyon tablosu nedir? İnsan ve makine işini birlikte planlamak"
description: "Standart iş kombinasyon tablosu: el işi, yürüme, makine işi ve beklemenin zaman çizelgesinde gösterilmesi. Streç sarma örneğiyle 107 saniyelik çevrimin 82 saniyeye inmesi."
updated: "2026-12-16"
image: "/img/video-zaman-etudu/og.jpg"
tool:
  name: "Video İş Etüdü"
  cta: "Adımları el işi, yürüme, makine ve bekleme olarak işaretleyin; kombinasyon tablosu otomatik çizilsin."
  url: "https://zaman-etudu.ysfdurak.com/"
  project: "/tr/projeler/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/analiz.webp"
---

**Kısa cevap:** Standart iş kombinasyon tablosu, bir çevrimdeki **insan işini ve makine işini aynı zaman çizelgesinde** gösterir. Her adım türüne göre çizilir: el işi, yürüme, makine işi ve bekleme. Makine çalışırken operatör başka bir iş yapabiliyorsa bu tabloda hemen görülür. Amaç, operatörün makineyi izleyerek beklediği süreyi ortadan kaldırmak ve çevrimi [takt zamanına](/tr/rehber/takt-zamani-nedir/) sığdırmaktır.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/standart-is/strecli-paletler.webp" width="1200" height="800" alt="Depoda streç filmle sarılmış paletler ve raflar" loading="lazy" decoding="async" />
  <figcaption>Streç sarma gibi makine işlerinde operatörün beklediği süre kombinasyon tablosunda görünür olur.</figcaption>
</figure>

## Tablo nasıl okunur?

| Çizgi türü | Anlamı |
| --- | --- |
| Düz çizgi | Operatörün el işi |
| Dalgalı çizgi | Yürüme |
| Kesikli çizgi | Makinenin kendi başına çalıştığı süre |
| Boşluk | Operatörün beklemesi |

Kurallar:
- El işi, yürüme ve bekleme **arka arkaya** gelir. Operatör aynı anda iki iş yapamaz.
- Makine işi, makine başlatıldığı andan itibaren **paralel** ilerler. Operatör o sırada başka bir işe geçebilir.
- Çevrim süresi, operatörün işi ile makinenin işinden **hangisi daha geç bitiyorsa** odur.

## Örnek: streç sarma istasyonu

Operatör paleti streç makinesine getiriyor, makineyi başlatıyor ve makine sararken başında bekliyor. Sarma bitince etiketi yazdırıp yapıştırıyor, sarılı paleti makineden çıkarıyor, sonra bir sonraki paleti hazırlıyor.

**Mevcut durum**

| Adım | Tür | Başlangıç | Bitiş |
| --- | --- | --- | --- |
| Paleti makineye sürme | Yürüme | 0 | 12 |
| Makineyi başlatma | El işi | 12 | 15 |
| Streç sarma | Makine | 15 | 60 |
| Makineyi izleme | Bekleme | 15 | 60 |
| Etiket yazdırma ve yapıştırma | El işi | 60 | 80 |
| Sarılı paleti çıkarma | Yürüme | 80 | 92 |
| Sonraki paleti hazırlama | El işi | 92 | 107 |

> Çevrim süresi = **107 sn**. Operatör 45 saniye makineyi izleyerek bekliyor.

**Yeni düzen:** etiketi yazdırma ve sonraki paleti hazırlama, makine sararken ve makinenin alanı dışında yapılıyor. Etiket, sarma bitip makine durunca yapıştırılıyor.

| Adım | Tür | Başlangıç | Bitiş |
| --- | --- | --- | --- |
| Paleti makineye sürme | Yürüme | 0 | 12 |
| Makineyi başlatma | El işi | 12 | 15 |
| Streç sarma | Makine | 15 | 60 |
| Etiketi yazdırma | El işi | 15 | 25 |
| Sonraki paleti hazırlama | El işi | 25 | 40 |
| Makineyi bekleme | Bekleme | 40 | 60 |
| Etiketi yapıştırma | El işi | 60 | 70 |
| Sarılı paleti çıkarma | Yürüme | 70 | 82 |

> Operatörün işi 62 sn, beklemesi 20 sn. Çevrim süresi = **82 sn**.

Aynı kişi ve aynı makineyle çevrim **107 saniyeden 82 saniyeye** iniyor: saatte yaklaşık 34 yerine **44 palet**. Bekleme 45 saniyeden 20 saniyeye düşüyor; kalan 20 saniye, makine sararken yapılabilecek başka bir iş için kullanılabilir.

<figure class="rehber-gorsel">
  <a href="/img/rehber/standart-is/vze-kombinasyon.webp" title="Büyük boyutta aç"><img src="/img/rehber/standart-is/vze-kombinasyon.webp" width="1400" height="406" alt="Video İş Etüdü standart iş kombinasyon tablosu: adımların zaman çizelgesi ve 6 saniyelik takt çizgisi" loading="lazy" decoding="async" /></a>
  <figcaption>Video İş Etüdü'nün standart iş kombinasyon tablosu (demo etüdü, sentetik veri): bu demoda adımların hepsi el işi olduğu için çubuklar düz. Tarama, toplamanın içinde yapılan eşzamanlı bir iştir; bu yüzden onunla üst üste görünür ve operatör süresine ayrıca eklenmez. Makine, yürüme ve bekleme seçilince alttaki açıklamadaki çizgi türleriyle çizilir; kırmızı çizgi takt.</figcaption>
</figure>

## Ne zaman kullanılır?

- İnsanın ve makinenin birlikte çalıştığı istasyonlarda: streç makinesi, otomatik bantlama, sorter besleme, CNC, pres.
- Bir operatörün birden fazla makineye baktığı durumlarda (çoklu makine kullanımı).
- [Hat dengeleme](/tr/rehber/hat-dengeleme-yamazumi/) sonrasında, bir istasyonun takta neden sığmadığını adım adım görmek için.

## Standart iş belgesinin üç parçası

Yalın üretimde standart iş genellikle üç belgeyle tanımlanır:

1. **Standart iş kombinasyon tablosu:** adımların sırası ve süreleri, insan ve makine birlikte.
2. **Standart iş akış şeması:** yerleşim planı üzerinde operatörün yolu.
3. **İş talimatı:** her adımın nasıl yapılacağı, kritik noktalar ve görseller.

**İlişkili yöntemler:** Adım sürelerini [zaman etüdüyle](/tr/rehber/zaman-etudu-nasil-yapilir/) ölçün, hedef çevrimi [takt zamanından](/tr/rehber/takt-zamani-nedir/) alın; işin istasyonlar arası dağılımını [Yamazumi grafiğiyle](/tr/rehber/hat-dengeleme-yamazumi/) görün.

## Sık yapılan hatalar

- **Makine süresini tahmin etmek.** Makine süresi de ölçülmelidir. Ayar ve hıza göre değişebilir.
- **Bekleme süresini tabloya koymamak.** Bekleme görünmezse kaldırılamaz.
- **Güvenliği gözden kaçırmak.** Makine çalışırken yapılacak iş, operatörü makinenin tehlikeli alanına sokmamalıdır.

## Tabloyu ölçümden çizmek

[Video İş Etüdü](https://zaman-etudu.ysfdurak.com/) adımları videodan ölçer. Her adımı el işi, makine, yürüme veya bekleme olarak işaretlediğinizde standart iş kombinasyon tablosunu otomatik çizer: makine işi paralel, diğerleri arka arkaya. Adım kartlarıyla görsel iş talimatı da hazırlayabilirsiniz. Bu yazıdaki zamanlama, uygulamanın standart iş kuralıyla hesaplandı.
