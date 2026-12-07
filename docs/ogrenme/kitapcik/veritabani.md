# Veritabanı el kitabı

Veritabanı, uygulamanın hafızası: kayıtları tablolarda tutar, aranmasını, birleştirilmesini ve aynı anda değiştirilmesini güvenli hâle getirir. Seçim soruları: veri ne kadar, kaç kişi aynı anda yazıyor, nerede duracak, nasıl yedeklenecek. Projelerinde üç motor var: SQLite (dosya), PostgreSQL (sunucu), Cloudflare D1 (bulutta SQLite).

## Sıfırdan: veriyi saklamak ve sorgulamak

### Neden dosya değil de veritabanı?
**Ne işe yarar:** Veriyi bir JSON ya da Excel dosyasında da tutabilirsin; ama aynı anda iki kişi yazınca biri diğerinin değişikliğini siler, dosya büyüdükçe arama yavaşlar, yarıda kalan yazma dosyayı bozar. Veritabanı bu üç sorunu çözer: eş zamanlı erişim, hızlı arama (indeks) ve ya hep ya hiç yazma (işlem).
**Karşılaştırma:** Dosya (JSON, CSV): basit; tek kullanıcı; küçük veri; ayar ve dışa aktarım için
SQLite: tek dosyada gerçek veritabanı; kurulum yok; tek sunucu
PostgreSQL: ayrı sunucu süreci; çok bağlantı; büyük veri ve çok proje
**Anahtar:** eş zamanlı yazma, indeksle arama, ya hep ya hiç

### SQL'in dört temel cümlesi
**Ne işe yarar:** SQL (Structured Query Language) ilişkisel veritabanlarının ortak dilidir; SQLite, PostgreSQL ve SQL Server'da neredeyse aynıdır.
**Nasıl:**
```sql
SELECT ad, puan FROM oneri WHERE durum = 'acik' ORDER BY puan DESC LIMIT 10;
INSERT INTO oneri (ad, durum) VALUES ('Raf etiketi', 'acik');
UPDATE oneri SET durum = 'kapali' WHERE id = 42;
DELETE FROM oneri WHERE id = 42;
```
**Dikkat:** `WHERE` olmadan yazılan `UPDATE` ya da `DELETE` bütün tabloyu değiştirir. Önce aynı WHERE ile `SELECT` çalıştırıp kaç satır etkileneceğine bak.
**Anahtar:** SELECT okur, INSERT ekler, UPDATE değiştirir, DELETE siler, WHERE şart

### Gruplama ve birleştirme: GROUP BY ve JOIN
**Ne işe yarar:** GROUP BY satırları gruplayıp sayar ya da toplar ("bölüm başına öneri sayısı"). JOIN iki tabloyu ortak sütunla birleştirir ("öneriyi sahibinin adıyla göster").
**Nasıl:**
```sql
SELECT bolum, COUNT(*) AS adet, AVG(puan) AS ort
FROM oneri GROUP BY bolum HAVING COUNT(*) > 5;

SELECT o.baslik, k.ad
FROM oneri o JOIN kullanici k ON k.id = o.sahip_id;      -- eşleşenler
SELECT k.ad, o.baslik
FROM kullanici k LEFT JOIN oneri o ON o.sahip_id = k.id; -- önerisi olmayanlar da
```
**Karşılaştırma:** INNER JOIN: iki tarafta da eşleşenler
LEFT JOIN: soldakilerin hepsi; sağda yoksa boş (NULL)
WHERE: gruplamadan önce satırları süzer
HAVING: gruplamadan sonra grupları süzer
**Anahtar:** GROUP BY topla, JOIN birleştir, LEFT JOIN eksikleri de, HAVING grup süzgeci

