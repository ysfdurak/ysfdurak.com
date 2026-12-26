---
layout: ../../../layouts/Guide.astro
title: "REBA nedir, nasıl hesaplanır? Tablolar, hesaplayıcı ve Excel formu"
description: "REBA adım adım: Tablo A, B ve C, sayfa içi hesaplayıcı, ücretsiz Excel ve PDF form, depo örneği, risk düzeyleri ve önlem sonrası karşılaştırma."
updated: "2026-12-26"
image: "/img/durus/og.jpg"
alt: "/en/guides/reba-assessment/"
tool:
  name: "Duruş – Ergonomi Analizi"
  cta: "REBA'yı fotoğraf veya videodan açıları otomatik bularak hesaplayın. Kurulum ve hesap yok."
  url: "https://durus.ysfdurak.com/"
  project: "/tr/projeler/durus-ergonomi-analizi/"
  shot: "/img/durus/durus-analizi.webp"
---

**Kısa cevap:** REBA (Rapid Entire Body Assessment), bir çalışma duruşunun kas-iskelet sistemi için ne kadar riskli olduğunu tüm vücut üzerinden puanlayan bir yöntemdir. Gövde, boyun ve bacaklar bir grup, kollar ve bilekler diğer grup olarak puanlanır. Yük, kavrama ve aktivite puanları eklenir. Sonuç 1 ile 15 arasında bir sayıdır. **8 ve üzeri yüksek risk** demektir: duruş kısa sürede incelenmeli ve değiştirilmelidir.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/reba/koli-yukleme.webp" width="1200" height="800" alt="Kamyonete karton koli yükleyen iki çalışan" loading="lazy" decoding="async" />
  <figcaption>Koli alma ve yerleştirme gibi tüm vücudun çalıştığı işler REBA ile puanlanır.</figcaption>
</figure>

Aşağıda her adımı, bir depo çalışanının alçak paletten koli alması örneğiyle hesaplıyorum.

## REBA hesaplayıcı

<div class="ka" data-hesap="reba"><p>Hesaplayıcı yükleniyor… JavaScript kapalıysa aşağıdaki adımlar yol gösterir.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Ücretsiz form:</strong> açı çizimli, yazdırılabilir tek sayfalık REBA formu ve aynı formun hesaplayan Excel’i. Uyan satırı işaretle; skorlar, tablo hücresi ve risk derecesi kendiliğinden gelsin. <a class="btn kucuk" href="/dosya/reba-formu.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/reba-formu.pdf" download>PDF</a> <a class="tum-formlar" href="/tr/formlar/">Tüm formlar →</a></p>

## REBA ne zaman kullanılır?

- Tüm vücudun çalıştığı, duruşun sık değiştiği işlerde: kaldırma, yerleştirme, raf düzenleme, montaj.
- Bir işin "riskli görünüp görünmediğini" sayıya dökmek ve önceliklendirmek için.
- Bir iyileştirmenin riski gerçekten düşürüp düşürmediğini ölçmek için (önce / sonra).

Daha çok masa başı ve üst ekstremite ağırlıklı işlerde [RULA](/tr/rehber/rula-nedir-reba-farki/), tekrarlı kaldırma için [NIOSH kaldırma denklemi](/tr/rehber/niosh-kaldirma-denklemi/) daha uygun olabilir.

## Örnek duruş

Çalışan, yerden yaklaşık 15 cm yüksekteki paletten 12 kg'lık bir koliyi alıyor:

- Gövde 45° öne eğik, boyun 25° öne eğik.
- İki ayak yerde, dizler 40° bükük.
- Üst kol 50° öne kalkık, dirsek 110° bükük, bilek 20° bükük.
- Koli tutamaksız ama kavranabiliyor. Bu hareketi dakikada 4'ten fazla tekrarlıyor.

## 1. Grup A: gövde, boyun, bacaklar

| Bölge | Durum | Puan |
| --- | --- | --- |
| Gövde | Dik | 1 |
| | 0–20° öne veya arkaya | 2 |
| | 20–60° öne, ya da 20°'den fazla arkaya | 3 |
| | 60°'den fazla öne | 4 |
| | Dönük veya yana eğik ise | +1 |
| Boyun | 0–20° öne | 1 |
| | 20°'den fazla öne ya da arkaya herhangi bir eğilme | 2 |
| | Dönük veya yana eğik ise | +1 |
| Bacaklar | İki bacağa eşit yük, yürüyor veya oturuyor | 1 |
| | Tek bacak üzerinde ya da dengesiz | 2 |
| | Diz 30–60° bükük | +1 |
| | Diz 60°'den fazla bükük (oturmuyorsa) | +2 |

