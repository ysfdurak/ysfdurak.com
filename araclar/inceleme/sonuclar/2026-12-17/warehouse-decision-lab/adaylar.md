# Birleştirilmiş adaylar

### M1 · [Blocker] · Alan uzmanı / Karar verici
Claim: Örnek depoda rota A koridorlarına giderken ANA koridorunun en batı ucuna (x≈4 m) kadar gidip A01-SON'dan geri dönüyor; Sevkiyat'a yakın A07/A08 rafları A01'den daha uzak hesaplanıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Turlar tablosunda Tur 7 → "Planda göster". Ayrıca Toplama → "Model doğrulama": Adres kodları 001-A08-060-01 (sonra 001-A01-060-01), ölçülen 100 → "Modelle karşılaştır".
Look for: Tur 7: 1 durak, 242 m; pembe çizgi ANA boyunca x≈4'e gidip A01-SON'dan A07'ye dönüyor. Model mesafesi: A08-060 = 226 m, A01-060 = 147 m.
Source: P C1

### M2 · [Blocker] · Karar verici
Claim: Adresleme önerisi, başlangıç Sevkiyat iken hızlı ürünleri Sevkiyat'a en yakın palet koridorları A08/A07'den en uzaktaki A01/A02'ye taşımayı öneriyor (dolambaçlı rotanın sonucu).
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adresleme Simülasyonu → "Senaryo oluştur" (Artımlı).
Look for: Hareket 16: P0001594 001-A08-044-04 → 001-A01-051-02 kazanç 46.8 m; hareket 19: 001-A08-018-02 → 001-A01-045-01 53.8 m. Başlangıç "Sevkiyat alanı: Sevkiyat" (x=50–76), A01 x≈6,7, A08 x≈45,7.
Source: P C2

### M3 · [Blocker] · Karar verici / İki dilli kullanıcı
Claim: Aynı örnek veri Türkçe ve İngilizce arayüzde farklı sonuç veriyor: varsayılan başlangıç/bitiş noktası dile göre değişiyor.
Repro: Temiz tarayıcı: A) http://localhost:8090/wdl.html → "Örnek veriyle dene" → "Simülasyonu çalıştır". B) temiz tarayıcı: http://localhost:8090/wdl.html?lang=en → "Try with sample data" → Run.
Look for: TR: 106.909 m, 6,5 dk, 201.637 TL, başlangıç "Sevkiyat alanı: Sevkiyat". EN: 62,932 m, 5.1 min, 160,675 TL, başlangıç "Door: Receiving dock 1".
Source: P C3, F C2
Also (F2):  Aynı örnek veri İngilizce sürümde farklı sonuç veriyor, çünkü varsayılan toplama başlangıcı/bitişi İngilizcede "Door: Receiving dock 1", Türkçede "Sevkiyat alanı". | Look for: EN: 62,932 m · 5.1 min · 160,675 TL. TR: 106.909 m · 6,5 dk · 201.637 TL. #simStart seçili metni farklı.

### M4 · [Blocker] · Karar verici
Claim: Takas + birliktelik yönteminde "Toplama başı kazanç" 874.3 m'ye kadar çıkıyor; 80×50 m'lik depoda olanaksız.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adresleme Simülasyonu → Yöntem: "Takas + birliktelik (mevcuttan)" → "Senaryo oluştur" → Hareket listesi.
Look for: 1. satır P0001262 SKU-00109 001-A07-012-03 → 001-A03-012-02 "874.3 m"; 2. satır 544.6 m. Artımlı yöntemde aynı sütun en çok ≈54 m.
Source: P C4, F C4
Also (F4):  Takas senaryosunun hareket listesinde "Toplama başı kazanç" 874,3 m gösteriyor; 80 × 50 m depoda bir toplama bu kadar kısalamaz. | Look for: Liste 1. satır: P0001262 · SKU-00109 · 874.3 m; 2. satır 544.6 m.

### M5 · [Blocker] · Karar verici
Claim: Planın bir bölümü silinip yeniden çalıştırılınca bulunamayan 701 satır süre ve maliyete hiç girmiyor; pano bunu iyileşme olarak gösteriyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Depo Yerleşimi → en soldaki rafa tıkla → Delete 5) Toplama → "Simülasyonu çalıştır" 6) Genel Bakış.
Look for: "374 / 1524 tur / satır", "701 lokasyonu bulunamayan satır", buna karşın sipariş başı süre 6,5 → 3,0 dk, yıllık maliyet 201.637 → 93.950 TL; Eğilim "-53%". Genel Bakış kartlarında bulunamayan satır uyarısı yok.
Source: P C5, F C23, F C24
Also (F23):  Rafların çoğu silindiğinde maliyet %53 düşmüş görünüyor: bulunamayan 701 satır süre ve maliyetten çıkıyor. | Look for: 201.637 TL → 93.950 TL; "701 lokasyonu bulunamayan satır"; tur 500 → 374.
Also (F24):  Genel Bakış eğilimi eksik toplanmış çalıştırmayı iyileşme gibi gösteriyor: "Sipariş başı süre −%53". | Look for: "Sipariş başı süre (sn) … 180,4 … -53%".

### M6 · [Blocker] · Saha yöneticisi
Claim: Sevkiyat simülasyonu 20 iş gününe yayılan 500 siparişi tek günde çıkıyormuş gibi hesaplıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sevkiyat → "Sevkiyatı simüle et".
Look for: "500 sevk paleti", her dalgada 125 sipariş, 4 geciken dalga, 18:00 dalgası 21:27–24:34 "394 dk gecikme". Toplama ekranı aynı set için "günlük iş yükü (25 sipariş)" diyor.
Source: P C6, F C1
Also (F1):  Sevkiyat ekranı dönem seçilmediğinde 20 güne yayılan 500 siparişin tamamını tek günün dört dalgasına dağıtıyor ve "4 geciken dalga" sonucunu veriyor; Toplama ekranı aynı set için günde 25 sipariş diyor. | Look for: Dalga başına 125 sipariş; "500 sevk paleti", "4 geciken dalga", "394 dk gecikme". Toplama ekranında "günlük iş yükü (25 sipariş)".

### M7 · [Major] · Saha yöneticisi
Claim: Sevkiyat alanı zirvesi, yüklenmesi bitmek üzere olan dalganın bütün paletlerini hâlâ alanda sayıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sevkiyat → "Sevkiyatı simüle et".
Look for: "241 / 97 sevkiyat alanı zirvesi (14:29)"; 12:00 dalgası 125 palet 11:22–14:29 arasında yükleniyor.
Source: P C7

### M8 · [Major] · Alan uzmanı
Claim: Sevkiyat her siparişi en az bir palet sayıyor; ortalama 3 satırlık siparişler için 125 sipariş = 125 palet çıkıyor ve kural ekranda yazmıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sevkiyat → "Sevkiyatı simüle et".
Look for: 12:00 satırı: Sipariş 125, Satır 365, Palet 125; aynı formda "Hacim yoksa: satır / palet 40".
Source: P C8, F C19
Also (F19):  Sevkiyatta her sipariş en az bir palet sayılıyor: ortalama 3 satırlık 500 sipariş 500 palet oluyor. | Look for: Dalga tablosunda Sipariş 125 = Palet 125 (dört satırda da); "sevkiyat alanı zirvesi 241 / 97" uyarısı.

