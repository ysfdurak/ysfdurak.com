---
layout: ../../../layouts/Guide.astro
title: "Makine duruş analizi nasıl yapılır? OEE ve 6 büyük kayıp (depo örneği)"
description: "Ekipman duruşlarını kaydetme, 6 büyük kayıp, OEE hesabı (kullanılabilirlik × performans × kalite), kayıp şelalesi, Pareto, MTBF ve MTTR; reach truck örneğiyle adım adım."
updated: "2026-12-16"
image: "/img/rehber/makine-durus/og.jpg"
tool:
  name: "Nabız – TPM ve OEE"
  cta: "Duruşları telefondan kaydedin; OEE, kayıp şelalesi, 6 büyük kayıp ve Pareto kendiliğinden hesaplansın."
  url: "https://nabiz.ysfdurak.com/"
  shot: "/img/rehber/makine-durus/nabiz-kayip.webp"
---

**Kısa cevap:** Makine duruş analizi, bir ekipmanın çalışması gerektiği hâlde çalışmadığı ya da beklenenden az iş çıkardığı süreleri kaydedip nedenlerine ayırmaktır. Üç adımda yapılır: **(1)** her duruşu başlangıç, bitiş ve neden koduyla kaydet, **(2)** kayıpları 6 büyük kayba ayırıp **OEE**'yi hesapla, **(3)** Pareto ile en çok süre kaybettiren nedeni bul ve önce onu çöz. OEE = **Kullanılabilirlik × Performans × Kalite** ve planlı sürenin ne kadarının gerçekten değerli işe gittiğini tek sayıyla gösterir.

## Duruş analizi neden önemli?

Depoda forklift, reach truck, streç makinesi, konveyör ya da sorter durduğunda iş durur ama çoğu zaman kaydı tutulmaz. Arıza bakım ekibinin defterine düşer, akü değişimi ya da koli sıkışması hiçbir yere yazılmaz. Sonuçta "ekipman yetmiyor, bir tane daha alalım" kararı, aslında kaybın nerede olduğu bilinmeden verilir.

Duruş analizinin üç faydası vardır:

- **Yatırımı doğru yere yönlendirir.** Ek ekipman almadan önce mevcut ekipmanın planlı süresinin ne kadarını kaybettiğini gösterir.
- **Bakımı veriye bağlar.** Hangi arızanın tekrarladığını ve onarımın ne kadar sürdüğünü (MTBF, MTTR) ortaya koyar.
- **Konuşmayı kişiden sürece taşır.** "Operatör yavaş" yerine "akü değişimi vardiya başına 20 dakika alıyor" denir.

## 1. adım: Duruşu doğru kaydetmek

Analiz, kaydın kalitesi kadar iyidir. Her duruş için şu alanlar yeterlidir:

| Alan | Örnek | Neden gerekli |
| --- | --- | --- |
| Ekipman | RT-03 (reach truck) | Hangi ekipmanın kaybettiğini görmek |
| Başlangıç ve bitiş | 10:42 – 11:20 | Süreyi elle değil saatten hesaplamak |
| Kayıp türü | Arıza / ayar / küçük duruş / hız / kalite | 6 büyük kayba ayırmak |
| Neden kodu | RT-HID: hidrolik kaçak | Pareto ve kök neden analizi |
| Kaydı açan | Vardiya operatörü | Gerekirse soru sormak, suçlamak için değil |

Kural olarak **neden kodu listeden seçilmeli**, serbest metin değil. "hidrolik", "yağ kaçağı", "hidrolik kaçak var" aynı nedendir ama serbest metinde üç ayrı satır olur ve Pareto bozulur. Açıklama alanı ayrıca bırakılabilir.

Kısa duruşlar (birkaç dakikalık sıkışmalar) en çok kaçan kayıptır. Her birini kaydetmek zorsa vardiya sonunda sayısı ve tahmini toplam süresi girilir. Hiç kaydedilmeyen küçük duruşlar yine kaybolmaz: OEE hesabında **performans kaybı** olarak görünür.

## 2. adım: 6 büyük kayıp

TPM (Toplam Verimli Bakım) yaklaşımında ekipman kayıpları altı gruba ayrılır. Her grup OEE'nin bir çarpanını düşürür:

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/makine-durus/nabiz-alti-kayip.webp" title="Büyük boyutta aç"><img src="/img/rehber/makine-durus/nabiz-alti-kayip.webp" width="780" height="1035" alt="Nabız 6 büyük kayıp listesi: ekipman arızası 20,7 saat, küçük duruşlar 6,8 saat, hata ve hasar 2,4 saat, hız düşüklüğü, başlangıç kayıpları, kurulum ve ayar" loading="lazy" decoding="async" /></a>
  <figcaption>Nabız'da 6 büyük kayıp (deneme alanı, sentetik veri): arıza ve kurulum kullanılabilirliği, küçük duruş ve hız kaybı performansı, hata ve başlangıç kayıpları kaliteyi düşürür.</figcaption>
