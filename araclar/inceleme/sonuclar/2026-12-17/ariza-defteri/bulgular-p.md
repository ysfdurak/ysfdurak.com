# Arıza Defteri · Reviewer P · bulgular (odak: sayılar)

Ölçüm: 17.12.2026 01:26–01:35 (TR), http://localhost:8401, sürüm 0.3.1. Bütün kayıtlar `arizalar?gun=1100&limit=2000` ile alındı (1442 kayıt), göstergeler Python ile yeniden hesaplandı (`hesap.py`, `b.py`, `c.py`, `e.py`, `u.py`).
**[SAAT]** işaretli bulgular: canlı sunucuda o an açık kayıt yoktu. Uygulamanın kendi klasörümdeki kopyası, yalnız saati kaydırılarak (`saat.cjs`, `an.py`) ayrı kapıda çalıştırıldı. Kaynak kod okunmadı; kopya sonra silindi. Yeniden üretmek için kopya `P/klon` olarak alınır, `python3 an.py 2026-12-11T14:00:00+03:00` çalıştırılır.

Ciddiyet 3: 4 · 2: 11 · 1: 4

## P1 · Süren arıza duruşa ve kullanılabilirliğe hiç girmiyor [SAAT] · 3
- Adımlar: saat 11.12.2026 14:00. RT-03 12:08'den beri arızalı (S-20261211-002, açık). `/v1/ozet?gun=1` ve pano.
- Beklenen: o ana kadarki 112 dk duruş sayılır ya da "süren duruş dahil değil" yazılır.
- Görülen: `gun=1` RT-03 için `acik:1, durusDk:0, kullanilabilirlik:1, mtbfSaat:24`. Makine dururken %100. Panoda 30 günlük satır "3 (+1 açık) · 6,7 sa · %99,1"; 6,7 sa = 400 dk yalnız kapanan kayıtlar. Akış satırında "Açık" yazıyor, ne kadardır açık olduğu yazmıyor. Kayıt ne kadar uzun açık kalırsa kalsın sayı aynı kalır (çıkarım).
- Öneri: açık duruş kaydını `şimdi − başlangıç` ile duruşa ve kullanılabilirliğe kat; MTTR'ye katma. Akışta "Açık · 1 sa 52 dk".

## P2 · MTBF ve kullanılabilirliğin planlı süresi, aynı API'nin planlı süresiyle çelişiyor · 3
- Adımlar: `/v1/uretim?gun=30` içinde ekipman başına `planli_dk` topla; `/v1/ozet?gun=30` ile karşılaştır.
- Beklenen: tek planlı süre.
- Görülen: RT-03 için uretim 31.550 dk = 525,8 sa; ozet 720 sa kullanıyor: (720 − 2,92 bakım − 6,25 duruş) / 2 = 355,4 sa. Uretim süresiyle (525,8 − 6,25) / 2 = 259,8 sa; gösterilen MTBF yaklaşık %37 yüksek. Kullanılabilirlik %99,1 yerine %98,8. SR-01: 24.077 dk = 401 sa, ozet 480 sa kullanıyor.
- Not: bakım sayacı üçüncü bir taban kullanıyor: `periyotSaat` 30 gün için 448 sa.
- Öneri: ozet'in paydası uretim'deki planlı süre olsun; panoda "planlı süre: vardiya × net dakika" yazılsın.

## P3 · Gece yarısını aşan açık arıza yeni günün özetinden düşüyor [SAAT] · 3
- Adımlar: saat 12.12.2026 00:30. RT-03 11.12 22:53'ten beri açık (S-20261211-003). `/v1/ozet?gun=1` ve `/v1/arizalar?acik=1`.
- Beklenen: RT-03 `acik:1`, gece yarısından beri 30 dk duruş.
- Görülen: ozet `arizaSayisi:0, acik:0, durusDk:0, kullanilabilirlik:1`; aynı anda `arizalar?acik=1` 1 kayıt, pano "Şu an açık 1". Dönem yalnız başlangıç saatine bakıyor; duruşun tamamı başladığı güne yazılıyor.
- Öneri: açık sayısını dönemden bağımsız ver; duruşu dönemle kesişen dakika kadar say.