**Örnekte:** gövde 45° → **3**, boyun 25° → **2**, bacak iki ayakta (1) + diz 40° (+1) → **2**.

Bu üç puan **Tablo A**’da kesiştirilir: satırda gövde, sütunda boyun ve altında bacak puanı. Örnekte gövde 3, boyun 2, bacak 2 → **5**.

<div class="table-wrap reba-tablo" role="region" aria-label="REBA Tablo A" tabindex="0">
<table id="tablo-a">
<thead><tr><th rowspan="2">Gövde ↓ · bacak →</th><th colspan="4">Boyun 1</th><th colspan="4">Boyun 2</th><th colspan="4">Boyun 3</th></tr><tr><th>1</th><th>2</th><th>3</th><th>4</th><th>1</th><th>2</th><th>3</th><th>4</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead>
<tbody><tr><th scope="row">1</th><td>1</td><td>2</td><td>3</td><td>4</td><td>1</td><td>2</td><td>3</td><td>4</td><td>3</td><td>3</td><td>5</td><td>6</td></tr><tr><th scope="row">2</th><td>2</td><td>3</td><td>4</td><td>5</td><td>3</td><td>4</td><td>5</td><td>6</td><td>4</td><td>5</td><td>6</td><td>7</td></tr><tr><th scope="row">3</th><td>2</td><td>4</td><td>5</td><td>6</td><td>4</td><td><strong>5</strong></td><td>6</td><td>7</td><td>5</td><td>6</td><td>7</td><td>8</td></tr><tr><th scope="row">4</th><td>3</td><td>5</td><td>6</td><td>7</td><td>5</td><td>6</td><td>7</td><td>8</td><td>6</td><td>7</td><td>8</td><td>9</td></tr><tr><th scope="row">5</th><td>4</td><td>6</td><td>7</td><td>8</td><td>6</td><td>7</td><td>8</td><td>9</td><td>7</td><td>8</td><td>9</td><td>9</td></tr></tbody>
</table>
</div>

### Yük puanı

| Yük | Puan |
| --- | --- |
| 5 kg'dan az | 0 |
| 5–10 kg | 1 |
| 10 kg'dan fazla | 2 |
| Ani yük veya darbe varsa | +1 |

12 kg → **+2**. **Skor A = 5 + 2 = 7**.

## 2. Grup B: üst kol, ön kol, bilek

| Bölge | Durum | Puan |
| --- | --- | --- |
| Üst kol | 20° geri ile 20° ileri arası | 1 |
| | 20°'den fazla geri ya da 20–45° ileri | 2 |
| | 45–90° ileri | 3 |
| | 90°'den fazla ileri | 4 |
| | Omuz yana açık ya da dönük | +1 |
| | Omuz kalkık | +1 |
| | Kol destekli ya da kişi öne yaslanmış | −1 |
| Ön kol | Dirsek 60–100° bükük | 1 |
| | 60°'den az ya da 100°'den fazla | 2 |
| Bilek | 0–15° bükük | 1 |
| | 15°'den fazla bükük | 2 |
| | Yana kırık ya da dönük | +1 |

**Örnekte:** üst kol 50° → **3**, ön kol 110° → **2**, bilek 20° → **2**.

Bu üç puan **Tablo B**’de kesiştirilir: satırda üst kol, sütunda ön kol ve altında bilek puanı. Örnekte üst kol 3, ön kol 2, bilek 2 → **5**.

<div class="table-wrap reba-tablo" role="region" aria-label="REBA Tablo B" tabindex="0">
<table id="tablo-b">
<thead><tr><th rowspan="2">Üst kol ↓ · bilek →</th><th colspan="3">Ön kol 1</th><th colspan="3">Ön kol 2</th></tr><tr><th>1</th><th>2</th><th>3</th><th>1</th><th>2</th><th>3</th></tr></thead>
<tbody><tr><th scope="row">1</th><td>1</td><td>2</td><td>2</td><td>1</td><td>2</td><td>3</td></tr><tr><th scope="row">2</th><td>1</td><td>2</td><td>3</td><td>2</td><td>3</td><td>4</td></tr><tr><th scope="row">3</th><td>3</td><td>4</td><td>5</td><td>4</td><td><strong>5</strong></td><td>5</td></tr><tr><th scope="row">4</th><td>4</td><td>5</td><td>5</td><td>5</td><td>6</td><td>7</td></tr><tr><th scope="row">5</th><td>6</td><td>7</td><td>8</td><td>7</td><td>8</td><td>8</td></tr><tr><th scope="row">6</th><td>7</td><td>8</td><td>8</td><td>8</td><td>9</td><td>9</td></tr></tbody>
</table>
</div>

