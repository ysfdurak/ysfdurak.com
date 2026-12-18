# Arıza Defteri · düzeltmeler (dal claude/tarama-18, push edilmedi)

Testler `tests/gosterge.test.js` (18 test, sabit saat; düzeltme öncesi kodda 18'i de kırmızı. Bir kısmı yeni alan adına da baktığı için yalnız adın yokluğundan da kızarır: kart ayrımı, kesilen liste, veriAz, eşit adet, çalışılmayan vardiya). Ekran testleri `tests/ekran/ekran.json`: düzeltilmemiş sürümde 18 denetimde 14 bulgu (`ekran-eski.txt`), düzeltilmişte 0. P5'in ve P1'in akış yarısı yeni metni aradığı için eski sürümde metin yokluğundan da kızarır.

| No | Sonuç | Test |
|---|---|---|
| P1 | Düzeltildi: süren arıza şu ana kadar duruşta ve kullanılabilirlikte; MTTR'ye girmez; akışta "Açık · 1 sa 37 dk" | süren arıza şu ana kadar…; ekran P1 |
| P2 | Düzeltildi: planlı süre = `/v1/uretim` planli_dk + süren vardiyanın geçen kısmı; panoda "531 sa planlı" | planlı süre /v1/uretim ile aynı; ekran P2 |
| P3 | Düzeltildi: açık sayısı dönemden bağımsız, duruş döneme düşen dakika. 30 günden eski açık kayıt da düşmez (rapordaki açık soru: evet, düşüyordu) | gece yarısını aşan…, çok eski açık kayıt…; ekran P3 |
| P4 | Düzeltildi: `toplam`, `limit`, `devamiVar` | kesilen liste belli olur; ekran P4 |
| P5 | Düzeltildi: kart yalnız arızayı sayar, diğer kayıp yanında | 24 saat kartı…; ekran P5 |
| P6 | Metinle + alan: Pareto kayıp süresine göre; hız/kalite satırı `durus:false`, ekranda "(duruş değil)". Duruş satırları = tablo toplamı | Pareto'nun duruş satırları…; ekran P6 + rastgele |
| P7 | Düzeltildi: payda şu anda biter | henüz yaşanmamış saat… |
| P8 | Düzeltildi: `acik` bakımı saymaz, `bakimda` alanı, "Şu an bakımda" rozeti | süren planlı bakım… |
| P9 | Düzeltildi: bakım bitince yapılmış sayılır, sayaç bitişten şimdiye. Aynı yerde "0 gün gecikmede" de çıkabiliyordu, düzeltildi | bakım bitmeden…, bakım gecikmesi… |
| P10 | Bırakıldı (K) | – |
| P11 | Düzeltildi: `tip` ve `ekipman` uygulanır; tanınmayan parametre/değer 400 | ozet tip ve ekipman…; ekran P11 + rastgele |
| P12 | Düzeltildi: çakışan dakika bir kez. Üretici değiştirilmedi (veri kuralı) | çakışan iki arıza… |
| P13 | Düzeltildi: "N onarım"; 5'ten azında "Veri az" (`veriAz`) | az onarımda…; ekran P13 |
| P14 | Düzeltildi: telefonda kart düzeni, bakım adın altında | ekran P14 |
| P15 | Bırakıldı (K) | – |
| P16 | Düzeltildi: "En sık kayıt"; eşitlikte "öne çıkan yok", CSV'de boş | eşit adette… |
| P17 | Metinle: "+2 diğer kayıp" | – |
| P18 | Düzeltildi: duruş varken en çok %99,9 | duruş varken…; ekran P18 |
| P19 | Düzeltildi: bulgu cümlesinde 15.12.2026 | bulgu cümlesi…; ekran P19 |

**Taramada yoktu, bulundu:** pano önbelleği dili ayırmıyordu. İngilizce istekten sonraki bir dakikada Türkçe ekranın bulgu cümleleri İngilizce geliyordu (8401'de üretildi). Test: bulgu cümlesi…

**Göz raporundan yapılan:** 1, 3, 6, 7, 8, 9, 13; 11'in metin kısmı (Pareto başlığı, payların toplamı %100, "kalan N türde kayıt yok"); 14 (API satırı "Geliştirici bilgisi" altında, asılı "·" kalktı). Kullanıcıya bırakılan: 2, 4, 5, 10, 12.

## Tüketiciye etkisi
Alan silinmedi, adı değişmedi. Nabız, Emanet ve Nabız Analiz kopyaları yalnız okundu, testleri koşturulmadı; Emanet ve Usta kodunda `/v1` çağrısı bulunmadı.
- `/v1/ozet` (Nabız okur): `durusDk` süren arızayı içerir, çakışanı bir kez sayar; `mtbfSaat` yaklaşık dörtte bir küçülür; `acik` planlı bakımı saymaz; `bakim.sonBakim`/`bakimdanBeriSaat` bakım bitince değişir. Pareto ve `kayiplar` süren kaydı da içerir.
- `/v1/bulgular` (Nabız okur): `metin` içindeki tarih GG.AA.YYYY oldu.
- Tanınmayan parametre artık 400. Nabız'ın ve Nabız Analiz'in gönderdikleri (gun, limit, ekipman, tur) testte geçiyor.
- `arizalar?acik=1` dönemsiz istenirse 7 gün değil bütün açıklar döner; koddaki tüketiciler kullanmıyor.

## Kullanıcıya
1. (P10) Bakım uyarısı takvimle mi, çalışma saatiyle mi, hangisi önce dolarsa mı verilsin?
2. (Göz 2) 75 dk süren, teknisyen gerektiren kayıt "küçük duruş" sayılıyor. Süre eşiği (ör. 10 dk) konsun mu?
3. (P15) Üretici teknisyenin doluluğunu ve vardiyasını gözetsin mi? Geçmiş veri değişir, Nabız Analiz sonuçları da.
4. (Göz 4, 10) "Dikkat çekenler" kartların hemen altına alınsın mı; kullanılabilirlik kartı "en çok duran ekipman" olsun mu?
5. (Göz 5, 12) Panoda "arıza nereden bildirilir" cümlesi ve ekipman kodundan o ekipmanın kayıtlarına geçiş istenir mi?

## Hata defteri adayları
1. **Süren kayıt toplamda yoktu.** Ne oldu: makine dururken kullanılabilirlik %100 göründü. Kök neden: toplam yalnız kapanan kaydı alıyordu. Düzeltme: süren kayıt şu ana kadar sayılır. Kural: süre toplayan her gösterge süren kaydı ve dönem sınırını hesaba katar. Koruma: gosterge.test.js + sabit saatli ekran testi.
2. **Aynı kavramın iki paydası.** Ne oldu: MTBF yaklaşık %37 yüksekti. Kök neden: özet vardiya × 8 saat, üretim ucu gerçek kullanım alıyordu. Düzeltme: tek planlı süre. Kural: bir büyüklük iki uçta varsa eşitliği testle bağlanır. Koruma: "planlı süre /v1/uretim ile aynı".
3. **Önbellek dili ayırmıyordu.** Ne oldu: Türkçe ekrana İngilizce cümle geldi. Kök neden: önbellek anahtarında dil yoktu. Düzeltme: dil başına kayıt. Kural: sunucuda cümle kuran yanıtın önbellek anahtarında dil bulunur. Koruma: "pano önbelleği dilleri karıştırmaz"; öteki depolarda aranmalı.
4. **Sessizce kesilen liste ve yok sayılan süzgeç.** Ne oldu: 246 kaydın 200'ü döndü, `tip=sorter` bütün ekipmanı verdi. Kök neden: API sınırı ve tanımadığı parametreyi bildirmiyordu. Düzeltme: `toplam`/`devamiVar` ve 400. Kural: API kesiyorsa söyler, tanımadığını reddeder. Koruma: gosterge.test.js.
5. **Gerçek saatte koşan test süren olayı görmez.** Ne oldu: testler yeşilken süren arıza hataları kaldı. Kök neden: test anında açık kayıt yoktu. Düzeltme: arızanın sürdüğü sabit an. Kural: zamana bağlı uygulamanın ekran testi olay sürerken koşar. Koruma: tests/ekran/sunucu.js.

Araç notu: ekran aracının `dil` bölümü "9/9 tanesi" ile "9 of 9"u ve "1.0.0"ı farklı sayar; ayarda yoksayıldı, araç değiştirilmedi.

# Yeniden denetim (Y) sonrası

Yedi yeni test (`tests/gosterge.test.js`, "Yeniden denetim" bölümü) düzeltmeden önce kırmızıydı. Sonra: `npm test` 63/63, ekran testleri 18 denetimde 0 bulgu, duman testi, çeviri ve durum denetimi, `tara.py` temiz. Ekran testi aracının kopyası ysfdurak.com'daki son hâliyle zaten aynıydı. `SENTETIK=false` sunucusu tarayıcıda ayrıca açıldı (TR 1280, EN 390).

| No | Sonuç | Test |
|---|---|---|
| N1 | Düzeltildi: üretim verisi olan günde planlı süre `/v1/uretim`; üretici açıkken verisi olmayan gün 0; `SENTETIK=false` ise açıkça yazılan varsayım (vardiya başına 8 saat, `planliKaynak: "varsayim"`, "720 sa (varsayım)" ve açıklama satırı). Aynı kök: kurumda demonun bakım takvimi de uydurma son bakım ve gecikme uyarısı üretiyordu; artık kayıt yokken "Bakım kaydı yok". "Örnek veri" rozeti kurumda görünmez | üretim verisi olmayan kurulumda…; veriden uzun dönemde… |
| N2 | Düzeltildi: bakım sürerken `gecikmede:false`, uyarı düşer; CSV'ye "Şu an bakımda" sütunu | bakım sürerken "gecikmede" denmez |
| N3 | Düzeltildi: son biten gerçek planlı bakım son bakım sayılır; sonraki plan = bakım günü + periyot | gerçek planlı bakım kapatılınca…; kurumda bakım takvimi… |
| N4 | Düzeltildi: beş uç da 400; `bas` varken hatalı `gun` ve `bas` > `bit` 400. Geçerli `gun` ile `bas` birlikteyse `bas` geçerli, API.md'de yazıyor | parametresi olmayan uçlar… |
| N5 | Belgeyle: API.md'de Pareto `adet` tanımı | – |
| N6 | Pay `null` → 0, sıfır dakikalık kayıt "kayıt yok" sayılmaz, İngilizce tekil/çoğul, `?lang=en` CSV İngilizce: düzeltildi. Arıza sürerken başlayan bakımın ortak dakikası (400 günde 1) bırakıldı: `/v1/uretim` de aynı yöntemde, yalnız özeti değiştirmek ikisini ayırırdı | o dakika başlayan tek kayıt… (ilk madde) |

**Tüketiciye etkisi (ek):** `SENTETIK=false` kurulumda `bakim.sonBakim`, `sonrakiPlan`, `bakimdanBeriSaat` ilk bakım kaydına kadar `null`. Nabız'ın kodu okundu: "–" gösterir ve "normal" sayar; bu hâliyle koşturulmadı. Bakım sürerken Nabız'da durum "gecikti" yerine "yaklaşıyor" olur. Parametresiz uçlara tanınmayan parametre artık 400.

**Bilinen sınır:** sonradan `SENTETIK=false` yapılan kurulumda eski örnek kayıtlar ve örnek kullanım dönem içinde kaldıkça hesaba girer; kurum temiz veritabanıyla başlamalı.

## Kullanıcıya (ek, ürün kararı)
6. Kurumda planlı süre varsayımı (vardiya başına 8 saat) kalsın mı, yoksa ekipman başına günlük çalışma saati ayarı mı eklensin?
7. Gerçek bakımdan sonraki plan bakım gününden mi (şimdiki), sabit takvimden mi yürüsün? Örnek veri sabit takvimden yürüyor.

## Hata defteri adayı (1. turdakilerden 2. maddeyle birleştirilebilir)
**Demo varsayımı kurumun gerçek verisine karıştı.** Ne oldu: `SENTETIK=false` iken planlı süre ve bakım gecikmesi demo üreticisinden geldi. Kök neden: gösterge kodu üretici fonksiyonunu verinin var olup olmadığına bakmadan çağırıyordu. Düzeltme: üretici kapalıysa açık varsayım ya da "kayıt yok". Kural: demo üreticisi olan her projede göstergeler boş veritabanı ve üretici kapalıyken de denenir. Koruma: "üretim verisi olmayan kurulumda…" testi.
