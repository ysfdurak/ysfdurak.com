# Kesit Power BI proje dosyası

Kesit Power BI, Power BI Desktop kurmadan DAX yazıp denetletebildiğin Türkçe bir eğitimdir. Tarayıcıda, DAX'ı benzeten kendi hesap motoru çalışır. Kaynaklar: kesit-powerbi (`kaynak` dalı) `docs/PROJE.md`, `NASIL.md`, `KALAN-GOREVLER.md`. Canlı: kesit.ysfdurak.com/powerbi (veriler kurgusal, Microsoft ile bağlantısı yok).

## Bir bakışta

### Kesit Power BI tek ekranda
**Nerede:** kesit.ysfdurak.com/powerbi → Ana sayfa
**Ne işe yarar:** Üç kapıdan biriyle başlarsın: hiç bilmiyorum, biraz biliyorum, işim için lazım. İlk ölçünü bir dakikada yazarsın; program doğru mu diye hesaplar.
**Ekran:** kesit-powerbi/ana.webp | Ana sayfa: üç başlangıç yolu ve bir dakikalık ilk ölçü
**Sayılar:** Ders = 161; Ders içi alıştırma = 1.459; Örnek rapor = 24 (104 sayfa); DAX işlevi = 260
**Anahtar:** kurulumsuz, DAX motoru, ilk ölçü

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Power BI Desktop yalnız Windows'ta çalışır ve kurulum ister. Türkçe kaynakların çoğu videodur; yazdığın ölçünün doğru olup olmadığını kimse söylemez. Burada Mac'te, telefonda, kurum bilgisayarında ölçü yazar ve cevabını denetletirsin.
**Anahtar:** Windows şartı, video, denetlenmeyen ölçü

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Yeni başlayan analistten PL-300 ve DP-600 sınavına hazırlanana kadar 12 yol var. 24 soruluk seviye testi bildiğin dersleri atlatır.
**Akış:** Yolunu seç → konu anlatımı → ölçüyü ya da görseli kur → Kontrol et → görev kâğıdını indir → Desktop'ta aynısını yap
**Anahtar:** 12 yol, PL-300, DP-600, görev kâğıdı

### Örnek raporlar ne öğretir?
**Ne işe yarar:** 24 raporun her biri bir soruya cevap verir: "Hedefe ve geçen yıla göre neredeyiz?" Sayılar resim değildir; yılı ya da kanalı değiştirince yeniden hesaplanır. Her raporun "Nasıl yapıldı" sekmesi vardır.
**Ekran:** kesit-powerbi/rapor.webp | Yönetici Özeti: 2024 net satışı, geçen yılla karşılaştırma ve kanal payı
**Anahtar:** soruyla başlayan rapor, canlı hesap, nasıl yapıldı

## Çalışma mantığı

### Filtre bağlamı: aynı ölçü, başka sayı
**Nerede:** `app/dax.js` → `visible`
**Ne işe yarar:** Aynı "toplam satış" ölçüsü Kitap satırında başka, Spor satırında başka sayı verir. Motor her hücre için önce hangi satırların göründüğünü bulur, sonra yalnız onları toplar. DAX'ın özü budur.
**Akış:** Hücre "Kitap" → Kategoriler süzülür → Urunler süzülür → Satislar süzülür → kalan satırlar toplanır
**Senaryo:** "Ölçü ile hesaplanmış sütun farkı ne?" → Sütun ürün kartındaki alan gibidir, bir kez yazılır ve durur. Ölçü ise raporu her açışında, o anki filtreye göre yeniden sayım yapmaktır.
**Anahtar:** görünen satırlar, ilişkiden akan filtre, ölçü ve sütun

### Cevap nasıl denetleniyor?
**Nerede:** `app/denetim.js`
**Ne işe yarar:** Yazdığın metne bakılmaz, sonuca bakılır. Görünen tabloda, iki değişik veride ve gizli dilimleyiciyle hesaplanır. `SUM` yerine `SUMX` yazıp doğru bulan da geçer; sonuçları tek tek elle yazan kalır.
**Alternatifler:** Metni çözümle karşılaştırmak: doğru ama başka yazılmış ölçü reddedilirdi.
**Ekran:** kesit-powerbi/olcu.webp | Mobil yerine Web yazılmış: farklı hücreler, senin sonucun ve beklenen yan yana
**Anahtar:** sonuç karşılaştırma, iki yeni veri, gizli dilimleyici

### Model kurma: ilişki ters olursa
**Nerede:** `app/gv.js`
**Ne işe yarar:** İki tabloyu sen bağlarsın. Bağı ters kurarsan motor gerçekten öyle hesaplar ve her kategoride aynı toplamı görürsün; nedeni de yazar.
**Senaryo:** Raporda bütün kategoriler 1.250.772 ₺ gösteriyor. → Filtre satış tablosuna ulaşmıyor: ilişki yok, ters ya da pasif. İşte de bu görüntüyü tanırsan sorunu dakikada bulursun.
**Ekran:** kesit-powerbi/model.webp | Ters kurulan ilişki: her satırda aynı değer ve açıklaması
**Anahtar:** ilişki yönü, her satırda aynı değer, önizleme

### Yıldız şema, depo diliyle
**Ne işe yarar:** Ortada hareketler (Satislar, 1.620 satır), çevresinde kartlar (ürün, müşteri, tarih) durur. Ürünün adını her fişe yazmazsın; fişte kod, kartta ad olur. Filtre karttan fişe akar.
**Dikkat:** Stok, günler boyunca toplanmaz. Pazartesi 100, salı 100 koli varsa iki günün stoğu 200 değildir.
**Anahtar:** olay tablosu, boyut, kart ve fiş, yarı toplanabilir

