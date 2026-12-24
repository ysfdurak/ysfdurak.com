# Kıvılcım proje dosyası

Kıvılcım, kısa molalar için 50 zihin oyunu. Hesap istemez, reklam göstermez, seni yalnız kendi geçmişinle karşılaştırır. Kaynaklar: kivilcim-zihin-oyunlari `docs/PROJE.md`, `docs/kararlar.md`. Canlı: kivilcim.ysfdurak.com.

## Bir bakışta

### Kıvılcım tek ekranda
**Nerede:** kivilcim.ysfdurak.com → Bugün
**Ne işe yarar:** Günün üç oyununu hazır verir, kaldığın oyunları ve az oynadığın alanlardan önerileri gösterir.
**Ekran:** kivilcim/ana.webp | Ana sayfa: solda haftalık seri, sağda günün üç oyunu, altta kaldığın yer
**Sayılar:** Oyun = 50 (7 alan); Düzey = 10 (oyun başına); Düzey atlama = %85 başarı; Hesap = yok (kayıt tarayıcıda)
**Anahtar:** günün karışımı, 50 oyun, hesapsız

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Beş dakikalık molada oyun açmak için hesap, reklam ya da "beyin yaşı" puanı gerekmez. Kıvılcım'da adres açılır, oyun başlar.
**Dikkat:** Bilimsel bir iddiası yoktur ve bunu sonuç ekranında yazar: sonuç yalnız o oyuna aittir.
**Anahtar:** kısa mola, bilimsel iddia yok, engelsiz başlangıç

### Kimin için, nasıl oynanır?
**Ne işe yarar:** Telefonda ya da bilgisayarda kısa mola veren yetişkin için. Kartın üstüne basınca üç satırda nasıl oynandığı çıkar; istersen önce kaydedilmeyen deneme turu oynarsın.
**Akış:** Oyunu seç → üç adımı oku → oyna → yıldızını gör → sonraki düzey
**Ekran:** kivilcim/acilis-tel.webp | Oyun açılışı: üç adım, başla düğmesi, deneme turu; düzey seçimi kapalı bölümde
**Anahtar:** üç adım, deneme turu, oyunu özelleştir

### Oyunlar nasıl gruplanıyor?
**Nerede:** Oyun kütüphanesi
**Ne işe yarar:** Yedi alan var: strateji 12, hafıza 11, dikkat 11, işlem 7, dinleme 4, sözel 3, uzamsal 2. Süre baskısı istemeyen "Sakin" süzgecini açar; orada 15 oyun var.
**Ekran:** kivilcim/oyunlar.webp | Kütüphane: üstte alan süzgeçleri ve Sakin, altta oyun kartları
**Anahtar:** yedi alan, Sakin süzgeci, arama

### Senin kararların
**Ne işe yarar:** 15 Aralık 2026'da üç karar yazıldı: oyun sitede ayrı "Yan projeler" bölümünde durur, tam İngilizce sürümü olur, kurum paketi olmaz.
**Senin projelerinde:** İş araçlarında kurum kiti var, burada yok. Oyun zaten herkese açık adreste oynanıyor; kurumda ayrıca kurmak bir şey kazandırmıyordu.
**Anahtar:** yan proje, İngilizce sürüm, kurum paketi yok

## Çalışma mantığı

### Düzey nasıl atlanıyor?
**Nerede:** `games.js` → `endGame`
**Ne işe yarar:** Kısa turda %85 ve üstü bir düzey yukarı, %55'in altı bir düzey aşağı taşır. Arası yerinde kalır. Bu boşluk, oyuncunun iki düzey arasında gidip gelmesini önler.
**Senaryo:** 10 soruda 8 doğru yaptın. Ne olur? → Düzey değişmez, bir yıldız alırsın. Dokuz doğru yapsaydın hem düzey açılır hem iki yıldız gelirdi.
**Anahtar:** %85, %55, arada boşluk

### Yıldız düzeyden neden ayrı?
**Ne işe yarar:** Düzey son tura bakar, inip çıkar. Yıldız o düzeydeki en iyi sonucuna bakar: %60 bir, %85 iki, %95 üç yıldız. Kötü bir gün yıldızını almaz.
**Ekran:** kivilcim/sonuc-tel.webp | Sonuç: yüzde, üç yıldız, açılan düzey ve "genel performans puanı değildir" notu
**Anahtar:** en iyi sonuç, düşmez, üç eşik

### Aynı soru neden tekrar geliyordu?
**Nerede:** `new-games.js` → `anlamCifti`
**Ne işe yarar:** Anlam Eşi her soruyu bütün listeden rastgele seçiyordu. 30 çiftten 10 soru sorunca oturumların %84'ünde bir çift ikinci kez geldi. Artık oturumda sorulan ve önceki iki oturumda sorulan çiftler atlanıyor.
**Dikkat:** Hatırlanan 20 çiftin üstüne çıkılamaz. Listede 30 çift var; 30'u da dışarıda kalsa sorulacak yeni çift kalmaz.
**Senaryo:** Dönemsel sayımda aynı rafı iki kez saydırmamak için ne yaparsın? → Sayılan rafı listeden düşersin, kalanlardan seçersin. Oyundaki düzeltme de budur.
**Ekran:** kivilcim/anlam-esi-tel.webp | Anlam Eşi: önce görev, sonra sözcük ve dört seçenek
**Anahtar:** rastgele seçim, tekrar, son iki oturum

