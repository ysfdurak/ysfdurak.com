---
layout: ../../../layouts/Guide.astro
title: "5 Neden ve balık kılçığı (Ishikawa) diyagramı: kök neden analizi örneği"
description: "Kök neden analizi adım adım: balık kılçığıyla olası nedenleri toplama, kanıtla eleme, 5 Neden ile derine inme. Dikim hattı vakası, Taiichi Ohno'nun duran makine örneği ve ücretsiz form."
updated: "2026-12-17"
alt: "/en/guides/fishbone-5-whys/"
tool:
  name: "İvme – Öneri ve Kaizen Merkezi"
  cta: "Kök nedenden çıkan iyileştirmeyi öneri olarak kaydedin; sorumlusunu, tarihini ve kazancını takip edin."
  url: "https://ivme.ysfdurak.com/"
  project: "/tr/projeler/ivme-oneri-kaizen/"
  shot: "/img/ivme/durum-panosu.webp"
---

**Kısa cevap:** Kök neden analizi, ortadan kalkınca sorunun tekrar etmeyeceği nedeni bulmaktır. İki araç birbirini tamamlar: **balık kılçığı (Ishikawa) diyagramı** olası nedenleri başlıklar altında **toplar**, **5 Neden** ise en güçlü nedenden başlayıp "neden?" diye sorarak **derine iner**. Bulunan neden **veriyle doğrulanmadan** kök neden sayılmaz.

## Hangisini ne zaman kullanmalı?

| Durum | Araç |
| --- | --- |
| Neden belirsiz, birçok etken olabilir | Önce balık kılçığı, sonra veriyle eleme |
| Tek bir güçlü neden var, derine inmek gerekiyor | 5 Neden |
| Müşteri şikâyeti ya da tekrarlayan hata, kapanışı belgelenmeli | İkisi birlikte, [8D](/tr/rehber/8d-nedir/) içinde (D4 adımı) |
| Hata henüz olmadı, süreç tasarlanıyor | [FMEA](/tr/rehber/fmea-nedir/) |

## Balık kılçığı nasıl doldurulur?

Sorun balığın başına, nedenler dallara yazılır. Üretimde en sık kullanılan dallar **6M**'dir:

| Dal | Sorulacak soru |
| --- | --- |
| **İnsan** (Man) | Beceri, deneyim, yorgunluk? |
| **Makine** (Machine) | Ekipmanın durumu, bakımı? |
| **Yöntem** (Method) | İşin yapılış biçimi, talimat? |
| **Malzeme** (Material) | Kumaş, parça, ambalaj? |
| **Ölçüm** (Measurement) | Veri var mı, doğru mu? |
| **Çevre** (Mother nature) | Yerleşim, ışık, sıcaklık? |

Dallar işe göre değişir. Hazır setlerden biriyle başlayın, kullanmadığınız dalı silin:

| Set | Dallar | Nerede? |
| --- | --- | --- |
| **4M** | İnsan, makine, malzeme, yöntem | Küçük üretim sorunları |
| **6M** | 4M + ölçüm, çevre | Üretim, depo, bakım |
| **4P** | Politika, prosedür, insan, tesis | Hizmet ve ofis |
| **Sürece göre** | Sürecin adımları | Sorunun hangi adımda doğduğu belirsizse |

Sonra sırayla:

| Adım | Ne yapılır? | Dikkat |
| --- | --- | --- |
| 1 | Sorunu balığın başına yazın | Suçlu ya da çözüm yazmayın |
| 2 | İşi yapanlara nedenleri sorun, hepsini yazın | Önce toplayın, sonra tartışın |
| 3 | Nedenleri dallara yerleştirin | Boş kalan dal için bir kez daha sorun |
| 4 | Her nedenin yanına kanıtını yazın | Ölçtük, gördük ya da tahmin |
| 5 | En güçlü 3 nedeni seçip veriyle kontrol edin | Veri olmadan çözüme geçmeyin |