### Desktop'a geçiş
**Nerede:** Ders sayfası → "Desktop'ta çalış"
**Ne işe yarar:** Tarayıcıda her şey yapılamaz. Dersin görev kâğıdını ve hazır çalışma dosyasını indirir, aynı işi gerçek Power BI'da yaparsın; beklenen sayılar kâğıtta yazar.
**Alternatifler:** Hazır .pbix dosyası: ikili biçim, kodla üretilemez. Bu yüzden metin tabanlı PBIP seçildi.
**Anahtar:** görev kâğıdı, PBIP, beklenen sayı

## Mimari ve teknoloji

### Neden kendi DAX motoru?
**Ne işe yarar:** Microsoft'un motoru tarayıcıda çalışmaz. Öğrencinin yazdığını çalıştırmanın tek yolu, DAX'ı okuyup hesaplayan bir motor yazmaktı.
**Alternatifler:** Sunucuda gerçek motor (lisans ve maliyet), cevabı ezberle karşılaştırmak (doğru cevabı reddeder), yalnız çoktan seçmeli soru (yazmayı öğretmez).
**Dikkat:** Motor Microsoft'un değildir; bilinen farklar uygulamanın Hakkında sayfasında yazar.
**Anahtar:** benzetim motoru, 260 işlev, bilinen farklar

### İki dal: mutfak ve servis
**Ne işe yarar:** `kaynak` dalında 100'den çok küçük dosya düzenlenir. Derleme bunları tek pakette toplar, paket `main` dalına ikinci bir PR ile gelir ve Cloudflare yayınlar.
**Akış:** kaynak'ta düzelt → testler → ghpack.sh ile derle → main'e yayın PR'ı → Cloudflare
**Dikkat:** Bir düzeltme iki PR ister. İkincisi unutulursa site eski kalır.
**Anahtar:** kaynak, main, yayın kopyası, iki PR

### Açılış neden ikiye bölündü?
**Ne işe yarar:** Paket büyüyünce açılış yavaşlıyordu. Mülakat ve sık hatalar ayrı dosyaya alındı; sayfa açıldıktan sonra gelir. Derleme, paket sınırı aşarsa durur.
**Sayılar:** Açılış paketi = 4,67 MB; Sıkıştırılmış = 1,43 MB (sınır 1,56 MB)
**Anahtar:** ertelenmiş paket, boyut sınırı

## Ürün kararları

### Uygulamalı olsun
**Ne işe yarar:** Kasım 2026'da Power BI'ı Kesit Excel kadar uygulamalı yapmak için dört aşama önerildi, dördünü de seçtin. Görsel ve model kurma görevleri, uygulamalı DAX dersleri ve çalışma paketi böyle geldi.
**Anahtar:** görsel kurma, model kurma, dört aşama

### Taklit etmemek
**Ne işe yarar:** Service, paylaşım ve yetki ekranları tarayıcıda gerçekten yapılamaz. Bunlar için sahte ekran çizilmedi; karar ve teşhis sorusu sorulur, gerçek adımlar "Kendi ortamında dene" kutusunda durur.
**Anahtar:** Service, karar sorusu, sahte ekran yok

### Veri, hesap ve yapay zekâ
**Ne işe yarar:** Hesap açılmaz, ilerleme tarayıcıda durur ve dosyayla taşınır. Uygulamanın içinde yapay zekâ çalışmaz; "Yapay zekâ için kopyala" düğmesi soruyu panoya alır, nereye yapıştıracağına sen karar verirsin. Ürün kararlarını sen verdin, kod ve içerik Claude ile geliştirildi; README bunu yazar.
**Anahtar:** hesapsız, yedek dosyası, panoya kopyala

## Kalite

### Gerçek Power BI ile karşılaştırma
**Ne işe yarar:** Motor, senin bilgisayarındaki Power BI Desktop ile altı turda karşılaştırıldı. Bulunan farklar motora işlendi. Örneğin boş tarihli satışlar için gerçek Power BI'ın eklediği boş satır da eklendi.
**Senaryo:** Mülakatçı "senin motorun yanılırsa öğrenci yanlış öğrenir" diyor. → Doğru, en büyük risk bu. Bu yüzden "birebir aynı" demiyorum; hangi ölçülerde denediğimi ve kalan farkları yazıyorum.
**Sayılar:** Karşılaştırılan ölçü = 1.112; Sorgu = 237; Vaka ölçüsü = 187; Power Query sorgusu = 207
**Anahtar:** altı tur, Desktop, kalan farklar

### Denetçiyi de sınamak
**Nerede:** `tests/hiddenval.js`
**Ne işe yarar:** Doğru çözümler bilerek bozulur (`ALL` yerine `ALLSELECTED` gibi) ve denetçinin yakalayıp yakalamadığına bakılır. Son koşuda 63 bozmanın 63'ü yakalandı. Bu, terazinin üstüne bilinen ağırlık koymaktır.
**Anahtar:** bilerek bozmak, 63 / 63, terazi

### Sınırlar
**Ne işe yarar:** Grafiğin rengi ve başlığı denetlenmez, yalnız taşıdığı veri denetlenir. Fabric'in SQL ve Spark kodu çalışmaz. İngilizce tanıtım turunda hâlâ eski ders sayısı (158) yazıyor. Sınır değeri denemesi (500 ve üstü) Excel'de yapıldı, burada yapılmadı.
**Anahtar:** biçim denetlenmez, Fabric çalışmaz, eski sayı