## P4 · `/v1/arizalar` 200 kayıtta sessizce kesiliyor · 3
- Adımlar: `/v1/arizalar?gun=180`, sonra aynısı `&limit=2000`.
- Beklenen: kesildiği yanıtta belli olur (toplam, devamı var).
- Görülen: 180 gün 200 / gerçek 246; 365 gün 200 / 499; 1100 gün 200 / 1442. Yanıtta yalnız `kayitlar` var. 180 günlük yanıtın en eski kaydı 23.07.2026; dönem Haziran'da başlıyor. Bu yanıttan hesap yapan kişi ya da bağlı uygulama eksik sayar.
- Öneri: yanıta `toplam`, `limit`, `devamiVar` ekle.

## P5 · "Son 24 saat arıza" kartı arıza olmayanları da sayıyor · 2
- Adımlar: pano, birinci kart ile Ekipman tablosundaki tanım.
- Beklenen: "Yalnız arıza sayılır: küçük duruş... ayrı gösterilir" tanımı kartta da geçerli.
- Görülen: canlıda "son 7 günde 6"; gerçek arıza 2 (RT-03 ×2), 4'ü küçük duruş (FL-05, ST-02, KV-01, ST-01). [SAAT] 12.12 11:30'da kart 4: 2 arıza + 6 dk koli sıkışması + 4 dk film kopması. Kartın notu yalnız "planlı bakım hariç" diyor.
- Öneri: kart "2 arıza · 4 küçük duruş" yazsın ya da adı "Son 24 saat duruş kaydı" olsun.

## P6 · Pareto toplamı tablodaki duruştan büyük · 2
- Adımlar: `/v1/ozet?gun=30`; Pareto `durusDk` toplamı ile ekipman `durusDk` toplamı.
- Beklenen: "toplam duruş süresine göre" denen liste duruş toplamını verir.
- Görülen: 30 gün 1463 / 1396 dk; fark 67 dk = FL-CAT "Çatal hasarı" (kalite kaybı), tanıma göre duruş değil. 180 günde 8506 / 7761 dk (+%9,6). Kümülatif yüzdeler de bu paydayla hesaplanıyor.
- Öneri: Pareto'dan hız ve kalite kayıplarını çıkar ya da başlığı "kayıp süresine göre" yap.

## P7 · Bugünün henüz yaşanmamış saatleri çalışma süresi sayılıyor · 2
- Adımlar: gece yarısından sonra (01:28) `/v1/ozet?gun=7`, RT-03.
- Beklenen: payda geçen süre.
- Görülen: MTBF 80,9 = (7×24 − 6,25) / 2. Dönemin başından o ana 145,5 saat geçmişti; doğrusu 69,6 sa (%16 fazla). 30 günde 355,4 yerine 344,2 (%3 fazla). [SAAT] 14:00'te `gun=1` MTBF 24 sa.
- Öneri: bugünü `şimdi`ye kadar say ya da dönemi dünle bitir.

## P8 · Süren planlı bakım, "Arıza" sütununda "+1 açık" görünüyor [SAAT] · 2
- Adımlar: saat 16.12.2026 12:00, FL-04 planlı bakımda.
- Beklenen: arıza sütununda bakım görünmez (tanım: "Planlı bakım arıza sayılmaz").
- Görülen: FL-04 satırı "1 (+1 açık)", üstteki kart "Şu an açık 0". 12.12 11:30'da FL-06 "0 (+1 açık)", kart yine 0.
- Öneri: satırda "bakımda" rozeti; `acik` yalnız planlı olmayanları saysın.

