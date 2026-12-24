# Kesit Excel proje dosyası

Kesit Excel, tarayıcıda çalışan Türkçe Excel eğitimidir. Formülü yazarsın; program cevabı gördüğün tabloda ve sayıları değiştirilmiş gizli bir kopyada dener. Kaynaklar: kesit-excel `docs/PROJE.md`, `NASIL.md`, `RELEASE_NOTES.md`. Canlı: kesit.ysfdurak.com/excel (veriler kurgusal).

## Bir bakışta

### Kesit Excel tek ekranda
**Nerede:** kesit.ysfdurak.com/excel → Ana sayfa
**Ne işe yarar:** Kaldığın dersi, bitirdiğin ders sayısını ve seviye testinin önerdiği modülü gösterir. Soldaki menüde dersler, beş atölye ve başvuru sayfaları durur.
**Ekran:** kesit-excel/ana.webp | Ana sayfa: ilk derse başla, seviyeni bul, formül atölyesi
**Sayılar:** Ders = 167 (22 modül); Alıştırma = 607; Excel işlevi = 212; Otomatik test = 252 (24 Aralık 2026)
**Anahtar:** Türkçe Excel, formül motoru, gizli kopya

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** İnternetteki örneklerin çoğu İngilizce yazılır (`SUMIF`, virgül); Türkçe Excel'e yapıştırınca çalışmaz. Alıştırma sitelerinin çoğu da yalnız sonucu sorar: 103 yazan geçer, formülü nasıl kurduğuna bakan olmaz.
**Senaryo:** Bir arkadaşın "YouTube'dan öğreniyorum zaten" diyor. → Videoda formülü izlersin, kendi formülünün yanlış olduğunu kimse söylemez. Burada yazdığın formül denetlenir ve hatanın nedeni yazılır.
**Anahtar:** İngilizce örnek, yalnız sonuç, denetlenmeyen formül

### Kimin için, nasıl kullanılır?
**Ne işe yarar:** Excel'i işte kullanan herkes için. Altı yol var: veri analisti, BI, operasyon ve planlama, finans ve bütçe, BT iş analisti, ofis işleri. İstersen 21 soruluk seviye testi başlangıç modülünü söyler.
**Akış:** Anlatımı oku → canlı örneğe bak → formülü kendin yaz → aşağı doldur → Kontrol et → dersin Excel dosyasını indir
**Anahtar:** altı yol, seviye testi, indirilen kitap

### Neler var, formülden başka?
**Ne işe yarar:** Özet tablo, Power Query, grafik ve pano, makro, Hedef Ara ve Çözücü de tarayıcıda çalışır. Özet tabloda bir sayıya tıklarsan aynı sonucu veren ÇOKETOPLA formülünü gösterir; böylece "pivot bu sayıyı nereden buldu" sorusu cevapsız kalmaz.
**Ekran:** kesit-excel/ozet-tablo.webp | Özet tablo atölyesi: şehir ve kanala göre adet, Ankara–Web hücresi seçili
kesit-excel/gorsellestirme.webp | Görselleştirme atölyesi: aralığı seç, grafik türünü değiştir
**Anahtar:** özet tablo, eşdeğer formül, Power Query, grafik

### Senin verdiğin yön
**Ne işe yarar:** 27 Kasım 2026'da içeriği inceleyip üç eksik söyledin: temel seviye az, veritabanı işlevleri (VSEÇTOPLA ailesi) yok, alıştırmalar gerçek Excel'e inmeli. Ders sayısı 111'den 152'ye çıktı, 12 işlev eklendi, her dersin altına Excel kitabı geldi.
**Anahtar:** içerik derinliği, VSEÇTOPLA, dersin Excel kitabı

## Çalışma mantığı

