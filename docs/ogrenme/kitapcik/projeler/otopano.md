# Otopano proje dosyası

Otopano Excel raporunu olduğu gibi okur, tek sayfalık yönetici özetine çevirir ve raporda yazan toplamların tutup tutmadığını denetler. Tarayıcıda tek dosya, Excel'de eklentidir. Kaynaklar: otopano `docs/PROJE.md`, `docs/KULLANICI_GOZUYLE.md`, `docs/ARSIV.md`.


## Bir bakışta

### Otopano tek ekranda
**Nerede:** `Otopano.html` → dosyayı bırak → Özet
**Ne işe yarar:** Özetin başında tek cümle durur: bu dönem kaç, geçen yıla göre ne kadar değişti, değişimi kim yaptı. Altındaki kartlara tıklayınca sayının hangi satırlardan geldiği açılır.
**Ekran:** otopano/ozet.webp | Yönetici özeti: tek cümle, kartlar ve kıyas
**Sayılar:** Denenen gerçek dosya = 621; Doğrulanan toplam = 2.911; Yanlış uyarı = 256'dan 0'a; Dışarı giden veri = 0
**Anahtar:** tek cümle, kart, satırları göster

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Elimizdeki Excel çoğu zaman rapordur: aylar yan yana, hücreler birleşik, arada toplam satırları var. Hazır araçlar düzgün tablo ister. Raporu her ay elle düzeltmek saat alır.
**Alternatifler:** Excel'deki Copilot ve Verileri Çözümle (düzgün tablo ister), Power BI (model kurmak gerekir), elle özet tablo (her ay baştan).
**Ekran:** otopano/acilis.webp | Açılış: solda dosya alanı, sağda raporun nasıl özete döndüğü
**Anahtar:** rapor biçimi, düzeltmeden okuma

### Kimin için ve akış
**Ne işe yarar:** Her ay yönetime rapor gönderen kişi için. Dosyayı açmadan da başlanır: Excel'de tabloyu kopyala, Otopano'da Ctrl+V.
**Akış:** Raporu bırak → program düzeltir ve ne yaptığını yazar → toplamlar denetlenir → özet çıkar → gerekirse sütun rolünü düzelt → Excel, PDF ya da metin olarak gönder
**Anahtar:** bırak, denetle, gönder

### Raporun kendi hatasını bulmak
**Ne işe yarar:** Yazan her toplam satırlardan yeniden hesaplanır. Tutmuyorsa hangi satır ve neden, yazar: "7. satırdaki sayı metin olarak yazılmış; Excel toplamına girmemiş."
**Senaryo:** Genel toplam 8.466 yazıyor, satırların toplamı 9.877. Yönetime hangisini gönderirsin? → Hiçbirini, önce nedenine bakarsın. Otopano farkın 5. satırdaki değere eşit olduğunu söylüyor: toplam formülü o satırı almamış. Formülü düzeltir, sonra gönderirsin.
**Ekran:** otopano/denetim.webp | Denetim: iki toplam tutmuyor, nedeni satır numarasıyla yazıyor
**Anahtar:** yeniden hesap, satır numarası, neden

## Çalışma mantığı

### Sütunun ne olduğunu nasıl anlıyor?
**Ne işe yarar:** Önce değerlere bakar, ada sonra. Tarih mi, toplanacak sayı mı, plan mı, bölge gibi bir başlık mı? Yaş, puan, oran ve birim fiyat toplanmaz, ortalaması alınır.
**Dikkat:** Yanılabilir. "Program bu veriyi şöyle okudu" satırındaki Düzelt ile rolü değiştirirsin.
**Anahtar:** önce değer, sonra ad, toplanmayan ölçü

### Ne değişti, nereye bakmalı?
**Ne işe yarar:** Değişimler yüzdeye göre değil tutara göre dizilir. Her grup kendi geçmişiyle kıyaslanır: "3 aydır düşüyor", "bu dönem hiç kayıt yok".
**Senaryo:** Bir ürün 1.000'den 11.000'e, öteki 14 binden 111 bine çıktı. Hangisi üstte durmalı? → İkincisi. Birincinin yüzdesi daha büyük, ama yöneticiyi ilgilendiren 97 binlik artış.
**Anahtar:** tutara göre sıra, kendi geçmişi

### Yarım dönem tuzağı
**Ne işe yarar:** Son haftanın pazarı dosyada yoksa 6 gün 7 günle kıyaslanır ve düşüş varmış gibi görünür. Program eksik günü veriden anlar ve özeti bir önceki tam haftadan kurar.
**Anahtar:** eksik gün, tam hafta