### İki doğru cevap nasıl engelleniyor?
**Nerede:** `sozcukler.js` → `anlamYasakli`
**Ne işe yarar:** "ZENGİN'in zıttı" sorusunda YOKSUL doğruyken FAKİR yanlış şık olarak çıkabiliyordu. Şimdi doğru cevabın eş anlamlıları o turda şıklara girmiyor.
**Anahtar:** çeldirici, eş anlamlı, tek doğru cevap

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Düz JavaScript, derleme yok. Cloudflare yalnız dosya verir; oyun oynayanın cihazında çalışır. Sonra yüklenen dosya öncekinin işlevini genişletir.
**Alternatifler:** React gibi bir çatı (oyunların çoğu kendi sahnesini çizdiği için kazancı az), mağaza uygulaması (hesap, onay ve ücret ister).
**Dikkat:** Dosyalar üst üste bindiği için bir davranışın nereden geldiğini bulmak zorlaştı. Sadeleştirme bekleyen iş olarak yazılı.
**Anahtar:** derleme yok, cihazda çalışır, katmanlı dosyalar

### Telefona kurulum ve çevrimdışı
**Nerede:** `sw.js`, `tools/sw-surum.mjs`
**Ne işe yarar:** Dosyaların kopyası telefonda durur, internet yokken oyun açılır. Kopyanın adı dosyaların içeriğinden üretilir; bir harf değişse ad da değişir ve "Yeni sürüm hazır" çıkar.
**Senaryo:** Düzeltme yayında ama telefonda eskisi görünüyor. → Yeni kopya beklemede. "Şimdi güncelle"ye basılınca geçer; oyun sürüyorsa önce oyun bitmelidir.
**Anahtar:** çevrimdışı kopya, içerikten ad, güncelleme bildirimi

### İngilizce sürümde sözcükler
**Ne işe yarar:** Arayüz metni çevrildi, oyun sözcükleri çevrilmedi. KİRAZ'ın harflerinden İngilizce sözcük çıkmaz; her dilin kendi takımı var.
**Alternatifler:** Sözel oyunları İngilizcede gizlemek ya da Türkçe bırakmak. İkisi de seçilmedi.
**Anahtar:** iki sözcük takımı, çeviri değil, anagram

## Ürün kararları

### Kayıt nerede duruyor?
**Nerede:** Yolculuğum
**Ne işe yarar:** Son 500 oyun, düzeyler ve favoriler yalnız o tarayıcıda durur. Başka cihaza geçerken yedek dosyası alınır ve orada yüklenir.
**Alternatifler:** Hesap açmak ilerlemeyi cihazlar arasında taşırdı; karşılığında sunucu, veritabanı ve kişisel veri sorumluluğu gelirdi.
**Ekran:** kivilcim/yolculugum.webp | Yolculuğum: tamamlanan oyun, oynanan gün, son yedi gün (örnek ilerleme)
**Anahtar:** tarayıcıda kayıt, yedek dosyası, 500 kayıt

### Sesli oyunlar
**Ne işe yarar:** Dinleme oyunlarında ses dosyası yoktur, notaları tarayıcı üretir. Bu yüzden indirme beklenmez ve çevrimdışı çalışır.
**Dikkat:** Telefon sessizdeyse ses gelmeyebilir. Oyun penceresinde "Sesi dene" düğmesi var ve günün karışımına sesli oyun konmaz.
**Anahtar:** üretilen ses, sesi dene, karışımda yok

### Ölçüm ne görüyor?
**Ne işe yarar:** Resmî adreste hangi ekranın ve hangi oyunun açıldığı, oyunun bitirilip bitirilmediği sayılır. Skor ve cevap gönderilmez. "Hangi oyun hiç açılmıyor" sorusu buradan cevaplanır.
**Anahtar:** oyun kimliği, skor yok, yalnız resmî adres

## Kalite

### Testler
**Ne işe yarar:** 50 oyun iki ekran genişliğinde erişilebilirlik için taranır. Ayrı testler doğru cevabın iki dilde de doğru sayıldığını, sorunun tekrarlanmadığını ve ikinci sekmenin ilerlemeyi silmediğini denetler.
**Dikkat:** Erişilebilirlik taraması her oyunun yalnız ilk turunu görür. Ekran okuyucuyla baştan sona oyun denenmedi.
**Anahtar:** 50 oyun taraması, tekrar testi, iki sekme

### Sınırlar ve dürüst cevaplar
**Ne işe yarar:** Sözcük listeleri büyüdü (558 sözcük, üç zorluk); Kelime Avı her düzeyde en az on oturum yeter. Cihazlar arası eşitleme yok. Yük testi yapılmadı, çünkü sunucuda çalışan bir program yok.
**Senaryo:** Mülakatçı "bugün baştan yapsan neyi değiştirirdin?" diyor. → Daha az oyun yapar, her birini daha iyi dengelerdim. Sözcük listesinin kaç oturum yeteceğini de oyunu yazmadan önce hesaplardım.
**Anahtar:** küçük liste, eşitleme yok, daha az oyun
