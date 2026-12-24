# Arıza Defteri proje dosyası

Arıza Defteri, depo ekipmanının ortak arıza kaydıdır: Nabız yazar; Nabız ve Nabız Analiz okur. İnsan gözüyle bakılacak yeri süzgeçli panosudur. Demoda verisi her gün üretilen, hikâyeli sentetik kayıtlardır. Kaynaklar: ariza-defteri `docs/PROJE.md`, `docs/API.md`, `docs/KIYAS.md`. Canlı: ariza.ysfdurak.com.

## Bir bakışta

### Arıza Defteri tek ekranda
**Nerede:** ariza.ysfdurak.com
**Ne işe yarar:** Tek süzgeç (dönem, tip, ekipman, vardiya) bütün sayıları birlikte değiştirir: arıza sayısı, duruş, kullanılabilirlik, açık işler, dikkat çekenler, Pareto.
**Ekran:** ariza-defteri/pano.webp | Pano, son 30 gün: açık işler solda, dikkat çekenler sağda
**Sayılar:** Ekipman = 18 (demo); Varsayılan dönem = son 24 saat; Örnek geçmiş = 3 yıl; Bulgu penceresi = 180 gün
**Anahtar:** tek süzgeç, ortak kayıt, pano

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Hangi ekipman, ne zaman, neden durdu, kim çözdü sorularının cevabı birden çok uygulamaya gerekiyordu. Her biri kendi verisini tutsaydı aynı ekipman her yerde farklı görünürdü.
**Alternatifler:** Arızayı Nabız'ın içinde tutmak: Nabız Analiz telefon uygulamasının veritabanına bağlanırdı.
**Dikkat:** Emanet ve Usta aynı kurgusal depoyu anlatır ama kendi verisiyle çalışır, buradan okumaz.
**Anahtar:** tek kaynak, Nabız yazar, Analiz okur

### Kimin için?
**Ne işe yarar:** Yazan insan değil uygulamadır; arıza Nabız'dan telefonla girilir. İnsan panoya bakar: mühendislik yöneticisi sabah "dün ne oldu" der, süreç geliştirmeci en büyük kaybı arar.
**Akış:** Nabız'da etiket "çalışamıyor" → kayıt açılır → teknisyen kapatır → pano ve bulgular güncellenir
**Dikkat:** Kendi kayıt ekranı bilerek yok: aynı arıza iki yerden girilmesin.
**Anahtar:** sabah sorusu, kayıt ekranı yok

### Senin koyduğun kurallar
**Ne işe yarar:** Varsayılan dönem son 24 saat. "Kim çözüyor" hız sıralaması yapmaz: iş yükünü ve düzenli çözen kişi sayısını gösterir. Tanımlar ekranı ayrı iştir; demoda eklenen gece silinir.
**Senin projelerinde:** Kişi başına süre gösterseydik zor arızayı alan deneyimli teknisyen "yavaş" görünürdü.
**Anahtar:** 24 saat, hız sıralaması yok, yedek kişi sayısı

## Çalışma mantığı

### Sentetik veri nasıl canlı görünüyor?
**Nerede:** `src/cekirdek/uretici.js`, `server/store.js`
**Ne işe yarar:** Yarının kayıtları önceden yazılır; API yalnız başlangıç saati gelmiş kaydı gösterir. Bitmemiş arıza "açık" görünür, sonucu gizlidir. Aynı gün hep aynı kayıtları üretir, çünkü tohum tarihten türer.
**Akış:** Tarih → tohum → günün kayıtları → görünürlük kuralı → pano
**Anahtar:** görünürlük kuralı, tarihten tohum, sürekli süreç yok

### Gerçek sıklık dersi
**Ne işe yarar:** İlk veride forklift başına yılda yaklaşık 160 kayıt vardı; sahada bu 5–15'tir. Şişirilmiş veride analiz "bakımı 30 günden 13 güne indir" diyordu, gerçek sıklıkta "30 gün yeterli" çıktı.
**Dikkat:** Deseni göstermek için sıklığı artırmak sonucu tersine çevirir. Gereken daha çok arıza değil, daha uzun geçmiştir. Akünün bitmesi de arıza değildir, şarj planının işidir.
**Anahtar:** yılda 9 kayıt, 3 yıl geçmiş, akü arıza değil

### MTTR, MTBF ve kullanılabilirlik
**Nerede:** `src/cekirdek/analiz.js` → `ekipmanOzeti`
**Ne işe yarar:** MTTR yalnız arızaların onarım süresidir. MTBF = (planlı çalışma − planlı bakım − duruş) / arıza sayısı. Küçük duruş ve ayar arıza sayılmaz. Kullanılabilirlik planlı süreyle ağırlıklıdır.
**Senin projelerinde:** Önceden her kayıt paydaya giriyordu; FL-03'ün MTBF'si 2.147 yerine 716 saat görünüyordu. Standart tanımla yan yana koyunca bulundu.
**Anahtar:** yalnız arıza, EN 13306, ağırlıklı oran

### Dikkat çekenler: bulgu mu, tesadüf mü?
**Ne işe yarar:** "Arızaların %35'i cuma" gibi sabit eşik 90 günlük veride 4 yanlış alarm verdi. Bunun yerine binom testi, bu kadarının tesadüfle çıkma olasılığına bakar. Tekrarlayan arızada da türün kendi sıklığıyla karşılaştırılır.
**Alternatifler:** Sabit eşik (yanlış alarm), yapay zekâ (açıklanamaz, maliyet).
**Senaryo:** RT-03 cuma günleri hidrolikten duruyor. → Sistem bunu söyler ve eylem önerir; nedenini (perşembe yıkaması mı, yoğunluk mu) ekip bulur.
**Anahtar:** binom testi, yanlış alarm, eylem bağlantısı

