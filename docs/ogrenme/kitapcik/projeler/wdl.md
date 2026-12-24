# WDL proje dosyası

WDL (Warehouse Decision Lab) depo yerleşimini metreyle çizer, adresleri üretir, stoğu yerleştirir ve toplamayı, mal kabulü, sevkiyatı, bütün günü simüle eder. Cevapladığı soru: "Yerleşimi değiştirsem ne kazanırım?" Kaynaklar: warehouse-decision-lab `docs/PROJE.md`, `docs/06-kural-setleri.md`, `docs/07-performans.md`, `docs/17-gercek-veri.md`.


## Bir bakışta

### WDL tek ekranda
**Nerede:** WDL → Örnek veriyle dene → Depo Yerleşimi
**Ne işe yarar:** Raf, koridor, kapı ve alanlar metre ölçekli bir planda durur. Örnek depo 80 × 50 metre, 3.210 adresli. Aynı plan üstünde adres, stok ve simülasyon çalışır.
**Ekran:** wdl/yerlesim.webp | Depo Yerleşimi: raflar, koridorlar, mal kabul ve sevkiyat alanı; sağda plan özeti
**Sayılar:** Kural = 231 (43 onaylı, 171 geçici, 17 açık); Ekran = 13; Birim ve referans testi = 162; MCP aracı = 11 (salt okuma)
**Anahtar:** metre ölçekli plan, adres, stok, simülasyon

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** "Hızlı ürünü öne alsak kaç kişi kazanırız?" sorusu çoğu depoda tahminle cevaplanır. Sahada denemek yüzlerce palet taşımak demektir. WDL aynı siparişi iki yerleşimde yürütür ve farkı ölçer.
**Senaryo:** Müdür "sorter alalım mı?" diye soruyor. Nereden başlarsın? → Konsept Karşılaştırma ekranından. SKU sayısı, günlük satır ve kişi maliyetini girersin; klasik toplama, sorter ve kutu deposu aynı talep ve aynı servis hedefiyle yan yana gelir. Fiyatlar örnektir, tedarikçi teklifini girmeden karar verme.
**Anahtar:** tahmin yerine deneme, aynı sipariş iki yerleşim, palet taşımadan karar

### Kimin için ve akış
**Ne işe yarar:** Depo yöneticisi ve süreç geliştirme için. Plan çizmeyen de sipariş dosyasıyla başlayabilir.
**Akış:** Planı çiz ya da şablonla üret → adresleri oluştur → stok ve siparişi yükle → toplamayı çalıştır → yeni yerleşim dene → karşılaştır → hareket iş emrini yazdır
**Anahtar:** şablon, içe aktarma, karşılaştırma, iş emri

### Neden Excel ya da hazır simülasyon değil?
**Ne işe yarar:** Excel raflar arasındaki gerçek yolu bilmez. Büyük simülasyon programları uzman ve bütçe ister. WDL tek dosyadır, çift tıkla açılır.
**Alternatifler:** Excel (yol hesabı yok), AnyLogic ya da FlexSim gibi programlar (daha ayrıntılı ama kurulum, lisans ve eğitim ister), danışmanlık çalışması (tek seferlik).
**Anahtar:** tek dosya, kurulum yok, gerçek yol

## Çalışma mantığı

### Yürüme mesafesi nasıl bulunur?
**Nerede:** `src/core/network.js`
**Ne işe yarar:** Koridorların orta hattı bir yol haritasına çevrilir. İki göz arasındaki mesafe bu haritada en kısa yoldur; rota rafın içinden geçemez.
**Dikkat:** Koridor yolu kopuksa o göz toplanamaz. Ekran bunu "lokasyonu bulunamayan satır" diye sayar; sessizce atlasa maliyet düşmüş görünürdü.
**Anahtar:** koridor ağı, en kısa yol, bulunamayan satır

### Toplama turu
**Nerede:** Toplama Simülasyonu
**Ne işe yarar:** Toplayıcı en yakın göze gider, sonra oradan en yakına. Süre iki parçadır: yürüme ve elleçleme. Örnek depoda 500 siparişte 60.349 metre yürünür; sürenin %46'sı yürümedir.
**Alternatifler:** S-şekli (koridoru baştan sona yürü), en büyük boşluk, 2-opt (kesişen yolu düzelt), "en iyisini seç".
**Ekran:** wdl/toplama.webp | Toplama sonucu: toplam yürüme, sipariş başı süre, kişi-saat ve model güveni
**Anahtar:** en yakın sonraki, yürüme payı, elleçleme

### Isı haritası
**Ne işe yarar:** İşin hangi rafta toplandığını plan üstünde gösterir. Koyu raf çok satır alır. Yavaş ürün kapının dibindeyse burada görünür.
**Ekran:** wdl/isi.webp | Isı haritası: koyu raflar en çok sipariş satırı alan raflar
**Anahtar:** sipariş satırı, koyu raf, yerleşim hatası

### Adresleme (slotting)
**Nerede:** `src/core/slotting.js`
**Ne işe yarar:** Ürünler sipariş satırına göre A, B, C sınıfına ayrılır. Her göze yürüme mesafesi ve kat cezasıyla puan verilir; hızlı ürün düşük puanlı göze gider. Artımlı yöntem "50 hareketle ne kazanırım?" sorusunu cevaplar.
**Senaryo:** Sistem iki paletin yerini değiştirmeni istiyor ama iki göz de dolu. İş emri ne yapmalı? → Bir paleti geçici alana aldırır, ötekini yerine koydurur, sonra geçicidekini yerleştirir. WDL'nin iş emri bu sırayı kendisi kurar; hedefi dolu bir adım yazmaz.
**Anahtar:** ABC, puan, artımlı hareket, uygulanabilir sıra

