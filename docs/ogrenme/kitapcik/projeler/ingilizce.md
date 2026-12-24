# İngilizce Atölyesi proje dosyası

İngilizce Atölyesi, Türkçe konuşanlar için A1'den C2'ye İngilizce öğretir ve YDS, e-YDS, YÖKDİL'e hazırlar. Hatanın nedenini Türkçe söyler, öğrendiğini unutmadan önce yeniden sorar. Kaynaklar: ingilizce-ogrenme-atolyesi `docs/PROJE.md`, `docs/MULAKAT.md`. Canlı: ingilizce-atolyesi.ysfdurak.com.

## Bir bakışta

### İngilizce Atölyesi tek ekranda
**Nerede:** ingilizce-atolyesi.ysfdurak.com → Bugün
**Ne işe yarar:** "Bugün ne çalışayım?" sorusunu cevaplar. Tekrar, yeni kelime, cümle kurma, ünite ve okuma sırayla dizilir; süresi yazar.
**Ekran:** ingilizce/bugun.webp | Bugün: dört adımlık plan, tahmini süre ve günün kelimesi
**Sayılar:** Dilbilgisi konusu = 193; Kelime ve kalıp = 15.000+; Hikâye = 165; YDS sözlüğü = 4.702 kayıt
**Anahtar:** günlük plan, A1–C2, YDS

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Uygulamaların çoğu ya oyun gibi kelime ezberletir ya da sınav sorusu yığar. Burada hatanın nedeni Türkçe yazılır, unutulan geri gelir, sınavda süre ölçülür.
**Anahtar:** Türkçe açıklama, unutmama, süre

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Kendi başına çalışan yetişkin ve sınava hazırlanan akademisyen ya da kamu çalışanı için. Hesap açılmaz.
**Akış:** Bugün → vadesi gelen tekrar → yeni kelime → cümle kur → ünite → oku
**Ekran:** ingilizce/konu.webp | Konu anlatımı: ne zaman kullanılır, örnek cümleler ve ses
**Anahtar:** hesapsız, günlük sıra, ünite

### Senin kararların
**Ne işe yarar:** Hesap yok, veri cihazda. YDS ve YÖKDİL öncelikli, sorular özgün; ÖSYM sorusu kopyalanmaz. Bildirim sunucusu kurulmadı, yerine takvim hatırlatıcısı kondu.
**Dikkat:** Hesapsız olmanın bedeli var: cihaz değişince yedek dosyası gerekir.
**Anahtar:** hesap yok, özgün soru, takvim

## Çalışma mantığı

### Tekrar ne zaman gelir?
**Nerede:** Tekrar; `tekrar.js`
**Ne işe yarar:** Her kelimenin ve konunun kendi raf ömrü var. Doğru bildikçe uzar, yanlışta kısalır. Vadesi en yakın olan önce sorulur.
**Alternatifler:** Sabit aralık (1, 3, 7 gün): kolay ve zor kelime aynı takvimde döner. SM-2: fazla tekrar ettirir. Seçilen FSRS-6 açık kaynak ve araştırmayla sınanmış.
**Senaryo:** Kolay kelimeyi her gün sormak neden yanlış? → Hızlı tükenmeyen malı her gün saymaya benzer: emek gider, bilgi gelmez. Sayım sapma riski artınca yapılır.
**Ekran:** ingilizce/tekrar.webp | Tekrar: kelime, dilbilgisi, deyim ve yanlışlar tek yerde
**Anahtar:** raf ömrü, FSRS, tek kuyruk

### Tekrar birikirse ne olur?
**Nerede:** `yeniKota()`
**Ne işe yarar:** Bekleyen tekrar günlük hedefin üç katını aşarsa yeni kelime yarıya iner, beş katını aşarsa durur.
**Senaryo:** Rampada bekleyen tır varken yeni randevu verir misin? → Önce bekleyeni boşaltırsın. Uygulama da borç erimeden yeni kelime eklemez.
**Anahtar:** tekrar borcu, üç kat, beş kat

### Notu neden öğrenciye sormuyor?
**Ne işe yarar:** Seçerek bilmek, yazarak bilmekten kolaydır. Uygulama notu soru türünden ve süreden çıkarır: şıktan doğru "zor", yazarak doğru "iyi", beş saniyeden hızlı yazış "kolay" sayılır.
**Dikkat:** Beş saniye bir tahmin; gerçek kullanım verisiyle ayarlanmadı.
**Anahtar:** soru türü, süre, otomatik not

