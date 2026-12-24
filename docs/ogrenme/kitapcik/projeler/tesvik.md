# Teşvik Laboratuvarı proje dosyası

Teşvik Laboratuvarı bir prim kuralını uygulamadan önce dener. Bilgisayardaki çalışanlar kurala kendi çıkarlarına göre tepki verir: kolay işi kapar, eşikte durur, hatayı gizler. Araç kuralın nerede delindiğini ve düzeltince ne olacağını gösterir. Kaynaklar: tesvik-laboratuvari `docs/PROJE.md`, `docs/MCP.md`. Canlı: tesvik.ysfdurak.com.

## Bir bakışta

### Laboratuvar tek ekranda
**Nerede:** tesvik.ysfdurak.com → Sonuç
**Ne işe yarar:** Üstte tek cümle: çıktı ne kadar artıyor, prim ne tutuyor, asıl tehlike ne. Örnekte satır başı prim çıktıyı %14,4 artırıyor ama zor iş beş kişiye kalıyor.
**Ekran:** tesvik/sonuc.webp | Satır başı prim: çıktı +%14,4, zor iş yükü %61
**Sayılar:** Kural bloğu = 10; Hazır kural = 8; Çalışan tipi = 5; MCP aracı = 7
**Anahtar:** önce dene, tek cümle, zor iş kimde

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Prim kuralı kâğıtta adil görünür, birkaç ay sonra delinir. Excel bugünkü performansı sabit sayar; oysa insanlar kurala göre davranışını değiştirir.
**Senaryo:** Mülakatçı "neden Excel yetmiyor?" diyor. → Excel "bugün 6 kişi eşiği geçiyor, prim şu kadar tutar" der. Eşik gelince yakın olan hızlanır, uzak olan bırakır, kolay işi kapan geçer. Bu araç o değişikliği hesaplar.
**Anahtar:** davranış değişir, Excel sabit sayar

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Prim sistemi tasarlayan müdür, İK ya da ücret uzmanı, ekip lideri kullanır. Çalışan bu ekrana girmez.
**Akış:** Kuralı bloklarla kur → ekibi tanımla ya da dökümü yükle → dene → açıkları gör → öneriyi dene → kuralları karşılaştır
**Ekran:** tesvik/kural.webp | Kural sekmesi: brüt taban, işveren maliyet katsayısı ve bloklar; sağda kural düz Türkçe okunuyor
**Anahtar:** tasarlayan kullanır, bloklar, düz Türkçe

### Senin koyduğun kurallar
**Ne işe yarar:** Oyun kuramını gösterip geçen bir parça istemedin; araç kendi kuralını ve kendi dökümünü alıyor. Sahadaki derdin "yük hep aynı kişilere biniyor" idi, sonuç ekranının ilk grafiği bu yüzden "Zor iş kimde?". Çalışanların katılacağı bir yarışma da istemedin.
**Ekran:** tesvik/zor-is.webp | Beş kişinin satırlarının %61'i zor; ekip geneli %30
**Anahtar:** kendi kuralın, zor iş grafiği, yarışma yok

## Çalışma mantığı

### Beş çalışan tipi
**Nerede:** `web/js/model.js` → `TIPLER`
**Ne işe yarar:** Hızlı, Titiz, Ortalama, Bedavacı ve Yeni başlayan. Her birinin hızı, hatası ve prime ne kadar tepki verdiği farklıdır. Kendi dökümünü yüklersen hız ve hata oradan gelir.
**Dikkat:** Dürüstlük ve prime duyarlılık dökümde görünmez; tip varsayımıdır ve öyle yazılır.
**Anahtar:** hız dökümden, huy varsayım

### Herkes kendi çıkarına bakarsa
**Nerede:** `web/js/denge.js`
**Ne işe yarar:** Sırayla her kişi "ötekiler böyle yaparken benim için en iyisi ne?" diye sorar. Kimse tek başına değiştirmek istemeyene kadar tur döner. Buna Nash dengesi denir. Araç sonunda kimsenin kayda değer kazancı kalmadığını ayrıca denetler.
**Senaryo:** Ekip primi neden çoğu kişiyi hızlandırmaz? → 20 kişilik ekipte senin fazladan satırının yirmide biri sana döner. Ekip küçülünce pay büyür ve etki artar.
**Anahtar:** en iyi tepki, kimse değiştirmek istemez, yirmide bir

### Kolay iş kapma
**Ne işe yarar:** Zor satır kolayın 1,8 katı sürer. Prim satır sayıyorsa kolay işi seçen aynı emekle daha çok kazanır; zor iş seçmeyene kalır. Zorluğa göre saymak bu farkı kapatır.
**Anahtar:** 1,8 kat süre, satır değil emek

