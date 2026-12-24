# Kesit SQL proje dosyası

Kesit SQL, kurulum ve hesap istemeden tarayıcıda SQL öğreten Türkçe bir eğitim. Yazdığın sorgu gerçek bir veritabanında çalışır, sonuç anında denetlenir. Kaynaklar: kesit-sql `kaynak` dalı `docs/PROJE.md`, `NASIL.md`, `dialect.js`.


## Bir bakışta

### Kesit SQL tek ekranda
**Nerede:** https://kesit.ysfdurak.com/sql/
**Ne işe yarar:** Ana sayfa sana bir öğrenme yolu seçtirir, kaldığın dersi açar, günlük hedefini gösterir. Solda SQL türünü seçersin; dersler ve görevler o türün yazımıyla gelir.
**Ekran:** kesit-sql/ana.webp | Ana sayfa: öğrenme yolu seçimi, kaldığın ders ve günlük hedef
**Sayılar:** Ders = 297; Alıştırma = 2.015 (1.517 SQL, 498 çoktan seçmeli); Pratik görevi = 602; Öğrenme yolu = 21; Tablo = 81
**Anahtar:** tarayıcıda SQL, kurulum yok, SQL türü seçimi, anında denetim

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** SQL öğrenmek isteyen kişi önce veritabanı kurmak zorunda kalır; kurum bilgisayarında buna izin çıkmayabilir. Kursların çoğu tek bir SQL türü öğretir. Kesit SQL'de adresi açar, işyerinde ne kullanıyorsan onu seçer, yazmaya başlarsın.
**Anahtar:** kurulum engeli, tek tür sorunu, kendi işindeki SQL

### Kimin için, nasıl ilerlenir?
**Ne işe yarar:** İlk sorgusunu yazandan veritabanı yöneticisine kadar. Bir öğrenme yolu seçersin, dersler ön koşul sırasıyla dizilir. Aynı ders iki yolda geçiyorsa bir kez bitirmen yeter.
**Akış:** Yol seç → dersi oku → görevi çöz → kontrol et → tekrar listesi → sınav
**Ekran:** kesit-sql/yollar.webp | Öğrenme yolları: ders sayısı, tahmini süre ve ilerleme
**Anahtar:** rol yolu, konu yolu, ön koşul sırası, tekrar

### Veri setleri
**Ne işe yarar:** Görevler hayali şirketlerin verisiyle çalışır: market, banka, havayolu, yemek teslimatı, insan kaynakları, bisiklet paylaşımı. Aynı veriyi kendi SQL Server'ına ya da PostgreSQL'ine kuracağın betikler de iner.
**Dikkat:** Şirketler ve kişiler kurgudur; gerçek veri yoktur.
**Ekran:** kesit-sql/veri-setleri.webp | Anadolu Market tabloları ve aralarındaki bağlar
**Anahtar:** altı veri seti, tablo ilişkileri, kendi veritabanında çalış

### SQL Arena
**Ne işe yarar:** Ders bitince oyun gibi pekiştirme: gizli testli meydan okumalar, dedektif vakaları, sonucu tahmin, haftalık turnuva.
**Ekran:** kesit-sql/arena.webp | SQL Arena: meydan okuma, dedektif vakası ve hız turu
**Anahtar:** meydan okuma, dedektif vakası, gizli test

## Çalışma mantığı

### Cevap nasıl denetleniyor?
**Nerede:** `index.html` › `submitEx`, `compare`
**Ne işe yarar:** Sorgunun metnine bakılmaz. Sorgun çalışır, çıkan tablo örnek çözümün tablosuyla karşılaştırılır. Farklı yazılmış doğru sorgu geçer.
**Akış:** Sorguyu yaz → temiz veritabanı kopyası → iki tabloyu karşılaştır → istenen yöntem var mı → gizli kopyada da doğru mu → "Doğru!"
**Senaryo:** Öğrenci çözümü `JOIN` ile, sen alt sorguyla yazmışsın. Reddedilir mi? → Hayır, sonuç aynıysa geçer. Yalnız soru "şu yöntemle yaz" diyorsa o yöntem aranır.
**Anahtar:** metin değil sonuç, tablo karşılaştırma, temiz kopya

### Gizli kopya
**Nerede:** `dialect.js` › `varyantGenel`
**Ne işe yarar:** Sonucu elle yazan (`SELECT 28`) bugünkü veride doğru görünür. Uygulama görevin tablolarından bazı satırları siler, çözümü ve cevabı yeniden çalıştırır. Çözümün sonucu değişir, seninki değişmezse cevap elle yazılmıştır.
**Senaryo:** Neden satır ekleyip denemiyor da siliyor? → Silmek verinin iç düzenini bozmaz. Uydurma bir satır, doğru cevabın dayandığı bir gerçeği bozabilir ve haklı öğrenciyi düşürür.
**Anahtar:** satır silme, yeniden çalıştırma, sabit cevap yakalama

### Sınır denetimi: "500 ve üzeri" ne demek?
**Nerede:** `dialect.js` › `sinirFail`, `sinir-senaryolari.js`
**Ne işe yarar:** Soru "500 TL ve üzeri" diyor, veride tam 500'lük ürün yoksa `> 500` yazan da aynı sonucu alır. Gizli kopyada bazı ürünlerin fiyatı tam 500 yapılır. Cevap, işareti bir kaydırılmış çözümle birebir aynıysa reddedilir.
**Senaryo:** Depoda "stok 20'nin altına düşünce sipariş aç" kuralını `<= 20` yazdın. Fark ne zaman çıkar? → Stok tam 20 olduğu gün. O güne kadar rapor doğru görünür; sınır testi bunu önceden yakalar.
**Dikkat:** Yalnız sayı sınırına bakar. Tarih sınırında kaydırılmış cevap birçok görevde hâlâ geçer.
**Ekran:** kesit-sql/sinir.webp | "500 ve üzeri" görevinde `> 500` yazan cevap ve gelen açıklama
**Anahtar:** büyük, büyük ya da eşit, tam sınırdaki satır, bir kaydırılmış çözüm

