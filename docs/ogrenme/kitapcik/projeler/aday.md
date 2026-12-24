# Aday Atölyesi proje dosyası

Aday Atölyesi, iş başvurusuna hazırlığı tek akışta toplar: hedef, pratik, vaka, geri bildirim, prova. İK tarafında teslimler ölçütle ve dayanakla değerlendirilir. Kaynaklar: aday_atolyesi `docs/PROJE.md`, `docs/MULAKAT.md`, `docs/YUK_TESTI.md`. Canlı: aday.ysfdurak.com.

## Bir bakışta

### Aday Atölyesi tek ekranda
**Nerede:** aday.ysfdurak.com → Çalışma alanım
**Ne işe yarar:** İlk gelen kişiye tek iş gösterir: hedefini belirle. Hedefi olan kişiye sıradaki çalışmayı açar.
**Ekran:** aday/ilk-acilis.webp | İlk açılış: sağda tek adım, altta üç adımlık yol
**Sayılar:** Pozisyon = 20; Rol sorusu = 187 (24 yetkinlik); Vaka = 20 (Word ve Excel dosyalı); Ölçüt seviyesi = 0–3 (tek puan yok)
**Anahtar:** tek adım, 20 pozisyon, 20 vaka

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Aday dağınık çalışır, yazdığı çözüme ya hiç geri bildirim gelmez ya da "iyi olmuş" denir. İK'da teslimler e-postayla dolaşır, aynı çözüm iki kişiden iki ayrı not alır.
**Anahtar:** dağınık hazırlık, boş geri bildirim, kişiye göre not

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Aday plan yapar, soru çözer, vaka teslim eder. Yönetici teslimi bir değerlendiriciye atar. Değerlendirici her ölçüte seviye verir ve dayanağını yazar. Aday geri bildirimle teslimini düzeltir.
**Akış:** Hedef → günlük plan → pratik → vaka teslimi → ölçütlü görüş → düzeltilmiş teslim → prova
**Ekran:** aday/plan.webp | Hazırlık planı: bugünün tek adımı, yanında hedef kartı
**Anahtar:** aday, değerlendirici, yönetici

### Atölyeler
**Ne işe yarar:** Zihin Parkuru sınav pratiğidir, Rol Atölyesi iş kararlarını çalıştırır, Mizaç çalışma tercihlerini sorar. Her biri kendi sayfasında çalışır, ilerlemesi plana yansır.
**Ekran:** aday/zihin-parkuru.webp | Zihin Parkuru: günlük hedef, doğruluk ve sıradaki adım
aday/rol-atolyesi.webp | Rol Atölyesi: 187 senaryo, 24 yetkinlik
**Anahtar:** Zihin Parkuru, Rol Atölyesi, Mizaç

### Vaka neden ayrı bir iş?
**Ne işe yarar:** Test sorusu bilgiyi ölçer, vaka karar vermeyi. Aday kurgusal şirketin belgelerini okur, Word ya da Excel'de çalışır ve kararını savunur.
**Ekran:** aday/vaka-atolyesi.webp | Vaka Atölyesi: 20 vaka, önce kendi yaklaşımını yaz
**Anahtar:** belge okuma, karar, referans çözüm sonra açılır

## Çalışma mantığı

### Günlük plan nasıl kuruluyor?
**Nerede:** `web/core.js` → `tasks`
**Ne işe yarar:** Günlük süren bütçe gibi harcanır. İlk iş girer, sonrakiler kalan dakikaya sığarsa eklenir.
**Senaryo:** Aday günde 30 dakika ayırdı, deneme sınavı 40 dakika. Ne çıkar? → 10 dakikalık yönerge çıkar; deneme için ayrıca zaman ayırması söylenir. Sığmayan iş plana yazılmaz.
**Anahtar:** süre bütçesi, sığan iş, bugünün adımı

### Tek puan neden yok?
**Nerede:** `server/review-model.mjs`
**Ne işe yarar:** Her ölçüt 0 ile 3 arası seviye alır, seviyeler toplanmaz. Aday "hesap doğru, dayanak eksik" bilgisini görür.
**Alternatifler:** Yüz üzerinden puan sıralamayı kolaylaştırırdı ama neyin düzeltileceğini söylemezdi.
**Anahtar:** ölçüt seviyesi, dayanak, toplam yok

### Kalibrasyon
**Nerede:** İK incelemesi → Kalibrasyon
**Ne işe yarar:** İki değerlendirici aynı kurgusal teslimi ayrı ayrı puanlar. Fark ancak ikisi de bitirince açılır ve en çok hangi ölçütten geldiği gösterilir.
**Senaryo:** İki kişi aynı paleti sayıyor, biri 48 biri 52 diyor. Ne yaparsın? → Ortalamasını almazsın, farkın hangi sıradan geldiğine bakarsın. Kalibrasyon da puanı değil ölçütü konuşturur.
**Ekran:** aday/kalibrasyon.webp | Kalibrasyon: aynı teslim, iki değerlendirici, ölçüt ölçüt
**Anahtar:** bağımsız puan, fark kaynağı, ortak ölçek