### Açıklar ve "Öneriyi dene"
**Nerede:** Açıklar sekmesi; `web/js/acik.js`
**Ne işe yarar:** Araç 16 tür açık arar: eşikte durma, bedavacılık, hata gizleme, ücretten kesinti gibi. Çoğunun yanında bir düzeltme vardır; denersen önceki ve sonraki sayılar yan yana gelir.
**Senaryo:** Hata başına ücretten kesinti koydun. Araç neden kırmızı yazıyor? → İş Kanunu 38. maddeye göre ücret kesme cezası ancak sözleşmede yazan nedenle verilir ve ayda iki gündeliği aşamaz. Kesintiyi yalnız primden yapmayı önerir. Bu bir hukuk görüşü değildir.
**Ekran:** tesvik/aciklar.webp | Açık kartı: ne oluyor, kime biniyor, ne önerilir
**Anahtar:** 16 açık, düzeltmeyi dene, madde 38

### Brüt ücret ve işverene maliyet
**Nerede:** Kural sekmesi → İşveren maliyet katsayısı
**Ne işe yarar:** Ücretler brüttür. İşveren üstüne SGK ve işsizlik payı öder; 2026'da indirimsiz brütün 1,2375 katı. Katsayıyı yazarsan sonuç "işverene 1.226 ₺" gibi ikinci tutarı da verir.
**Dikkat:** Katsayı tutarı büyütür, yüzdeyi değiştirmez; çünkü primli ayı da primsiz ayı da çarpar.
**Alternatifler:** Oranı koda gömmek: indirimler sektöre ve yıla göre değişir, eskiyen oran sessizce yanlış rakam üretirdi.
**Anahtar:** brüt, 1,2375, oranı sen yazarsın

### Kendi dökümünle denemek
**Nerede:** Ekip sekmesi → Kendi dökümümden
**Ne işe yarar:** Kişi, satır ve saat sütunları yeter. Araç her kişinin hızını çıkarır ve modeli bugünkü davranışı verecek biçimde ayarlar. Adlar "Kişi 01" diye değiştirilir, dosya saklanmaz.
**Anahtar:** üç sütun, takma ad, saklanmaz

## Mimari ve teknoloji

### Neden tarayıcıda?
**Ne işe yarar:** Performans dökümü kişisel veridir, cihazdan çıkmaması gerekir. Hesap bir saniyenin altında, arka planda yapılır; sunucu gerekmez.
**Alternatifler:** Sunucuda hesap: kişi verisi dışarı çıkar. Excel makrosu: kurumlarda kapalı olur, denge hesabı ağır kalır.
**Anahtar:** kişisel veri, arka planda, sunucu yok

### Neden yapay zekâ ajanı değil?
**Ne işe yarar:** Çalışanı taklit eden bir dil modeli her seferinde başka cevap verir ve nedenini açıklayamaz. Burada aynı girdi hep aynı sonucu verir ve her kişinin yanında nedeni yazar.
**Alternatifler:** Tek bir "esneklik" katsayısı: kimin neden değiştiğini söylemez.
**Anahtar:** aynı girdi aynı sonuç, nedeni yazar

## Ürün kararları

### Claude ile kullanım
**Ne işe yarar:** "Bizim dökümümüzle bu primin açıklarını bul" diyebilirsin; sunucu bilgisayarında çalışır, yalnız izin verdiğin klasörü okur.
**Dikkat:** Bir ayarın adı `kisi_sayisi` idi ve ekip büyüklüğü sanılıyordu: 1 yazınca 20 kişi hesaplanıp tabloda tek satır çıkıyordu. Adı `tabloda_goster` oldu. Yapay zekâ bir aracı adına bakarak doldurur; ad yanlış anlaşılıyorsa cevap da yanlış olur.
**Anahtar:** izinli klasör, ad açık olmalı

### Kuralları yan yana koymak
**Ne işe yarar:** En çok dört kural aynı ekipte denenir. "En dengeli" sırası yalnız çıktıya bakmaz; maliyet, hata, zor iş yükü ve açık sayısı da girer.
**Ekran:** tesvik/karsilastir.webp | Satır başı prim ile dengeli kural: çıktı yakın, zor iş yükü %61 yerine %30
**Anahtar:** dört kural, tek ölçüte bakmaz

## Kalite

### Model doğru mu?
**Ne işe yarar:** Prim etkisi yayımlanmış bir araştırmayla karşılaştırıldı: satır başına 0,50 ₺ prim modelde yaklaşık %29 artış veriyor, araştırma %20–36 arası buluyor. Varsayımlar yarıya inip bir buçuk katına çıkınca sonucun yönü değişiyor mu, araç bunu da gösterir.
**Senaryo:** Mülakatçı "bu sayılar uydurma değil mi?" diyor. → Hız ve hata dökümden gelir, huylar varsayımdır ve öyle yazar. Tek bir rakam değil, yön ve aralık sunarım.
**Sayılar:** Test = 29; Ekran denetimi = 20; Modelde 0,50 ₺ prim = +%29
**Anahtar:** araştırmayla karşılaştır, yön ve aralık

### Sınırlar
**Ne işe yarar:** İşe giriş çıkış, kayırma ve zamanla öğrenme modellenmez. Tempo normalin 1,3 katını geçemez. Örnek taban 30.000 ₺ bugünkü asgari ücretin altındadır; kendi tabanını yazmalısın, çünkü taban yükselince aynı prim daha az etki eder.
**Anahtar:** sade model, tempo tavanı, kendi tabanın
