# Kesit İstatistik proje dosyası

Kesit İstatistik, istatistiği formülden değil karardan başlatan Türkçe bir eğitimdir. Önce veriyi görür, sonra hesabı yapar, en sonda "ne karar veririm, neyi söyleyemem" sorusunu cevaplarsın. Kaynaklar: kesit-istatistik `docs/PROJE.md`, `NASIL.md`, `DURUM.md`. Canlı: kesit.ysfdurak.com/istatistik (veriler kurgusal).

## Bir bakışta

### Kesit İstatistik tek ekranda
**Nerede:** kesit.ysfdurak.com/istatistik → Ana sayfa
**Ne işe yarar:** Tek bir grafikle başlar: bir işlem uzayınca ortalama 6'ya çıkar, ortanca 3'te kalır. "Hangisi tipik süre?" sorusu ilk dersin konusudur.
**Ekran:** kesit-istatistik/ana.webp | Ana sayfa: tek uzun işlem ortalamayı kaydırıyor, ortancayı kaydırmıyor
**Sayılar:** Ders = 120 (30 modül); Kesit verisiyle görev = 363; Vaka = 13; Alıştırma türü = 33 (her açılışta yeni sayı)
**Anahtar:** önce veri, ortalama ve ortanca, karar

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** İstatistik dersleri ya formül ezberletir ya da on sayılık örnekle çalışır. İşte gelen veri binlerce satırdır, eksiği vardır, birkaç uç değer taşır. Sorulan da "p kaç" değil, "bunu yayalım mı"dır.
**Anahtar:** oyuncak veri, gerçek boyut, yayalım mı

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Dört yol var: veri analizi ve BI, veri bilimi, makine öğrenmesi, süreç ve kalite analizi. Senin işine en yakını sonuncusu: kontrol grafiği, ölçüm sistemi, süreç yeterliliği.
**Akış:** Anla → gör → çöz → dene → aktar → Kesit verisiyle hesapla → kararını yaz
**Ekran:** kesit-istatistik/atolye-tel.webp | Alıştırma atölyesi telefonda: 33 soru türü, denenen ve doğru sayısı
**Anahtar:** dört yol, süreç ve kalite, beş adım

### Kesit ailesindeki yeri
**Ne işe yarar:** Aynı kurgusal şirketler Kesit SQL, Power BI ve Python'da da var. Tabloyu SQL ile çeker, Python ile test eder, Power BI ile gösterir, burada yorumlarsın.
**Senaryo:** "Neden dört uygulamada aynı veri?" → Depoda da malı her bölüm için ayrı saymazsın. Aynı sayı dört ekranda aynı çıkmalı; çıkmıyorsa biri yanlış hesaplıyordur ve bunu görürsün.
**Ekran:** kesit-istatistik/vakalar.webp | Kesit verileriyle: 6 ortak veri setinde 13 vaka
**Anahtar:** ortak veri, SQL, Python, Power BI

## Çalışma mantığı

### Bir görev nasıl denetleniyor?
**Nerede:** Ders sayfası → "Kesit verisiyle hesapla"; `docs/v10-alistirma.js`
**Ne işe yarar:** Cevabı yazarsın, program kabul aralığıyla karşılaştırır. Virgülü de noktayı da anlar. Oran istenirken yüzde yazarsan bunu söyler. Çözümü açınca Python kodunu ve kabul aralığını görürsün. Temel 12 derste bu panel kapalı gelir ve isteğe bağlıdır.
**Ekran:** kesit-istatistik/gorev.webp | Ders 5: teslim süresinin ortalaması 37,74 doğru; ortancanın çözümü açık
**Anahtar:** kabul aralığı, virgül ve nokta, yüzde ve oran

### Kabul aralığı neden göreli?
**Ne işe yarar:** 0,0012 ile 1.228 için aynı sabit pay kullanılamaz. Cevabın %0,5'i ya da istenen son basamağın yarısı, hangisi büyükse o alınır. Sayım sorusunda ("kaç sipariş?") tam doğru istenir.
**Senaryo:** Öğrenci "1.228" yazıyor, doğru cevap 1228. → Nokta Türkçede binlik ayracıdır. Program iki okumayı da dener, uyanı kabul eder ve nasıl okuduğunu yazar.
**Anahtar:** göreli pay, sayımda tam doğru, binlik nokta

### Cevap anahtarı nereden geliyor?
**Nerede:** `alistirma_v10.py`
**Ne işe yarar:** Cevabı kimse elle yazmaz. Görevin Python kodu gerçek veride çalışır, çıkan sayı cevap olur. Aynı kod ders defterine, aynı cevap Excel kitabına girer.
**Alternatifler:** Cevabı elle yazmak: kod ile cevap zamanla ayrılır, hangisinin doğru olduğu bilinmez.
**Akış:** Veri → görev kodu çalışır → cevap → uygulama, defter (.ipynb) ve Excel kitabı
**Anahtar:** cevap koddan, tek kaynak, üç çıktı

### Bir vaka nasıl ilerliyor?
**Ne işe yarar:** Önce tahmin edersin, sonra yöntemi seçersin, SQL, Python ve DAX kodunu görürsün, sonucu okur ve karara çevirirsin. En sonda "bu analiz neyi söyleyemez" yazar.
**Senaryo:** Yeni tasarımda satın alma %10,9'dan %14,6'ya çıkıyor. "Yayalım mı?" → Fark 3,76 puan, ama güven aralığı 0,85 ile 6,68 arasında. Karar alt uca bakar: gerçek kazanç 1 puanın altındaysa da maliyeti karşılıyor mu?
**Ekran:** kesit-istatistik/vaka.webp | A/B vakası: sonuç tablosu, hata çubuklu grafik ve kararın sınırı
**Anahtar:** önce tahmin, güven aralığı, alt uç, sınır

