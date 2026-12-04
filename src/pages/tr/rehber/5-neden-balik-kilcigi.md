---
layout: ../../../layouts/Guide.astro
title: "5 Neden ve balık kılçığı (Ishikawa) diyagramı: kök neden analizi örneği"
description: "Kök neden analizi adım adım: balık kılçığıyla 6M dallarında olası nedenleri toplama, 5 Neden ile derine inme, veriyle doğrulama; forklift raf çarpması örneği ve sık hatalar."
updated: "2026-12-05"
tool:
  name: "İvme – Öneri ve Kaizen Merkezi"
  cta: "Kök nedenden çıkan iyileştirmeyi öneri olarak kaydedin; sorumlusunu, tarihini ve kazancını takip edin."
  url: "https://ivme.ysfdurak.com/"
  project: "/tr/projeler/ivme-oneri-kaizen/"
  shot: "/img/ivme/durum-panosu.webp"
---

**Kısa cevap:** Kök neden analizi, bir sorunun belirtisini değil, ortadan kalkınca sorunun tekrar etmeyeceği nedeni bulmaktır. En sık kullanılan iki araç birbirini tamamlar: **balık kılçığı (Ishikawa) diyagramı** olası nedenleri altı başlıkta **genişlemesine** toplar; **5 Neden** ise en güçlü görünen nedenden "neden?" diye sorarak **derine** iner. Bulunan neden **veriyle doğrulanmadan** kök neden sayılmaz.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/5-neden/forklift-depo.webp" width="1200" height="800" alt="Depoda raflar arasında forklift kullanan bir operatör" loading="lazy" decoding="async" />
  <figcaption>Raf çarpması tipik bir "belirti": operatörü uyarmak bir sonraki çarpmayı önlemez, kök neden çoğu zaman yerleşimde ya da süreçtedir.</figcaption>
</figure>

## Örnek sorun

Bir depoda reach truck'lar raf ayaklarına ayda ortalama 4 kez çarpıyor. Raf hasarı hem maliyet hem güvenlik riski; her çarpmada raf kontrolü ve bazen ayak değişimi gerekiyor.

## 1. Problemi tek cümleyle yaz

Ölçülebilir ve kişiden bağımsız: "Ocak–Mart döneminde reach truck'lar raf ayaklarına ayda ortalama 4 kez çarptı; 12 çarpmanın 9'u C ve D koridorlarının girişinde." Problemde suçlu ya da çözüm geçmez.

## 2. Balık kılçığıyla olası nedenleri topla

Problem balığın başına yazılır; dallara ekip beyin fırtınasıyla olası nedenleri ekler. Üretim ve operasyonda en sık kullanılan dallar **6M**'dir:

| Dal | Soru | Örnekte |
| --- | --- | --- |
| **İnsan** (Man) | Beceri, deneyim, yorgunluk? | Yeni operatörler, eğitim 1 gün |
| **Makine** (Machine) | Ekipmanın durumu? | Geri vites uyarısı arızalı |
| **Yöntem** (Method) | İşin yapılış biçimi, talimat? | Toplama listesi koridoru iki kez gezdiriyor |
| **Malzeme** (Material) | Ürün, palet, ambalaj? | Taşan palet genişliği artırıyor |
| **Ölçüm** (Measurement) | Veri ve kontrol? | Hafif çarpmalar kaydedilmiyor |
| **Çevre** (Mother nature) | Ortam, yerleşim, ışık? | Koridor girişi loş, dönüş dar |

**Kendin dene:** Aşağıdaki çalışma kâğıdında her dala olası nedenleri yaz (her satıra bir neden); balık kılçığı sen yazdıkça çizilir. Sonra en güçlü nedenden "neden?" diye sorarak zinciri kur. "Örneği yükle" bu rehberdeki raf çarpması örneğini getirir.

<div class="ka" data-arac="5neden"><p>Çalışma kâğıdı yükleniyor… JavaScript kapalıysa yukarıdaki tabloyu ekibinle doldurabilirsin.</p></div>
<script src="/js/kalite-araclari.js" defer></script>

## 3. Veriyle ele

Her dalı kayıtlarla karşılaştır. Örnekte:

- Çarpmaların 9'u **C ve D koridorlarının girişinde** (konum verisi). Bu iki girişte aydınlatma diğerlerinden düşük ve dönüş alanı 40 cm daha dar.
- Çarpmaların operatörlere dağılımı deneyimle ilişkili değil; deneyimli operatörler de çarpmış. "Yeni operatör" dalı zayıflar.
- Geri vites uyarısı yalnız bir araçta arızalı; çarpmalar dört araçta görülmüş.

