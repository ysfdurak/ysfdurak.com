# Nabız proje dosyası

Nabız, depo ekipmanı için telefonda çalışan bir TPM (toplam üretken bakım) uygulamasıdır: operatör vardiya başında QR okutup kısa bir kontrol yapar, gördüğü sorunu etiketler, teknisyen kapatır, mühendislik yöneticisi gecikeni izler. Kaynaklar: nabiz `docs/PROJE.md`, `docs/kararlar.md`, `docs/KIYAS.md`. Canlı: nabiz.ysfdurak.com (her ziyaretçiye 72 saatlik ayrı deneme alanı, veri sentetik).

## Bir bakışta

### Nabız tek ekranda
**Nerede:** nabiz.ysfdurak.com → Özet
**Ne işe yarar:** Özet ekranı üç soruya cevap verir: kontroller yapılıyor mu, hangi etiket gecikti, ekipman duruyor mu. Beş sekme var: Ekipman, Etiket, Kayıp, Bakım, Özet.
**Ekran:** nabiz/ozet.webp | Mühendislik yöneticisinin özeti: uyum, geciken etiketler, duran ekipman
nabiz/ekipman-tel.webp | Telefonda açılış: ekipman listesi ve bu vardiyanın kontrol durumu
**Sayılar:** Kontrol = 4–6 madde (1–2 dakika); Kırmızı etiket hedefi = 3 gün (duran ekipman 1 gün, emniyet aynı gün); Beyaz etiket hedefi = 7 gün; Deneme alanı = 72 saat
**Anahtar:** vardiya başı kontrol, kırmızı ve beyaz etiket, geciken, özet

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** TPM'in ilk adımı otonom bakımdır: operatör kendi ekipmanının temel durumunu kendisi izler. Kâğıtta form kaybolur, etiketin bakım ekibine ulaşıp ulaşmadığı bilinmez, kontrolün yapılmadığı ay sonunda anlaşılır.
**Senin projelerinde:** Saha kısıtı tasarımı belirledi: personel işten uzun süre çekilemez. Bu yüzden iki büyük düğme (Tamam, Sorun var) ve en çok altı madde var.
**Anahtar:** otonom bakım, kâğıt form kaybolur, işten çekilemeyen personel

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Operatör kontrol yapar ve etiket açar; teknisyen kırmızı etiketi üstlenir ve kapatır; mühendislik yöneticisi sorumlu atar, çözümü onaylar, kontrol listelerini yönetir.
**Akış:** QR okut → kontrol (Tamam / Sorun var) → etiket ve fotoğraf → teknisyen üstlenir → müdahale ya da beklemede → açan kişi onaylar → kapalı
**Ekran:** nabiz/kart-tel.webp | Ekipman kartı: bu vardiyanın kontrolü ve açık etiketler
nabiz/kontrol-tel.webp | Vardiya kontrolü: her madde için iki düğme
**Anahtar:** operatör, teknisyen, mühendislik yöneticisi, QR

### Kırmızı mı, beyaz mı?
**Nerede:** `src/cekirdek/kurallar.js`
**Ne işe yarar:** Beyaz etiketi operatör kendisi giderir (temizlik, gevşek vida); kırmızı bakım ekibine gider. Emniyet maddesinde (fren, çatal, acil stop) renk seçtirilmez: etiket kırmızı açılır, ekipman duruyor sayılır, hedef aynı gündür.
**Senaryo:** Operatör acil stopu bozuk buldu ama "beyaz" demek istiyor. → Uygulama izin vermez; sunucu da aynı kuralı uygular, çünkü ekranda gizlemek yetmez.
**Ekran:** nabiz/etiketler.webp | Etiket listesi: sorumlusu, hedefi ve kaç gün geciktiği her satırda
**Anahtar:** beyaz operatör, kırmızı bakım, emniyet aynı gün, sunucu kuralı

