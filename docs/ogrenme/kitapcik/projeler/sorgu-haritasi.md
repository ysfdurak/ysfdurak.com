# Sorgu Haritası proje dosyası

Sorgu Haritası bir SQL sorgusunu çalıştırmadan okur. Hangi tablolardan geçtiğini çizer, rapordaki sütunun nereden geldiğini gösterir ve sessizce yanlış sonuç veren kalıpları bulur. Kaynaklar: sorgu-haritasi `docs/PROJE.md`, `docs/MCP.md`, `docs/DESTEK_MATRISI.md`. Canlı: sorgu-haritasi.ysfdurak.com.

## Bir bakışta

### Sorgu Haritası tek ekranda
**Nerede:** sorgu-haritasi.ysfdurak.com → sorguyu yapıştır → Haritayı çıkar
**Ne işe yarar:** Üstte tek cümle: kaç tablodan kaç sütun üretiliyor, en yüksek risk ne. Altında soldan sağa akan harita.
**Ekran:** sorgu-haritasi/harita.webp | Kaynak tablolar solda, ara adımlar ortada, sonuç sağda; rozetler risk sayısı
**Sayılar:** SQL kuralı = 41; Power BI model kuralı = 8; SQL diyalekti = 8; MCP aracı = 10
**Anahtar:** çalıştırmadan okur, harita, en yüksek risk

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Başkasından 300 satırlık bir rapor sorgusu devralırsın. "Net tutar nereden geliyor, bu sütunu değiştirirsem ne bozulur?" sorusu satır satır okunarak cevaplanır. Araç bu izi kendisi çıkarır.
**Akış:** Sorguyu yapıştır → harita → sütun kökeni → riskler → belge olarak indir
**Anahtar:** devralınan sorgu, sütunun izi, değişirse ne bozulur

### Rakiplerden farkı
**Ne işe yarar:** Veritabanının kendi planı erişim izni ister ve sütunun nereden geldiğini söylemez. İnternetteki çizim araçları sorguyu kendi sunucularına gönderir. Burada sorgu tarayıcıdan çıkmaz.
**Senaryo:** Mülakatçı "SSMS'teki yürütme planı varken neden bu?" diyor. → Plan sorgunun nasıl çalıştığını gösterir, ne anlattığını göstermez. LEFT JOIN'in satır kaybettirdiğini plan söylemez.
**Anahtar:** plan erişim ister, sorgu dışarı çıkmaz, anlam hatası

### Sütun kökeni
**Nerede:** Sütun kökeni sekmesi
**Ne işe yarar:** Sonuçtaki her sütunun hangi tablodan, hangi hesapla geldiğini adım adım yazar. "Neyi etkiliyor?" düğmesi aynı izi ters yönde yürür.
**Ekran:** sorgu-haritasi/koken.webp | Solda sonuç sütunları, sağda seçilen sütunun kaynağına inen adımlar
**Anahtar:** nereden geliyor, neyi etkiliyor, adım adım

## Çalışma mantığı

### Kurallar neyi arar?
**Nerede:** Riskler sekmesi; `web/js/rules.js`
**Ne işe yarar:** Hata vermeyen ama yanlış sonuç veren kalıpları: satır kaybettiren LEFT JOIN, tutarı katlayan join, boş dönen NOT IN, WHERE'siz DELETE. Her bulguda nedeni ve önerilen yazım durur.
**Dikkat:** Araç veriyi görmez, bu yüzden "olabilir" der. Birçok bulgunun yanında, sorunu veride gösterecek küçük bir kontrol sorgusu vardır.
**Ekran:** sorgu-haritasi/riskler.webp | Bulgu kartları: önem, satır, neden ve öneri
**Anahtar:** sessiz yanlış, neden, öneri, kontrol sorgusu

### LEFT JOIN + COUNT(*) tuzağı
**Ne işe yarar:** Müşteri başına sipariş sayarken siparişi olmayan müşteri 0 yerine 1 görünür. LEFT JOIN o müşteriyi satır olarak tutar, COUNT(*) da satır sayar. Doğrusu COUNT(s.MusteriId): boş olan sayılmaz.
**Senaryo:** "O zaman her LEFT JOIN + COUNT(*) yanlış mı?" → Hayır. Siparişten müşteriye gidiyorsan saydığın şey sipariştir ve doğrudur. Kural bu yüzden hangi tarafın satırı çoğalttığına bakar.
**Ekran:** sorgu-haritasi/sayim.webp | Bulgu ve önerilen yazım: COUNT(*) yerine COUNT(s.MusteriId)
**Anahtar:** 0 yerine 1, satır sayar, sağ tablonun sütunu

### Çift sayım
**Nerede:** `web/js/fanout.js`
**Ne işe yarar:** Siparişin üç kalemi varsa sipariş tutarı join'den sonra üç kez toplanır. Araç hangi tarafın "çok" olduğunu tablo anahtarından bulur. Şema yoksa sütun adından tahmin eder ve önemi orta tutar.
**Anahtar:** bire çok, tutar katlanır, anahtar ya da ad