### Günlük Akış ve darboğaz
**Nerede:** `src/core/dayFlow.js`
**Ne işe yarar:** On operasyon aynı saatte çalışır: mal kabulden sayıma. Biri gecikince sonraki bekler. Darboğazı bulmak için her kaynağa bir tane eklenir ve gün yeniden çalıştırılır.
**Senaryo:** Toplamacı %96 dolu, yükleme kapısı %57 dolu. Hangisini artırırsın? → Doluluğa değil sonuca bak. Örnek günde bir kapı gecikmeyi 102 dakika, bir toplamacı 45 dakika azaltıyor. Darboğaz kapıdır.
**Ekran:** wdl/gunluk-akis.webp | Darboğaz tablosu: her kaynaktan bir tane daha eklenince ne değişiyor
**Anahtar:** aynı saat, bir tane ekle, doluluk yanıltır

### Fazla mesai neden ayrı?
**Ne işe yarar:** Vardiya bitince toplanmış siparişin paketlenmesi sürer. Eskiden bu süre vardiyaya yazılıyor, istasyon %184 dolu görünüyordu. Artık doluluk yalnız vardiya içinden hesaplanır, kalanı fazla mesai olarak ayrı yazılır.
**Anahtar:** vardiya içi doluluk, ayrı fazla mesai

## Mimari ve teknoloji

### Tek dosya, sunucu yok
**Ne işe yarar:** `wdl.html` çift tıkla açılır. Veri tarayıcının kendi deposunda kalır; güvenlik kuralı sayfanın internete bağlanmasını yasaklar.
**Alternatifler:** Sunucu ve veritabanı: beş kişi aynı stoğu güncelleyecekse ya da WMS'ten veri akacaksa gerekir. Bugün tek kullanıcılı olduğu için maliyet ve giriş ekranı gereksiz.
**Dikkat:** Tarayıcı verisi silinirse planlar da gider. Yedek almayı unutma.
**Anahtar:** çift tık, veri cihazda, yedek

### Raf, adres ve stok ayrı
**Ne işe yarar:** Adres rafın kimliğini tutar, konumu tutmaz. Raf taşınınca adres kodu değişmez. Stok ayrı bir settedir, çünkü plan onaylanıp kilitlenir ama stok her gün değişir.
**Alternatifler:** Hepsini tek kayıtta tutmak: her stok hareketi yeni plan sürümü doğururdu.
**Anahtar:** üç katman, sabit kod, kilitli plan

### 3B görünüm
**Ne işe yarar:** Aynı planı üç boyutlu gösterir, hesaplanan turu yürütür. Yerleşimi üst yönetime anlatırken işe yarar; hesap 2B ile aynıdır.
**Ekran:** wdl/3b.webp | 3B görünüm: raflar, paletler ve mal kabul kapıları
**Anahtar:** aynı plan, tur oynatma, anlatım

## Ürün kararları

### Kural kodda, değer sende
**Ne işe yarar:** Hız, süre ve eşikler Parametreler ekranından girilir. Koddaki sayılar örnektir. Ekran sen ölçene kadar "Kalibre edilmedi" yazar.
**Senaryo:** Başka bir depo WDL'yi kullanmak istiyor. İlk işi ne olmalı? → Kendi sürelerini girmek ya da el terminali kaydıyla kalibre etmek. Yoksa sonuç senin deponun örnek süreleriyle çıkar. İki yerleşimin farkı yine yön gösterir, mutlak süre göstermez.
**Anahtar:** parametre, örnek değer, kalibrasyon

### Konsept karşılaştırma
**Ne işe yarar:** Klasik toplama, sorter, kutu AS/RS ve karma yapıları on yıllık net bugünkü değerle sıralar. Örnek değerlerle klasik toplama önde çıkıyor: hiçbir yatırım kendini geri ödemiyor.
**Alternatifler:** Sorterın şut ve kat ayrıntısı Sorter Studio'dadır; iki araç bilerek ayrı tutuldu, ama sorter fiyatı, hızı ve hat boyu ortak dosyadan gelir; WDL ön eleme yapar.
**Ekran:** wdl/konsept.webp | Konsept Karşılaştırma: tek cümle sonuç ve yapıların on yıllık değeri
**Anahtar:** net bugünkü değer, aynı servis hedefi, ayrı araç

## Kalite

### Doğru hesapladığını nereden biliyoruz?
**Ne işe yarar:** Üç dayanak var. Küçük durumlar kâğıtta çözülüp karşılaştırılır. Aynı sayının her ekranda aynı olduğu test edilir. Toplama hızı yayımlanmış ölçülerle kıyaslanır: örnek planda kişi-saatte 66 satır, tekstilde yayımlanan 60–110.
**Dikkat:** Satırda çok adet alınan işte örnek süreler ölçülenden 2,2 kat yavaştır. Böyle bir depoda önce süreleri düzelt.
**Anahtar:** kâğıtta çözüm, aynı sayı, yayımlanmış ölçü

### Büyük depoda hız
**Ne işe yarar:** 54 bin adresli planda bir düzenleme 742 milisaniyeden 60'a indi. Sır: yalnız değişen katman yeniden denetlenir.
**Anahtar:** 54 bin adres, yalnız değişen katman

### Sınırlar
**Ne işe yarar:** Tek kullanıcılıdır. Asansör kuyruğunu hesaplamaz. Gerçek bir deponun kaydıyla uçtan uca denenmedi. Henüz sürüm olarak yayımlanmadı; paket GitHub'daki test çalışmasından alınır.
**Anahtar:** tek kullanıcı, gerçek veri bekliyor, yayımlanmadı