### M9 · [Blocker] · Karar verici
Claim: Karar raporu, stok değiştiği için "güncel değil" olan senaryolara "tüm senaryolar güncel" yazıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adresleme → "Senaryo oluştur" → "Senaryoyu kaydet" 4) Sonuçlar → bütün yerleşimleri işaretle → "Karşılaştır" 5) Adres Yönetimi → Stok ve doluluk → 5 taşıyıcıda "Sil" 6) Sonuçlar → "Karar raporu (HTML/PDF)".
Look for: Ekranda senaryo "güncel değil: stok güncellendi"; inen dosyada "Stok 2197 taşıyıcı" ve "Senaryo güncelliği: tüm senaryolar güncel", karşılaştırma sayıları eski.
Source: P C9

### M10 · [Major] · Günlük kullanıcı
Claim: Stok değişince Toplama sonucu ve Genel Bakış kartları eski kalıyor, "güncel değil" uyarısı çıkmıyor (senaryo listesinde çıkıyor).
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Adres Yönetimi → Stok ve doluluk → bir taşıyıcı "Sil" 5) Toplama Simülasyonu, Genel Bakış.
Look for: Sonuç kartı 106.909 m / 201.637 TL uyarısız; Adresleme'de senaryo "güncel değil: stok güncellendi".
Source: P C10

### M11 · [Major] · Günlük kullanıcı
Claim: Bütün palet rafları silindikten sonra da Genel Bakış ve Toplama eski simülasyon sonucunu uyarısız gösteriyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Depo Yerleşimi → en soldaki rafa tıkla → Delete 5) Genel Bakış / Toplama (yeniden çalıştırmadan).
Look for: Kartlar 6,5 dk · 201.637 TL; aynı sayfada "Raf / koridor 3 / 6".
Source: P C11

### M12 · [Major] · Karar verici
Claim: Raf silindikten sonra doluluk eski kapasiteyle hesaplanıyor: 2.400 adres geçersizken %69 dolu ve 1008 boş adres yazıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Depo Yerleşimi → en soldaki rafa tıkla → Delete 4) Genel Bakış, Adres Yönetimi → Adresler ve Stok ve doluluk.
Look for: Genel Bakış: "Adres 3.210 · %69 dolu" ve "Adres birimi 810"; Adresler: "Fiziksel adres birimi 810", "Geçersiz 2400"; Stok: "69%", "1008 fiziksel boş adres", "0 kapasite aşımı".
Source: P C12

### M13 · [Minor] · Günlük kullanıcı
Claim: Doğrulama uyarı sayısı iki ekranda farklı: Depo Yerleşimi 16 uyarı, Genel Bakış 0 uyarı.
Repro: C12 adımları.
Look for: Depo Yerleşimi "1 hata · 16 uyarı"; Genel Bakış "1 hata, 0 uyarı".
Source: P C13

### M14 · [Major] · Karar verici
Claim: Sonuçlar ekranında hız değişince karşılaştırma tablosu eski kalırken Hassasiyet analizi yeni hızla hesaplanıyor; aynı ekranda iki farklı taban var.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Sonuçlar → "Karşılaştır" 4) Hız (m/sn) = 2, Saatlik maliyet = 500 5) "Hassasiyet analizi".
Look for: Tablo: Mevcut stok yerleşimi 6,5 dk · 2.7 kişi-saat · 201.637 TL; Hassasiyet: "Taban: 1,9 kişi-saat/gün · gereken 0,3".
Source: P C14

### M15 · [Major] · Günlük kullanıcı
Claim: Aynı parametre değişikliği Toplama sonucunu anında güncelliyor, Sonuçlar tablosunu güncellemiyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Hız = 2 → 4,6 dk / 143.435 TL olur. 5) Hız = 1; Sonuçlar → "Karşılaştır" → Hız = 2.
Look for: Toplama kartı değişiyor; Sonuçlar tablosunda 6,5 dk / 201.637 TL duruyor, uyarı yok.
Source: P C15

### M16 · [Major] · Karar verici
Claim: Parametre değişince pano kartı yenileniyor, aynı panodaki Eğilim "Son" değeri eski kalıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Hız (m/sn) = 2 5) Genel Bakış.
Look for: Kart "Sipariş başı süre 4,6 dk", "1,9 kişi-saat/gün"; Eğilim "Son 387,1 sn" (=6,5 dk), "Kişi-saat / gün 2,7".
Source: P C16

### M17 · [Major] · Günlük kullanıcı
Claim: Sayfa yenilenince toplama sonucu siliniyor; pano "toplama simülasyonu yok" derken altında son çalıştırmayı tarih-saatiyle gösteriyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) F5 5) Genel Bakış.
Look for: Kartlar "—" ve "toplama simülasyonu yok"; altta "Son çalıştırma: Mevcut stok yerleşimi · En yakın sonraki lokasyon · <tarih saat>".
Source: P C17, F C54
Also (F54):  Toplama sonucu yenilemeden sonra kayboluyor; Genel Bakış aynı anda hem "toplama simülasyonu yok" hem de son çalıştırmanın eğilimini gösteriyor. | Look for: "Sipariş başı süre — toplama simülasyonu yok" ile "Eğilim (son 2 çalıştırma) … 180,4".

### M18 · [Major] · Karar verici
Claim: Eğilim tablosu farklı sipariş setlerini yan yana koyup yüzde değişim gösteriyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sipariş adedi = 100 → "Sentetik sipariş üret" 5) "Simülasyonu çalıştır" 6) Genel Bakış.
Look for: "Kişi-saat / gün 0,5 · -81%", "Gereken toplamacı 0,1 · -81%"; tek fark 500 yerine 100 sipariş.
Source: P C18

### M19 · [Major] · Karar verici
Claim: Yıllık maliyet %85 verimliliği hesaba katmıyor, gereken toplamacı katıyor; iki sayı farklı zaman tabanında.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır"
Look for: 201.637 TL; 0,4 toplamacı.
Source: P C19, F C7
Also (F7):  Yıllık toplama maliyeti verimliliği hesaba katmıyor: %85 ve %50 verimlilikte tutar aynı 201.637 TL. | Look for: "yıllık toplama maliyeti" 201.637 TL değişmiyor; "gereken toplamacı" 0,4 → 0,7, satır/kişi/vardiya 193 → 113.

### M20 · [Major] · Karar verici
Claim: "Satır / kişi-saat 28" ile "193 satır / kişi / vardiya" 8 saatlik vardiyada tutmuyor; ikisinde de yalnız "model" yazıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Genel Bakış ile karşılaştır.
Look for: Genel Bakış "28 model"; Toplama "193 model: satır / kişi / vardiya".
Source: P C20

### M21 · [Major] · Saha yöneticisi
Claim: Vardiya akışında işlenmeden kalan siparişler hiçbir kartta yazmıyor: "Akşamdan biriken" profilinde 25 siparişin 13'ü işleniyor, "kesimde bekleyen" 0 görünüyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Geliş profili: "Akşamdan biriken" → "Vardiya akışını hesapla"; sonra "Sabah yoğun".
Look for: Akşamdan biriken: 13 işlenen, 0 kesimde bekleyen, 12 en yüksek birikim. Sabah yoğun: 22 işlenen, 0 bekleyen. Düz: 25.
Source: P C21, F C16
Also (F16):  Vardiya akışı vardiya bittiğinde işlenmeden kalan siparişi hiçbir kartta göstermiyor: "Akşamdan biriken" profilinde 25 siparişin 13'ü işleniyor, kartlar "0 kesimde bekleyen" diyor. | Look for: Kartlar: 13 işlenen · 0 kesimde bekleyen · 12 en yüksek birikim.