### Senin koyduğun kurallar
**Ne işe yarar:** Başkasına atanmış işi başka teknisyen kapatamaz ya da üzerine alamaz. Çözüm onaysız kapanmaz; reddedilirse Arıza Defteri'ndeki aynı arıza yeniden açılır, duruş kaybolmaz. "Hepsini tamam işaretle" düğmesi yoktur. Kişi bazlı ölçüleri yalnız mühendislik yöneticisi görür.
**Senin projelerinde:** Bunların çoğu 17 Aralık 2026'daki kendi telefon denemenden çıktı: 16 madde, beş ayrı düzeltme paketi. Rol yapısını 19 Aralık'ta düzelttin: vardiya amiri idari hattadır, etiketi mühendislik yöneticisi yönetir.
**Anahtar:** yalnız sorumlu kapatır, onay ve ret, toplu işaretleme yok, rol düzeltmesi

## Çalışma mantığı

### Etiketin aşamaları ve süreler
**Nerede:** `kurallar.js` → `ASAMALAR`, `asamaSureleri`
**Ne işe yarar:** Yalnız "açık / kapalı" olsaydı işin beklediği mi, yapıldığı mı görünmezdi. Aşamalar ayrı süre verir: açılıştan müdahaleye bekleme, müdahalede geçen iş, beklemede geçen ve nedeni (parça, dış servis, ekipman boşalmadı).
**Akış:** Açık → Atandı → Müdahalede → Beklemede (nedeniyle) → Onay bekliyor → Kapalı
**Dikkat:** Beklemenin nedeni zorunludur; "en çok neyi bekliyoruz" raporu buradan çıkar.
**Anahtar:** altı aşama, bekleme nedeni zorunlu, iş süresi ayrı

### Kontrol uyumu nasıl hesaplanır?
**Nerede:** `kurallar.js` → `kontrolUyumu`, `kontrolVardiyasi`
**Ne işe yarar:** Payda, ekipmanın çalıştığı ve başlamış vardiyaların sayısıdır; pay, kontrolü yapılmış olanlar. Henüz başlamamış vardiya eksik sayılmaz. Vardiyadan en çok 15 dakika önce başlayan devir kontrolü gelen vardiyaya yazılır.
**Dikkat:** Madde başına 6 saniyeden kısa süren kontrol "hızlı kontrol" diye ayrılır: bakılmadan işaretlenmiş olabilir. Ceza değil, konuşma konusudur. 6 saniye bir varsayımdır, sahada ölçülmedi.
**Anahtar:** ekipman × vardiya, başlamamış vardiya sayılmaz, 15 dakika devir, hızlı kontrol

### OEE ve kayıplar
**Nerede:** `src/cekirdek/oee.js`
**Ne işe yarar:** OEE = kullanılabilirlik × performans × kalite. Birden çok ekipmanı toplarken oranların ortalaması alınmaz: süreler ve adetler toplanır, oran sonra hesaplanır. Yoksa az çalışan ekipman sonucu çok etkiler.
**Dikkat:** Performans kısmı demoda sentetiktir; gerçek depoda WMS hareketlerinden gelmelidir. Hesap, Vorne'un yayımlanmış örneğiyle (%74,79) aynı çıkar.
**Ekran:** nabiz/kayip.webp | Kayıp ekranı: sonuç cümlesi üstte, ayrıntı altta
**Anahtar:** süreyi topla sonra böl, altı büyük kayıp, referans örnek

### Bakım: takvim, sayaç ve 7 adım
**Nerede:** `src/cekirdek/bakim.js`, `olgunluk.js`
**Ne işe yarar:** Üç durum ayrı gösterilir: takvime göre gecikti (şirket kuralı), önerilen aralığı aştı (veri daha sık diyor), yaklaşıyor. İkisini tek "gecikti"de toplamak uyarı körlüğü yaratırdı. Otonom bakımın 7 adımı beyanla değil kayıtla geçilir; ölçülemeyen adımda yüzde uydurulmaz, "ölçülmüyor" yazar.
**Ekran:** nabiz/bakim.webp | Bakım takvimi: geciken ve yaklaşan bakımlar
**Anahtar:** kural ile öneri ayrı, kanıtla geçilen adım, uyarı körlüğü

