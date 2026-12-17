# Arıza Defteri · yeniden denetim (Y)

Sürüm: `claude/tarama-18` @ df824d8, kopya `Y/kod`. Düzeltmeyi yapan ben değilim; depoya dokunulmadı.

**Yöntem**
- `hesap.mjs`: göstergeler ham kayıttan, `analiz.js` kullanılmadan (dakika kümesiyle) yeniden hesaplandı. 60 gün × 10 saat (00:00, 00:30, 03:54, 08:00, 08:01, 12:00, 14:00, 16:00, 20:30, 23:58) × `gun=1/7/30` × 18 ekipman = 32.400 satır. **Fark 0** (yuvarlama payı: süre 1 dk, MTBF 0,2 sa, kullanılabilirlik 0,0011). Anlarda 16 açık arıza ve 20 süren bakım var.
- `uc.mjs`, `kurum.mjs`: uçlar, süzgeçler, gerçek (G-) kayıt, `SENTETIK=false`.
- `ekran.py` (8421): 12.12 00:30 (arıza sürerken), 13.12 10:40 (bakım sürerken), 15.12 08:01 (açık kayıt yok); 1280 TR, 360 TR, 360 EN. 15.12'nin 360 EN metni yarıda kesildi; taşması ölçüldü.
- Deponun testleri 56/56. Ekran testleri 18 denetim, 0 bulgu; 13.12 10:40'ta ayrıca rastgele bölümü, 0 bulgu.

## Düzeltildi denenler

| No | Sonuç | Kanıt |
|---|---|---|
| P1 | Düzelmiş | 12.12 00:30: RT-03 "1 açık kayıt", duruş 11 sa 14 dk, MTTR süreni almıyor; akış "Açık · 1 sa 37 dk" (22:53 → 00:30) |
| P2 | **Kısmen** | Sentetik veride planlı süre `/v1/uretim` + süren vardiya, 32.400 satırda tutuyor. Kurum kurulumunda ve veriden uzun dönemde tutmuyor: N1 |
| P3 | Düzelmiş | 12.12 00:30 `gun=1`: RT-03 `acik:1`, `durusDk:30`. İki gün açık kalan G- kayıtta `gun=1` saat 10:00'da 600 dk |
| P4 | Düzelmiş | 180 gün: `toplam 246`, 200 kayıt, `devamiVar:true`; limit 2000'de 246 ve `false` |
| P5 | Düzelmiş | Kart "2 · ayrıca 0 diğer kayıp · son 7 günde 4 arıza, 3 diğer kayıp". 600 anda kart = ham sayım |
| P6 | Düzelmiş | `durus:true` satırların toplamı = tablo toplamı (bütün anlar); "Çatal hasarı (duruş değil)" |
| P7 | Düzelmiş | Payda şu anda bitiyor (yukarıdaki hesap) |
| P8 | Düzelmiş | 13.12 10:40 FL-05: arıza 0, "Şu an bakımda"; kart "0 · ayrıca 1 ekipman bakımda" |
| P9 | Düzelmiş, yan etkisi var | Bütün anlarda `sonBakim` = son **biten** bakım, sayaç geçen süreyi aşmıyor. Yan etki: N2 |
| P11 | **Kısmen** | `ozet?tip=sorter` yalnız SR-01; `tip=YOK`, `kayip=`, `acik=0` → 400. Beş uç hâlâ yok sayıyor: N4 |
| P12 | Düzelmiş | Çakışan dakika bir kez (dakika kümesiyle aynı) |
| P13 | Düzelmiş | Streç "3 onarım · Veri az" |
| P14 | Düzelmiş | 360 px: sayfa ve tablo taşması 0; kartta bakım adın altında |
| P16, P17, P19 | Düzelmiş | "öne çıkan yok", "+2 diğer kayıp", "plan: 29.11.2026" |
| P18 | Düzelmiş | 32.400 satırda duruşu olup %100 görünen yok |
| Dil önbelleği | Düzelmiş | Aynı dakikada EN, sonra TR istek: cümleler kendi dilinde |

## Nabız (tüketici)
- Nabız'ın testleri kopyada: kendi örnek verisiyle 85/85, aynı dosyalar **bu sürümün** yanıtlarıyla yeniden üretilince de 85/85.
- Nabız'ın gerçek istemcisi bu sürüme bağlandı (12.12 00:30, 13.12 10:40, 11.12 14:00): kayıp, bakım, ekipman kartı, A3, arıza aç/kapat çalışıyor; 400 alan istek yok.
- 11.12 14:00'te süren arızanın 112 dakikası Nabız'da "OEE dışı duruş"a düşüyor, tanımına uygun.
- Nabız Analiz'in kodundaki parametreler (`gun`, `ekipman`, `limit`) geçerli; testleri koşturulmadı.

## Yeni bulgular