### İlişki türleri ve yabancı anahtar
**Ne işe yarar:** Tablolar birbirine yabancı anahtarla (foreign key) bağlanır: `oneri.sahip_id` → `kullanici.id`. Veritabanı, var olmayan bir kullanıcıya öneri yazılmasını engeller.
**Karşılaştırma:** Bire çok: bir kullanıcının çok önerisi; çoktaki tabloya sahip_id
Çoka çok: öneri ve etiket; araya bağlantı tablosu (oneri_etiket)
Bire bir: kullanıcı ve profil; nadiren ayrı tablo
**Anahtar:** yabancı anahtar, bire çok, çoka çok ara tablo

### Normalleştirme: veriyi bir kez yaz
**Ne işe yarar:** Aynı bilgi iki yerde tutulursa biri güncellenip diğeri unutulur. Normalleştirme her bilgiyi tek yerde tutar ve diğer yerlerden numarasıyla gösterir (bölüm adı her öneride değil, bölüm tablosunda).
**Dikkat:** Raporlamada (Power BI) bilerek tersine gidilir: okumayı hızlandırmak için yıldız şemada boyut tabloları düzleştirilir. İşlem veritabanı normal, rapor modeli yıldız.
**Anahtar:** tek yerde tut, tekrar = tutarsızlık, rapor modeli yıldız şema

### NULL ve veri tipleri
**Ne işe yarar:** NULL "bilinmiyor ya da yok" demektir; 0 ya da boş metin değildir. `puan = NULL` hiçbir zaman doğru olmaz; `puan IS NULL` yazılır. Her sütunun tipi vardır (sayı, metin, tarih, mantıksal); doğru tip yanlış veriyi baştan engeller.
**Senaryo:** `SELECT COUNT(*) FROM oneri WHERE puan <> 5` neden puanı boş olanları saymıyor? → NULL ile karşılaştırma bilinmeyen döner, WHERE onları eler. `OR puan IS NULL` eklenmeli.
**Anahtar:** NULL bilinmeyen, IS NULL, tip yanlış veriyi engeller

## Temeller

### Tablo, satır, sütun, birincil anahtar
**Nerede:** Her ilişkisel veritabanı
**Ne işe yarar:** Tablo bir varlık türü (öneri, çağrı, kişi), satır tek kayıt, sütun bir alan. Birincil anahtar (`id`) satırı tek başına tanımlar; yabancı anahtar başka tablodaki satıra bağlar (`cagri.kisi_id → kisi.id`).
**Nasıl:**
```sql
CREATE TABLE cagri (
  id INTEGER PRIMARY KEY,
  konu_id INTEGER NOT NULL REFERENCES konu(id),
  acilis TEXT NOT NULL,
  durum TEXT NOT NULL DEFAULT 'acik'
);
```
**Ağaç:** konu (id, ad, kritiklik)
- cagri (id, konu_id → konu.id, acilis, durum)
  - cozum_notu (id, cagri_id → cagri.id, metin)
- kisi (id, ad)
  - cagri.cozen_id → kisi.id
**Anahtar:** tablo, birincil anahtar, yabancı anahtar, NOT NULL

### İndeks
**Nerede:** `CREATE INDEX`
**Ne işe yarar:** Kitabın arkasındaki dizin gibi: belli sütuna göre aramayı tüm tabloyu taramadan yapar. Okumayı hızlandırır, yazmayı biraz yavaşlatır, yer kaplar.
**Nasıl:**
```sql
CREATE INDEX ix_cagri_durum ON cagri(durum, acilis);
EXPLAIN QUERY PLAN SELECT * FROM cagri WHERE durum = 'acik';   -- SQLite: indeks kullanılıyor mu?
```
**Ne zaman:** Sık süzülen ve sıralanan sütunlarda (durum, tarih, kişi). Yük testinde yavaşlayan sorgunun ilk ilacı.
**Anahtar:** hızlı arama, yazmayı yavaşlatır, EXPLAIN