### Şıklar cevabı ele vermesin
**Nerede:** `tests/soru-denetimi.cjs`
**Ne işe yarar:** Konuyu bilmeyen birini taklit eden küçük bir program şıkları yalnız biçimine bakarak seçer. İlk ölçümde %82 doğru yaptı: doğru şık çoğu zaman uzunluğundan belli oluyordu. Sorular yeniden yazıldı; bugün %35, şans payı %25.
**Dikkat:** İki ölçümde şık sayısı ve yöntem aynı değil; yön doğru, oranlar birebir kıyaslanmaz.
**Anahtar:** kör çözücü, dört makul şık, şans payı

## Mimari ve teknoloji

### Neden tarayıcıda Python çalışmıyor?
**Ne işe yarar:** Görevlerin cevabı değişmez; bir kez hesaplanıp saklanır. Her ziyaretçiye yaklaşık 10 MB'lık Python indirmek ilk açılışı yavaşlatırdı. Kodu çalıştırmak isteyen dersin defterini indirir.
**Alternatifler:** Tarayıcıda Python (Kesit Python böyle çalışır; orada öğrencinin kendi kodunu denemesi gerekir).
**Anahtar:** hazır cevap, hızlı açılış, defteri indir

### Üretim ve yayın
**Ne işe yarar:** İçerik bizim bilgisayarda Python betikleriyle üretilir, `docs` klasörüne yazılır, Cloudflare yayınlar. Mutfakta pişirip servise tabak göndermek gibi. Uygulama sunucusu yoktur.
**Alternatifler:** React gibi bir çatı: 120 sabit ders için gereksiz bir derleme katmanı.
**Anahtar:** üretilen dosya, statik site, Cloudflare

### İlerleme nerede duruyor?
**Ne işe yarar:** Tarayıcıda üç ayrı kayıtta: ders cevapları, atölye ve vakalar, Kesit görevleri. Yedek dosyası üçünü birden taşır. İki sekme açıkken biri öbürünün kaydını silmez. Üçü de beş Kesit'in ortak kayıt dosyasıyla yazılır.
**Dikkat:** Üç kayıt uygulama katman katman büyüdüğü için oluştu. Bugün baştan kurulsa tek kayıt olurdu.
**Anahtar:** üç kayıt, tek yedek, iki sekme

## Ürün kararları

### Tekrar bölümü
**Ne işe yarar:** Çözdüğün görev 1, 3, 7, 16 ve 35 gün sonra yeniden gelir; yanlış yaparsan ertesi güne döner. Yalnız yanlışı sormak yetmez: unutulan çoğu zaman bir kez doğru yapılmış olandır.
**Dikkat:** Yalnız derslerin üç sorusu tekrara girer. Sınav, belge ve günlük seri yoktur.
**Anahtar:** aralıklı tekrar, 1-3-7-16-35 gün, yedek hatırlatması

### Yapay zekâ ve uzman onayı
**Ne işe yarar:** Kapsamı, hedef kitleyi ve ürün kararlarını sen belirledin; kod ve içerik Claude ile yazıldı. Hesaplar SciPy ile karşılaştırıldı, ama yöntem anlatımını bir istatistikçi incelemedi. README ve DURUM bunu açıkça yazar.
**Senaryo:** Mülakatçı "içeriğin doğruluğuna kim kefil?" diyor. → Sayılara bilinen kütüphaneler kefil. Anlatıma henüz bir uzman kefil değil; bunu sınır olarak yazdık, sonraki adım o inceleme.
**Anahtar:** SciPy, uzman incelemesi yok, açıkça yazmak

### Ekranda sürüm kodu yok
**Ne işe yarar:** Ekranın bir yerinde "V9" yazıyor, görev paneli V10 aşamasından geliyordu. Öğrenciye bir şey söylemediği için 24 Aralık 2026'da kaldırıldı.
**Dikkat:** Menüde birbirine benzeyen dört kapı duruyor: Atölye, Kavramı gör, Konu panoları, Alıştırma atölyesi. Birleştirme kararı sende.
**Anahtar:** V9 rozeti, kullanıcı dili, menü kararı

## Kalite

### Hesaplar nasıl sınandı?
**Ne işe yarar:** Tarayıcıdaki hesap motoru 39 sabit SciPy sonucuyla her değişiklikte karşılaştırılır. Ayrıca yaklaşık 4.000 rastgele girdide 8.000 karşılaştırma yapıldı. 33 alıştırma türünün her biri 300 kez üretilip kontrol edilir.
**Sayılar:** SciPy referansı = 39; Rastgele karşılaştırma = 8.000; Alıştırma üretimi = 33 × 300
**Anahtar:** SciPy, rastgele girdi, tekrar üretim

### Belgedeki sayı içerikten gelir
**Nerede:** `tests/sayilar.cjs`
**Ne işe yarar:** 7 Aralık'ta bir derse 3 görev eklendi, README 360 demeye devam etti; doğrusu 363'tü. Artık sayılar içerikten sayılır, belge tutmazsa test durur. Raf etiketiyle sistem stoğunu karşılaştırmak gibi.
**Anahtar:** 363 görev, içerikten sayım, etiket ve stok

### Sınırlar
**Ne işe yarar:** Gerçek öğrenciyle deneme yapılmadı. Kardeş depodaki veri değişirse cevaplar kendiliğinden yenilenmez, betik yeniden çalıştırılır. Excel kitapları LibreOffice'te denendi, gerçek Excel'de denenmedi.
**Anahtar:** pilot yok, elle yeniden üretim, Excel denemesi