### Formül motoru ne yapar?
**Nerede:** `docs/motor/formul.js`, `islevler.js`, `kitap.js`
**Ne işe yarar:** Yazdığın metni parçalara ayırır, hangi işlemin önce yapılacağını bir ağaca dizer ve hesaplar. Türkçe harfleri, noktalı virgülü, tarihleri ve komşu hücrelere taşan sonuçları Excel gibi ele alır.
**Akış:** Metin → parçalar (işlev, hücre, sayı) → ağaç → değer → sonuç birden çoksa komşu hücrelere taşar
**Alternatifler:** Hazır motor HyperFormula (lisansı GPL ya da ücretli, dosyası büyük), formula.js (yalnız işlevler, formül metnini okumaz).
**Anahtar:** parçalara ayırma, ağaç, taşma, Türkçe yazım

### Gizli kopya neden var?
**Nerede:** `docs/motor/denetci.js` → `varyant`
**Ne işe yarar:** Cevabın ikinci kez, satırları karışmış ve sayıları değişmiş bir tabloda denenir. Sonucu elle yazan, yanlış hücreye bağlanan ya da satır sırasına güvenen burada kalır.
**Senaryo:** Öğrenci "kaç satır Mobil?" sorusuna `=103` yazıyor. → Görünen tabloda doğru. Gizli kopyada Mobil sayısı değiştiği için kalır ve "sonucu elle yazmışsınız" iletisini görür.
**Anahtar:** ikinci tablo, elle yazılan sonuç, satır sırası

### Sınır değeri: 500 ve üstü mü, 500'den büyük mü?
**Nerede:** `docs/motor/esik.js`
**Ne işe yarar:** 24 Aralık 2026'da görüldü ki 8 görev, `>=` yerine `>` yazan formülü doğru sayıyordu; çünkü tabloda tam 500 olan satır yoktu. Artık gizli kopyada bazı satırlar tam sınıra eşitlenir. Barem denerken 499, 500 ve 501 koli koymak gibi.
**Senaryo:** Prim kuralı "1.000 TL ve üstü", formülde `>1000` yazıyor. → Tam 1.000 TL satan kişi primini alamaz ve bunu ay sonunda o fark eder. Ders bu hatayı şimdi yakalıyor.
**Ekran:** kesit-excel/sinir-degeri.webp | Prim formülünde > yazılmış: görünen tabloda tutuyor, sınırdaki satırlarda kalıyor
**Anahtar:** sınır değeri, ve üstü, prim baremi

### Hatanın nedeni nasıl bulunuyor?
**Ne işe yarar:** Neden tahmin edilmez, denenir. Program `$` işaretini ya da `>` işaretini değiştirip yeniden hesaplar; sonuç düzeliyorsa neden odur. "P2 yerine P$2" diye yazar. Bulamazsa yalnız farklı satırı gösterir.
**Dikkat:** Eskiden ilk satır doğru, altı yanlışsa hep "$ işaretlerine bakın" deniyordu. `$`'ı doğru 18 yanlış cevabın 9'unda bu ileti yanlıştı.
**Anahtar:** deneyerek teşhis, $ işareti, yanlış yönlendirme

### Makro atölyesi
**Nerede:** `docs/motor/vba.js`
**Ne işe yarar:** VBA'nın sık kullanılan bölümünü çalıştırır ve yaptıklarını kaydedip koda çevirir. Gizli kopya burada uzatılır: `For r = 2 To 241` yazan makro, eklenen satırları atladığı için kalır.
**Dikkat:** Dosya, Outlook ve form işleri yoktur; bunlar `.bas` dosyası indirilip gerçek Excel'de denenir.
**Ekran:** kesit-excel/makro.webp | Makro atölyesi: kod, çalıştır düğmesi ve çalışma sayfası
**Anahtar:** VBA alt kümesi, kaydedici, sabit son satır

## Mimari ve teknoloji

### Neden sunucu yok?
**Ne işe yarar:** Hesap tarayıcıda yapılır, ilerleme de orada durur. Yazdığın formül bilgisayarından çıkmaz. Kurum isterse `docs` klasörünü kendi web sunucusuna kopyalar; kurulacak program ya da veritabanı yoktur.
**Alternatifler:** Sunuculu sürüm: hesap ve ortak sıralama gelirdi, ama parola, yedek ve bakım işi de gelirdi. Öğretmen paneli istenirse gerekir.
**Anahtar:** tarayıcıda hesap, klasörü kopyala, kurum içi