### İşlem (transaction) ve tutarlılık
**Nerede:** `BEGIN ... COMMIT`
**Ne işe yarar:** Birlikte olması gereken değişiklikler ya hep birlikte olur ya hiç olmaz. Örnek: öneriyi devret + devir kaydını yaz; biri başarısızsa ikisi de geri alınır.
**Nasıl:**
```sql
BEGIN;
UPDATE oneri SET sorumlu = 7, version = version + 1 WHERE id = 42 AND version = 3;
INSERT INTO hareket (oneri_id, tur) VALUES (42, 'devir');
COMMIT;
```
**Senin projelerinde:** İvme'nin iyimser eşzamanlılığı `WHERE version = ?` ile: aynı anda değiştirilen kayıtta ikinci yazan 409 alır.
**Anahtar:** hep ya da hiç, BEGIN COMMIT, iyimser eşzamanlılık

### Göç (migration)
**Nerede:** Projede `migrations/` ya da `drizzle/` klasörü
**Ne işe yarar:** Tablo yapısındaki değişiklikleri numaralı dosyalar olarak tutar (0001 tablo aç, 0002 sütun ekle). Her ortam (geliştirme, demo, kurum) aynı sırayla aynı yapıya ulaşır.
**Senin projelerinde:** İvme'de `drizzle/0000` göçü; boş bir D1'de temel tablolar bu yapıyla kuruluyor.
**Dikkat:** Sütun silmek ya da adını değiştirmek eski sürümde çalışan kodu bozar; önce yeni sütunu ekle, kodu taşı, sonra eskisini kaldır.
**Anahtar:** numaralı değişiklik, her ortam aynı yapı, geri uyumlu

### Parametreli sorgu
**Nerede:** Uygulama kodundaki her sorgu
**Ne işe yarar:** Kullanıcı verisi sorgu metnine yapıştırılmaz, ayrı gönderilir; SQL enjeksiyonu imkânsız olur.
**Nasıl:**
```python
con.execute("SELECT * FROM kisi WHERE ad = ?", (ad,))      # doğru
con.execute(f"SELECT * FROM kisi WHERE ad = '{ad}'")        # yanlış: ad = "x' OR '1'='1"
```
**Anahtar:** ?, ayrı gönderilir, enjeksiyon

## Motorlar

### SQLite: dosyadaki veritabanı
**Nerede:** Tek bir `.db` dosyası; Python'da `sqlite3`, Node'da `node:sqlite`
**Ne işe yarar:** Sunucu programı yok: veritabanı uygulamanın içinde çalışan bir kütüphane, veri tek dosyada. Kurulum sıfır, yedek = dosyayı kopyalamak, okuma çok hızlı.
**Ne zaman:** Tek sunucuda çalışan, yazmaları saniyede yüzlerle sınırlı uygulamalar; demolar; masaüstü ve telefon uygulamaları; kurum içi küçük-orta kullanım.
**Alternatifler:** PostgreSQL: çok sayıda eş zamanlı yazan, birden çok uygulama sunucusu, gelişmiş türler (JSON sorguları, tam metin) gerekiyorsa. Fark: SQLite'ta aynı anda yalnız bir yazan olur (okuyanlar beklemez, WAL kipinde), PostgreSQL'de satır düzeyinde kilit.
**Senin projelerinde:** Emanet, Pusula, Arıza Defteri, Zimmet, Nabız SQLite. Neden: her proje tek kapta, kullanıcı sayısı yüzlerle, yazmalar kısa; yedek ve kurum teslimi basit (tek dosya). Gece yük testi bu yapıyı 1000 eş zamanlı kullanıcıyla sınıyor.
**Senaryo:** Mülakatçı "neden PostgreSQL değil SQLite?" diye soruyor. → Ölçek ve işletme maliyeti: tek sunucu, yüzlerce kullanıcı, kısa yazma işlemleri için SQLite yeterli ve bakım istemiyor; yedek tek dosya, kurum kurulumu ek servis istemiyor. Yazma yoğunluğu ya da birden çok uygulama sunucusu gerekirse PostgreSQL'e geçiş yolu açık (SQL standart, sorgular parametreli).
**Karşılaştırma:** SQLite: tek dosya; sunucu yok; tek yazan (WAL ile okuyan beklemez); yedek = dosya kopyası
PostgreSQL: ayrı servis; çok bağlantı ve satır kilidi; kullanıcı ve yetki; pg_dump ile yedek
Cloudflare D1: yönetilen SQLite; Workers'tan env.DB; Time Travel 30 gün; sunucu yok
Belge veritabanı (MongoDB): esnek yapı; birleştirme ve tutarlılık zayıf
**Anahtar:** tek dosya, sunucusuz, tek yazan, yedek kolay