### Okunamayan parça
**Ne işe yarar:** Hazır okuyucular tanımadığı tek sözcükte bütün sorgudan vazgeçer. Bu araç o parçayı atlar, kalanını gösterir ve ne atladığını yazar.
**Dikkat:** Atlanan parça varken "risk bulunmadı" yazmaz: "Okunan kısımda risk yok, 2 parça okunamadı ya da atlandı" der. 0.8.4'e kadar bunu söylemiyordu.
**Senaryo:** Betikte `EXEC(@sql)` var, başka uyarı yok. Güvenebilir misin? → Hayır. O metnin içinde tablo silen bir komut bile olabilir; dinamik metni ayrıca yapıştırıp okut.
**Anahtar:** atla ve söyle, dinamik SQL, dürüst cümle

### Puan neden tek sorguda yok?
**Ne işe yarar:** Tabloyu boşaltan bir DELETE 80/100 alıyordu; rakam cümleden inandırıcı duruyordu. Artık tek sorguda en yüksek risk yazar. Puan yalnız klasör taramasında, hangi dosyaya önce bakılacağını sıralar ve yüksek riskte 50'yi geçmez.
**Alternatifler:** Ağırlıkları artırmak: yine tek rakam, yine nedeni görünmez.
**Anahtar:** en yüksek risk, sıralama için puan, en çok 50

### Klasör taraması
**Ne işe yarar:** SQL dosyaları, dbt modelleri, SSIS paketleri ve Power BI raporu birlikte okunur. "Bu tabloyu değiştirirsem hangi rapor etkilenir?" sorusunun cevabı dosyalar arasındadır.
**Anahtar:** dosyalar arası, SSIS dbt Power BI, etkilenen rapor

## Mimari ve teknoloji

### Kendi okuyucumuz
**Nerede:** `lexer.js` (sözcük), `parser.js` (ağaç), `analyze.js` (bağ)
**Ne işe yarar:** Sorguyu önce sözcüklere ayırır, sonra ağaç kurar, sonra her sütunu tablosuna bağlar. Amaç çalıştırmak değil haritalamak olduğu için küçük kaldı.
**Alternatifler:** node-sql-parser (tanımadığı parçada durur), sqlglot (Python ister; tarayıcıda onlarca MB).
**Anahtar:** sözcük, ağaç, bağ, hataya dayanıklı

### Tek çekirdek, dört kullanım
**Ne işe yarar:** Web sayfası, Claude (MCP), VS Code eklentisi ve komut satırı aynı kuralları çalıştırır. Ekip ayarı bir dosyada durur, hepsi ona uyar.
**Anahtar:** web, MCP, VS Code, komut satırı

### Measure Sieve ile ortak kod
**Ne işe yarar:** İki araç da Power BI okuyordu ve farklı sayı verebiliyordu. Okuyucu ve "kullanılmıyor" kararı tek kaynağa (Measure Sieve) indi; burada kopyası durur, elle değişirse test kızarır.
**Alternatifler:** npm paketi: iki projede de derleme adımı yok, paket bunu gerektirirdi.
**Anahtar:** tek kaynak, kopya ve parmak izi, iki araç birbirini sınar

## Ürün kararları

### Sorgu neden cihazdan çıkmaz?
**Ne işe yarar:** Şirket sorgusu tablo adlarını ve iş kurallarını taşır. Bu yüzden sunucu, hesap ve bağlantıyla paylaşma yok. Sorgu sayfa kapanınca silinir.
**Anahtar:** sunucu yok, paylaşım bağlantısı yok

### Yanlış alarm da hatadır
**Ne işe yarar:** Doğru sorguya uyarı verilirse kullanıcı ikinci gün uyarıya bakmaz. Her kuralın susması gereken örnekleri de testte durur. LEFT JOIN + COUNT(*) kuralının ilk hâli 101 sorguda üç boş uyarı verdi, daraltılınca hiç kalmadı.
**Anahtar:** susması gereken örnek, boş uyarı, güven

## Kalite

### Testler ve ölçüler
**Ne işe yarar:** 30 test dosyasında 181 test var. Araç 395 gerçek iş SQL dosyasında ve başka projelerin 2.605 sorgusunda denendi.
**Senaryo:** Mülakatçı "az uyarı vermesi iyi bir şey mi?" diyor. → Tek başına değil. Bir sürümde uyarı azalmıştı, çünkü ifadeler okunmadan atlanıyordu. Bu yüzden okunan tablo sayısına da bakılıyor.
**Sayılar:** Test = 181; Gerçek dosya = 395; Karşılaştırılan sorgu = 2.605
**Anahtar:** gerçek dosya, okunan ile uyarı birlikte

### Sınırlar
**Ne işe yarar:** Değişkenle kurulan dinamik SQL ve çağrılan yordamın içi okunmaz. Şema verilmezse çift sayım bazı join'lerde denetlenemez ve bu yazılır. Araç rakamın doğru olduğunu değil, yazımın riskli olduğunu söyler.
**Anahtar:** dinamik SQL, şema gerekir, rakamı bilmez