</figure>

| Kayıp | Depoda örnek | OEE bileşeni |
| --- | --- | --- |
| **Arıza** | Hidrolik kaçak, akü arızası, sensör hatası | Kullanılabilirlik |
| **Kurulum ve ayar** | Vardiya ortasında akü değişimi, ataşman değişimi | Kullanılabilirlik |
| **Küçük duruşlar** | Konveyörde koli sıkışması, fotosel kirlenmesi | Performans |
| **Hız düşüklüğü** | Yavaş modda çalışma, yıpranmış lastikle hız kısıtı | Performans |
| **Başlangıç kayıpları** | Vardiya başı ısınma, şarj sonrası kontrol, streç makinesinde ilk ayar sarımları | Kalite |
| **Hata ve hasar** | Çatal hasarı, yanlış adrese yerleştirilip tekrar taşınan palet | Kalite |

**Depoya özgü not:** Üretimde başlangıç kaybı çoğunlukla hurda ürün demektir. Depoda ise genellikle süre kaybıdır (ısınma, kontrol, ilk ayar). Bu yüzden birçok depo başlangıç kaybını süre olarak kaydedip duruşa ekler. Hangisini seçerseniz seçin, her ay aynı kuralı uygulayın, yoksa aylar karşılaştırılamaz.

## 3. adım: OEE'yi hesaplamak

OEE (Overall Equipment Effectiveness, Toplam Ekipman Etkinliği) üç oranın çarpımıdır:

- **Kullanılabilirlik** = Çalışma süresi ÷ Planlı süre
- **Performans** = (İş adedi × İdeal çevrim süresi) ÷ Çalışma süresi
- **Kalite** = İyi iş adedi ÷ Toplam iş adedi

Burada **planlı süre**, vardiya süresinden planlı bakım ve planlı molalar çıkarıldıktan sonra kalan süredir. **Çalışma süresi** ise planlı süreden duruşlar çıkarılınca kalan süredir.

Kısa yolu da vardır: **OEE = İyi iş adedi × İdeal çevrim süresi ÷ Planlı süre.** İki yol aynı sonucu vermelidir; vermiyorsa bir sayı yanlış girilmiştir.

### Örnek: reach truck, bir vardiya

Bir reach truck'ın 8 saatlik vardiya verisi:

| Kalem | Değer |
| --- | --- |
| Vardiya süresi | 480 dk |
| Planlı bakım (vardiya başı kontrol dahil) | 30 dk |
| **Planlı süre** | **450 dk** |
| Duruşlar: arıza 40 + akü değişimi 20 | 60 dk |
| **Çalışma süresi** | **390 dk** |
| Kayıtlı küçük duruş (çalışma süresinin içinde; performansı düşürür) | 10 dk |
| İdeal hız (standart rotada palet yerleştirme) | 30 palet/saat → 2 dk/palet |
| Yapılan iş | 160 palet hareketi |
| Hatalı iş (yanlış adres, hasarlı palet) | 4 |

Hesap:

1. **Kullanılabilirlik** = 390 ÷ 450 = **%86,7**
2. **Performans** = 160 × 2 ÷ 390 = 320 ÷ 390 = **%82,1**
3. **Kalite** = 156 ÷ 160 = **%97,5**
4. **OEE** = 0,867 × 0,821 × 0,975 = **%69,3**

Sağlama: 156 iyi iş × 2 dk = 312 dk değerli süre. 312 ÷ 450 = %69,3. Sonuç tutuyor.

Küçük duruş 6 büyük kayıp tablosunda performans kaybıdır, bu yüzden kaydedilmiş olsa da çalışma süresinden düşülmez. Kurumunuz onu duruş sayıyorsa kullanılabilirlik düşer, performans yükselir, OEE aynı kalır; önemli olan her ay aynı kuralı uygulamaktır.

**Kayıp şelalesi.** Aynı vardiya, planlı süreden değerli süreye:

| Basamak | Kayıp | Kalan |
| --- | --- | --- |
| Planlı süre | | 450 dk |
| Duruş (arıza, akü değişimi) | −60 dk | 390 dk |
| Küçük duruş | −10 dk | 380 dk |
| Hız kaybı | −60 dk | 320 dk |
| Hatalı iş (4 palet × 2 dk) | −8 dk | **312 dk değerli süre** |