### Veri kontrolü
**Nerede:** Veriyi düzelt → Veri kontrolü
**Ne işe yarar:** Farklı yazılmış adları birleştirir, toplam satırlarını çıkarır, aykırı değeri gösterir. Her düzeltmeyi kapatabilirsin; dosyan değişmez.
**Ekran:** otopano/kontrol.webp | Veri kontrolü: bulunanlar ve açılıp kapanan düzeltmeler
**Anahtar:** aç kapat, dosya değişmez

### Formül aracı ve tarih
**Nerede:** Formül ve araçlar → Formüller
**Ne işe yarar:** DÜŞEYARA'yı sütun numarası saymadan kurar, Excel'de yazılacak formülü gösterir.
**Senaryo:** DÜŞEYARA ile tarih getirdin, hücrede 45.823 yazıyor. Veri mi bozuk? → Hayır. Excel tarihi gün sayısı olarak tutar; tarih gibi görünmesini hücrenin biçimi sağlar. Araç bu biçimi kaynağından alır.
**Ekran:** otopano/formul.webp | Formül aracı: seçenekler, önizleme ve Excel'deki karşılığı
**Anahtar:** formül önizleme, tarih gün sayısı, hücre biçimi

## Mimari ve teknoloji

### Neden tek dosya?
**Ne işe yarar:** `Otopano.html` e-postayla gider, çift tıkla açılır. İnternet, üyelik, kurulum istemez. Sayfanın dışarı bağlanması yasaktır.
**Alternatifler:** Sunuculu uygulama: raporu yüklemek gerekirdi. Masaüstü program: kurulum izni isterdi.
**Anahtar:** çift tık, internetsiz, bağlantı yasak

### Neden bir de Excel eklentisi?
**Ne işe yarar:** Rapor zaten Excel'dedir; çıkmak istemeyen için aynı işi şeritten yapar. Sonucu yeni sayfaya yazar, kendi sayfan bozulmaz.
**Alternatifler:** Yalnız tarayıcı: tek kod olurdu, ama Excel'den çıkmak gerekirdi.
**Dikkat:** Kurallar iki dilde ayrı yazılıdır. Biri değişince öteki de değişir; aynı dosyalar iki tarafta denenir.
**Anahtar:** şerit, yeni sayfa, iki dilde kural

### Küp arşivi
**Ne işe yarar:** Şirket küpü yalnız son yılları tutuyorsa eski yıl yılbaşında düşer. Arşiv her çekimi kendi dosyana yazar; değişen değerin eskisi de kalır.
**Anahtar:** eski yıllar, değişim günlüğü, tek dosya

## Ürün kararları

### Neden yapay zekâ yok?
**Ne işe yarar:** Aynı dosya her zaman aynı sonucu vermeli ve her sayının satırı gösterilebilmeli. Rapor da şirketin dışına çıkmamalı.
**Alternatifler:** Dil modeli daha esnek okurdu, ama iki seferde iki farklı özet verebilir ve nedenini gösteremezdi.
**Anahtar:** aynı sonuç, satır kanıtı

### Emin değilse susmak
**Ne işe yarar:** Yanlış uyarı, uyarının hepsine olan güveni bitirir. Program toplamın neyi topladığını anlayamazsa hüküm vermez. 383 gerçek iş kitabında önceki sürümün 256 uyarısının hepsi yanlıştı; şimdi 8 uyarı var, hepsi doğru.
**Anahtar:** yanlış alarm, güven, gerçek dosya

## Kalite

### Testler yeşilken neden yanlıştı?
**Ne işe yarar:** İlk testler düzgün listelerle yazılmıştı. Birleşik hücreli raporda üç vardiyadan yalnız biri sayılıyordu ve kimse görmedi. Artık beklenen sayı programdan ayrı hesaplanıyor, örnekler gerçek raporlardan geliyor.
**Anahtar:** bağımsız beklenen sayı, gerçek rapor biçimi

### Sınırlar
**Ne işe yarar:** Excel'de 50 bin satırlık özet yaklaşık 1,5 dakika sürer; tarayıcı 300 bin satırı 4,5 saniyede açar. Süzülmüş ALTTOPLAM'ı ayırt edemez. Eklentide bir sayfadaki tablolardan yalnız seçili olan özetlenir.
**Anahtar:** büyük dosyada tarayıcı, ALTTOPLAM, tek tablo
