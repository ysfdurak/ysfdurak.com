---
layout: ../../../layouts/Guide.astro
title: "FMEA nedir? Hata türü ve etkileri analizi, RPN hesabı ve depo örneği"
description: "FMEA adım adım: hata türü, etki, neden, mevcut kontrol; şiddet × olasılık × saptanabilirlik ile RPN, eylem önceliği, depo sipariş toplama örneği ve sık yapılan hatalar."
updated: "2026-12-16"
tool:
  name: "Kalkan – Yaşayan risk değerlendirmesi"
  cta: "Riskleri kanıta bağlayın: ramak kala, saha turu ve periyodik kontrollerle risk kaydı ve düzeltici faaliyetler tek yerde."
  url: "https://kalkan.ysfdurak.com/"
  shot: "/img/kalkan/risk-kaydi.webp"
---

**Kısa cevap:** FMEA (Failure Mode and Effects Analysis, Türkçesiyle **Hata Türü ve Etkileri Analizi**), bir ürünün ya da sürecin **nasıl hata yapabileceğini, bunun sonucunun ne olacağını ve neden olacağını** hata olmadan önce sistemli biçimde listeleyen bir risk analizidir. Her hata türü üç puanla değerlendirilir: **Şiddet (Ş)**, **Olasılık (O)** ve **Saptanabilirlik (S)**. Klasik yöntemde bu üçünün çarpımı **RPN** (Risk Öncelik Sayısı) verir ve önlemler en yüksek risklerden başlar. Amaç puan üretmek değil, hatayı müşteriye ulaşmadan önlemektir.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/fmea/siparis-toplama.webp" width="1200" height="800" alt="Depoda raflar arasında sipariş toplayan çalışanlar, yukarıdan görünüm" loading="lazy" decoding="async" />
  <figcaption>Sipariş toplama gibi her gün binlerce kez tekrarlanan bir süreçte küçük bir hata olasılığı bile haftada onlarca şikâyete dönüşür. FMEA bu hataları olmadan önce sıralar.</figcaption>
</figure>

## FMEA nerede kullanılır?

FMEA otomotiv, havacılık ve sağlık gibi hatanın pahalı olduğu sektörlerden yayıldı; bugün depo ve lojistikte de süreç tasarlarken ya da değiştirirken kullanılır.

| Tür | Neye bakar? | Depo örneği |
| --- | --- | --- |
| **Tasarım FMEA (DFMEA)** | Ürünün ya da ekipmanın tasarımındaki olası hatalar | Yeni raf sisteminin taşıma kapasitesi, koli tasarımı |
| **Süreç FMEA (PFMEA)** | Bir işin adımlarındaki olası hatalar | Mal kabul, yerleştirme, sipariş toplama, paketleme, sevkiyat |

Depo için en sık kullanılan **süreç FMEA**'dır: süreci adımlara bölersin ve her adımda "burada ne ters gidebilir?" diye sorarsın.

## Adım adım FMEA

1. **Kapsamı ve ekibi belirle.** Hangi süreç, hangi sınır? Ekipte işi yapan çalışan, vardiya amiri ve kalite ya da süreç sorumlusu olsun. FMEA tek kişinin masa başı işi değildir.
2. **Süreci adımlara böl.** Örneğin sipariş toplama: listeyi al, göze git, ürünü al, okut, araca koy, paketlemeye bırak.
3. **Her adım için hata türlerini yaz.** Hata türü, adımın beklenenden nasıl saptığıdır: yanlış ürün, eksik adet, hasarlı ürün, yanlış lokasyona bırakma.
4. **Etkiyi yaz ve şiddeti puanla (Ş, 1–10).** Hata müşteriye ya da sonraki adıma ulaşırsa ne olur? 10 en ağır sonuçtur (güvenlik, yasal sorun).
5. **Nedenleri yaz ve olasılığı puanla (O, 1–10).** Her hata türünün birden çok nedeni olabilir; her neden ayrı satırdır.
6. **Mevcut kontrolleri yaz ve saptanabilirliği puanla (S, 1–10).** Bugün bu hata müşteriye ulaşmadan yakalanıyor mu? **1 kesin yakalanır, 10 hiç yakalanmaz**; yani saptanabilirlik puanı yüksekse durum kötüdür.
7. **Önceliklendir, önlem al, yeniden puanla.** Önlemin sorumlusu ve tarihi olsun. Önlem uygulanıp etkisi görülünce puanlar güncellenir.