## P9 · Bakım sürerken yapılmış sayılıyor; çalışma saati sayacı imkânsız değer veriyor [SAAT + canlı] · 2
- Adımlar: FL-04 bakımı 16.12 09:59–13:56. `/v1/ozet` `bakim` alanı.
- Beklenen: sayaç bakım bitince sıfırdan başlar, geçen süreyi aşamaz.
- Görülen: 16.12 12:00'de (bakım bitmemiş) `sonBakim: 2026-12-16`, panoda "Sonraki 15.01.2027", `bakimdanBeriSaat: 10`. Canlıda 17.12 01:27'de sayaç 30; bakım bitişinden o ana 11,5 saat geçmişti.
- Öneri: son bakımı bitiş saatiyle kaydet; sayacı bitişten bugünkü saate kadar hesapla.

## P10 · Saat periyodu aşılmış ekipman "gecikmede değil" · 2K
- Adımlar: `/v1/ozet?gun=30`, `bakimdanBeriSaat` ile `periyotSaat`.
- Beklenen: iki ölçüden biri geçince uyarı ya da hangisinin esas olduğu yazılı.
- Görülen: FL-01 519/447, RT-03 477/448, KV-01 823/673, KV-03 690/671 saat; dördünde de `gecikmede:false`. Yalnız takvim gecikmesine bakılıyor (ST-02 2 gün). P9'daki sayaç hatası farkın bir kısmını açıklayabilir.
- Öneri: önce P9; sonra "takvim ya da saat, hangisi önce dolarsa" kuralı.

## P11 · `ozet?tip=` belgede var ama uygulanmıyor; tanınmayan süzgeçler sessizce yok sayılıyor · 2
- Adımlar: README'deki `GET /v1/ozet?gun=30&tip=forklift` gibi `tip=sorter`; `tip=YOK`; `ozet?ekipman=RT-03`; `arizalar?acik=abc`.
- Beklenen: süzülmüş sonuç ya da 400.
- Görülen: `ozet?tip=sorter` FL-01'den başlayan listeyi 200 ile döndürüyor; `tip=YOK` ve `ekipman=RT-03` da öyle. `arizalar?kayip=ariza` ilk kayıt olarak planlı bakımı veriyor. `acik=0`, `acik=2`, `acik=abc` süzgeçsiz 10 kayıt. Buna karşılık `gun`, `limit`, `ekipman`, `bas` hataları doğru 400 veriyor.
- Öneri: `tip`'i uygula ya da belgeden çıkar; tanınmayan parametre ve değere 400.

## P12 · Aynı ekipmanda çakışan iki arıza duruşu iki kez sayıyor · 2
- Adımlar: RT-03, 13.11.2026: S-20261113-002 14:11–19:44 (333 dk), S-20261113-003 19:27–20:34 (67 dk), aynı tür.
- Beklenen: makine 14:11–20:34 arası 383 dk durdu.
- Görülen: duruş 400 dk (17 dk iki kez). [SAAT] 11.12 14:00'te panoda RT-03 "6,7 sa" = bu 400 dk. Bütün veride aynı ekipmanda 8 çakışma var; bazıları bakım sırasında arıza (S-20250530-002/003).
- Öneri: aralıkları birleştirerek topla; açık kayıt varken aynı ekipmana ikinci arızayı üretme ya da uyar.

## P13 · Risk etiketi iki kayıtla veriliyor, kayıt sayısı görünmüyor · 2
- Adımlar: pano "Kim çözüyor", Streç makinesi; `/v1/cozenler?gun=7`.
- Beklenen: az kayıtta "veri az" denir.
- Görülen: Streç "Orta" ve %50/%50; `toplam` yalnız 2 onarım. `gun=7` forklift: tek onarım, Murat Kaya %100, `risk:"yuksek"`. Panoda adet yazmıyor.
- Öneri: "2 onarım" adedini yaz; 5 kayıttan azında etiket yerine "veri az".