### M22 · [Minor] · Saha yöneticisi
Claim: İkmalde toplama gözü miktarı 0 olan SKU-00226 "Günlük talep gözü aşıyor" diye, gözde miktarı 0 olan diğerleri "Toplama gözünde yok" diye işaretleniyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) "İkmal ihtiyacını hesapla".
Look for: SKU-00226: talep 3, gözde 0 → "Günlük talep gözü aşıyor"; SKU-00305, 00371, 00298: gözde 0 → "Toplama gözünde yok".
Source: P C22

### M23 · [Minor] · Karar verici
Claim: Yatırım kartında 1. yıl tasarrufu bugünkü hacimle, büyüme tablosundaki 1. yıl ise %10 büyümüş hacimle hesaplanıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Tam ABC senaryosunu kaydet 4) Sonuçlar → hepsini işaretle → "Karşılaştır" → "Yatırım ve büyümeyi hesapla".
Look for: Tasarruf 1. yıl 34.959 TL (= bugünkü fark), 2. yıl 38.455; Büyüme tablosu 1. yıl 28 sipariş, 0. yıl 25.
Source: P C23

### M24 · [Major] · Karar verici
Claim: Yatırım hesabı, yerleşimi kurmak için gereken hareket emeğini yatırıma katmıyor.
Repro: C23 adımları (Tam ABC yerleşimi).
Look for: Karşılaştırmada 2202 hareket (146.8 kişi-saat); yatırım 0. yıl yalnız 290.000 TL (form kalemleri).
Source: P C24

### M25 · [Major] · Karar verici
Claim: Yatırım kalemleri örnek tutarlarla dolu geliyor; dokunmadan hesaplayınca 290.000 TL gerçek yatırım gibi NBD ve geri ödemeye giriyor.
Repro: C23 adımları, kalem alanına dokunmadan.
Look for: Alanda "Raf düzenlemesi;250000…" hazır; sonuç "290.000 TL toplam yatırım", "geri ödeme: ufukta yok"; üstteki tabloda aynı yerleşim "Geri dönüş 314.9 gün".
Source: P C25

### M26 · [Major] · Karar verici
Claim: Karar raporunun özeti yalnız en kısa süreliyi "En iyi sonuç" ilan ediyor; 11 günde geri dönen seçenekten söz etmiyor ve seçtiğinin 314.9 günlük geri dönüşünü özette yazmıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Artımlı ve Tam senaryoları kaydet 4) Sonuçlar → üçünü işaretle → "Karşılaştır" → "Karar raporu".
Look for: Özet: "En iyi sonuç: Tam ABC… Gereken hareket: 2202 (146.8 kişi-saat)". Tablo: Tam ABC -17.3% / 314.9 gün; Artımlı -11.2% / 50 hareket / 11 gün.
Source: P C26, F C10
Also (F10):  Karar raporu yalnız en düşük iş yüküne göre "En iyi sonuç" seçiyor ve 50 harekete karşı yaklaşık 2200 hareket isteyen yerleşimi ek hareketin bedelini söylemeden öne çıkarıyor. | Look for: "Best result: Full ABC 80/95 …"; tabloda 2201 moves / 445.3 days; Incremental 50 moves / 11.9 days.

### M27 · [Minor] · Karar verici
Claim: Hassasiyet analizi tek yerleşim varken de "en iyi: Mevcut stok yerleşimi" ve 8 satırda "sağlam" diyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Sonuçlar → yalnız "Mevcut stok yerleşimi" → "Karşılaştır" → "Hassasiyet analizi".
Look for: "en iyi: Mevcut stok yerleşimi"; Karar sütunu hep "sağlam".
Source: P C27

### M28 · [Major] · Kaos kullanıcısı
Claim: Günlük sipariş alanı eksi değer kabul ediyor ve eksi maliyet gösteriyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Günlük sipariş = -5, Tab.
Look for: "-0,5 kişi-saat", "günlük iş yükü (-5 sipariş)", "-40.327 TL yıllık toplama maliyeti", "-0,1 gereken toplamacı".
Source: P C28

### M29 · [Minor] · Kaos kullanıcısı
Claim: Geçersiz süre/kaynak değerleri hiçbir mesaj vermeden eski değere dönüyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Verimlilik 0 / 150, Vardiya süresi 30, Yıllık iş günü 500, Saatlik maliyet -250; her birinden sonra Tab.
Look for: Alan 85 / 8 / 300 / 250'ye dönüyor, mesaj yok.
Source: P C29, F C42
Also (F42):  Geçersiz parametre girişi gerekçe gösterilmeden eski değere dönüyor: Verimlilik 0, −5 ve 150 yazılınca alan sessizce 50'ye, Hız 0 yazılınca 1'e dönüyor. | Look for: Alan değeri önceki değer; toast ya da hata yok.

### M30 · [Minor] · Kaos kullanıcısı
Claim: Yürüme hızı 99999 m/sn kabul ediliyor ve "yürüme payı %0" ile sonuç üretiyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Hız = 99999, Tab.
Look for: 2,7 dk, 85.234 TL, "%0 sürenin yürüme payı".
Source: P C30

### M31 · [Major] · Kaos kullanıcısı
Claim: Raf kat sayısı 500 kabul ediliyor; 10 m yüksekliğindeki depoda doğrulama hata vermiyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Depo Yerleşimi → en soldaki rafa tıkla → Kat sayısı 500, Tab 4) Genel Bakış.
Look for: "Adres birimi 240810", "Doğrulama 0 hata, 0 uyarı".
Source: P C31

### M32 · [Minor] · Günlük kullanıcı
Claim: Kat sayısı 6 yapılınca 6 × 1,2 m = 7,2 m oluyor, raf yüksekliği 6 m kalıyor; uyarı yok.
Repro: C31 adımları, Kat sayısı 6.
Look for: Raf yüksekliği (m) 6, Kat yüksekliği (m) 1.2, Adres birimi 3690, 0 uyarı.
Source: P C32

### M33 · [Minor] · Kaos kullanıcısı
Claim: Kat sayısı 0 ya da -2 yazılınca alan yazılan değeri gösteriyor, plan eski değerle kalıyor, mesaj çıkmıyor.
Repro: C31 adımları: önce 6, sonra 0, sonra -2 (Tab).
Look for: Alan "0" / "-2"; Genel Bakış "Adres birimi 3690" değişmiyor.
Source: P C33

### M34 · [Major] · Günlük kullanıcı
Claim: Raf kat sayısı değişince adresler yenilenmiyor ve hiçbir yerde eksik adres uyarısı çıkmıyor.
Repro: C31 adımları, Kat sayısı 6.
Look for: Genel Bakış: "Adres 3.210" ama "Adres birimi 3690"; adımlar listesinde adres adımı ✅, "0 uyarı".
Source: P C34

### M35 · [Major] · Kaos kullanıcısı
Claim: Bir rafa tek tık 26 nesnelik grubu seçiyor; Delete onaysız 16 raf ve 10 koridoru siliyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Depo Yerleşimi → en soldaki rafa tıkla → Delete.
Look for: Panelde "26 NESNE SEÇİLİ"; sonra Raf/koridor 19/16 → 3/6, "Geçersiz adres 2400", onay sorulmuyor (Ctrl+Z geri alıyor).
Source: P C35