## RPN hesabı

Klasik yöntemde risk öncelik sayısı üç puanın çarpımıdır:

**RPN = Şiddet × Olasılık × Saptanabilirlik**

Her puan 1–10 arasında olduğu için RPN 1 ile 1.000 arasındadır.

**Kendin dene:** Aşağıdaki hesaplayıcıda bir hata türünü puanla; RPN ve öncelik anında hesaplanır. "Örneği yükle" bu rehberdeki sipariş toplama tablosunu getirir. Her satırın altına önlem, sorumlu, termin ve önlem sonrası puanları yazabilirsin; hepsi Excel dosyasına ve çıktıya geçer.

<div class="ka" data-arac="rpn"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki örnek tablo yol gösterir.</p></div>
<script src="/js/kalite-araclari.js" defer></script>

## Depo örneği: sipariş toplama

<div class="table-wrap" role="region" aria-label="Sipariş toplama FMEA tablosu" tabindex="0">

| Hata türü | Etki (Ş) | Neden (O) | Mevcut kontrol (S) | RPN |
| --- | --- | --- | --- | --- |
| Yanlış ürün (ürünü alma) | Müşteriye yanlış ürün, iade (7) | Benzer ambalajlar yan yana (6) | Paketlemede gözle kontrol (6) | **252** |
| Eksik adet (ürünü alma) | Eksik teslimat, şikâyet (6) | Koli içi adet etikette yok (5) | Paketlemede rastgele sayım (7) | **210** |
| Hasarlı ürün (araca koyma) | İade, ürün kaybı (5) | Ağır ürün hafifin üstünde (4) | Paketlemede gözle kontrol (6) | **120** |
| Yanlış masaya bırakma | Gecikme (3) | Masa numarası görünmüyor (3) | Paketlemeci her kolide masa numarasına bakıyor (5) | **45** |

</div>

Aynı kontrol her satırda aynı puanı alır: “paketlemede gözle kontrol” yoğunlukta atlanabildiği için iki satırda da 6. İlk iki satır (RPN 200’ün üstünde) önceliklidir. Önlemler ve yeni puanlar:

<div class="table-wrap" role="region" aria-label="Önlemler ve yeni puanlar" tabindex="0">

| Hata türü | Önlem | Sorumlu | Yeni Ş · O · S | Yeni RPN |
| --- | --- | --- | --- | --- |
| Yanlış ürün | El terminalinde barkod okutma zorunlu; benzer ürünler ayrı göze | Süreç sorumlusu | 7 · 4 · 1 | **28** |
| Eksik adet | Gözde adet etiketi; paketlemede tartım kontrolü | Vardiya amiri | 6 · 3 · 4 | **72** |

</div>

## RPN'in sınırı ve eylem önceliği

RPN kolaydır ama yanıltabilir. Üç puan eşit ağırlıkta çarpıldığı için **şiddeti 10 olan bir hata**, olasılığı ve saptanabilirliği düşük diye listenin sonuna düşebilir. Aynı RPN'i veren farklı satırlar da aynı riski taşımaz: 10 × 2 × 5 ile 2 × 10 × 5 aynı sonucu (100) verir, ama ilki güvenlik sorunu olabilir.

Bu yüzden otomotivde 2019'da yayımlanan AIAG-VDA FMEA el kitabı, RPN eşikleri yerine **eylem önceliği** (Action Priority: yüksek, orta, düşük) kullanır. Eylem önceliği şiddete daha çok ağırlık verir: şiddet yüksekse olasılık düşük olsa bile önlem beklenir. Tablonun kendisi el kitabındadır; otomotiv tedarik zincirinde çalışıyorsanız oradaki tabloyu kullanın. Depo süreçlerinde basit bir kural da işe yarar: **şiddeti 9–10 olan her satır, RPN'i ne olursa olsun ele alınır.**