### "Yok" ile "bilinmiyor" ayrı söylenir
**Nerede:** Bakım ve Etiket ekranları; `bakim.js`, `servis.etiketler`
**Ne işe yarar:** Hiç bakım kaydı olmayan ekipmanda gecikme hesaplanamaz; ekran "geciken yok" değil "bilinmiyor" der ve ilk bakımın nereden girileceğini söyler. Etiket listesi 200 satırda kesilirse "200 / 432 etiket gösteriliyor" yazar, devamı düğmeyle gelir. Excel çıktısı hep bütün satırları verir.
**Senin projelerinde:** İkisi de 24 Aralık 2026 denetiminde çıktı. Demoda görünmüyordu, çünkü demoda bakım geçmişi doludur ve etiket sayısı azdır.
**Senaryo:** Yeni kurulan depoda yönetici Bakım ekranına bakıyor. → "Bakımların gecikip gecikmediği bilinmiyor" yazar; teknisyen kartta "Planlı bakım yapıldı" dedikçe takvim işlemeye başlar.
**Anahtar:** boş veri iyi haber değildir, toplamı söyle, Excel'de hepsi

## Mimari ve teknoloji

### Üç servis: Nabız, Arıza Defteri, Nabız Analiz
**Ne işe yarar:** Nabız telefon arayüzü ve etiketleri tutar; gerçek arızayı ve ana veriyi (ekipman, kişi, tür) Arıza Defteri'nden alır; bakım aralığı hesabını Python servisi Nabız Analiz yapar. Bir servis düşerse Nabız son okuduğu veriyle açılır. Kurumda hiç okunmadıysa liste boş gelir; Arıza Defteri adresi zorunludur.
**Akış:** Etiket "çalışamıyor" → giden kutusu → Arıza Defteri kaydı → etiket kapanınca kayıt da kapanır
**Alternatifler:** Tek büyük uygulama: Nabız Analiz (Python) aynı arıza verisini okur, telefon uygulamasının veritabanına bağlanması gerekirdi. Etiketi Pusula'ya iş olarak göndermek: ilk sürümde vardı, aynı iş iki yerde kapandığı için kaldırıldı.
**Anahtar:** tek kaynak, giden kutusu, çift kayıt israfı

### Neden giden kutusu ve bağlantısız kontrol?
**Nerede:** `server/entegrasyon.js`, `web/app.js`
**Ne işe yarar:** Karşı servis kapalıysa etiket kaybolmaz: gönderilecek kayıt veritabanında sırada bekler, cevap gelene kadar en çok 60 dakika arayla yeniden denenir. Yalnız Arıza Defteri'nin reddettiği kayıt "hata" kalır. Telefonda bağlantı yoksa kontrol telefonda saklanır; aynı kayıt iki kez giderse sunucu `istemciId` ile tanır ve ilkini döner.
**Alternatifler:** Anında çağrı (kullanıcı bekler, hata olursa kaybolur), bellekte kuyruk (sunucu yeniden başlayınca silinir).
**Senaryo:** Operatör yüksek raf arasında bağlantısız kaldı, iki kez Kaydet'e bastı. → Telefonda tek kayıt bekler, bağlantı gelince bir kez yazılır; saat kontrolün bittiği andır.
**Anahtar:** giden kutusu, istemciId, tekrar güvenli gönderim

### Neden Node, SQLite ve düz JavaScript?
**Ne işe yarar:** Kardeş projelerle aynı kalıp: derleme adımı yok, veritabanı paketi yok, tek konteyner. Arayüzde her metin `textContent` ile yazılır, böylece kullanıcı metni kod olarak çalışamaz.
**Alternatifler:** React (bu ekran sayısı için gereksiz derleme), PostgreSQL (tek süreçli küçük yazma yükünde gereksiz).
**Dikkat:** Çok sunucuya bölmek gerekirse SQLite yetmez; o gün PostgreSQL'e geçilir.
**Anahtar:** aynı kalıp, derleme yok, tek dosya veritabanı

