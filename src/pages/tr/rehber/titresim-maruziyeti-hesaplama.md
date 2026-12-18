---
layout: ../../../layouts/Guide.astro
title: "Titreşim maruziyeti nasıl hesaplanır? A(8), el-kol ve tüm vücut titreşimi"
description: "Günlük titreşim maruziyeti A(8) hesabı, Titreşim Yönetmeliği'ndeki el-kol (2,5 / 5 m/s²) ve tüm vücut (0,5 / 1,15 m/s²) değerleri; NIOSH forklift ölçümleri ve HSE alet değerleriyle gerçek verili örnekler."
updated: "2026-12-18"
image: "/img/durus/og.jpg"
alt: "/en/guides/vibration-exposure-calculation/"
tool:
  name: "Duruş – Ergonomi Analizi"
  cta: "Her alet ya da aracın ivmesini ve günlük süresini girin; A(8), eylem ve sınır değerleri ve en büyük katkı otomatik hesaplansın."
  url: "https://durus.ysfdurak.com/"
  project: "/tr/projeler/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh.webp"
---

**Kısa cevap:** Titreşimin günlük etkisi tek bir sayıyla ölçülür: **günlük titreşim maruziyeti, A(8)**. Bu değer, gün içindeki titreşimin 8 saate yayılmış eşdeğeridir. Çalışanların Titreşimle İlgili Risklerden Korunmalarına Dair Yönetmelik iki tür titreşim için ayrı değerler verir: **el-kol titreşiminde eylem değeri 2,5 m/s², sınır değer 5 m/s²; tüm vücut titreşiminde eylem değeri 0,5 m/s², sınır değer 1,15 m/s²**.

> A(8) = a × √(T ÷ 8)

a, titreşimin frekans ağırlıklı ivmesi (m/s²); T, o titreşime gün içinde gerçekten maruz kalınan süredir (saat). Gün içinde birden çok kaynak varsa her birinin A(8)'i ayrı hesaplanır ve kareleri toplanır:

> A(8) = √( A₁(8)² + A₂(8)² + … )

## El-kol ve tüm vücut titreşimi

| | El-kol titreşimi | Tüm vücut titreşimi |
| --- | --- | --- |
| Nereden gelir? | Elde tutulan aletler: taşlama, matkap, kırıcı, somun sıkma | Oturulan ya da üzerinde durulan araçlar: forklift, iş makinesi, kamyon |
| Neye yol açar? | Parmaklarda beyazlama, uyuşma, damar ve sinir hasarı, karpal tünel | Bel ağrısı, omurga hasarı |
| Hangi ivme? | Üç eksenin toplam değeri (a_hv) | En yüksek eksen: 1,4·ax, 1,4·ay ya da az |
| Eylem / sınır değer | 2,5 / 5 m/s² | 0,5 / 1,15 m/s² |

**Süre, tetik süresidir.** Vardiyada aletin elde olduğu süre değil, gerçekten çalışıp ele titreşim verdiği süre sayılır. Çalışanların bu süreyi tahmini genellikle fazla çıkar; birkaç işi izleyip kronometreyle ölçün ve vardiyaya yayın.

**Süre ile ivme aynı ağırlıkta değildir.** A(8) ivmeyle doğru, sürenin kareköküyle orantılıdır. İvmeyi yarıya indirmek A(8)'i yarıya indirir; aynı etkiyi süreyle almak için süreyi dörtte bire indirmek gerekir.

## Gerçek ölçüm: forklift operatörleri (tüm vücut)