### SQLite WAL kipi
**Nerede:** `PRAGMA journal_mode=WAL;`
**Ne işe yarar:** Yazma sürerken okumalar beklemez; değişiklikler önce `-wal` dosyasına yazılır. Eş zamanlı kullanımda büyük fark yaratır.
**Dikkat:** Çalışan bir SQLite dosyasını `cp` ile kopyalamak yarım yedek verebilir; `sqlite3 kaynak.db ".backup yedek.db"` ya da uygulamanın yedek komutu kullanılır.
**Anahtar:** WAL, okuma beklemez, .backup

### PostgreSQL: sunucu veritabanı
**Nerede:** Ayrı bir servis (senin sunucunda tek kap `postgres`)
**Ne işe yarar:** Birçok bağlantıyı aynı anda kaldıran, satır düzeyinde kilitleyen, kullanıcı ve yetki yönetimi olan tam veritabanı sunucusu.
**Nasıl:**
```bash
bash ~/ysfdurak.com/sunucu/db-olustur.sh <proje>          # projeye ayrı veritabanı ve kullanıcı
sudo docker exec -it postgres psql -U admin -l             # veritabanlarını listele
```
**Senin projelerinde:** PostgreSQL 18 tek kapta; her proje kendi veritabanı ve kullanıcısıyla. Ortak ölçüm servisi (`olcum`) burada. Gece `pg_dump` ile yedek alınıp R2'ye şifreli gidiyor.
**Dikkat:** Bağlantı sayısı sınırlıdır; her istek yeni bağlantı açarsa yük altında tükenir: bağlantı havuzu kullanılır.
**Anahtar:** çok bağlantı, satır kilidi, proje başına veritabanı, bağlantı havuzu

### Cloudflare D1: bulutta SQLite
**Nerede:** Cloudflare paneli → Storage & Databases → D1; Worker'da `env.DB`
**Ne işe yarar:** Cloudflare'in yönettiği SQLite. Sunucu yok, yedek ve kopyalama Cloudflare'de. "Time Travel" ile son 30 günün herhangi bir anına dönülebilir.
**Senin projelerinde:** İvme'nin demosu ve kurumun Cloudflare yolu D1. Kurumun kendi sunucusu yolunda aynı kod workerd içinde çalışıyor, D1 verisi birimde bir SQLite dosyası. Yani İvme her iki yolda da SQLite.
**Alternatifler:** Workers KV (anahtar-değer, sorgu yok), Durable Objects (tek nesnede güçlü tutarlılık), dış PostgreSQL (Hyperdrive ile). Öneri ve iş akışı tablo ve sorgu gerektirdiği için D1.
**Anahtar:** yönetilen SQLite, env.DB, Time Travel 30 gün, workerd

### İlişkisel mi, belge mi?
**Nerede:** Mimari karar
**Ne işe yarar:** İlişkisel (SQLite, PostgreSQL) tablolar ve ilişkilerle; veri yapısı belli ve tutarlılık önemliyse. Belge veritabanı (MongoDB, Firestore) her kaydı JSON belge olarak tutar; yapısı kayıttan kayda değişen veride esnek, ama birleştirme ve tutarlılık zayıf.
**Senin projelerinde:** Projelerin hepsi ilişkisel: öneri-kişi-bölüm, çağrı-konu-kişi gibi ilişkiler ve raporlar var. Ünite Atölyesi ise tarayıcı tarafında belge tipi depo (kitap, ilerleme belgeleri) kullanıyor; çünkü veri kişiye özel ve ilişkisi az.
**Anahtar:** ilişki ve tutarlılık, belge esnekliği, raporlama