### Kurumda tek kurulum: bakım seti
**Nerede:** `kurulum/bakim-seti/kur.sh`
**Ne işe yarar:** Üç uygulamayı tek komutla kurar, anahtarları kendisi üretir ve Nabız'ın öteki ikisine ulaştığını dener. Kurum kendi kodlarını (FRK-12 gibi), arıza türlerini ve vardiya saatlerini Arıza Defteri'nin Tanımlar ekranından girer; Nabız oradan alır.
**Alternatifler:** Üç ayrı kurulum kılavuzu: anahtarlar elle eşleştirilir, biri yanlışsa arıza deftere düşmez ve kimse fark etmez.
**Dikkat:** Kontrol maddesinin hazır arıza türü kurumda yoksa uygulama türü sorar. Emniyet etiketi türsüz de açılır; türü bakım ekibi sonra seçer.
**Anahtar:** tek komut, kendi kodların, tür sorulur

## Ürün kararları

### Giriş: neden PIN?
**Nerede:** `GIRIS=kisi`, `server/pin.js`
**Ne işe yarar:** Kurumda herkes kişi kodu ve PIN'le girer, kayıt oturumdaki kişiye yazılır. Depo telefonları paylaşılır ve operatörlerin çoğunun kurumsal e-postası yoktur; bu yüzden ilk seçenek SSO değil PIN oldu.
**Dikkat:** Aynı ağdan çok yanlış PIN gelince doğru PIN yine girer; yoksa tek kişinin yanlışları bütün depoyu kilitlerdi.
**Anahtar:** paylaşılan telefon, kişi kodu ve PIN, ağ sınırı

### Tanımlar ve içe aktarma
**Nerede:** Özet → Tanımlar; `web/ice-aktarma.js`
**Ne işe yarar:** Kontrol listeleri ekrandan ya da Excel'den değişir. Kaldırılan madde silinmez, pasif olur: eski kontroller metnini göstermeye devam eder. Dosya önce denenir, tek satır hatalıysa hiçbir şey yazılmaz.
**Senin projelerinde:** Dosya okuma ortak çatının ilk paketinden gelir: Türkçe Excel'in Windows-1254 dosyası bozulmaz, hata Excel'deki satır numarasını söyler.
**Ekran:** nabiz/tanimlar.webp | Vardiya kontrol listeleri: madde, renk, arıza türü, emniyet
**Anahtar:** pasif silmek değildir, önce dene, ortak içe aktarma paketi

## Kalite

### Testler ve yük
**Ne işe yarar:** Birim ve API testleri kuralları, tarayıcı testleri gerçek akışı dener; ekran testleri aynı sayının her ekranda aynı olduğunu denetler. Gece yük testi 1000 kişiyi diğer projelerle birlikte çalıştırır.
**Senin projelerinde:** Kapasite hatası denetimde bulundu: istek sınırı IP başınaydı, tek depodan çıkan 15 telefon birbirini engelliyordu. Girişli kullanıcı artık kendi oturumuyla sınırlanır.
**Anahtar:** ekran testi, tek IP sorunu, 1000 kişi

### Sınırlar ve sonraki adımlar
**Ne işe yarar:** iPhone'da denenmedi. Teknisyene "sana iş atandı" bildirimi yok; yalnız mühendislik yöneticisine sabah özeti gider. Tek depo varsayılır. Aynı forklift için Zimmet'te ikinci bir vardiya başı listesi var; tek listeye inmesi konuşulacak.
**Senaryo:** Mülakatçı "gerçek depoda kullanılıyor mu?" diyor. → Hayır, veri sentetik ve bunu söylüyorum. Gerçek olan, kuralların sahadan gelmesi ve benim denememle değişmesi.
**Anahtar:** iPhone, bildirim yok, tek depo, iki kontrol listesi