ABD İş Sağlığı ve Güvenliği Enstitüsü NIOSH, iki üretim tesisinde forklift operatörlerinin koltuğunda titreşim ölçtü ve sonuçları kamuya açık bir raporda yayımladı ([HHE 2012-0182-0208-3300](https://stacks.cdc.gov/view/cdc/172365)). Ölçüm, koltuğa yerleştirilen ivmeölçerle ISO 2631-1'e göre yapıldı. Raporda yalnız düşey eksen (z) verilmiş:

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Tesis | Operatör | Ortalama az | En düşük – en yüksek | Günlük kullanım |
| --- | --- | --- | --- | --- |
| A (cam yünü yalıtım üretimi) | 8 | 0,63 m/s² | 0,42 – 1,27 m/s² | 8,5 – 10 saat |
| B (çamaşır kurutma makinesi üretimi) | 10 | 0,72 m/s² | 0,56 – 0,92 m/s² | 7,5 – 8 saat |

</div>

Bu değerlerle A(8):

- **B tesisi, ortalama operatör, 8 saat:** 0,72 × √(8/8) = **0,72 m/s²**. Eylem değeri (0,5) aşılıyor, sınır değerin (1,15) altında.
- **A tesisi, ortalama operatör, 10 saat:** 0,63 × √(10/8) ≈ **0,70 m/s²**. Eylem değeri aşılıyor.
- **A tesisinde en yüksek değerli operatör:** 1,27 m/s² ile 8,5 saatte 1,31, 10 saatte **1,42 m/s²**. Sınır değer aşılıyor.

Raporda yalnız z ekseni olduğu için bunlar alt sınırdır: yönetmelik en yüksek ekseni kullanır ve yan eksenler 1,4 ile çarpılır. Aynı tesiste aynı işi yapan iki operatör arasında iki katı aşan fark olması da ders: araç, koltuk ayarı, zemin ve sürüş biçimi kişiden kişiye değişir. Tek bir operatörü ölçüp herkese genellemeyin.

## Önlemlerin etkisi: forklift

Bir çalışmada beş forklift operatörü aynı 10 dakikalık sipariş toplama işini farklı koşullarda yaptı ve titreşim her koşulda ölçüldü ([Motmans, 2012](https://doi.org/10.3233/WOR-2012-0484-2476)):

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Önlem | Önce | Sonra | Azalma |
| --- | --- | --- | --- |
| Bozuk beton yerine yeni düz beton zemin | 1,14 m/s² | 0,69 m/s² | %39 |
| Hız sınırı 15 km/sa yerine 8 km/sa | 1,05 m/s² | 0,78 m/s² | %26 |
| Mekanik yerine havalı süspansiyonlu koltuk | 1,02 m/s² | 0,80 m/s² | %22 |

</div>

Önlemlerin hiçbiri tek başına titreşimi eylem değerinin altına indirmedi. Üçü birlikte uygulanınca 0,5 m/s²'nin altına inildi. Depoda ilk bakılacak yer çoğu zaman zemindir: derz, çukur ve rampa geçişleri.

## Hesap: el-kol titreşiminde 15 dakikanın etkisi

Bir bakım teknisyeninin gününü düşünelim. İvmeler İngiltere İSG kurumu HSE'nin ilk risk değerlendirmesi için yayımladığı başlangıç değerlerinden ([HSE, titreşim risk değerlendirmesi](https://www.hse.gov.uk/vibration/hav/advicetoemployers/assessrisks.htm)); **süreler bizim varsayımımız**.

<div class="table-wrap" role="region" aria-label="Tablo" tabindex="0">

| Alet | İvme (HSE başlangıç değeri) | Tetik süresi | Kısmi A(8) | Günlük payı |
| --- | --- | --- | --- | --- |
| Açılı taşlama, flap disk | 4 m/s² | 2 saat | 2,00 m/s² | %15 |
| Matkap | 5 m/s² | 1 saat | 1,77 m/s² | %12 |
| Havalı kırıcı | 25 m/s² | 15 dakika | 4,42 m/s² | %73 |

</div>

> A(8) = √( 2,00² + 1,77² + 4,42² ) ≈ **5,16 m/s²**

Sonuç **sınır değerin (5 m/s²) üzerinde**. Günlük titreşimin dörtte üçü yalnızca 15 dakikalık kırıcı kullanımından geliyor. 25 m/s²'lik bir kırıcı tek başına yaklaşık 5 dakikada eylem değerine, 19 dakikada sınır değere ulaşır. Kırıcı işini başka bir yönteme ya da başka bir güne kaydırmak, taşlama süresini kısaltmaktan çok daha etkilidir: kırıcısız gün **2,67 m/s²** çıkar.

Üretici kataloğundaki titreşim değeri laboratuvar koşulunda ölçülür; HSE, bu değerin sahadaki titreşimi ciddi biçimde düşük gösterebileceği konusunda uyarır. Karar verirken sahada ölçüm ya da kullanım biçimine uygun değer kullanın.

## Önlem sırası

1. **Kaynakta azaltma:** düşük titreşimli alet ya da yöntem, aletin bakımı (balans, keskin uç), forklifte düzgün zemin ve havalı koltuk.
2. **Süreyi azaltma:** iş rotasyonu, titreşimli işi gün içine ve kişiler arasına bölmek.
3. **Tutma ve duruş:** aletin ağırlığını taşıyan askı ve destek, daha az tutma kuvveti; forklift koltuğunun kişiye göre ayarı.
4. **Sağlık gözetimi:** eylem değeri aşılan çalışanlarda düzenli kontrol. Anti-vibrasyon eldivenin etkisi sınırlıdır; tek önlem olarak kullanılmaz.

**İlişkili yöntemler:** Aynı ölçüm turunda [gürültü maruziyetini](/tr/rehber/gurultu-maruziyeti-hesaplama/) de hesaplayın; titreşimli aletlerin çoğu gürültülüdür. Sonuçları [Fine-Kinney](/tr/rehber/fine-kinney-risk-analizi/) risk değerlendirmesine taşıyın; forklift operatörünün duruşunu [REBA](/tr/rehber/reba-nasil-hesaplanir/) ile puanlayın.

## Sık yapılan hatalar

- **Aletin elde kaldığı süreyi tetik süresi saymak.** Bu, A(8)'i olduğundan yüksek gösterir; gerçek tetik süresini izleyerek ölçün.
- **Kaynakların A(8)'lerini düz toplamak.** 2 ve 2 m/s²'nin toplamı 4 değil, √8 ≈ 2,83 m/s²'dir.
- **Yalnız z eksenine bakmak.** Tüm vücut titreşiminde yan eksenler 1,4 ile çarpılır; sürekli dönen ve yanlamasına sarsılan araçlarda en yüksek eksen yan eksen olabilir.
- **Üretici değerini sorgusuz kullanmak.** Sahadaki kullanım, aşınmış uç ya da sert malzeme titreşimi katlayabilir.
- **Eldiveni çözüm saymak.** Anti-vibrasyon eldiven yüksek frekansı biraz azaltır, el-kol titreşiminin asıl kısmını değil.

## Hesabı uygulamada yapmak

[Duruş](https://durus.ysfdurak.com/) gün içindeki aletleri ve araçları satır satır girmenizi sağlar, A(8)'i hesaplar, yönetmelik değerleriyle karşılaştırır ve en büyük katkıyı yapan kaynağı gösterir. O kaynakla tek başına eylem ve sınır değerine kaç dakikada ulaşıldığını da söyler. Bu yazıdaki hesaplar Duruş'un titreşim hesabıyla aynı formülle yapıldı.