### Tarayıcıda veri: localStorage ve IndexedDB
**Nerede:** Tarayıcı geliştirici araçları → Application
**Ne işe yarar:** Sunucusuz uygulamalarda veriyi ziyaretçinin tarayıcısında tutmak. localStorage küçük ve basit (birkaç MB, metin); IndexedDB büyük ve yapılandırılmış.
**Ne zaman:** Veri kişiye özelse ve "veri dışarı gitmez" sözü veriliyorsa (Kesit uygulamaları, Termin Olasılığı).
**Dikkat:** Tarayıcı verisi silinirse gider; başka cihazda görünmez. Bu yüzden dışa aktarma (yedek dosyası) düğmesi şart.
**Anahtar:** localStorage, IndexedDB, cihaza özel, dışa aktarma

## İşletme

### Yedek ve geri yükleme
**Nerede:** Sunucuda yedek betiği; Cloudflare'de Time Travel
**Ne işe yarar:** SQLite için tutarlı kopya (`.backup`), PostgreSQL için `pg_dump`, D1 için Time Travel ve dışa aktarma.
**Nasıl:**
```bash
sudo zcat /var/backups/postgres/<dosya>.sql.gz | sudo docker exec -i postgres psql -U admin   # PostgreSQL geri yükleme
```
**Dikkat:** Geri yüklemeyi canlının üzerine değil önce ayrı bir yere yap; neyi kaybedeceğini gör.
**Akış:** Gece 03:30 yedek betiği → SQLite .backup ve pg_dump → sıkıştır → rclone crypt ile şifrele → R2'ye gönder (30 gün) → sunucuda 7 gün tut → geri yüklemeyi ayrı yerde dene
**Anahtar:** .backup, pg_dump, Time Travel, ayrı yere geri yükle

### Veri modeli tasarlarken sorulacaklar
**Nerede:** Projenin başında
**Ne işe yarar:** Sonradan pahalıya düzelen kararlar: silme mi arşiv mi (kayıt silinince raporlar bozulur), geçmiş tutulacak mı (kim, ne zaman değiştirdi), kişisel veri nerede ve ne kadar süre, çok kiracılı mı (her kurum/ziyaretçi ayrı alan).
**Senin projelerinde:** İvme'de her hareket kayda geçiyor (denetim izi), ödül kaydı kuralın o anki kopyasını saklıyor; ziyaretçi demolarında her ziyaretçiye ayrı alan.
**Anahtar:** silme değil arşiv, denetim izi, kişisel veri süresi, ayrı alan

## Bizde gerçekte ne var (Aralık 2026)

Sunucudaki PostgreSQL 7 Aralık 2026'da salt okuyan bir betikle okundu (`docker exec postgres psql`). Yedek klasörü ve zamanlama dosyası yalnız root'a açık olduğu için okunamadı.