### Pareto
**Ne işe yarar:** Türleri kaybettirdiği süreye ya da adede göre sıralar; çubuk ve kümülatif çizgi aynı %0–100 ölçeğindedir, %80 çizgisi vardır.
**Dikkat:** Süre ile adet farklı sonuç verir: konveyör sıkışması çoktur ama kısadır, hidrolik azdır ama uzundur.
**Ekran:** ariza-defteri/pareto.webp | Pareto: çubuk türün payı, çizgi birikimli toplam
**Anahtar:** süre ve adet, aynı ölçek, %80

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Node ve SQLite, sürümlü `/v1` API, tek ekran pano, salt okunur MCP. Saatlik zamanlayıcı eksik günleri tamamlar; sunucu bir gece kapansa da açılınca yetişir.
**Alternatifler:** Python/FastAPI (kalıp birliği bozulurdu), sunucunun zamanlayıcısı (ek kurulum adımı).
**Anahtar:** v1 API, kendini tamamlayan zamanlayıcı

### Yetki: kişi değil anahtar
**Nerede:** `server/config.js`
**Ne işe yarar:** Kullanıcıları insanlar değil sistemler olduğu için giriş ekranı yoktur. Her istemcinin ayrı anahtarı vardır; kaydı yalnız açan istemci ya da yönetici kapatır. Silme yoktur, iptal vardır ve izi kalır.
**Senaryo:** Yanlış açılmış arıza MTBF'yi bozuyor. → Yönetici iptal eder: göstergeden düşer ama kim, ne zaman, neden diye kayıtta kalır.
**Anahtar:** istemci anahtarı, iptal silmek değildir

### Tanımlar ekranı
**Nerede:** `web/tanimlar.html`, `src/cekirdek/tanimlar.js`
**Ne işe yarar:** Ekipman, tür, kişi ve tip ekrandan ya da Excel'den eklenir. Kod ve tip sonradan değişmez, kayıt silinmez; yoksa eski arızalar sahipsiz kalır. Üretici donmuş kopyayı okur, böylece örnek veri aynı kalır.
**Senin projelerinde:** Ortak içe aktarma paketine geçerken üç hata çıktı: büyük harfle yazılan "INACTIVE" sessizce aktif sayılıyordu, boş satır hata numarasını kaydırıyordu, uygulama kendi tip dosyasını geri alamıyordu.
**Ekran:** ariza-defteri/tanimlar.webp | Tanımlar: ekipman listesi ve Excel ile al, ver
**Anahtar:** pasife al, kod değişmez, ortak paket

### Kurumun ilk günü
**Nerede:** Tanımlar › Vardiya ve "Geçmiş ve üretim" sekmesi, `src/cekirdek/vardiya.js`, `server/toplu.js`
**Ne işe yarar:** Kurum kendi FL-01'iyle, 07-15-23 vardiyasıyla ve Excel'deki eski arızalarıyla başlar. OEE için iş adedi WMS'ten dosyayla ya da API ile girer. Bir satır hatalıysa dosyanın hiçbiri yazılmaz, hatalı satırların numarası söylenir.
**Dikkat:** Gece yarısını aşan vardiya, saatlerinin çoğunun düştüğü güne yazılır: 23:00–07:00 bittiği güne, 16:00–02:00 başladığı güne.
**Alternatifler:** Doğru satırları yazıp hatalıları atlamak: hangi satırın girdiğini kullanıcı arardı.
**Senaryo:** Aynı geçmiş dosyası yanlışlıkla ikinci kez alındı. → Ekipmanı, türü ve başlangıcı aynı olan kayıtlar atlanır, kaç tane olduğu söylenir; arıza sayısı ikiye katlanmaz.
**Anahtar:** vardiya takvimi, hep ya hiç, çift kayıt yok

## Ürün kararları

### Kişi bilgisi kime görünür?
**Ne işe yarar:** Kurumda "kim çözüyor" kapalı başlar; anahtarsız okumada bildiren ve çözen boş gelir. Yalnız bölümü gizlemek yetmezdi: ham listeden aynı ölçü yeniden hesaplanabilirdi.
**Anahtar:** varsayılan kapalı, ham veriden sızıntı

## Kalite

### Testler ve sınırlar
**Ne işe yarar:** Testler üç farklı 180 günlük dönemde yalnız tasarlanan desenlerin bulunduğunu denetler. Pano, tablo ve Pareto toplamlarının birbirini tuttuğu ayrıca sınanır.
**Dikkat:** İş adedi girilmezse planlı süre kurumda varsayımdır: her vardiya, takvimdeki süresi kadar dolu sayılır. "Gördüm" işareti yalnız o tarayıcıda durur. Tek depo varsayılır; ikinci depoda FL-01 kodu çakışır.
**Senaryo:** Hurdaya ayrılan forklift için "bakım gecikti" uyarısı sürüyor. → Hataydı, düzeldi: pasife alınan ekipmanın bakımı beklenmez, yeniden açılırsa uyarı döner.
**Senaryo:** Mülakatçı "bulgular gerçek mi?" diyor. → Desenleri ben yerleştirdim; test, sistemin onları bulduğunu ve olmayanı bulmadığını gösterir. Gerçek veride eşiklerin yeniden ayarı gerekir.
**Anahtar:** yalnız tasarlanan desen, varsayılan süre, tek depo