### N1 · Kurum kurulumunda planlı süre sentetik üreticiden geliyor · ciddiyet 2
- **Adım:** `SENTETIK=false` (kurulum kitinin varsayılanı), boş veritabanı, 16.12 09:00'da FL-02'ye bir G- arıza. 12:00'de `/v1/ozet?ekipman=FL-02`.
- **Görülen:** `planliDk 32156` (panoda "536 sa planlı"), MTBF 532,9 sa, %99,4. `/v1/uretim` 0 satır. Sayı `kullanimDk`'dan, yani demo senaryosunun doluluk, sezon ve rastgele oynamasından geliyor.
- **Aynı kök, sentetik veriyle:** 200 günlük veride `gun=365` → özet 325.331 dk, uretim 184.475 dk; MTBF 303,7 yerine 539,1. Varsayılan `GECMIS_GUN=1095` ile görünmez.
- **Beklenen:** API.md'nin dediği gibi `/v1/uretim` ile aynı süre; üretim verisi yoksa "planlı süre bilinmiyor" ya da açıkça yazılan bir varsayım.
- Eski sürüm de varsayım kullanıyordu (vardiya × 8 saat). Yeni olan: kurumun gerçek verisine uydurma kullanım karışması ve ekranda kesin sayı gibi yazılması.

### N2 · Süren bakım aynı ekranda "gecikmede" diye de uyarılıyor · ciddiyet 2
- **Adım:** 13.12.2026 10:40, pano (FL-05 bakımı 10:12–11:29).
- **Görülen:** Tabloda "Şu an bakımda"; "Dikkat çekenler"de "Forklift 5: planlı bakım 14 gündür gecikmede". 200 günde geciken 26 bakımın hepsinde böyle (toplam 104 bakım). CSV'de "Bakım gecikmede" evet, bakımda olduğunu söyleyen sütun yok. Nabız'ın bakım tablosu da "gecikti" diyor.
- **Beklenen:** Bakım sürerken uyarı düşer ya da "gecikmişti, şu an yapılıyor" yazar. P9 düzeltmesiyle geldi: önceden bakım günü baştan yapılmış sayılıyordu.

### N3 · Gerçek bakım kaydı bakım durumunu değiştirmiyor · ciddiyet 2, eski
- **Adım:** 10.12, FL-05 11 gün gecikmede; G- planlı bakım 08:00'de açıldı, 09:30'da kapatıldı.
- **Görülen:** `sonBakim 2026-10-30`, `gecikmeGun 11` aynen kaldı; panoda uyarı sürüyor. Son bakım günü her zaman senaryo takviminden geliyor; kurumda geciken bakım uyarısı kayıtla kapatılamaz.
- **Beklenen:** Son biten planlı bakım kaydı, kaynağı ne olursa olsun, son bakım sayılır.

### N4 · Tanınmayan parametre beş uçta hâlâ yok sayılıyor · ciddiyet 1
- **Görülen:** `/v1/ekipman?tip=sorter` 18 ekipmanın hepsini 200 ile verir; `/v1/pano?gun=7`, `/v1/durum?x=1`, `/v1/ana-veriler?tip=x`, `/v1/arizalar/{id}?x=1` de 200. `arizalar?gun=abc&bas=2026-12-01` geçersiz `gun`'u söylemeden atar; `bas` > `bit` boş liste verir.
- **Beklenen:** API.md "tanınmayan parametre 400" diyor: hepsinde uygulanmalı ya da belge daraltılmalı.

### N5 · Pareto adedi ile arıza sayısı farklı tanımda · ciddiyet 1
- **Adım:** 12.12 00:30, `/v1/ozet?gun=1&ekipman=RT-03`.
- **Görülen:** `arizaSayisi 0`, Pareto'da aynı arıza 1 kez. Pareto önceden başlayıp dönemde süreni de sayıyor; belgede yalnız `arizaSayisi`'nin tanımı var.
- **Beklenen:** Aynı tanım ya da belgede bir cümle.

### N6 · Küçükler · ciddiyet 1
- Dönemin tek kaydı o dakika başladıysa Pareto `pay` ve `kumulatif` `null` döner; `kayiplar`'da `adet 1, durusDk 0`. Koda göre pano o tür için "kayıt yok" der (dakikaya bakıyor, adede değil); ekranda denenmedi.
- Arıza sürerken bakım başlarsa ortak dakika hem bakım olarak planlı süreden düşer hem duruş sayılır (S-20261016-001 / -002, 23 dk). Koddan çıkarım; `/v1/uretim` de aynı yöntemde. 400 günde 1 örnek.
- İngilizcede "1 open records".
- Eski: `?lang=en` CSV'de "MTTR (dk)", "hayır" ve arıza adları Türkçe.

## Bakılmadı
Koyu tema, MCP kapısı (yalnız kodu okundu), yük testi, sunucu saat başı üretim yaparken pano.