### Kavrama puanı

| Kavrama | Puan |
| --- | --- |
| İyi: sağlam tutamak, güç kavrama | 0 |
| Orta: tutamak yok ama kavranabiliyor | 1 |
| Kötü: kavraması zor, güvensiz | 2 |
| Kabul edilemez: tutacak yer yok, vücutla destekleniyor | 3 |

Tutamaksız koli → **+1**. **Skor B = 5 + 1 = 6**.

## 3. Tablo C ve aktivite puanı

Skor A (satır) ile Skor B (sütun) **Tablo C**’de kesiştirilir. Skor A 7 ve Skor B 6 → **9**.

<div class="table-wrap reba-tablo" role="region" aria-label="REBA Tablo C" tabindex="0">
<table id="tablo-c">
<thead><tr><th>Skor A ↓ · B →</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr></thead>
<tbody><tr><th scope="row">1</th><td>1</td><td>1</td><td>1</td><td>2</td><td>3</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>7</td><td>7</td></tr><tr><th scope="row">2</th><td>1</td><td>2</td><td>2</td><td>3</td><td>4</td><td>4</td><td>5</td><td>6</td><td>6</td><td>7</td><td>7</td><td>8</td></tr><tr><th scope="row">3</th><td>2</td><td>3</td><td>3</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>7</td><td>8</td><td>8</td><td>8</td></tr><tr><th scope="row">4</th><td>3</td><td>4</td><td>4</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>8</td><td>9</td><td>9</td><td>9</td></tr><tr><th scope="row">5</th><td>4</td><td>4</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>8</td><td>9</td><td>9</td><td>9</td><td>9</td></tr><tr><th scope="row">6</th><td>6</td><td>6</td><td>6</td><td>7</td><td>8</td><td>8</td><td>9</td><td>9</td><td>10</td><td>10</td><td>10</td><td>10</td></tr><tr><th scope="row">7</th><td>7</td><td>7</td><td>7</td><td>8</td><td>9</td><td><strong>9</strong></td><td>9</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td></tr><tr><th scope="row">8</th><td>8</td><td>8</td><td>8</td><td>9</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td></tr><tr><th scope="row">9</th><td>9</td><td>9</td><td>9</td><td>10</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td><td>12</td><td>12</td><td>12</td></tr><tr><th scope="row">10</th><td>10</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td><td>11</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td></tr><tr><th scope="row">11</th><td>11</td><td>11</td><td>11</td><td>11</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td></tr><tr><th scope="row">12</th><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td></tr></tbody>
</table>
</div>

Son olarak aktivite puanı eklenir, her biri +1:

- Bir veya daha fazla vücut bölgesi 1 dakikadan uzun süre sabit tutuluyor.
- Küçük açılı hareket dakikada 4'ten fazla tekrarlanıyor.
- Duruşta hızlı ve büyük değişimler var ya da zemin dengesiz.

Örnekte hareket dakikada 4'ten fazla tekrarlanıyor → **+1**.

**REBA skoru = 9 + 1 = 10**

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/reba/durus-reba-puan.webp" title="Büyük boyutta aç"><img src="/img/rehber/reba/durus-reba-puan.webp" width="1003" height="542" alt="Duruş REBA sonucu: gövde 4, boyun 1, bacak 2, Tablo A 5 artı yük 2 eşittir Skor A 7; üst kol 3, ön kol 2, bilek 1, Tablo B 4 artı kavrama 1 eşittir Skor B 5; Tablo C 9 artı aktivite 1 eşittir REBA 10, yüksek risk" loading="lazy" decoding="async" /></a>
  <figcaption>Duruş'un hesap dökümü aynı adımları izler: Grup A, Grup B, Tablo C, aktivite. Bu karede açılar yukarıdaki örnekten biraz farklıdır (gövde 73°, 4 puan; boyun 0°, 1 puan; bilek 0°, 1 puan); yük, kavrama ve tekrar aynıdır. Sonuç yine REBA 10.</figcaption>