### M36 · [Major] · Günlük kullanıcı
Claim: Veri atölyesinde var olan SKU kodu yalnız adla kaydedilince ölçü, ağırlık ve koli bilgisi siliniyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Veri Yönetimi → SKU ana verisi: Kod SKU-00001, Ad "Değişti" → "Ekle / güncelle".
Look for: Önce "13×28×18 · 7.42 · koli 6"; sonra "—×—×— · —"; mesaj yalnız "SKU kaydedildi."
Source: P C36

### M37 · [Minor] · Günlük kullanıcı
Claim: Stokta kullanılan bir SKU tek tıkla, onaysız siliniyor; stokta ve siparişte kodu kalıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Veri Yönetimi → SKU-00001 satırında "Sil" 4) Adres Yönetimi → Stok ve doluluk.
Look for: SKU tanımı 400 → 399; P0000030 hâlâ "SKU-00001 × 71"; uyarı 0 → 1.
Source: P C37

### M38 · [Minor] · Günlük kullanıcı
Claim: Taşıyıcı (palet) kaydı da tek tıkla onaysız siliniyor; "Sil" düğmesi "Düzenle"nin hemen yanında.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adres Yönetimi → Stok ve doluluk → ilk satırda "Sil".
Look for: 2202 → 2201 taşıyıcı, yalnız kısa "Taşıyıcı silindi." bildirimi.
Source: P C38

### M39 · [Blocker] · Günlük kullanıcı
Claim: Sipariş içe aktarımında "1.000" miktarı 1 olarak okunuyor (Türkçe binlik ayraç).
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "CSV / Excel yükle…" → dosya: siparis_no;sku;miktar;tarih / X1;SKU-00001;1.000;2026-03-01 / X2;SKU-00002;1,5;2026-03-01 → Devam 4) "CSV dışa aktar".
Look for: Dışa aktarılan dosyada X1 miktarı 1; önizleme 1.000 gösteriyordu. "1,5" → 1.5.
Source: P C39

### M40 · [Major] · Günlük kullanıcı
Claim: Geçersiz tarih 2026-13-45 içe aktarımda kabul ediliyor ve sipariş setinin tarih aralığına yazılıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) CSV yükle: X1;SKU-00001;2;2026-03-01 / X5;SKU-00004;;2026-13-45 → Devam.
Look for: "Tarih aralığı 2026-03-01 → 2026-13-45".
Source: P C40, F C20
Also (F20):  Sipariş içe aktarımı takvimde olmayan tarihleri kabul ediyor ve gün sayısına katıyor. | Look for: Tarih aralığı: "2026-02-31 → 2026-13-01 (32 gün)".

### M41 · [Minor] · Günlük kullanıcı
Claim: İçe aktarımda miktarı boş satır sessizce 1 adet oluyor.
Repro: C39 gibi, satır: X5;SKU-00004;;2026-03-05; sonra "CSV dışa aktar".
Look for: Dışa aktarımda X5;SKU-00004;1.
Source: P C41

### M42 · [Major] · Günlük kullanıcı
Claim: İçe aktarımda reddedilen satırların hangileri olduğu ve nedeni yazmıyor; önizleme ise bütün satırlara "hazır" diyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) CSV yükle: 7 satırdan biri -2, biri "abc" miktarlı (P/in_dup.csv) → Devam.
Look for: Önce "7 satır aktarılmaya hazır.", sonra "5 sipariş satırı yüklendi, 2 satır reddedildi."
Source: P C42, F C21
Also (F21):  Sipariş içe aktarımında reddedilen satırların hangileri olduğu söylenmiyor. | Look for: Sayfanın en altında yalnız "1049 sipariş satırı yüklendi, 3 satır reddedildi."; sihirbaz önceden "1052 satır aktarılmaya hazır." diyordu.

### M43 · [Major] · Günlük kullanıcı
Claim: "Sentetik sipariş üret" yüklenmiş gerçek sipariş setinin yerine onaysız geçiyor; arayüzde önceki sete dönecek sipariş seti listesi yok.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) kendi CSV'nizi yükleyin (set adı dosya adı olur) 4) "Sentetik sipariş üret" 5) Veri Yönetimi → Sipariş satırları.
Look for: Ad "in_dup.csv" → "Sentetik siparişler"; onay penceresi yok; yalnız "Yeni boş sipariş seti" ve "seti değiştirir" seçenekleri var.
Source: P C43

### M44 · [Minor] · Kaos kullanıcısı
Claim: Sentetik üretimde sipariş adedi -5 yazılınca 1, 0 yazılınca 500 sipariş üretiliyor; mesaj yok.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Sipariş adedi = -5 → "Sentetik sipariş üret"; sonra 0.
Look for: "1 / 1"; ardından "500 / …".
Source: P C44, F C44
Also (F44):  Sentetik sipariş üretici sınır dışı adetleri sessizce değiştiriyor: 0 → 500, −5 → 1, 1.000.000 → 20.000 sipariş. | Look for: "Sipariş / satır" 500 / 1553, 1 / 1, 20000 / 62756; ileti yok.

### M45 · [Major] · Günlük kullanıcı
Claim: "Tam yedekten geri yükle" yanlış JSON dosyasında hiçbir mesaj göstermiyor; hata yalnız konsolda.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Veri Yönetimi → "Tam yedekten geri yükle…" → parametre dosyası ya da {"format":"x"}.
Look for: Ekranda değişiklik yok; konsolda "Bu dosya bir WDL tam yedeği değil (format "wdl-workspace-bundle" olmalı)."; plan "İçe aktar…" aynı dosyada mesaj veriyor.
Source: P C45

### M46 · [Minor] · Kaos kullanıcısı
Claim: "Senaryoyu kaydet"e çift tık aynı ad ve saatle iki senaryo kaydediyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adresleme → "Senaryo oluştur" → "Senaryoyu kaydet"e çift tık.
Look for: Kayıtlı senaryolarda iki satır "Artımlı 50 hareket · kat 2 m", aynı zaman; Sonuçlar'da ayırt edilemiyorlar.
Source: P C46

### M47 · [Minor] · Kaos kullanıcısı
Claim: Sevkiyat'ta Toplamacı 0 ve Yükleme kapısı 0 sessizce 4 toplamacı ve 2 kapı ile hesaplanıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sevkiyat → Toplamacı 0 → "Sevkiyatı simüle et"; Yükleme kapısı 0 → tekrar.
Look for: 12:00 dalgası 0 toplamacıyla da 11:22 toplama bitişi (4 ile aynı).
Source: P C47

### M48 · [Minor] · Kaos kullanıcısı
Claim: Palet doluluk payı 0–1 denmesine rağmen 5 kabul ediliyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sevkiyat → Palet doluluk payı 5 → "Sevkiyatı simüle et".
Look for: Alan 5 kalıyor, sonuç üretiliyor, uyarı yok.
Source: P C48