### Kimse kendi teslimini değerlendiremez
**Nerede:** `server/pilot-service.mjs` → `reviewGate`
**Ne işe yarar:** 19 Aralık 2026 kararı. Yönetici bile kendi teslimine görüş yazamaz. Başkasına atanmış teslimi değerlendirecekse önce kendine atar, atama izi kalır.
**Dikkat:** Denetim sunucudadır. Düğmeyi gizlemek yetmez, isteği elle gönderen biri yine geçerdi.
**Anahtar:** kendi teslimi, önce kendine ata, atama izi

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Cloudflare üzerinde çalışır: istek gelince çalışan program (Worker), veritabanı (D1), dosya deposu (R2). Hazırlık kayıtları tarayıcıda durur, hesaba yalnız sen istersen gider.
**Alternatifler:** Kendi sunucun (VPS): kalıcı kayıt tutulacak gerçek kullanımda daha uygun, demo için bakım yükü. Dosyayı veritabanına gömmek: elendi.
**Anahtar:** Worker, D1, R2, önce tarayıcı

### İki cihaz birbirini neden ezmiyor?
**Nerede:** `web/account-sync.js`, `server/save-guard.mjs`
**Ne işe yarar:** Her kayıtta sürüm numarası var. Cihaz eski numarayla gelirse yazılmaz ve kullanıcıya söylenir. Boş cihaz da dolu hesabın üstüne yazamaz.
**Senaryo:** Aday yeni bilgisayarda giriş yaptı, ekran boş. Kaydet derse telefondaki çalışması gider mi? → Hayır. Sunucu gelen kayıtta çalışma olmadığını görür ve hesaptakini korur.
**Anahtar:** sürüm numarası, boş cihaz, çakışma

### Demo: herkese ayrı alan
**Ne işe yarar:** Her ziyaretçi üç rolü kendi alanında dener. Her gece 03.00'te hepsi silinir.
**Dikkat:** İlk sürümde hesaplar ortaktı, birinin yüklediği dosyayı başkası görebiliyordu. Şimdi yalnız hazır örnek dosya kabul edilir.
**Anahtar:** ayrı alan, hazır dosya, gece silme

## Ürün kararları

### Yapay zekâ neden yok?
**Ne işe yarar:** Aday metni hiçbir modele gitmez, kullanıcı başına ücret oluşmaz. Görüşü insan yazar.
**Alternatifler:** Otomatik yorum daha hızlı olurdu. Karşılığında aday verisi dışarı çıkar ve "neden bu seviye?" sorusuna güvenilir cevap vermek zorlaşırdı.
**Anahtar:** veri dışarı çıkmaz, insan değerlendirir

### Mülakat soruları sayfaları
**Nerede:** aday.ysfdurak.com/mulakat-sorulari
**Ne işe yarar:** 20 pozisyonun her biri için ayrı sayfa vardır: sorulabilecek sorular, güçlü cevabın özellikleri, sık yapılan hata. Aramadan gelen kişi uygulamayı böyle bulur.
**Dikkat:** Sayfalar içerikten üretilir. İçerik değişip sayfa üretilmezse test durur.
**Anahtar:** arama, 20 sayfa, içerikten üretim

### Kör değerlendirme
**Ne işe yarar:** Değerlendirici adayın adı yerine bir kod görür. Kod gizli anahtarla üretilir; e-posta listesi olan biri kimin kim olduğunu hesaplayamaz. Kör ayarda yönetici de teslimi önce kendine atar, geri bildirimi yayımlayana kadar kimliği görmez. Aday, değerlendirme başlamadan teslimini geri çekebilir; dosya silinir, yalnız vaka ve tarih izi kalır.
**Dikkat:** Aday belgenin içine adını yazdıysa silinemez.
**Anahtar:** takma ad, gizli anahtar, yazar bilgisi

## Kalite

### Şıklar cevabı ele veriyor mu?
**Nerede:** `tests/check-kor-cozucu.cjs`
**Ne işe yarar:** Konuyu bilmeyen bir program yalnız şıkların yazılışından cevap tahmin eder. İlk hâlde %83 buluyordu, sorular elden geçince %31'e indi. Rastgele tahmin %25'tir.
**Dikkat:** Bu, sorunun iş başarısını öngördüğünü göstermez. Onun için gerçek aday verisi gerekir.
**Anahtar:** kör çözücü, %83'ten %31'e, sınır %36

### Testler, yük ve sınırlar
**Ne işe yarar:** 56 kontrol betiği var. 1.000 eş zamanlı ziyaretçi denemesinde 9.870 istekte sunucu hatası çıkmadı (8 Aralık 2026, yerel). Kuyruk 1.500 aday ve teslimle denendi.
**Dikkat:** Gerçek adayla pilot yapılmadı. Örnek cevaplar uzman incelemesi bekleyen taslak.
**Senaryo:** Mülakatçı "bunu gerçek işe alımda kullanır mısın?" diyor. → Pilot olarak evet, tek karar aracı olarak hayır. Önce örnek cevapları uzman onaylamalı, sonra gruplar arası fark izlenmeli.
**Anahtar:** 56 betik, 1.000 ziyaretçi, pilot yapılmadı
