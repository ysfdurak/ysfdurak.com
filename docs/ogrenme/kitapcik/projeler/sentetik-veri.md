# Sentetik Veri Atölyesi proje dosyası

Sentetik Veri Atölyesi, gerçek kişi içermeyen ama gerçeğe benzeyen iş verisi üretir: e-ticaret, depo ya da İK. İstersen yanına bilerek bozulmuş bir sürüm ve her hatanın yerini yazan cevap anahtarı koyar. Kaynaklar: sentetik-veri-atolyesi `docs/PROJE.md`, `docs/MCP.md`. Canlı: sentetik.ysfdurak.com.

## Bir bakışta

### Atölye tek ekranda
**Nerede:** sentetik.ysfdurak.com → senaryo seç → Veriyi üret
**Ne işe yarar:** Sayfa örnek setle açılır. Solda ayarlar, sağda üretilen tablolar. "Bütünlük kontrollerinin hepsi geçti" cümlesi tabloların birbirine bağlandığını söyler.
**Ekran:** sentetik-veri/acilis.webp | 8 tablo, 26.538 satır; kirli sürümdeki 1.325 hatanın hepsi cevap anahtarında
**Sayılar:** Senaryo = 3; Veri bölgesi = 2 (Türkiye, International); Hata türü = 12 (International'da 13); SQL diyalekti = 6; MCP aracı = 4
**Anahtar:** üç senaryo, bütünlük, cevap anahtarı

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Power BI ya da SQL öğrenirken şirket verisi kullanılamaz, internetteki hazır setler ise tek tablodur ve tertemizdir. Gerçek işin iki zor yanı eksik kalır: tabloları bağlamak ve kirli veriyi temizlemek.
**Anahtar:** şirket verisi olmaz, çok tablo, kirli veri

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Öğrenen kişi alıştırma yapar, eğitmen herkese aynı veriyi dağıtır, portföy hazırlayan rapor kurar.
**Akış:** Senaryo ve bölge seç → boyut ve dönem → kirlilik düzeyi → üret → zip indir → temizle → cevap anahtarıyla karşılaştır
**Senaryo:** On kişilik bir eğitim veriyorsun, herkes aynı cevabı bulmalı. Ne yaparsın? → Tarif dosyasını paylaşırsın. Aynı tohum herkeste aynı veriyi üretir; dosya göndermeye gerek kalmaz.
**Anahtar:** öğrenen, eğitmen, tarif dosyası

### Rakiplerden farkı
**Ne işe yarar:** Rastgele veri üreten siteler tek tek sütun doldurur; grafiğe dökünce düz çizgi çıkar. Burada kasımda satış artar, bayramda düşer, iade teslimden sonra olur.
**Ekran:** sentetik-veri/egilim.webp | Aylık sipariş sayısı: kasım zirvesi ve ocak düşüşü
**Anahtar:** düz çizgi değil, bayram ve kasım, sıra tutar

### Senin verdiğin karar: iki ayrı veri bölgesi
**Ne işe yarar:** İngilizce sürüm Türkiye verisinin çevirisi olmadı. Altı ülkede çalışan kurgusal bir şirketin kendi verisi var: yerel para, dolar karşılığı, ülke tatili, ülkenin izin kuralı. Türkiye verisi ise aynı kaldı.
**Anahtar:** çeviri değil ayrı veri, altı ülke, Türkiye aynı

## Çalışma mantığı

### Tohum: aynı ayar, aynı veri
**Nerede:** `web/js/rng.js`
**Ne işe yarar:** Tohum, rastgele sayı listesinin başlangıç sayfasıdır. Her tablo kendi sayfasından okur; iade oranını değiştirince müşteri adları değişmez.
**Alternatifler:** `Math.random()`: iki kişi aynı ayarla farklı veri alırdı. Tek ortak liste: bir ayar bütün tabloları kaydırırdı.
**Anahtar:** başlangıç sayfası, tablo başına ayrı, tekrar üretilir

### Önce hikâye, sonra sayı
**Nerede:** `web/js/senaryolar/`
**Ne işe yarar:** Tablolar ayrı ayrı doldurulup sonra bağlanmaz. Müşteri gelir, sipariş verir, kargo yola çıkar, teslimden sonra iade olur. Tarihler bu yüzden baştan doğru sıradadır.
**Ekran:** sentetik-veri/iliski.webp | Tabloların birbirine hangi sütunla bağlandığı
**Anahtar:** olay sırası, sonradan düzeltme yok, ilişki şeması

### Depo senaryosu neye uyar?
**Ne işe yarar:** Sabah vardiyası hep açıktır; akşam ve gece ancak iş yetiyorsa açılır. Gece verimi sabahın altındadır. Toplayıcının vardiyada ne kadar dolu çalıştığı ayrıca ölçülür, hedef %55–85. Yemek ve çay molası üç gruba kaydırılır, her ürünün rafı sabittir ve sipariş koridor sırasıyla toplanır.
**Senaryo:** İlk denemede verim hedefi 85 iken veride 64 çıktı. Neden? → Görevler arasında boşluk var ve birkaç uzun görev ortalamayı yukarı çekiyor. Süre formülü bu iki etkiyi hesaba katınca hedef tuttu.
**Anahtar:** hacme göre vardiya, gece düşük, doluluk %55–85

### Kirli sürüm ve cevap anahtarı
**Nerede:** Cevap anahtarı sekmesi; `web/js/kirlet.js`
**Ne işe yarar:** Temiz tablonun kopyasında seçilen hücreler bozulur: fazladan boşluk, "YASEMİN", "729,90 TL", karşılığı olmayan kayıt. Her biri satırı ve doğru değeriyle anahtara yazılır.
**Dikkat:** Anahtar uygulanınca veri temiz sürüme birebir döner; test bunu denetler. Anahtar eksik olsaydı dönüş tutmazdı.
**Ekran:** sentetik-veri/anahtar.webp | Her hatanın satırı, sütunu, temiz ve kirli değeri
**Anahtar:** kopyada boz, her hata yazılı, birebir dönüş

### Verinin doğru olduğunu nereden biliyoruz?
**Nerede:** Doğrulama sekmesi
**Ne işe yarar:** İstenen oran ile veride çıkan oran yan yana durur. Altında her bağ için ihlal sayısı yazar: hepsi 0 olmalı.
**Ekran:** sentetik-veri/dogrulama.webp | Hedef ve gerçekleşen oranlar, altında sıfır ihlalli kontroller
**Anahtar:** hedef ve gerçekleşen, ihlal 0

### Kendi hedefin kanıt değildir
**Ne işe yarar:** Hedefleri biz yazıyorduk, veri de tutuyordu. Dış kaynakla karşılaştırınca ortalama teslim 73 saat çıktı; Ticaret Bakanlığı'nın 2025 ortalaması 42,2 saatti. Kargo süresi 46 saate çekildi, İK ücretleri de o yılın asgari ücretine bağlandı.
**Senaryo:** Mülakatçı "sentetik verinin gerçekçi olduğunu nasıl savunursun?" diyor. → Her ana ölçü için dış bir kaynak gösteririm; test de o kaynakla karşılaştırır.
**Anahtar:** dış kaynak, 73'ten 46 saate, asgari ücret

## Mimari ve teknoloji

### Neden tarayıcıda?
**Ne işe yarar:** Üretim birkaç saniye sürer ve saklanacak bir şey yoktur. Hesap arka planda (Worker) yapılır, sayfa donmaz. Tarayıcıda 1,2 milyon, Claude ile kullanımda 5 milyon satır sınırı var.
**Alternatifler:** Sunucuda üretmek: maliyet, sıra ve "veri nereye gidiyor?" sorusu.
**Anahtar:** saklanan yok, arka planda, 1,2 milyon satır

### Dosyayı açılır hâlde vermek
**Nerede:** `web/js/disa.js`
**Ne işe yarar:** CSV, Türkçe Excel'de çift tıklayınca doğru açılır. SQL dosyası önce tabloları kurar, sonra veriyi yazar, bağları en sona bırakır; böylece ekleme sırası dert olmaz. Kirli veri ayrı `_ham` tablolara metin olarak yüklenir.
**Anahtar:** çift tıkla aç, bağlar sonda, ham tablo

## Ürün kararları

### Gerçek kişi yok
**Ne işe yarar:** Ad ve soyad rastgele birleşir, e-postalar var olamayacak bir alan adındadır. TC kimlik, telefon ve kart numarası hiç üretilmez.
**Alternatifler:** Gerçek veriyi maskelemek: az rastlanan il, yaş ve meslek birleşince kişi yine tanınabilir.
**Anahtar:** kimlik no üretilmez, maskeleme yetmez

## Kalite

### Testler
**Ne işe yarar:** Üç senaryo ellişer farklı tohumla üretilir ve hiçbirinde kopuk bağ çıkmaz. SQL dosyası gerçekten bir veritabanına yüklenir. En büyük İK verisi 85 saniyeden yaklaşık 8 saniyeye indi.
**Sayılar:** Bütünlük denemesi = 150; Test = 84; En büyük İK verisi = 33.000 kişi
**Anahtar:** 150 üretim, SQL gerçekten yüklenir

### Sınırlar
**Ne işe yarar:** Dönem 2020–2030 arasıdır, çünkü bayram tarihleri bu yıllar için tanımlı. Konum il düzeyindedir, ilçe yoktur. Kendi tablo yapını tanımlayamazsın. Uluslararası kurlar ve ücretler kurgusaldır.
**Anahtar:** 2020–2030, ilçe yok, üç hazır senaryo