### M49 · [Major] · Günlük kullanıcı
Claim: Karşılaştırma ve ikmal CSV'leri noktalı virgül ayraçlı ama ondalıkları noktalı; Türkçe Excel 2.69'u sayı olarak okumaz. Diğer CSV'ler virgül kullanıyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Sonuçlar → "Karşılaştır" → "CSV dışa aktar"; Toplama → "İkmal…" → "CSV indir"; Veri Yönetimi → SKU "CSV dışa aktar".
Look for: wdl-karsilastirma.csv: 2.69; wdl-ikmal.csv: 8.8;3.47; wdl-sku.csv: 7,42; wdl-hareket-listesi.csv: 45,8.
Source: P C49, F C26
Also (F26):  İkmal ve karşılaştırma CSV'leri noktalı virgül ayraçla birlikte nokta ondalık kullanıyor; Türkçe Excel "8.8" gibi değerleri tarihe çevirir. | Look for: wdl-ikmal.csv: SKU-00305;8.8;0;67;…;0.39. wdl-karsilastirma.csv: 2.69;201637.

### M50 · [Minor] · Tasarımcı
Claim: Aynı tabloda ondalık ayraç karışık: "2.7" yanında "0,4"; "314.9 gün", "45.8 m".
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adresleme → "Senaryo oluştur"; Sonuçlar → "Karşılaştır".
Look for: "6,5 dk · 2.7 · 0,4" aynı satırda; hareket listesinde "45.8 m"; Toplu deneyde virgül.
Source: P C50, F C49
Also (F49):  Aynı karşılaştırma satırında iki ondalık biçimi var: kişi-saat "2.7", toplamacı "0,4". | Look for: "6,5 dk | 2.7 | 0,4 | 201.637 TL"; farklar "-2.3%", geri dönüş "314.9 gün".

### M51 · [Minor] · Tasarımcı
Claim: Yüzde yazımı karışık: aynı uygulamada "%69 dolu" ve "69%", "-11.2%", "%-9".
Repro: Genel Bakış, Stok ve doluluk, Sonuçlar, Yatırım kartı.
Look for: Genel Bakış "%69 dolu" ↔ Stok "69%"; iç verim oranı "%-9".
Source: P C51, F C50
Also (F50):  Yüzde işaretinin yeri karışık: Türkçede "%35" yanında "-17.3%" ve "%-9,6"; İngilizcede "%44". | Look for: TR "+%11" / "%-9,6"; EN "%44 walking share of time".

### M52 · [Major] · İki dilli kullanıcı
Claim: İngilizce karar raporunda Türkçe metinler kalmış.
Repro: http://localhost:8090/wdl.html?lang=en · 1) "Try with sample data" 2) Results and Comparison → "Compare" 3) "Decision report (HTML/PDF)".
Look for: "plan v1 (taslak, operasyonel)", "referans", "dahil / 1", "veriden · 300 days", "A %80"; dosya adı wdl-karar-raporu-….html.
Source: P C52, F C51
Also (F51):  İngilizce sürümde çevrilmemiş metinler var: tur satırlarında "▶ 3B", karşılaştırmada "referans", karar raporunda "plan v1 (taslak, operasyonel)". | Look for: Bu üç metin birebir.

### M53 · [Minor] · İki dilli kullanıcı
Claim: İngilizce arayüzde yüzde işareti Türkçe düzende.
Repro: http://localhost:8090/wdl.html?lang=en · "Try with sample data" → Run.
Look for: "%44 walking share of time".
Source: P C53

### M54 · [Major] · İki dilli kullanıcı
Claim: Dil değiştirince bulunulan ekran ve simülasyon sonucu kayboluyor: Toplama'dan Warehouse Layout'a dönülüyor.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) "English" düğmesi 5) Overview.
Look for: Ekran "Warehouse Layout"; Overview kartları boş, "no picking simulation".
Source: P C54, F C53
Also (F53):  Dil düğmesi sayfayı yeniden yükleyip kullanıcıyı Depo Yerleşimi'ne atıyor ve çalıştırılmış simülasyon sonucunu siliyor. | Look for: Açılan sayfa Depo Yerleşimi araç çubuğu; URL ?lang=en.

### M55 · [Minor] · Yeni gelen
Claim: Ekranda iç belge yolu ve geliştirme notları duruyor.
Repro: Genel Bakış ve Veri Yönetimi.
Look for: "Kural setleri: docs/06-kural-setleri.md.", Modüller tablosunda "Aşama 1…6", Veri Yönetimi'nde "Henüz yok: Doğrudan .xlsx okuma…" (oysa içe aktarım penceresi .xlsx kabul ettiğini yazıyor).
Source: P C55, F C39
Also (F39):  Geliştirme notları ve iç kural kodları kullanıcı ekranında duruyor: "R10 — geçici, birlikte değerlendirilecek", "Adres üretimi Aşama 2'de", "docs/06-kural-setleri.md". | Look for: Bu metinler birebir; docs yolu bağlantı değil ve uygulamada açılacak bir dosya yok. Adres üretimi ise zaten çalışıyor.

### M56 · [Minor] · Mobil kullanıcı
Claim: 390 px'te Genel Bakış kartlarının sağ sütunu ekrandan taşıyor; kaydırma ipucu yok.
Repro: http://localhost:8090/wdl.html · 390×844 · örnek veri → Simülasyonu çalıştır → Genel Bakış.
Look for: Kartların sağ kenarı x≈820; "Model güveni" metni "varsayılan/geçici d…" diye kesik.
Source: P C56, F C33
Also (F33):  390 px'te Genel Bakış kartlarının ikinci sütunu ekranın dışına taşıyor ve "Model güveni" açıklaması kesiliyor; sayfa yatay kaymıyor. | Look for: .tile sağ kenarı 820 px; scrollWidth 390.

### M57 · [Minor] · Alan uzmanı
Claim: Örnek stokta taşıyıcı ağırlığı içeriğiyle tutmuyor: 2201 taşıyıcının 810'unda kayıtlı kg, miktar × birim ağırlıktan az.
Repro: http://localhost:8090/wdl.html · 1440×900 · 1) temiz tarayıcı 2) "Örnek veriyle dene" 3) Adres Yönetimi → Stok ve doluluk, P0000030; Veri Yönetimi → SKU-00001.
Look for: P0000030: SKU-00001 × 71, 327 kg; SKU-00001 birim 7.42 kg. Miktarı 0 olan P0000011 404 kg.

## Hypotheses
- İk
Source: P C57, F C59
Also (F59):  Örnek stokta palet ağırlığı içindeki ürünle tutmuyor: P0000009'da 4,43 kg'lık üründen 3 adet var, ağırlık 195 kg. | Look for: SKU-00003 × 3 → 195 kg; SKU-00216 × 4 → 797 kg; SKU-00063 × 0 → 404 kg.

### M58 · Blocker · Günlük kullanıcı / alan uzmanı
Claim: "Takas + birliktelik" iş emri basıldığı sırayla uygulanamıyor: 1845 hareketin 922'sinde hedef adres o anda başka bir taşıyıcıyla dolu.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Adresleme Simülasyonu → Yöntem "Takas + birliktelik" → Senaryo oluştur → kaydet 4) Toplama → 9 · Yazdırılabilir çıktılar → "Hareket iş emri" 5) Adres Yönetimi → Stok CSV dışa aktar ile karşılaştır
Look for: İlk satır: P0000001 → 001-A04-060-02; stok CSV'sinde bu adreste P0000815 var.
Source: F C3