Herkesi bir araya toplamak şart değil. Operatör, bakımcı ve vardiya sorumlusuyla işin başında ayrı ayrı konuşarak da doldurulur. Önemli olan, işi yapanın sözünün diyagrama girmesidir.

## Gerçek vaka örneği: hatta neden ara stok yığılıyor?

Bir tekstil atölyesinde elbise 13 adımda dikiliyor ve istasyonların arasında yarım ürün yığılıyor. İş etüdünde dallar atölyeye göre seçildi: malzeme, ölçüm ve çevre yerine yerleşim, bakım ve yönetim var.

<figure class="rehber-gorsel">
  <a href="/img/rehber/5-neden/vaka-balik-kilcigi.svg" title="Büyük boyutta aç"><img src="/img/rehber/5-neden/vaka-balik-kilcigi.svg" width="800" height="524" alt="Ara stok yığılması için balık kılçığı: yerleşim, makine, operatör, metot, bakım ve yönetim dallarında on dört neden" decoding="async" /></a>
  <figcaption>Sorun sağda, nedenler altı dalda. Büyütmek için dokunun.</figcaption>
</figure>

Diyagram nedenleri toplar ama hangisinin doğru olduğunu söylemez. Her neden için şunu sorun: **elimizde bunu gösteren ne var?**

| Olası neden | Eldeki kanıt | Sıradaki iş |
| --- | --- | --- |
| **Yerleşim:** gereksiz taşıma | Art arda gelen bazı istasyonlar uzak; mesafe ölçülmedi | Parçanın yolunu ölçmek |
| **Metot:** standart yok | Parçalar sayılmadan yığın halinde taşınıyor | Taşıma adedini belirlemek |
| **Yönetim:** kötü planlama | Operatörler o anki duruma göre yer değiştiriyor | Kim, ne zaman, nereye: yazmak |
| **Operatör:** bilgisizlik | Yeni çalışan hatalı dikiyor; hata kaydı yok | Hatayı kaydetmek |
| **Makine:** sık arıza | Bir makinede 70 gözlemin 3’ü tamir (%4) | O makinede öncelik değil |

Diyagramda olmayan bir neden de ölçümle çıktı: adımlar **38 ile 389 saniye** arasında sürüyor, en yavaşı en hızlısından on kat uzun. Bu fark tek başına yığılmaya yol açabilecek kadar büyük.

- **Balık kılçığı ekibin aklına gelenleri gösterir.** Aklına gelmeyeni ölçüm gösterir. İlk ölçümden sonra diyagramı bir kez daha açın.
- **"Gördük" ile "ölçtük" aynı şey değildir.** Ayrı yazın; önce neyi ölçeceğiniz böyle belli olur.