## P14 · Telefonda tablonun beş sütunu ekran dışında, ipucu yok · 2
- Adımlar: 360 px, Ekipman tablosu.
- Beklenen: bakım gecikmesi ve MTTR kaydırmadan ya da belli bir ipucuyla bulunur.
- Görülen: tablo 761 px, kap 282 px. MTTR, MTBF, Kullanılabilirlik, En sık, Bakım sağda kalıyor; Duruş sütunu "45 d" diye kesik. Ekipman sütunu sabit değil, kaydırınca hangi makine olduğu görünmez. "2 gün gecikmede" rozeti en sağda.
- Öneri: telefonda kart düzeni ya da sabit ilk sütun ve "sağa kaydır" ipucu; Bakım'ı öne al.

## P15 · Bir teknisyen aynı anda iki ya da üç işte · 2K
- Adımlar: kayıtları çözen kişiye göre sırala, çakışan aralıklara bak.
- Beklenen: kişi yükü gerçekçi; "kim çözüyor" payı buna dayanıyor.
- Görülen: ardışık 58 çakışma. Örnek 10.11.2026 Murat Kaya: KV-03 bakım 09:32–11:42, SR-01 bakım 09:37–12:41, FL-05 çatal 09:38–10:27. 27.10.2026 Serkan Aydın aynı saatte üç bakımda. Ayrıca çözen teknisyenin vardiyası 517 kayıtta kaydın vardiyasından farklı.
- Öneri: üretici kişinin doluluğunu ve vardiyasını gözetsin; vardiya dışı çözüm nöbet/çağrı ise belirtilsin.

## P16 · "En sık" sütunu, arızası 0 olan ekipmanda arıza adı veriyor · 1
- Görülen: FL-01 Arıza 0, En sık "Uyarı ışığı / sensör hatası (1)"; bu küçük duruş. CSV başlığı "En sık arıza", aynı satırda "Arıza sayısı 0". FL-06'da iki ayrı kayıptan (adetleri 1-1) biri "en sık" gösteriliyor.
- Öneri: başlık "En sık kayıt"; eşitlikte "–" ya da ikisi.

## P17 · "+2 küçük kayıp" içinde hasar kaydı var · 1
- Görülen: FL-06 "+2 küçük kayıp", duruş 47 dk; ikinci kayıt 67 dk'lık "Çatal hasarı" (Hata ve hasar). Küçük değil, duruşa da girmiyor.
- Öneri: "+2 diğer kayıp" (CSV'deki ad da "Diğer kayıp").

## P18 · Duruş varken "%100,0" · 1
- Görülen: KV-02 15 dk duruş, ST-02 3 dk duruş; ikisi de %100,0 (CSV'de 100). Hesap: KV-02 %99,97.
- Öneri: duruş varsa en çok "%99,9" ya da ">%99,9".

## P19 · Aynı sayfada iki tarih biçimi · 1
- Görülen: Dikkat çekenler "plan: 2026-12-15", tabloda "Sonraki 19.12.2026".
- Öneri: bulgu metninde de 15.12.2026.

## Bakıldı, tutuyor
- Kapalı kayıtlarda süre = bitiş − başlangıç (1442/1442). Takvim günü dönemine göre arıza sayısı, duruş ve MTTR 30 günde tutuyor; hesabımda görülen farklar kayan pencere/takvim günü ayrımından geliyor.
- Kullanılabilirlik %99,8 = 18 ekipmanın ortalaması (0,998). CSV 365 gün, ozet ile birebir aynı.
- "9/9 cuma": RT-03 RT-HID kayıtları 180 günde 9, hepsi cuma; beklenen 9/7 = 1,3. "Murat Kaya %89": 16/18. "ST-02 2 gün gecikme": 16.10 + 60 gün = 15.12, doğru.
- `gun` için 0, −5, abc, 1.5, 99999 → 400; bilinmeyen ekipman → 400; anahtarsız POST → 401.

## Bakılamadı / sorular
- 30 günden eski açık kayıt 30 günlük özetten de düşer mi? P3'ün kuralı bunu düşündürüyor, denenmedi.
- Anahtarlı yazma kapısı (bildir, kapat) denenmedi.
- FL-05 bakımı 14 gün geç yapıldı (13.12), sonraki plan 29.12 (16 gün sonra): plan sabit takvimden mi yürümeli, son bakımdan mı?