### Tek motor, iki kapı
**Nerede:** `mcp/server.mjs`
**Ne işe yarar:** Aynı motor Claude Desktop'a sekiz araç olarak da açılır: formül hesapla, çevir, alıştırma getir, denetle, grafik çiz, makro çalıştır. Ağa çıkmaz, dosya yazmaz.
**Alternatifler:** Ayrı bir MCP motoru yazmak: iki kod zamanla farklı sonuç verirdi.
**Anahtar:** MCP, sekiz araç, aynı motor

### Excel dosyası nasıl üretiliyor?
**Nerede:** `docs/js/xlsx-yaz.js`
**Ne işe yarar:** Dersin Excel kitabı indirdiğin anda tarayıcıda hazırlanır: her alıştırmaya bir sayfa, sarı hedef hücre, en sonda çözümler. Ders değişince dosya da değişir.
**Alternatifler:** 167 dosyayı önceden üretip saklamak: içerik değişince eskirdi.
**Anahtar:** anında üretim, sarı hücre, çözüm sayfası

## Ürün kararları

### İlerleme ve yedek
**Nerede:** `docs/js/durum.js`
**Ne işe yarar:** Hesap yoktur. İlerlemeyi dosyaya indirir, başka cihazda yüklersin; bu cihazdaki kayıt silinmez, eksikler eklenir. 0.9.3'ten beri seviye testinin sonucu ve son ders de taşınır.
**Dikkat:** Tarayıcı verisi silinirse ilerleme de gider. 30 gündür yedek almadıysan uygulama hatırlatır.
**Anahtar:** yedek dosyası, birleştirme, seviye sonucu

### Tekrar bölümü
**Ne işe yarar:** Çözdüğün görev 1, 3, 7, 16 ve 35 gün sonra yeniden gelir; yanlış yaparsan ertesi güne döner. Yalnız yanlışı sormak yetmez: unutulan çoğu zaman bir kez doğru yapılmış olandır.
**Dikkat:** Eskiden çözdüklerin bir günde yığılmaz, günde 10'ar sıraya girer. Sınav, belge ve günlük seri yoktur.
**Anahtar:** aralıklı tekrar, 1-3-7-16-35 gün, yedek hatırlatması

### Ne bilerek yok?
**Ne işe yarar:** Harita grafiği yok, çünkü Excel'de Bing'e bağlanır; burada veri cihazdan çıkmaz. Sayfa koruması ve dosya şifreleme yalnız anlatılır; taklidi "yaptım" sanısı verirdi.
**Anahtar:** harita grafiği, taklit etmemek, sınırı yazmak

## Kalite

### Motorun doğru olduğu nereden belli?
**Ne işe yarar:** Üç bağımsız kaynakla karşılaştırıldı: LibreOffice (300 formül), internetten bulunan 617 gerçek Excel dosyasındaki 8.578 formül ve senin bilgisayarındaki Türkçe Excel.
**Senaryo:** Mülakatçı "kendi yazdığın motoru kendi testinle mi doğruladın?" diyor. → Hayır, hakem dışarıdan: LibreOffice ve Excel'in dosyada sakladığı sonuçlar. Türkçe Excel'e 191 işlev adı soruldu; altı hata böyle bulundu.
**Sayılar:** LibreOffice karşılaştırması = 300 / 300; Gerçek dosya = 617; Gerçek formül = 8.578
**Anahtar:** bağımsız hakem, LibreOffice, gerçek Excel

### Test yeşilken hata nasıl kaldı?
**Ne işe yarar:** Testler doğru cevabın geçtiğini sınıyordu; en sık yanlış cevabın kaldığını sınayan yoktu. Şimdi her çözümün işareti bilerek bozulur: 84 denemenin 82'si reddedilir, kalan ikisinin gerekçesi yazılıdır. Aynı iş, "Yinelenen" görevinin hep boş sonuç verdiğini de ortaya çıkardı.
**Dikkat:** 0.7.0 ve sonrasında eklenen içerik gerçek Excel'de henüz denenmedi; ders kitaplarını Türkçe Excel'de açma işi sende.
**Anahtar:** yanlış cevabı sınamak, mutasyon testi, boş sonuç