Şelale, tek bir OEE sayısından daha çok şey söyler. Bu örnekte hız kaybı (60 dk) duruş kadar büyük. Yani ekipman çalışıyor ama ideal hızın altında. Nedeni yavaş mod, uzun yol, adres arama ya da kaydedilmemiş küçük duruşlar olabilir. Bunu bulmak için [zaman etüdü](/tr/rehber/zaman-etudu-nasil-yapilir/) ya da [iş örneklemesi](/tr/rehber/is-orneklemesi-nedir/) yapılabilir.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/makine-durus/nabiz-oee.webp" title="Büyük boyutta aç"><img src="/img/rehber/makine-durus/nabiz-oee.webp" width="780" height="1070" alt="Nabız kayıp ve OEE ekranı: depo OEE yüzde 77,7; kullanılabilirlik 99,7, performans 78,2, kalite 99,6" loading="lazy" decoding="async" /></a>
  <figcaption>Nabız'ın OEE ekranı (deneme alanı, sentetik veri): OEE üç oranın çarpımıdır ve ekran en büyük kaybı düz cümleyle söyler. Bu ekranda başka bir veri var (OEE %77,7); orada da en büyük kayıp duruşta değil, hızda.</figcaption>
</figure>

### Depoda "ideal hız" nasıl belirlenir?

Üretim makinesinin ideal çevrim süresi kataloğunda yazar. Depo ekipmanında ise iş, mesafeye ve raf yüksekliğine göre değişir. Pratik yollar:

- **Standart rota:** Belirli bir mesafe ve yükseklik için ölçülmüş çevrim süresi (örnekteki 2 dk/palet).
- **Görev tipine göre ağırlık:** Yere bırakma 1,5 dk, üst rafa yerleştirme 2,5 dk gibi süreler ayrı ayrı tanımlanır.
- **Sorter ve konveyör:** Üretici kapasitesi (koli/saat) doğrudan kullanılabilir.

Performans %100'ü geçiyorsa ideal hız düşük tanımlanmıştır ya da adet yanlış sayılmıştır. Bu durumda sayıyı %100'e kırpmayın, tanımı düzeltin.

### %85 dünya sınıfı mı?

Sık anılan "%85 dünya sınıfı OEE" Seiichi Nakajima'nın üretim için verdiği bir kıyastır: kullanılabilirlik %90'ın, performans %95'in, kalite %99'un üstünde. (Bazı kaynaklarda kalite %99,9 yazar; kitaptaki eşik %99'dur.) Depo ekipmanında yol gösterici olarak kullanılabilir ama **hedef olarak konmamalıdır.** Kendi ekipmanınızın geçen ayki değerini kıyas almak daha anlamlıdır.

## 4. adım: Pareto ile önceliği bulmak

OEE neyin kaybedildiğini söyler. Pareto ise **nedenini** sıralar. 30 günlük duruş kayıtlarını neden koduna göre toplayıp büyükten küçüğe dizin:

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/makine-durus/nabiz-pareto.webp" title="Büyük boyutta aç"><img src="/img/rehber/makine-durus/nabiz-pareto.webp" width="780" height="925" alt="Nabız Pareto listesi: en çok duruş yaratan arıza türleri ve kümülatif yüzdeleri; ilk sırada hidrolik kaçak yüzde 42" loading="lazy" decoding="async" /></a>
  <figcaption>Nabız'da Pareto (deneme alanı, sentetik veri): ilk iki üç tür, toplam duruşun yarısından fazlasını oluşturur. Bir türe dokununca A3 problem çözme taslağı açılır.</figcaption>
</figure>

Bu örnekte iyileştirme sırası açıktır:

1. **Reach truck'ta hidrolik kaçak (13,2 saat, 4 kez, duruşun %42'si):** Tekrarlayan bir arızadır. Vardiya başı kontrol listesine "hortum ve bağlantıda yağ izi" maddesi eklenir, kaçak arıza olmadan yakalanır.
2. **Sorter'da tray / klape arızası (3,2 saat, 2 kez):** Süresi uzun, sayısı az. Yedek klape stoğu ve değişim talimatı gözden geçirilir.
3. **Forkliftte hidrolik kaçak (2,8 saat, tek arıza):** Aynı kontrol maddesi forkliftlere de eklenir.
4. **Konveyörde bant kayması (2,6 saat, 5 kez):** Süresi kısa ama en sık tekrarlayan tür. Bant gerginliği ayarı bakım planına alınır.

İlk sıra tek başına ikinci sıranın dört katı. Önce o çözülür, sonra Pareto yeniden çizilir.

Her neden için kök neden analizi ([5 Neden](/tr/rehber/5-neden-balik-kilcigi/), balık kılçığı) ve bir A3 sayfası açılabilir. "Diğer" kalemi toplamın %10'unu geçiyorsa neden kodu listesi yetersizdir, yeni kod eklenmelidir.