En güçlü aday: **koridor girişlerindeki dar dönüş ve loş aydınlatma**.

## 4. 5 Neden ile derine in

Seçilen nedenden başlayarak "neden?" diye sor; her cevap bir öncekinin nedeni olmalı ve kontrol edilebilir bir şeye ulaşınca dur. Beş sayısı kural değildir; bazen üç, bazen yedi soru gerekir.

1. **Neden raf ayağına çarpıyor?** Koridora girerken dönüş yarıçapı yetmiyor, araç ayağa sürtüyor.
2. **Neden dönüş yarıçapı yetmiyor?** C ve D girişlerinde ana koridor, diğer girişlerden 40 cm dar.
3. **Neden dar?** Geçen yıl bu iki girişin önüne geçici bir palet alanı çizildi.
4. **Neden geçici alan hâlâ orada?** Yerleşim değişikliği için onay ve kapanış adımı yok; geçici alanlar takip edilmiyor.
5. **Neden takip edilmiyor?** Yerleşim değişikliği yalnız sözlü talimatla yapılıyor; değişiklik kaydı ve gözden geçirme tarihi yok.

**Kök neden:** Yerleşim değişikliklerinin kayıt ve gözden geçirme süreci yok. Belirtiyi (çarpma) değil bu nedeni ortadan kaldıran önlem: geçici palet alanını kaldırmak (hemen) ve yerleşim değişikliğini kayda, tarihe ve İSG onayına bağlamak (kalıcı). Aydınlatma iyileştirmesi destekleyici önlemdir.

## 5. Önlemi doğrula

Önlemden sonra aynı ölçüye bakılır: çarpma sayısı ve konumu. Örnekte iki ay boyunca C ve D girişlerinde çarpma olmaz; toplam çarpma ayda 1'e iner. Kalan çarpmalar için yeni bir analiz başlar.

<figure class="rehber-gorsel">
  <a href="/img/rehber/5-neden/kalkan-dof-onlem.webp" title="Büyük boyutta aç"><img src="/img/rehber/5-neden/kalkan-dof-onlem.webp" width="1200" height="300" alt="Kalkan DÖF ekranı: termini geçmiş iki faaliyet; biri koridor sonundaki geçici palet alanının taşınması" loading="lazy" decoding="async" /></a>
  <figcaption>Önlem bir göreve dönüşmezse unutulur. Kalkan'da (deneme alanı) aynı tür önlem sorumlusu ve terminiyle DÖF olarak izleniyor; termin geçince listenin başına çıkıyor.</figcaption>
</figure>

## Hangisini ne zaman kullanmalı?

| Durum | Araç |
| --- | --- |
| Neden belirsiz, birçok etken olabilir | Önce balık kılçığı, sonra veriyle eleme |
| Tek bir güçlü neden var, derine inmek gerekiyor | 5 Neden |
| Müşteri şikâyeti ya da tekrarlayan hata, kapanışı belgelenmeli | İkisi birlikte, [8D](/tr/rehber/8d-nedir/) içinde (D4 adımı) |
| Hata henüz olmadı, süreç tasarlanıyor | [FMEA](/tr/rehber/fmea-nedir/) |

## Sık yapılan hatalar

- **"İnsan hatası"nda durmak.** Bir sonraki soru her zaman: "Sistem bu hataya neden izin verdi?"
- **Her "neden"de başka bir dala atlamak.** 5 Neden tek bir zinciri izler; dallanırsa her dal ayrı zincir olarak yazılır.
- **Doğrulamadan kök neden ilan etmek.** Beyin fırtınasından çıkan neden bir hipotezdir; veriyle desteklenmeli.
- **Kontrol dışı bir nedende durmak.** "Hava yağmurluydu" kök neden olamaz; "yağmurda zemin neden kaygan kalıyor?" sorusu devam eder.
- **Analizi tek kişinin yapması.** İşi yapan çalışan olmadan dallar eksik kalır.

## Sık sorulanlar

**Balık kılçığının dalları her zaman 6M mi?** Hayır. Hizmet ve ofis işlerinde 4P (Politika, Prosedür, İnsan, Tesis) ya da işe özgü dallar kullanılabilir. Önemli olan dalların bütün olası neden alanlarını kapsaması.

**5 Neden mi, balık kılçığı mı daha iyi?** Biri genişlik, diğeri derinlik içindir. Karmaşık sorunlarda önce balık kılçığı, sonra seçilen neden için 5 Neden en sağlıklı sıradır.