</figure>

## 4. Risk düzeyini yorumlayın

| REBA skoru | Risk | Ne yapılmalı? |
| --- | --- | --- |
| 1 | Önemsiz | Önlem gerekmiyor |
| 2–3 | Düşük | Önlem gerekebilir |
| 4–7 | Orta | İnceleme ve önlem gerekli |
| 8–10 | Yüksek | Kısa sürede inceleme ve değişiklik gerekli |
| 11–15 | Çok yüksek | Hemen değişiklik yapılmalı |

Örnekteki 10 puan **yüksek risk** demektir.

## 5. Önlemi aynı yöntemle ölçün

Puan tablosu, riski en çok neyin artırdığını da gösterir. Örnekte gövde, üst kol ve yük öne çıkıyor. En etkili önlem paleti bel hizasına kaldırmak: makaslı kaldırıcı veya palet yükseltici.

Önlem sonrası duruş: gövde 10°, boyun 10°, dizler neredeyse düz, üst kol 30°, dirsek 80° bükük, bilek 10°. Yük, kavrama ve tekrar aynı kalıyor. Puanlar:

| | Önce | Sonra |
| --- | --- | --- |
| Skor A (yük dahil) | 7 | 4 |
| Skor B (kavrama dahil) | 6 | 2 |
| Tablo C | 9 | 4 |
| **REBA** | **10 · Yüksek** | **5 · Orta** |

Risk yarıya indi ama hâlâ orta düzeyde. Bir sonraki adım yükü azaltmak (daha küçük koli) ya da tutamaklı kasa kullanmak olabilir.

<figure class="rehber-gorsel">
  <a href="/img/rehber/reba/durus-poz-analizi.webp" title="Büyük boyutta aç"><img src="/img/rehber/reba/durus-poz-analizi.webp" width="1400" height="536" alt="Duruş duruş analizi: yerdeki koliyi alan çalışanın fotoğrafı üzerinde eklem noktaları ve açılar; gövde 73, diz 47, üst kol 53 derece; yanında REBA 10 ve hesap dökümü" loading="lazy" decoding="async" /></a>
  <figcaption>Duruş'ta örnek kare: eklem noktaları otomatik bulunur, açılar fotoğrafın üzerinde ölçülür. Yük kaldırma işi seçildiği için sonuç REBA ile verilir (yüz bulanıklaştırılmış).</figcaption>
</figure>

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/reba/durus-senaryo.webp" title="Büyük boyutta aç"><img src="/img/rehber/reba/durus-senaryo.webp" width="1003" height="632" alt="Duruş senaryo karşılaştırması: gövde 73ten 20 dereceye, diz 47den 10 dereceye; REBA 10dan 6ya, yüksek riskten orta riske" loading="lazy" decoding="async" /></a>
  <figcaption>Yukarıdaki fotoğraftaki iş palet yükseltici ile: gövde 20°, diz 10° olunca REBA 10'dan 6'ya iner. Tabloda 5 çıkmasının nedeni, orada gövdenin yanında kolun da düzelmesidir (üst kol 30°, dirsek 80°). Önlem kararı, ölçülen önce ve sonra puanıyla verilir.</figcaption>
</figure>

**İlişkili yöntemler:** Ofis işlerinde REBA yerine [ROSA](/tr/rehber/ofis-ergonomisi-rosa/) kullanılır; yükün kendisini değerlendirmek için [KIM kaldırma ve taşıma](/tr/rehber/kim-yontemi-kaldirma-tasima/) daha uygundur.

## Sık yapılan hatalar

- **Açıyı gözle tahmin etmek.** 20°, 45° ve 60° sınırları puanı değiştirir. Sınıra yakın açılarda birkaç derece puanı bir basamak oynatabilir.
- **Yalnızca bir anı puanlamak.** İşin en zorlayıcı ve en sık tekrarlanan duruşlarını ayrı ayrı puanlayın.
- **Sol ve sağ tarafı karıştırmak.** Grup B'yi daha çok yüklenen taraf için hesaplayın ya da iki tarafı ayrı puanlayın.
- **Skoru tek başına karar sanmak.** REBA bir önceliklendirme aracıdır. Yüksek skorlu işlerde ayrıntılı inceleme ve çalışanın görüşü gerekir.

## Sık sorulanlar