### Ortak PostgreSQL'i kim kullanıyor
**Nerede:** Sunucu · `postgres` kabı (postgres:18-alpine), yalnız `db` ağında
**Ne işe yarar:** Kurulumda her proje için ayrı veritabanı ve kullanıcı açılabilsin diye ortak bir PostgreSQL kuruldu (`sunucu/db-olustur.sh <ad>`). Bugün onu yalnız ölçüm servisi kullanıyor; projelerin hepsi kendi SQLite dosyasında çalışıyor (mimari kitapçığı).
**Sayılar:** Sürüm = PostgreSQL 18.6; Veritabanı = olcum (8,3 MB), postgres ve admin (boş, 7,7 MB); Toplam = 38 MB; En büyük tablo = olcum.olay (216 kB, 678 satır), olcum.olay_bot (206 satır); Bağlantı = 9 (çoğu PostgreSQL'in kendi arka plan süreçleri); Rol = admin (süper kullanıcı), olcum (yalnız kendi veritabanı)
**Dikkat:** "Boş" veritabanı 7,7 MB tutar: bu, PostgreSQL'in her veritabanına koyduğu sistem kataloğudur, veri değil.
**Anahtar:** ortak PostgreSQL, yalnız olcum, db-olustur.sh, SQLite projelerde, 38 MB

### Ayarlar: varsayılanlar ve anlamları
**Nerede:** `psql -c "select name, setting from pg_settings ..."`
**Ne işe yarar:** Ayarların hepsi resmî imajın varsayılanı; bu boyutta bir veritabanı için doğru tercih.
**Ağaç:** Bizdeki değerler
- max_connections [100]: aynı anda en fazla 100 bağlantı; bugün 9 kullanılıyor
- shared_buffers [128 MB]: PostgreSQL'in kendi önbelleği. Sunucuda 11 GB bellek var; veri 38 MB olduğu için büyütmeye gerek yok. Veri GB'lara çıkarsa belleğin dörtte birine kadar çıkarılır
- work_mem [4 MB]: bir sıralama ya da birleştirme işlemine ayrılan bellek
- password_encryption [scram-sha-256]: parolalar güncel yöntemle özetleniyor
- ssl [off]: bağlantılar şifresiz, ama PostgreSQL dışarıya hiç açık değil (port yayınlanmamış), yalnız `db` ağındaki kaplar ulaşır
- log_min_duration_statement [-1]: yavaş sorgu kaydı kapalı. Yük testinde yavaşlık aranırsa 500 ms yapılabilir
- statement_timeout ve idle_in_transaction_session_timeout [0]: sınırsız; asılı kalan bir sorgu sonsuza kadar bekleyebilir
- autovacuum [on]: silinen satırların yeri kendiliğinden geri kazanılıyor
**Anahtar:** varsayılan ayar, shared_buffers, scram-sha-256, ssl off ama dışarı kapalı, statement_timeout 0

### Erişim kuralları (pg_hba.conf)
**Nerede:** Kabın içinde `$PGDATA/pg_hba.conf`
**Ne işe yarar:** Kimin, nereden, hangi yöntemle bağlanabileceğini satır satır belirler; ilk eşleşen satır geçerlidir.
**Ağaç:** Bizdeki kurallar
- local (kabın içinden, dosya soketi) → trust: parolasız
- host 127.0.0.1 ve ::1 (kabın kendi içinden) → trust: parolasız
- host all all all → scram-sha-256: başka her yerden parolayla
**Dikkat:** "trust" satırları resmî imajın varsayılanı ve yalnız kabın kendi içini kapsar; sunucuda `docker exec` yetkisi olan biri (docker grubu = root) zaten her şeyi yapabilir. Diğer kaplar `db` ağından parolayla bağlanır. Bu yüzden şu an risk değil, ama bilinmeli.
**Anahtar:** pg_hba.conf, ilk eşleşen satır, trust yalnız kabın içi, scram-sha-256

### Yedek
**Nerede:** `/etc/cron.d/ysf-yedek` · `/usr/local/bin/ysf-yedek` · `/var/backups/postgres`
**Ne işe yarar:** Her gece bütün veritabanları sıkıştırılmış döküm olarak alınır; son 7 gün sunucuda kalır, şifrelenmiş kopyası Cloudflare R2'ye gider (`sunucu/README.md`, 3. aşama). Geri yükleme komutları orada yazılı.
**Dikkat:** Zamanlama dosyası ve yedek klasörü yalnız root'a açık; salt okuma betiği bu yüzden son yedeği göremedi. Yedeğin gerçekten çalıştığından emin olmanın tek yolu son dosyaya bakmak ve arada bir geri yüklemeyi denemektir:
```bash
ssh -t ysf 'sudo ls -lt /var/backups/postgres | head -3'
```
**Anahtar:** gece yedeği, 7 gün yerel, R2 şifreli, geri yüklemeyi dene