Bu hattın nasıl dengelendiği [hat dengeleme rehberinde](/tr/rehber/hat-dengeleme-yamazumi/#gerçek-vaka-örneği-13-adımlı-dikim-hattı).

<p class="form-indir"><strong>Ücretsiz form:</strong> boş balık kılçığı, kanıt tablosu ve 5 Neden zinciri. Excel’de nedenleri listeye yazınca diyagram dolar; dikim hattı örneği de içinde. <a class="btn kucuk" href="/dosya/balik-kilcigi-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/balik-kilcigi-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## 5 Neden nasıl yapılır?

En güçlü nedeni seçtikten sonra "neden?" diye sorarak derine inersiniz. Her cevap bir öncekini açıklamalı ve yerinde kontrol edilebilmelidir.

En bilinen örnek, Toyota Üretim Sistemi'nin kurucularından Taiichi Ohno'nun kitabında anlattığı duran makinedir:

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/5-neden/neden-zinciri.svg" width="560" height="454" alt="Duran makine için 5 neden zinciri: sigorta attı, yatak yağlanmıyor, pompa yeterince basmıyor, pompa mili aşınmış, süzgeç olmadığı için metal talaşı giriyor" loading="lazy" decoding="async" />
  <figcaption>Zinciri tersten "bu yüzden" diyerek okuyun: süzgeç yok, bu yüzden talaş giriyor, bu yüzden mil aşınıyor… Her adım mantıklıysa zincir sağlamdır. Örnek: Ohno (1988).</figcaption>
</figure>

Aynı arızada nerede durduğunuz, ne yapacağınızı değiştirir:

| Nerede durduk? | Alınacak önlem | Sonuç |
| --- | --- | --- |
| 1. neden | Sigortayı değiştirmek | Makine çalışır, sigorta yine atar |
| 3. neden | Pompayı değiştirmek | Bir süre çalışır, yeni pompa da aşınır |
| 5. neden | Süzgeç takmak | Talaş girmez, zincir kopar |

**Beş sayısı kural değildir.** Bazen üç, bazen yedi soru gerekir. Bu örnekte bile bir adım daha gidilebilir: "Süzgeç neden yoktu?" Cevap bakım planında ya da makine alımında bir eksik gösteriyorsa, aynı hata diğer makinelerde de bekliyor olabilir.

**Nerede durmalı?** Cevap sizin değiştirebileceğiniz bir şeyse ve değişince sorun tekrar etmeyecekse durun.

**Kendiniz deneyin:** Aşağıdaki çalışma kâğıdında her dala olası nedenleri yazın (her satıra bir neden); balık kılçığı siz yazdıkça çizilir. Sonra en güçlü nedenden zinciri kurun. "Örneği yükle" duran makine örneğini getirir; zincir Ohno'nundur, dallardaki diğer olası nedenleri örnek olsun diye biz ekledik.

<div class="ka" data-arac="5neden"><p>Çalışma kâğıdı yükleniyor… JavaScript kapalıysa yukarıdaki tabloyu ekibinle doldurabilirsiniz.</p></div>
<script src="/js/kalite-araclari.js" defer></script>

## Önlemi doğrulayın

Önlemden sonra **aynı ölçüye** yeniden bakın. Makine örneğinde bu, duruş sayısı ve yağ basıncıdır; dikim hattında istasyonlar arasında bekleyen parça sayısı. Sayı düşmediyse bulduğunuz neden kök neden değildir, zincire geri dönün.

Önlem bir göreve dönüşmezse unutulur. Her önleme bir **sorumlu** ve bir **tarih** yazın.

**İlişkili yöntemler:** Kök neden bulunduktan sonra kalıcı çözümü ve takibini [8D adımlarıyla](/tr/rehber/8d-nedir/) yürütün; aynı hatanın başka yerde çıkma olasılığını önceden puanlamak için [FMEA](/tr/rehber/fmea-nedir/) yapın.

## Sık yapılan hatalar

- **"İnsan hatası"nda durmak.** Bir sonraki soru her zaman: "Sistem bu hataya neden izin verdi?"
- **Her "neden"de başka bir dala atlamak.** 5 Neden tek bir zinciri izler; dallanırsa her dal ayrı zincir olarak yazılır.
- **Doğrulamadan kök neden ilan etmek.** Beyin fırtınasından çıkan neden bir hipotezdir; veriyle desteklenmeli.
- **Kontrol dışı bir nedende durmak.** "Hava yağmurluydu" kök neden olamaz; "yağmurda zemin neden kaygan kalıyor?" sorusu devam eder.
- **Analizi tek kişinin yapması.** İşi yapan çalışan olmadan dallar eksik kalır.

## Sık sorulanlar

**Balık kılçığının dalları her zaman 6M mi?** Hayır. Hizmet ve ofis işlerinde 4P (Politika, Prosedür, İnsan, Tesis) ya da işe özgü dallar kullanılabilir. Önemli olan dalların bütün olası neden alanlarını kapsaması.

**5 Neden mi, balık kılçığı mı daha iyi?** Biri genişlik, diğeri derinlik içindir. Karmaşık sorunlarda önce balık kılçığı, sonra seçilen neden için 5 Neden en sağlıklı sıradır.

## Kaynaklar

- Ohno, T. (1988). *Toyota Production System: Beyond Large-Scale Production*, s. 17. Örneğin İngilizce özeti: [Lean Enterprise Institute, Five Whys](https://www.lean.org/lexicon-terms/five-whys/).