**REBA puanı kaç olmalı?** "Geçer not" yoktur; puan düştükçe risk azalır. 1 önemsiz, 2–3 düşük, 4–7 orta, 8–10 yüksek, 11–15 çok yüksek risktir. 8 ve üzeri çıkan duruş kısa sürede incelenip değiştirilmelidir; 4–7 arasında da inceleme ve önlem gerekir.

**REBA ile RULA arasındaki fark nedir?** REBA tüm vücudu, bacaklar dahil puanlar ve duruşun sık değiştiği kaldırma, yerleştirme gibi işlere uyar. RULA kol, bilek ve boyna daha ayrıntılı bakar; masa başı ve el-kol ağırlıklı işlerde tercih edilir. Ayrıntısı [RULA ve REBA farkı](/tr/rehber/rula-nedir-reba-farki/) rehberinde.

**REBA'da hangi duruş puanlanır?** İşin en zorlayıcı duruşu ile en sık tekrarlanan duruşu ayrı ayrı puanlanır. Tek bir anı puanlamak işi olduğundan iyi ya da kötü gösterebilir.

**REBA puanı yüksek çıkarsa ne yapılır?** Puan dökümünde en çok puan alan bölgeye bakılır. Örnekte gövde, üst kol ve yük öne çıktığı için palet bel hizasına kaldırıldı ve puan 10'dan 5'e indi. Önlemden sonra duruş aynı yöntemle yeniden puanlanır.

**REBA açı ölçmeden yapılabilir mi?** Yapılabilir ama 20°, 45° ve 60° sınırlarına yakın duruşlarda gözle tahmin puanı bir basamak oynatabilir. Açı ölçmeden hızlı tarama gerekiyorsa [OWAS](/tr/rehber/owas-nedir/) bu iş için tasarlanmıştır.

## REBA'yı fotoğraf veya videodan hesaplamak

Açıları sahada açıölçerle ölçmek zordur. Fotoğraf veya videodan bir kare seçip eklem noktalarını işaretlemek daha hızlıdır ve kayıt olarak saklanabilir.

[Duruş](https://durus.ysfdurak.com/) bu işi tarayıcıda yapar: önce iş türünü sorar ve ona uyan yöntemi açar (yük kaldırma ve hareketli işte REBA, oturarak ya da sabit istasyonda RULA, çok sayıda duruşta [OWAS](/tr/rehber/owas-nedir/)). Eklem noktalarını görüntüden bulur, açıları ölçer ve sonucu tek sayfalık Excel ya da PDF form olarak verir. Fotoğraf yoksa açıları çizim üzerinden göz kararı seçebilirsiniz. Görüntü cihazınızdan çıkmaz, kurulum ve hesap gerekmez. Bu yazıdaki örnek hesap da Duruş'un REBA tablolarıyla doğrulandı.

## Mevzuat ne istiyor?

REBA hiçbir yönetmelikte adıyla geçmez. Mevzuat yöntemi değil, değerlendirmenin yapılmasını ister: işveren risk değerlendirmesi yapmak ya da yaptırmakla yükümlüdür (6331 sayılı İş Sağlığı ve Güvenliği Kanunu, Madde 10). Nasıl yapılacağını **İş Sağlığı ve Güvenliği Risk Değerlendirmesi Yönetmeliği** anlatır (Resmî Gazete 29.12.2012, sayı 28512); değerlendirme çok tehlikeli işyerlerinde en geç iki, tehlikeli işyerlerinde dört, az tehlikeli işyerlerinde altı yılda bir yenilenir.

REBA'nın buradaki yeri, kas-iskelet tehlikesini "ergonomik risk var" cümlesinden çıkarıp puana bağlamaktır: hangi istasyonun önce ele alınacağı ve alınan önlemin işe yarayıp yaramadığı aynı puanla gösterilir. Kaldırma işlerinde ayrıca Elle Taşıma İşleri Yönetmeliği uygulanır; ayrıntısı [NIOSH kaldırma denklemi](/tr/rehber/niosh-kaldirma-denklemi/) rehberinde. Bu bölüm bilgilendirme içindir, hukuki görüş değildir.

## Kaynaklar

- Hignett, S. ve McAtamney, L. (2000). Rapid Entire Body Assessment (REBA). *Applied Ergonomics*, 31(2), 201–205.
- İş Sağlığı ve Güvenliği Risk Değerlendirmesi Yönetmeliği. *Resmî Gazete*, 29 Aralık 2012, sayı 28512.