### Çeviri sorusunda "yanlış" demek
**Nerede:** `app.js` → `grCheck`, `qFb`
**Ne işe yarar:** Cevap bir kabul listesiyle karşılaştırılır. Listede yoksa artık "Yanlış" değil "Listemizdeki cevapla aynı değil" yazar ve kabul edilen biçimler görünür. "10" ile "ten" eşit sayılır.
**Dikkat:** Listede olmayan doğru çeviri yine tekrar listesine düşer.
**Senaryo:** Okuttuğun barkod sistemde yok. Ürün yanlış mı? → Hayır, tanımsız. Ekran da "yanlış" derse çalışan doğru ürünü geri götürür.
**Ekran:** ingilizce/ceviri-tel.webp | Listede olmayan çeviri: ileti ve kabul edilen altı biçim
**Anahtar:** kabul listesi, rakam ve yazı, tanımsız cevap

### Türkçe klavye tuzağı
**Nerede:** `app.js` → `grN`
**Ne işe yarar:** "fılm" ya da "TİCKET" yazan kişi hatasını göremez, çünkü harfler neredeyse aynıdır. İngilizce cevapta ı ve İ artık i sayılır.
**Anahtar:** noktasız ı, büyük İ, görünmez hata

### Tamamlandı bilgisi neye dayanıyor?
**Ne işe yarar:** Eskiden konuşma görevi "yaptım" düğmesiyle hiç konuşmadan bitiyordu. Şimdi söylenen ya da yazılan metin en az kelime sayısını geçmeli.
**Dikkat:** Bu, işin yapıldığını gösterir; cümlenin doğru olduğunu göstermez. Ekranda yazar.
**Anahtar:** beyan değil kanıt, sayım fişi

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Sunucuda çalışan program yok. Cloudflare dosyaları dağıtır, her şey tarayıcıda olur. Ders metinleri ve sınav soruları ancak gerekince iner.
**Alternatifler:** React ve derleme: bu yapıda kazancı düşük. Sunucu ve hesap: cihazlar arası eşitleme verirdi, gizlilik sözünü bozardı.
**Anahtar:** derleme yok, gerekince iner, çevrimdışı

### Sınavda adım adım çözüm
**Nerede:** Sınav merkezi
**Ne işe yarar:** "Doğru cevap B" yetmez; öteki şıkların neden elendiği de yazılır. Cümle çözümlemesi geliştirme sırasında bir kez yapılır ve hazır veri olarak yayımlanır.
**Alternatifler:** Çözümlemeyi telefonda yapmak: onlarca MB model inerdi.
**Dikkat:** Emin olunmayan şıkta not yazılmaz.
**Ekran:** ingilizce/sinav-merkezi.webp | Sınav merkezi: taktikler, soru türü raporu ve YDS kelimeleri
**Anahtar:** önceden hesap, şık eleme, boş bırakma

## Ürün kararları

### Yapay zekâ neden bağlı değil?
**Ne işe yarar:** Uygulama hiçbir yapay zekâ hizmetine bağlanmaz; maliyet ve hesap yok. Rol oyununu kendi yapay zekânda sürdürmek istersen hazır metni kopyalarsın.
**Ekran:** ingilizce/rol-oyunu.webp | Rol oyunu: otel, doktor, toplantı, tedarikçi görüşmesi
**Anahtar:** ücretsiz, hazır istem, veri çıkmaz

### İlerleme nerede duruyor?
**Nerede:** Profil → yedek
**Ne işe yarar:** Bütün ilerleme tek kayıt olarak tarayıcıda durur. Yedek dosyası alıp başka cihazda yüklersin.
**Alternatifler:** Hesap ve sunucu cihazları kendiliğinden eşitlerdi; karşılığında kişisel veri, bakım ve maliyet gelirdi.
**Dikkat:** Tarayıcı verisi silinirse ve yedek yoksa ilerleme gider.
**Anahtar:** tek kayıt, yedek dosyası, cihazda

### Kurma önerisi ne zaman çıkar?
**Ne işe yarar:** Sayfa açılır açılmaz değil, ilk ders bitince sorulur. O anda söyleyecek bir şey vardır: yarın tekrarların hazır.
**Anahtar:** önce değer, ders sonu, ana ekran

## Kalite

### Testler ve sınırlar
**Ne işe yarar:** Her değişiklikte tekrar motoru, günlük plan, sınav soruları, cevap denetimi ve eski kaydın korunması denenir.
**Dikkat:** Seviye etiketleri öğretmen onayı bekliyor. Telaffuz ölçülmez, yalnız kelime aranır. Puan tahmini gerçek ÖSYM puanıyla doğrulanmadı.
**Senaryo:** Mülakatçı "tahmin edilen puana güvenebilir miyim?" diyor. → Hayır, yön gösterir. Son üç denemenin aralığından çıkar; gerçek sınav sonucuyla karşılaştırılmadı.
**Anahtar:** cevap denetimi, öğretmen onayı, tahmin doğrulanmadı