## MTBF ve MTTR: arızanın sıklığı ve süresi

OEE'nin kullanılabilirlik kısmını iki göstergeye bölmek bakım planlaması için faydalıdır:

- **MTBF (Arızalar Arası Ortalama Süre)** = Toplam çalışma süresi ÷ Arıza sayısı. Arızanın ne sıklıkla geldiğini gösterir; büyümesi iyidir.
- **MTTR (Ortalama Onarım Süresi)** = Toplam onarım süresi ÷ Arıza sayısı. Arızanın ne kadar sürdüğünü gösterir; küçülmesi iyidir.

**Örnek:** Bir reach truck 30 günde 13.500 dk planlı süreye sahip, 6 arıza yaşamış ve onarımlar toplam 240 dk sürmüş.

- MTBF = (13.500 − 240) ÷ 6 = **2.210 dk ≈ 36,8 saat**
- MTTR = 240 ÷ 6 = **40 dk**
- Arıza açısından kullanılabilirlik = MTBF ÷ (MTBF + MTTR) = 2.210 ÷ 2.250 = **%98,2**

MTBF düşükse önleyici bakım ve otonom bakım kontrolleri güçlendirilir. MTTR yüksekse yedek parça stoğu, teknisyenin ulaşma süresi ve arıza tarifinin netliği incelenir. Filo değerinin nasıl hesaplanacağı, MTTR'nin parçalara ayrılması ve bakım aralığının seçimi [MTBF ve MTTR rehberinde](/tr/rehber/mtbf-mttr-hesaplama/).

**İlişkili yöntemler:** Arıza sıklığını ve onarım süresini [MTBF ve MTTR](/tr/rehber/mtbf-mttr-hesaplama/) ile izleyin; hız kaybı istasyonlar arası dengesizlikten geliyorsa [hat dengeleme](/tr/rehber/hat-dengeleme-yamazumi/) yapın. Duruş kayıtlarını [özet tabloyla](/tr/rehber/pivot-tablo-nasil-yapilir/) Pareto'ya çevirin. OEE ve kayıp paylarını Power BI'da ölçü olarak yazmak için [DAX CALCULATE](/tr/rehber/dax-calculate-nasil-kullanilir/) rehberine bakın.

## Sık yapılan hatalar

- **Oranların ortalamasını almak.** Üç vardiyanın OEE'si %60, %70 ve %80 diye ortalaması %70 değildir. Süreler ve adetler toplanır, oran sonra hesaplanır. Uzun vardiya kısa vardiyadan ağır basar.
- **Planlı bakımı duruş saymak.** Planlı bakım planlı süreden çıkarılır. Duruş sayılırsa bakım yapan ekip cezalandırılmış olur ve bakım ertelenir.
- **Yalnız arızayı kaydetmek.** Akü değişimi, sıkışma ve yavaş çalışma kaydedilmezse OEE yüksek görünür ama gerçek kayıp performansta saklanır.
- **Serbest metinle neden yazmak.** Aynı neden farklı yazılınca Pareto dağılır ve en büyük neden küçük görünür.
- **OEE'yi kişi karnesine çevirmek.** OEE ekipmanın ve sürecin göstergesidir. Operatörü puanlamak için kullanılırsa kayıtlar eksik girilmeye başlar.
- **Tek bir sayıyla yetinmek.** %69 OEE tek başına bir şey söylemez. Şelale ve Pareto birlikte okunmalıdır.

## Duruşları telefondan kaydedip analizi otomatik almak

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/makine-durus/nabiz-kayip.webp" width="1440" height="900" alt="Nabız uygulamasının Kayıp ve OEE ekranı: depo OEE yüzde 77,7, kullanılabilirlik, performans ve kalite kartları; yanında 6 büyük kayıp listesi ve Pareto başlangıcı." loading="lazy" decoding="async" />
  <figcaption>Duruş kaydı tutulunca analiz kendiliğinden çıkar: 30 günlük OEE, 6 büyük kayıp ve Pareto (Nabız, sentetik veri).</figcaption>
</figure>

[Nabız](https://nabiz.ysfdurak.com/) depo ekipmanı için bir TPM uygulamasıdır. Operatör ekipmanın QR kodunu okutur, vardiya başı kontrolünü yapar ve duruşu telefondan kaydeder. Kayıp ve OEE ekranı kullanılabilirlik, performans, kalite, kayıp şelalesi, 6 büyük kayıp ve Pareto'yu kendiliğinden hesaplar. Pareto'daki bir nedene dokununca A3 problem çözme taslağı açılır. Demo sentetik veriyle çalışır; ücretsizdir ve kurulum gerektirmez.