### M59 · Major · Alan uzmanı
Claim: Takas senaryosu 457 harekete eksi kazanç yazıyor (en kötüsü −920,9 m) ve bunları iş emrine koyuyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Adresleme → Takas → Senaryo oluştur 4) "Hareket listesini CSV indir" 5) dosyanın son satırı
Look for: Satır 1845: P0000101 · SKU-00109 (A sınıfı) · 001-A01-030-04 → 001-A07-051-05 · -920,9
Source: F C5

### M60 · Major · Günlük kullanıcı
Claim: "Tam yeniden yerleşim" 2202 hareket gerektiğini söylüyor ama hareket listesi, CSV ve iş emri vermiyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Adresleme → "Tam yeniden yerleşim" → Senaryo oluştur → Senaryoyu kaydet 4) Toplama → İş emri seçimi
Look for: Sonuçta "Hareket listesi" ve "Hareket listesini CSV indir" yok; iş emri seçiminde yalnız "hareket listeli senaryo yok".
Source: F C6

### M61 · Major · Alan uzmanı
Claim: Raf ölçüleri birbiriyle çelişse de doğrulama geçiyor: 3 m yüksek raf, 5 kat × 3 m kat yüksekliği, 2,7 m gözde 6 palet ve 0,9 m koridor için "✓ Fiziksel doğrulama hatası yok" yazıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Boş plan 90×60×12 2) Şablon: A01–A10, 5 kat, raf yüksekliği 3, kat yüksekliği 3, göz başına 6 palet, koridor 0,9, uzunluk 27, göz 10 3) Oluştur 4) Doğrulama sekmesi 5) Adres oluştur
Look for: "✓ Çakışma veya sınır ihlali yok." ve "✓ Fiziksel doğrulama hatası yok."; 6000 adres üretiliyor.
Source: F C8

### M62 · Major · Yönetici
Claim: İki farklı yerleşim planı karşılaştırılamıyor: karşılaştırma listesi yalnız açık planın mevcut stoğunu ve senaryolarını gösteriyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Veri Yönetimi → Yeni plan ("B Planı", 70×60) → Oluştur 4) Sonuçlar ve Karşılaştırma
Look for: "Karşılaştırılacak yerleşimler" altında tek satır: "Mevcut stok yerleşimi"; "Örnek depo" seçeneği yok.
Source: F C9

### M63 · Major · Günlük kullanıcı / erişilebilirlik
Claim: Çalıştırma hatası düğmenin 2742 px altında, sayfanın en sonunda ve canlı bölge olmadan beliriyor; ekranda hiçbir şey değişmiyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Rota yöntemi "Toplama yolu sırası (tanımlı yol)" 4) yol boşken "Simülasyonu çalıştır"
Look for: "Hata: "Toplama yolu sırası (tanımlı yol)" için önce toplama yolunu tanımlayın." metni DIV.info; role yok, aria-live yok; düğmeye uzaklık 2742 px.
Source: F C11

### M64 · Major · Günlük kullanıcı
Claim: Simülasyon bitince sonuç düğmenin çok altında kalıyor, sayfa kaymıyor ve odak BODY'ye düşüyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) kaydırmadan bak
Look for: scrollY = 0, "Sonuç —" başlığı görünümün 1983 px altında; document.activeElement = BODY.
Source: F C12

### M65 · Major · Günlük kullanıcı
Claim: Partili toplama listesi birleştirilmiş adedi siparişlere bölmüyor; toplayıcı hangi siparişe kaç adet koyacağını göremiyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Parti = 4 4) çalıştır 5) "Toplama listesi" (Tur 1) 6) HTML'yi aç
Look for: 3. durak: SKU-00004 · Adet 11 · Satır 3; sipariş sütunu yok, üstte yalnız "S000001, S000002, S000003, S000004".
Source: F C13

### M66 · Major · Alan uzmanı
Claim: Yaya toplayıcı profili palet raflarının 4. ve 5. katından ürün topluyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Ekipman "Yaya toplayıcı" (varsayılan) 4) Parti 4, çalıştır 5) Toplama listesi Tur 1
Look for: 001-A01-030-04, 001-A02-008-04, 001-A03-006-05, 001-A03-026-05 durakları; süre yalnız kat başı 6 sn ekleniyor.
Source: F C14

### M67 · Major · Alan uzmanı
Claim: Toplama ve ikmal modülleri farklı toplama gözü varsayıyor: ikmal yalnız 1. kat + minirack'i toplama gözü sayıp 51 SKU'ya "Toplama gözünde yok" derken simülasyon bu SKU'ları üst katlardan toplayıp 0 bulunamayan satır veriyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) "İkmal ihtiyacını hesapla"
Look for: "51 talebi olup toplama gözünde olmayan SKU" ile "0 lokasyonu bulunamayan satır" aynı sayfada.
Source: F C15

### M68 · Major · Günlük kullanıcı
Claim: Boş bırakılan toplamacı sayısı iki ekranda farklı sayılıyor: vardiya akışında 1, sevkiyatta 4 kişi; sonuçta bu varsayım yazmıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) "Vardiya akışını hesapla" 5) Sevkiyat → simüle et (Toplamacı boş)
Look for: Vardiya: kapasite kullanımı %35 (22 sipariş). Sevkiyat: 125 sipariş 08:00–11:22.
Source: F C17

### M69 · Major · Alan uzmanı
Claim: Sevkiyat ekranı toplama bitişini hesaplarken %85 verimliliği uygulamıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sevkiyat → "Sevkiyatı simüle et"
Look for: İlk dalga toplama bitişi 11:22.
Source: F C18

### M70 · Major · Yönetici
Claim: Stok ile sipariş SKU'ları hiç eşleşmediğinde simülasyon durmuyor; "0 TL yıllık toplama maliyeti" ve "0 sn sipariş başı süre" sonuç kartları basıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) my_sip.csv (URN-… kodları) yükle 4) çalıştır
Look for: "0 m · 0 sn · 0 TL", tur/satır "0 / 1049", bulunamayan 1049.
Source: F C22

### M71 · Major · Günlük kullanıcı
Claim: Ön koşullar, rafı silinmiş adresler için de ✅ veriyor: 3210 adresin 2400'ü rafsızken "✅ Adresler (3210)".
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Depo Yerleşimi: A raf grubunu seç, Delete 4) Toplama Simülasyonu
Look for: "✅ Adresler (3210)"; Adres Yönetimi'nde "Geçersiz (rafı yok / yuva yok) 2400".
Source: F C25

### M72 · Major · İlk kez gelen
Claim: Karşılama ekranında plan yokken Şablon, Toplu koridor, Plan, Altlık ve Katlar düğmeleri etkin görünüyor ve tıklanınca sessizce JavaScript hatası veriyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) temiz profil 2) araç çubuğunda "Şablon"a tıkla
Look for: Ekranda değişiklik yok; konsol: "Cannot read properties of null (reading 'objects')" (Plan: settings, Altlık: underlay, Katlar: floors).
Source: F C27

### M73 · Minor · İlk kez gelen
Claim: Hiç plan yokken "Kaydet" düğmesi "Yerel olarak kaydedildi." diyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) temiz profil 2) araç çubuğunu sağa kaydır, "Kaydet"
Look for: toast role=status: "Yerel olarak kaydedildi."
Source: F C28