## FMEA ile Fine-Kinney farkı

| | FMEA | Fine-Kinney |
| --- | --- | --- |
| Neye bakar? | Ürün ya da süreç hataları (kalite) | İş sağlığı ve güvenliği tehlikeleri |
| Puanlar | Şiddet, olasılık, saptanabilirlik | Olasılık, frekans, şiddet |
| Ayırt edici puan | Hatanın müşteriye ulaşmadan yakalanması | Tehlikeye maruz kalma sıklığı |
| Tipik kullanıcı | Kalite ve süreç ekibi | İSG uzmanı ve risk değerlendirme ekibi |

<figure class="rehber-gorsel">
  <a href="/img/rehber/fmea/kalkan-risk-kaydi.webp" title="Büyük boyutta aç"><img src="/img/rehber/fmea/kalkan-risk-kaydi.webp" width="1200" height="645" alt="Kalkan'ın risk kaydı ekranı: her risk için bölge, tehlike, olasılık × frekans × şiddet ve Fine-Kinney puanı" loading="lazy" decoding="async" /></a>
  <figcaption>Kalkan'da Fine-Kinney risk kaydı (deneme alanı, sentetik veri). İSG tehlikeleri böyle puanlanır; kalite hataları ise FMEA tablosuna girer.</figcaption>
</figure>

İkisi birbirinin yerine geçmez. Bir forklift–yaya çarpışması İSG riskidir ve [Fine-Kinney](/tr/rehber/fine-kinney-risk-analizi/) ile değerlendirilir; yanlış ürün toplama ise kalite hatasıdır ve FMEA'ya girer.

**İlişkili yöntemler:** Hata gerçekleştikten sonra sorunu kapatmak için [8D](/tr/rehber/8d-nedir/), kök nedeni bulmak için [balık kılçığı ve 5 Neden](/tr/rehber/5-neden-balik-kilcigi/) kullanın. Ekipman hatalarında [MTBF ve MTTR](/tr/rehber/mtbf-mttr-hesaplama/) verisi olasılık puanını gerçekçi yapar.

## Sık yapılan hatalar

- **Neden yerine etkiyi yazmak.** "Müşteri şikâyeti" bir etkidir; neden "benzer ürünlerin yan yana durması" gibi kontrol edilebilir bir şeydir.
- **Saptanabilirliği ters puanlamak.** Yüksek S puanı "kolay yakalanır" değil, "zor yakalanır" demektir.
- **Önlem olarak yalnız "eğitim" yazmak.** Eğitim olasılığı biraz düşürür ama hatayı sistemle engellemez. Barkod okutma, renk ayrımı, tartım gibi önlemler daha kalıcıdır. Kök nedeni bulmak için [5 Neden ve balık kılçığı](/tr/rehber/5-neden-balik-kilcigi/) yardımcı olur.
- **FMEA'yı bir kez doldurup bırakmak.** Süreç, ürün ya da yerleşim değiştiğinde ve gerçek bir hata yaşandığında FMEA güncellenir. Gerçek hata, FMEA'da öngörülmemişse yeni satırdır.
- **Puanları tek kişinin vermesi.** Puan farkları tartışma demektir ve tartışma FMEA'nın asıl değeridir.

## Sık sorulanlar

**FMEA'da kaç RPN üstü önlem gerektirir?** Evrensel bir eşik yoktur. Kurumlar kendi eşiklerini koyar; eşikle birlikte şiddete de bakılmalıdır. Bu sayfadaki hesaplayıcı örnek olarak 200 ve üstünü yüksek, 100–199’u orta, altını düşük öncelik sayar; bu bir standart değildir, kurumunuzun eşiği varsa onu kullanın. Yukarıdaki kural (şiddet 9–10 her zaman ele alınır) iyi bir başlangıçtır.

**FMEA ile 8D arasındaki fark nedir?** FMEA hatayı **olmadan önce** öngörür; [8D](/tr/rehber/8d-nedir/) ise **olmuş** bir sorunu çözer. 8D'de bulunan kök neden, ilgili FMEA'ya geri yazılmalıdır.