### Yöntem şartı
**Nerede:** `dialect.js` › `yontemSartlari`
**Ne işe yarar:** Görev "geçici tablo oluştur" ya da "LOWER kullan" diyorsa cevapta o aranır. Yoksa ders, konusu yazılmadan biter. Aynı komutun öteki yazımı kabul edilir: `RIGHT JOIN` ile `RIGHT OUTER JOIN` birdir.
**Ekran:** kesit-sql/yontem.webp | Geçici tablo isteyen görevde tablosuz cevap: sonuç doğru, yöntem eksik
**Anahtar:** X ile yaz, geçici tablo, OUTER isteğe bağlı

### Tek motor, birkaç SQL türü
**Nerede:** `dialect.js` › `runDialect`, `forward`
**Ne işe yarar:** Altta tek bir SQLite var. SQL Server, PostgreSQL, MySQL ya da Oracle yazımı önce ona çevrilir; harf sıralaması ve hata iletileri de o türe benzetilir.
**Alternatifler:** Her tür için gerçek sunucu: doğru sonuç verir ama barındırma, güvenlik ve para ister. Dört motoru tarayıcıya koymak: indirme çok büyür.
**Anahtar:** SQLite, çeviri katmanı, harmanlama, taklit

## Mimari ve teknoloji

### Neden sunucu yok?
**Ne işe yarar:** Her öğrencinin veritabanı kendi tarayıcısında. Bin kişi aynı anda gelse sorguyu herkes kendi bilgisayarında çalıştırır; bizim taraf yalnız dosya verir.
**Alternatifler:** VPS'te uygulama ve veritabanı: bakım, yedek ve eş zamanlı kullanıcı sorunu getirir. Şimdilik karşılığı yok.
**Anahtar:** tarayıcıda çalışır, statik dosya, Cloudflare

### 10 MB'lık veritabanı ne zaman iner?
**Ne işe yarar:** Ana sayfada inmez. Başka bir ekrana geçince motor (1,3 MB) ve hazır veritabanı (yaklaşık 10 MB) gelir, sonra önbellekte kalır. Yalnız göz atan ziyaretçi beklemez.
**Anahtar:** geç yükleme, önbellek, çevrimdışı

### İki dallı yayın
**Ne işe yarar:** `kaynak` dalında site, denetim araçları ve belgeler durur. Yalnız site dosyaları `main` dalına alınır, Cloudflare oradan yayınlar.
**Alternatifler:** Tek dal ve derleme adımı: dosyalar zaten olduğu gibi çalıştığı için gerekmedi.
**Dikkat:** `index.html` içindeki betik değişince güvenlik özeti yenilenmeli; yoksa site hiç açılmaz.
**Anahtar:** kaynak, main, CSP özeti

## Ürün kararları

### Doğruyu reddetmek, yanlışı kabul etmekten kötüdür
**Ne işe yarar:** Yanlış geçerse öğrenci bir şey kaçırır. Doğru reddedilirse araca güvenmez, bırakır. Bu yüzden emin olunmayan yerde denetim susar.
**Senaryo:** Mülakatçı "o zaman bazı yanlışlar geçiyor" diyor. → Evet. Senaryo üretilemeyen karşılaştırmalar `sinir_kapsam.json` dosyasında açıkça yazıyor; sayıyı bilmek, bilmiyormuş gibi yapmaktan iyi.
**Anahtar:** haksız ret, güven, açık yazılan sınır

### Hesap ve kişisel veri
**Ne işe yarar:** Hesap yok. İlerleme tarayıcıda kalır, dosyaya indirip başka cihazda yüklersin.
**Alternatifler:** Hesaplı ilerleme: cihazlar eşitlenir ama parola, sunucu ve KVKK işi başlar.
**Anahtar:** localStorage, yedek dosyası, hesap yok

### Lisans
**Ne işe yarar:** PolyForm Shield 1.0.0. Kişi, okul ve kurum kendi içinde ücretsiz kullanır; satmak ya da rakip ürün yapmak yazılı izin ister.
**Anahtar:** kurum içi serbest, satış izinli

## Kalite

### Nasıl sınandı?
**Ne işe yarar:** Her çözüm her SQL türünde otomatik çalışır. Yanlış olduğu bilinen cevapların reddedildiği, farklı yazılmış doğruların geçtiği ayrıca denenir. Çözümler gerçek SQL Server, PostgreSQL, MySQL ve Oracle'da da çalıştırılıp karşılaştırıldı.
**Sayılar:** Çözüm = 2.119 (10.425 çalıştırma, reddedilen yok); Sınır denetimi = 120 yanlış reddedildi, 869 doğru geçti; Gerçek Oracle = 1.772 / 1.773 aynı
**Anahtar:** her türde çalıştırma, bilerek yanlış cevap, gerçek sunucu karşılaştırması

### Sınırlar
**Ne işe yarar:** Motor SQLite olduğu için kilit ve eş zamanlılık gerçek değildir. Çok ağır bir sorgu sekmeyi dondurabilir; Durdur düğmesi sonraki büyük sürüme kaldı. BigQuery yazımı gerçek sunucuda denenmedi.
**Anahtar:** kilit yok, Durdur yok, BigQuery denenmedi