### M74 · Major · Tasarımcı
Claim: 1366 px genişlikte yerleşim araç çubuğunun 15 düğmesi ekranın sağında kalıyor; Geri al, Sil, Plan, Kaydet ve Yedek görünmüyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Depo Yerleşimi
Look for: getBoundingClientRect().left > 1346 olan düğmeler: Şablon, Toplu koridor, ↶, ↷, Çoğalt, Döndür, Sil, Grupla, Çöz, Yapış, Altlık, Doluluk, Plan, Kaydet, Yedek.
Source: F C29

### M75 · Minor · Tasarımcı
Claim: 1366 px'te üst menü sayfaların yarısını kesiyor ve açık olan sayfa menüde görünmeyebiliyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Sonuçlar ve Karşılaştırma
Look for: Çubukta görünen son öğe "Toplama Simü…"; seçili "Sonuçlar ve Karşılaştırma" görünür alanda değil.
Source: F C30

### M76 · Minor · Tasarımcı
Claim: Durum kutusu yerleşim planının altını örtüyor; 1366×768'de mal kabul kapıları kutunun altında kalıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Depo Yerleşimi
Look for: "Mod: Seçim…" kutusu x 8–606 px; "Mal kabul kapısı 1/2" simgeleri arkada.
Source: F C31

### M77 · Minor · Tasarımcı
Claim: 390 px'te "Geri bildirim ver" düğmesi 3B görünümün "Toplayıcıyı izle / Üstten plan" düğmelerini örtüyor.
Repro: http://localhost:8090/wdl.html · 390×844 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) 3B Görünüm
Look for: Yuvarlak düğme alt düğme sırasının üzerinde.
Source: F C32

### M78 · Major · Erişilebilirlik
Claim: Yerleşim planı klavyeyle kullanılamıyor: planın SVG'sinde tabindex, role ve ad yok, nesne seçmenin odaklanılan bir yolu bulunmuyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Depo Yerleşimi 4) Tab ile gez
Look for: İlk SVG: tabindex=null, role=null, aria-label=null; Tab sırası panelden üst menüye atlıyor.
Source: F C34

### M79 · Minor · Erişilebilirlik
Claim: Sekme ve menü durumu ekran okuyucuya bildirilmiyor: Özellikler/Doğrulama düğmelerinde role=tab ve aria-selected, menüde aria-current yok.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Depo Yerleşimi
Look for: [aria-current],[aria-selected=true],[aria-pressed] sayısı 0.
Source: F C35

### M80 · Minor · Erişilebilirlik
Claim: Simge düğmelerinin (↶ ↷ + − ⤢ ◌ ✕) aria-label'ı yok; pencere kapatma ✕ düğmesinin title'ı da yok.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Boş plan oluştur 2) pencerede ✕
Look for: aria-label=null; ✕ için title="".
Source: F C36

### M81 · Minor · Erişilebilirlik
Claim: Pencerelerin erişilebilir adı yok: "Yeni depo planı" dialog'unda aria-label ve aria-labelledby bulunmuyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) "Boş plan oluştur"
Look for: dialog[open] için iki öznitelik de null.
Source: F C37

### M82 · Minor · Erişilebilirlik
Claim: Veri atölyesinde 200 "Düzenle" ve 200 "Sil" düğmesi aynı adla sıralanıyor; hangi SKU olduğu adında yok.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Veri Yönetimi
Look for: Görünen düğme adları: Düzenle ×200, Sil ×200.
Source: F C38

### M83 · Minor · İlk kez gelen
Claim: Veri Yönetimi "Doğrudan .xlsx okuma — yerel kütüphane gerekir" satırını "Henüz yok" altında listeliyor; oysa .xlsx sipariş dosyası doğrudan açılıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Veri Yönetimi 4) Toplama → "CSV / Excel yükle…" ile my_sip.xlsx
Look for: Sihirbaz "Dosya (.csv, .txt veya .xlsx)" diyor ve 1049 satır yükleniyor.
Source: F C40

### M84 · Minor · Günlük kullanıcı
Claim: Operasyon başlıkları 4, 5, 6, 7'den sonra 9'a atlıyor; 8 numaralı bölüm yok.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Toplama sayfasının altı
Look for: "7 · Kalibrasyon sihirbazı — R16" ardından "9 · Yazdırılabilir çıktılar".
Source: F C41

### M85 · Minor · Günlük kullanıcı
Claim: Parti alanı 2,5 siparişi kabul ediyor; 100000 yazılınca bildirmeden 50'ye indiriyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Parti = 2.5 → çalıştır 4) Parti = 100000 → çalıştır
Look for: 2.5 alanda kalıyor ve 200 tur çıkıyor; ikincisinde alan 50, 10 tur.
Source: F C43

### M86 · Minor · Günlük kullanıcı
Claim: Dönem sonu başından önce seçilince neden belirtilmiyor; yalnız "Sipariş satırı (0, dönem filtreli)" yazıp sentetik üretmeyi öneriyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Dönem başı 2026-01-20, sonu 2026-01-10
Look for: "⬜ Sipariş satırı (0, dönem filtreli) — sentetik üretin, CSV/Excel yükleyin…" ve devre dışı çalıştır düğmesi.
Source: F C45

### M87 · Major · Günlük kullanıcı
Claim: Yatırım hesabı hatalı kalemde eski sonucu ekranda bırakıyor: "Raf;-5000;0" ve "abc" yazılıp hesaplatılınca tutarlar değişmeden kalıyor, hata sayfa sonunda çıkıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) bir artımlı senaryo kaydet 4) Karşılaştır 5) Yatırım ve büyümeyi hesapla 6) kalemleri boz, yeniden hesapla
Look for: "290.000 TL toplam yatırım" ve "-225.941 TL" duruyor; altta "Hata: Yatırım kalemi 1…".
Source: F C46

### M88 · Major · Günlük kullanıcı
Claim: Model doğrulamada adres kodu bulunamasa da uygulama kalan kodlarla katsayı hesaplayıp uygulanmasını öneriyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Adres kodları "001-A01-001-01, XX-9", ölçülen 200 m 4) Modelle karşılaştır
Look for: "Mesafe katsayısını 1.003 olarak uygula" düğmesi ile "Bulunamayan kodlar: XX-9" birlikte.
Source: F C47

### M89 · Minor · Alan uzmanı
Claim: Kalibrasyon durak ve satır sürelerinin ayrı ayrı güvenilir olmadığını yazıyor ama ikisini ayrı ayrı uygulatıyor (durak 4,3 sn, satır 19,6 sn).
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sentetik kayıt üret 5) Kalibre et
Look for: "Durak ve satır süreleri ayrı ayrı güvenilir değil" metni ve etkin "Önerilen değerleri uygula (genel profil)".
Source: F C48

### M90 · Minor · İlk kez gelen
Claim: İngilizce sürümde inen dosyaların adları Türkçe: wdl-toplama-listesi-tur-1.html, wdl-siparisler.csv, wdl-karar-raporu-….html.
Repro: http://localhost:8090/wdl.html?lang=en · 1366×768 · 1) örnek veri, çalıştır 2) Pick list / Export CSV / Decision report
Look for: Önerilen dosya adları.
Source: F C52

### M91 · Minor · Günlük kullanıcı
Claim: "Planı onayla" onay sormadan planı kilitliyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Plan ayarları → "Planı onayla"
Look for: Doğrudan toast: "Plan onaylandı ve kilitlendi."; geri dönüş yalnız "Taslak kopya oluştur".
Source: F C55

### M92 · Minor · Günlük kullanıcı
Claim: Eşleşmeyen koridor yazılınca etiket dosyası boş iniyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Etiket — koridorlar = Z9 4) Adres etiketleri
Look for: wdl-adres-etiketleri.html 1050 bayt, hiç etiket yok; uyarı çıkmıyor.
Source: F C56

### M93 · Minor · Alan uzmanı
Claim: Koridor olay günlüğü vardiyayı ve sipariş tarihini yok sayıyor: tüm turlar 2026-01-01T08:00Z'den başlayıp kesintisiz 26,9 saat sürüyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) Sıkışmayı hesapla 5) "Olay günlüğünü indir (CSV)"
Look for: T1 başlangıcı 2026-01-01T08:00:00Z; sipariş tarihi 2026-01-05. "26,9 sa bitiş süresi (2 kişi)".
Source: F C57

### M94 · Major · Alan uzmanı
Claim: Varsayılan λ = 0,5 takas yerleşimi salt ABC'den daha uzun yürütüyor (105.326 m ile 86.365 m) ve uygulama bunu bir uyarıya bağlamıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Sonuçlar → "ABC ile kıyasla"
Look for: "ABC + birlikte sipariş (λ = 0.5) … +22%"; altında yorum yok, λ varsayılanı 0,5 kalıyor.
Source: F C58

### M95 · Minor · Günlük kullanıcı
Claim: SKU formundaki hata iletisi alan adlarını kod olarak yazıyor: "lengthCm geçersiz, weightKg geçersiz".
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) Veri Yönetimi: Kod SKU-00001, Uzunluk −10, ağırlık −3 4) Ekle / güncelle
Look for: "Hata: lengthCm geçersiz, weightKg geçersiz"
Source: F C60

### M96 · Minor · Alan uzmanı
Claim: Şablon kat sayısında 2,5'i kabul edip 3 kat üzerinden adres hesaplıyor.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Boş plan 90×60 2) Şablon: Raf kat sayısı = 2.5
Look for: Alan 2.5; özet "720 adres birimi", "✓ Çakışma veya sınır ihlali yok."
Source: F C61

### M97 · Minor · Alan uzmanı
Claim: Toplama listesi sahada gereken bilgileri taşımıyor: ürün adı, birim/koli, tarih ve dalga yok; durak başına kat/ekipman bilgisi de yok.
Repro: http://localhost:8090/wdl.html · 1366×768 · 1) Temiz tarayıcı profiliyle aç 2) "Örnek veriyle dene" 3) "Simülasyonu çalıştır" 4) "Toplama listesi"
Look for: Sütunlar: ✓, Durak, Adres, SKU, Adet, Satır.

## Hypotheses
- Tam yerle
Source: F C62

mal ve toplama aynı anda yürüyor mu? Panodaki "Gereken toplamacı" ikmal yükünü (0,4 sa/gün) içermiyor; ekip planında ayrı mı sayılmalı?
- "risk işaretli SKU 3" ile "toplama gözünde olmayan SKU 51" kartlarının farkı ekranda açıklanmıyor; tabloda iki uyarı da aynı "Uyarı" sütununda.
- "ABC + birlikte sipariş" ABC'den %22 daha uzun yürüme veriyor (105.326 m'ye karşı 86.365 m). Dolambaçlı koridor ağı düzelince sonuç değişir mi? Adresleme ekranındaki "%8 yerleşim maliyeti düşüşü" yürümede %1,5'e denk geliyor; kullanıcı hangisine bakmalı?
- "Geri dönüş 314.9 gün" iş günü mü takvim günü mü (yılda 300 iş günü)? Etikette yazmıyor.
- Model doğrulamadaki "sapma" (ölçülen − model)/model; sahada genelde ters yön beklenir. Tanım ekranda yazmıyor.
- Artımlı öneri taşıyıcıları üst katlara da koyuyor (…-04, …-05); yaya toplayıcı için üst kat toplaması gerçekçi mi?
- Yaya toplayıcı profilinde 5 katlı palet rafının bütün katlarından toplama varsayılıyor; gerçekte zemin toplanır, üst kat ikmal edilir. Varsayılan toplama tipi "zemin" olmalı mı?
- 3B görünüm açıldıktan sonra yazılım tabanlı WebGL'de başka ekranlar yanıt vermedi (test ortamı etkisi olabilir); 3B çizim döngüsü ekrandan çıkınca duruyor mu?
- Tam yedek geri yüklenince açık plan değişmiyor; yüklenen planın "Planları listele / aç" ile açılması gerektiği kullanıcıya söyleniyor mu?
- "Tüm adresleri sil" ve "Seti sil" ilk tıkta bir şey yapmadı ve pencere de çıkmadı; onay adımının (varsa) görünürlüğüne bakılmalı.

## Test notları (bulgu çıkmayanlar)
- Hesaplar tuttu: kişi-saat/gün, satır başı yürüme, NBD (%30 iskonto), dönem sınaması (%26 / %22 / %85), hareket emeği, adres sayısı (2400+810), boş palet adresi 752, mal kabul boşaltma süreleri.
- Yenilemeden sonra plan, stok, sipariş ve senaryolar duruyor; plan JSON'u bozuk dosyada doğru hata veriyor.
- Escape denenen 6 pencerenin hepsini kapattı. Rastgele yürüyüş (explore.py, tohum 7, 60 adım): 0 hata, adsız denetim 0.
- İngilizce ekranlar (temiz başlangıç): Türkçe kalıntı yok; kalıntılar yalnız raporda. probes.py koşulmadı.
şimde 2202 taşıyıcının 2202'si de "gereken hareket" sayılıyor; zaten uygun yerde olanlar da taşınıyor olabilir. Liste olmadığı için doğrulanamadı.
- Artımlı öneride aynı SKU'nun 4 paleti birden öne alınıyor (SKU-00109) ve her birine ayrı "toplama başı kazanç" yazılıyor; toplama en yakın paletten yapıldığı için toplamda çift sayım olabilir.
- Sıkışmada 2,5 saat çakışma var ama tahmini bekleme 0; eşik 2,5 m, en dar koridor 3,2 m. 3,2 m koridorda iki transpaletin geçişi sahada gerçekten beklemesiz mi?
- A sınıfı %80 eşiğinde hareketli SKU'ların %30'u (83/277) A oluyor; satır payı yerine SKU payı sınırı da gerekli olabilir.
- Örnekteki dört ayar bölümü (süre, tipler, bölgeler) üç sayfada aynen tekrarlanıyor; tek yerde toplanması sayfaları kısaltır.
- Mal kabulde ABC kuralı daha uzun yerleştirme yolu veriyor (124,4 m, en yakın boşta 81,3 m); toplama kazancı aynı ekranda gösterilmediği için kullanıcı yanlış kuralı seçebilir.
- Kural kıyası 20 günün ilk 5'inde duruyor; haftanın günleri farklıysa erken durma yanıltabilir.
- Stok içe aktarımı "1.250,5" biçimini reddediyor; Türkçe ERP dökümlerinde binlik noktalı sayı sık mı?
- Tek tıklamanın tüm raf grubunu (26 nesne) seçmesi ve Delete'in sormadan silmesi ilk kullanıcıyı şaşırtabilir; Geri al iletisi var.
- Bayrak: okuyucuyla sınanmadığı için barkod basılmıyor; etiketin sahada işe yaraması için QR/Code128 gerekir mi?
