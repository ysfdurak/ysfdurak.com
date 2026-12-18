# Sorgu Haritası · Reviewer P bulguları (17 Aralık 2026)

Yöntem: ~100 sorgu arayüzden çalıştırıldı (TR/EN, 1280 ve 360 px), çıktı elle çıkarılan doğru cevapla karşılaştırıldı. `[SQLite]` yazanlar küçük veriyle SQLite 3.53'te ayrıca doğrulandı; ötekilerde beklenen sonuç SQL kuralından çıkarıldı.
**Not (bağımsızlık):** `ortak.md` kaynak kodu okumayı yasaklıyor. Bu dosya açılmadan önce aynı anda `app/README.md`, `app/docs/DESTEK_MATRISI.md`, `index.html` başı ve `web/js/rules.js` dosyasının ilk bölümü okunmuştu. Sorguların seçimi bundan etkilenmiş olabilir. Yasağı gördükten sonra kod okunmadı; aşağıdaki her bulgu ekrandan üretildi.

Adımlarda "çalıştır": SQL kutusuna yapıştır, diyalekti seç, "Haritayı çıkar".

### P1 · Sürüm karşılaştırma, sonucu değiştiren farklarda "anlam farkı yok" diyor · Ciddiyet 3
Adım: "Önceki sürümle karşılaştır" kutusuna eskiyi, SQL'e yeniyi yaz, çalıştır (T-SQL), Fark sekmesi.
Görülen: Şu altı çiftin hepsinde "İki sürüm arasında anlam farkı yok (biçim ve yorum farkları sayılmaz)":
- `WITH c AS (SELECT s.id, s.t FROM s) SELECT c.id, c.t FROM c` → CTE içinde `s.t*0.8 AS t`
- `SELECT TOP 10 a.x FROM a ORDER BY a.x` → `TOP 5`
- aynı sorguda `ORDER BY a.x` → `ORDER BY a.x DESC` (TOP 10 ile)
- `SELECT a.x FROM a UNION ALL SELECT b.x FROM b` → `EXCEPT`
- aynı UNION ALL'un ikinci kolunda `b.x` → `-b.x`
- `WHERE a.d='A'` → `WHERE a.d='a'` (harfe duyarlı veritabanında farklı satır)
Beklenen: Hepsi "değer" ya da "satır sayısı" farkı olmalı. Kullanıcı bu cümleye güvenip sürümü yayına alır; ilk örnekte bütün tutarlar %20 değişir.

### P2 · "Önerileri SQL'e uygula" anlamı koruduğunu söylüyor ama sonucu değiştiriyor · Ciddiyet 3
Adım: T-SQL `SELECT COUNT(a.telefon) n, COUNT(*) t FROM a` çalıştır › Riskler › "Önerileri SQL'e uygula".
Görülen: Üstteki metin "Öneriler yalnız anlamı değiştirmeyen mekanik yeniden yazımlardır". Daha uzun sorguda `COUNT(s.telefon) AS telefonu_dolu, COUNT(*) AS musteri` → `COUNT(*) AS telefonu_dolu, COUNT(*) AS musteri` oldu; puan 60'tan 100'e çıktı. [SQLite] 2 kişiden 1'inin telefonu varken 1 olan değer 2 olur. `a=1 OR a=2 AND b=0` parantezlemesi ve BETWEEN genişletmesi de satırları değiştirir.
Beklenen: Sonucu değiştirenler toplu uygulamaya girmemeli (özellikle "dolu olanı saymak bilinçliyse yok say" denen COUNT) ve cümle "sonucu değiştirebilir" demeli.

### P3 · Uygulanan öneri çalışan sorguyu bozuyor, ekran 100/100 veriyor · Ciddiyet 3
Adım: T-SQL `SELECT a.ad + ' ' + a.soyad AS tam, COUNT(*) n FROM a GROUP BY a.ad + ' ' + a.soyad` › "Önerileri SQL'e uygula".
Görülen: `SELECT ISNULL(a.ad, '') + ' ' + ISNULL(a.soyad, '') AS tam … GROUP BY a.ad + ' ' + a.soyad`. Yalnız SELECT değişti. Ekran "Kalite puanı 100/100 Risk bulunmadı".
Beklenen: SELECT ifadesi artık GROUP BY'daki ifadeyle aynı değil; SQL Server bunu "GROUP BY'da yok" hatasıyla reddeder. Öneri iki yeri birlikte değiştirmeli ya da hiç çıkmamalı; GROUP BY kuralı da yeni hâli yakalamalı.

### P4 · Oracle'da BETWEEN önerisi DATE sözcüğünü düşürüyor · Ciddiyet 2
Adım: Oracle `SELECT a.id FROM a WHERE a.kayit_zamani BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'` › uygula.
Görülen: `a.kayit_zamani >= DATE '2026-01-01' AND a.kayit_zamani < '2026-02-01'`.
Beklenen: `< DATE '2026-02-01'`. Düz metin oturumun NLS_DATE_FORMAT ayarına göre çevrilir; varsayılan biçimde (DD-MON-RR) sorgu hata verir.

### P5 · İki bire-çok LEFT JOIN'de çift sayım kaçıyor, puan 100 · Ciddiyet 3
Adım: PostgreSQL `SELECT m.id, SUM(s.tutar) AS ciro, SUM(o.tutar) AS odeme FROM musteri m LEFT JOIN siparis s ON s.musteri_id=m.id LEFT JOIN odeme o ON o.musteri_id=m.id GROUP BY m.id`. Birincil anahtarlı şemayla da dene.
Görülen: İki durumda da "Kalite puanı 100/100 Risk bulunmadı".
Beklenen: [SQLite] 2 sipariş (150) ve 3 ödeme (60) olan müşteride sonuç 450 ve 120. Raporlardaki en bilinen çift sayım kalıbı; araç tek join'li hâlini (sipariş + detay) doğru buluyor. Detay CTE'den gelince de (`WITH d AS (SELECT … FROM siparis_detay) … SUM(s.tutar) … JOIN d`) çift sayım yerine yalnız "Hiçbir sütunu kullanılmayan join" çıkıyor.

### P6 · LEFT JOIN'i INNER'a çeviren dört yaygın yazım kaçıyor · Ciddiyet 3
Adım: PostgreSQL, hepsinde `FROM siparis s LEFT JOIN kargo k ON k.id=s.kargo_id`:
a) ardından `JOIN bolge b ON b.id = k.bolge_id` · b) `WHERE NOT (k.durum='X')` · c) `WHERE COALESCE(k.durum,'YOK') = 'TESLIM'` · d) dışta: `SELECT x.id FROM (… LEFT JOIN …) x WHERE x.durum='TESLIM'`
Görülen: a, b, d: "100/100 Risk bulunmadı". c: yalnız "WHERE'de COALESCE() içinde sütun" (indeks uyarısı).
Beklenen: Dördünde de kargosu olmayan sipariş düşer; kural "LEFT JOIN fiilen INNER JOIN" demeli. (a) en sık rastlananıdır.

### P7 · FULL JOIN için yanlış açıklama ve öneri · Ciddiyet 3
Adım: PostgreSQL `SELECT COALESCE(a.id,b.id) id FROM a FULL JOIN b ON a.id=b.id WHERE a.yil=2026`.
Görülen: "FULL JOIN fiilen INNER JOIN: a … Sonuç INNER JOIN ile aynı olur … Eşleşmeyenler istenmiyorsa INNER JOIN yaz."
Beklenen: Sonuç LEFT JOIN'e eşittir: a'nın eşleşmeyen satırları kalır, yalnız b'ninkiler düşer. [SQLite] FULL+WHERE 2 satır, LEFT 2 satır, INNER 1 satır. Öneriye uyup INNER yazan satır kaybeder.

### P8 · APPLY / LATERAL (VALUES …) ile gelen sütunun kökeni kopuyor · Ciddiyet 3
Adım: T-SQL `SELECT x.k, x.v FROM siparis s CROSS APPLY (VALUES ('a', s.tutar), ('b', s.kdv)) x(k, v)` › Sütun kökeni. PostgreSQL `CROSS JOIN LATERAL (VALUES …)` aynı.
Görülen: `v` için "Kaynak sütunu yok (sabit değer)". `tutar` ve `kdv` siparis kutusunda da yok; "Neyi etkiliyor?" sekmesinde kaynak listesi boş, açıklama da yok. Okunamayan parça bildirilmiyor, puan 100.
Beklenen: v ← siparis.tutar, siparis.kdv. Sütunu satıra çevirmenin standart T-SQL yolu; "tutar sütununu değiştirirsem ne etkilenir" sorusu "hiçbir şey" oluyor. `UNPIVOT` ile yazılan aynı iş doğru çözülüyor.

### P9 · `NOT IN (1, 2, NULL)` riski bulunmuyor · Ciddiyet 2
Adım: `SELECT a.id FROM a WHERE a.k NOT IN (1,2,NULL)` (T-SQL ve PostgreSQL).
Görülen: "100/100 Risk bulunmadı".
Beklenen: Sorgu hiçbir zaman satır döndürmez. [SQLite] 0 satır. Araç alt sorgulu hâlini "yüksek" sayıyor; burada NULL açıkça yazılı.

### P10 · Şema NOT NULL dese de NOT IN "yüksek" alarm veriyor · Ciddiyet 2
Adım: T-SQL `SELECT p.id FROM p WHERE p.id NOT IN (SELECT a.id FROM a)`; şema `CREATE TABLE a(id int primary key); CREATE TABLE p(id int primary key);`
Görülen: "[Yüksek] NOT IN alt sorgusu NULL dönerse sonuç boş gelir", puan 80.
Beklenen: Birincil anahtar (ve `NOT NULL` sütun) NULL olamaz; bulgu çıkmamalı. COUNT kuralı aynı şema bilgisini kullanıp doğru biçimde susuyor.

### P11 · Şemada DATE olan sütuna "gün sonu" uyarısı · Ciddiyet 2
Adım: T-SQL `SELECT a.id FROM a WHERE a.kayit BETWEEN '2026-01-01' AND '2026-01-31'`; şema `CREATE TABLE a(id int, kayit date);`
Görülen: "[Orta] Tarih sütununda BETWEEN gün sonu: a.kayit", puan 93.
Beklenen: `date` türü saat tutmaz; şema bunu söylüyor, bulgu yanlış alarm. Aynı kural BigQuery'de tablo son eki olan `_TABLE_SUFFIX BETWEEN '20260101' AND '20260131'` için de "saat de tutuyorsa" diyor.

### P12 · PostgreSQL'de geçerli GROUP BY "hata verir" deniyor · Ciddiyet 2
Adım: PostgreSQL `SELECT s.id, s.ad, SUM(d.adet) a FROM s JOIN d ON d.s_id=s.id GROUP BY s.id`; şemada `s(id int primary key, ad text not null, …)`.
Görülen: "[Yüksek] GROUP BY'da olmayan, toplanmayan sütun: s.ad … SQL Server, PostgreSQL ve Oracle bu sorguda hata verir", puan 80.
Beklenen: PostgreSQL birincil anahtara göre gruplanınca aynı tablonun öteki sütunlarına izin verir. Anahtar şemada yazılı; bulgu susmalı, metin de PostgreSQL için düzeltilmeli.

### P13 · Oracle `(+)` haritada düz join görünüyor, INNER'a dönüşü de bulunmuyor · Ciddiyet 2
Adım: Oracle `SELECT e.ad, p.prim FROM emp e, prim p WHERE p.sicil(+) = e.sicil AND p.yil = 2026`.
Görülen: Haritada "← emp, prim"; dış join etiketi yok. Tek bulgu genel "Eski Oracle (+) join sözdizimi".
Beklenen: Kenarda LEFT yazmalı ve `p.yil = 2026` satırında (+) unutulduğu için join'in INNER'a döndüğü söylenmeli. Bulgu metni bu tuzağı kendisi anlatıyor ama sorguda olup olmadığını söylemiyor. Ayrıca (+) yazılan her sütun ayrı bulgu: iki sütunlu tek join puanı 14 düşürüyor.

### P14 · Oracle'da `ROWNUM <= 5 … ORDER BY` riski bulunmuyor · Ciddiyet 2
Adım: `SELECT e.ad, e.maas FROM emp e WHERE ROWNUM <= 5 ORDER BY e.maas DESC`.
Görülen: "100/100 Risk bulunmadı".
Beklenen: ROWNUM sıralamadan önce uygulanır: gelen, en yüksek maaşlı 5 kişi değil, rastgele 5 kişinin sıralanmış hâlidir. Araç sırasız TOP/LIMIT'i buluyor, Oracle karşılığını bulmuyor.

### P15 · Oracle'da `sütun = ''` bulunmuyor · Ciddiyet 2
Adım: Oracle `SELECT a.id FROM a WHERE a.ad = ''`.
Görülen: "100/100 Risk bulunmadı".
Beklenen: Oracle boş metni NULL sayar; koşul hiç doğru olmaz. `= NULL` kuralının Oracle karşılığı.

### P16 · TRUNCATE ve DROP sessizce atlanıyor · Ciddiyet 2
Adım: T-SQL `TRUNCATE TABLE dbo.Ozet; DROP TABLE dbo.Eski; INSERT INTO dbo.Ozet SELECT s.id FROM s;`
Görülen: Yalnız INSERT gösteriliyor, "100/100 Risk bulunmadı"; "Okunamayan ya da atlanan parçalar" kutusu yok. Proje taramasında da TRUNCATE içeren yordam için "Okunamayan 0", yazma listesinde TRUNCATE yok.
Beklenen: Tabloyu boşaltan/silen ifade yazma sayılmalı ya da en azından atlananlar kutusunda görünmeli. WHERE'siz DELETE için uyarı var; daha ağırı için yok.

### P17 · Şemada olmayan sütun fark edilmiyor, kaynak diye gösteriliyor · Ciddiyet 2
Adım: T-SQL `SELECT s.id, s.tutarr FROM siparis s`; şemada siparis(id, musteri_id, tutar, tarih, durum).
Görülen: "100/100 Risk bulunmadı"; kökende `siparis.tutarr`, belgede de kaynak sütun.
Beklenen: "Şemada siparis.tutarr yok". Daha sinsi hâli de kaçıyor: `WHERE m.id IN (SELECT ad FROM siparis)`; siparis'te `ad` yok, musteri'de var. SQL bunu dıştaki `m.ad` diye okur, hata vermez ve süzme anlamını yitirir.

### P18 · Sütun sayısı tutmayan INSERT ve UNION'da uyarı yok · Ciddiyet 2
Adım: `INSERT INTO dw.f (id, ad, tutar) SELECT s.id, s.ad FROM s` ve `SELECT a.id, a.ad FROM a UNION ALL SELECT b.id FROM b`.
Görülen: İkisi de "100/100 Risk bulunmadı"; ilki "2 sütun üretiyor … dw.f hedefine yazılıyor".
Beklenen: İkisi de her veritabanında hata verir; iki sayı da metinde yazılı.

### P19 · İsimli pencere (`WINDOW w`) bölme ve sıralama sütunlarını kaybediyor · Ciddiyet 2
Adım: PostgreSQL `SELECT AVG(s.t) OVER w ort FROM s WINDOW w AS (PARTITION BY s.m ORDER BY s.g)`; sonra aynı tanımı `OVER (…)` içine yaz.
Görülen: İsimli yazımda köken yalnız `s.t`; içeride yazımda `s.t, s.m, s.g`.
Beklenen: Aynı sorgu, aynı köken. İlk yazımda `s.m` değişirse "etkilenmez" sonucu çıkıyor.

### P20 · Haritalanan köken "doğrudan" etiketiyle hesabı gizliyor · Ciddiyet 2 · K
Adım: Örnek sorgu › Belge › "Çıktı sütunları ve kökeni".
Görülen: `toplanan_satir | doğrudan | wms.toplama_gorevi (satır sayımı)`; `gun | doğrudan | …bitis_zamani`. Gerçekte CTE'de COUNT(*) ve CAST var. `SELECT * FROM (… ROW_NUMBER() … rn …) t` sorgusunda `rn | doğrudan | siparis.musteri_id, siparis.tarih`.
Beklenen: Tür yalnız son adımı anlatıyor, yanındaki kaynak sütunu ise zincirin başını. Yan yana okuyan "rn doğrudan musteri_id'den geliyor" anlar. Türü zincirin bütününden ver (ör. "toplama · toplama CTE'sinde") ya da başlığı "Son adım" yap.

### P21 · EXCEPT/MINUS ikinci kolu değer kaynağı sayılıyor, haritada UNION'dan ayrılmıyor · Ciddiyet 2
Adım: T-SQL `WITH a AS (SELECT musteri_id FROM siparis EXCEPT SELECT id FROM musteri) SELECT a.musteri_id, (SELECT COUNT(*) FROM siparis) AS toplam FROM a`.
Görülen: `musteri_id ← siparis.musteri_id, musteri.id`; haritada "← siparis, musteri", işlem adı yok.
Beklenen: Çıkan değer yalnız birinci koldan gelir; ikinci kol süzgeçtir. Kenarda EXCEPT yazmalı.

### P22 · `SELECT *` sütun adı "* (satır sayımı)" ve "1 sütun üretiyor" · Ciddiyet 2
Adım: Şemasız `SELECT * FROM stg.f` çalıştır.
Görülen: "Bu sorgu 1 tablodan 1 sütun üretiyor"; köken listesinde `* (satır sayımı) · yıldızdan · stg.f.*`.
Beklenen: Sayma yok; COUNT(*) etiketi yıldıza karışmış. "Sütun sayısı bilinmiyor (SELECT *); şema yapıştır" denmeli.

### P23 · UNION'a uygulanan LIMIT için uyarı yok, tek satırlık sonuca var · Ciddiyet 2
Adım: PostgreSQL `SELECT a.x FROM a UNION ALL SELECT b.x FROM b LIMIT 10`; sonra `SELECT COUNT(*) n FROM a LIMIT 1`; T-SQL `SELECT TOP 1 MAX(a.x) m FROM a`.
Görülen: Birincide "Risk bulunmadı"; öteki ikisinde "[Orta] LIMIT/TOP var, ORDER BY yok".
Beklenen: Tersi. Birinci sorgu her çalışmada farklı 10 satır getirebilir; GROUP BY'sız toplama zaten tek satırdır, orada sıra gerekmez.

### P24 · Karşılaştırmada takma ad değişimi "filtre ve formül değişti" sayılıyor · Ciddiyet 2
Adım: Eski `SELECT a.x FROM t a WHERE a.y=1`, yeni `SELECT z.x FROM t z WHERE z.y=1`.
Görülen: "Satır sayısını etkileyebilecek 2 değişiklik, değerleri etkileyen 1 değişiklik". Öte yandan UNION → UNION ALL için "0 değişiklik" yazıyor (yalnız "giderilen bulgu" var).
Beklenen: İlki anlamca aynı; ikincisi satır sayısını değiştirebilir. Kaynak adı çözülerek karşılaştırılmalı.

### P25 · Proje "Metrikler": aynı adlı ciro farklı süzgeçle hesaplanıyor, "fark yok" · Ciddiyet 2 · K
Adım: Klasörde iki dosya: view `SUM(s.tutar) AS ciro … WHERE s.durum='OK'`; rapor `SUM(s.tutar) AS ciro` (süzgeçsiz), aynı tablo ve gruplama. Klasör tara › Metrikler.
Görülen: "Dosyalar arasında farklı tanımlanmış metrik bulunmadı."
Beklenen: İki rapor aynı adla farklı ciro verir; sekmenin açıklaması tam bu sorunu bulacağını söylüyor. En azından "süzgeçler karşılaştırılmaz" notu.

### P26 · Yazılan sorgu, "Örnek sorguyu aç" ya da "Temizle" ile sorulmadan siliniyor · Ciddiyet 2
Adım: SQL kutusuna kendi sorgunu yaz › "Örnek sorguyu aç" (ya da "Temizle") › kutuda Ctrl+Z.
Görülen: Metin gider, onay sorulmaz; örnekten sonra Ctrl+Z geri getirmez, "geri al" düğmesi yok.
Beklenen: Kutuda kullanıcı metni varsa sor ya da geri al sun. Düğme "Haritayı çıkar"ın hemen yanında; sorgu başka yerde de saklanmıyor.

### P27 · SQL değişince eski harita, puan ve belge güncelmiş gibi duruyor · Ciddiyet 2
Adım: Örnek açıkken kutuya `DELETE FROM dbo.Siparis` yaz, çalıştırma, bekle.
Görülen: "Bu sorgu 6 tablodan 4 CTE üzerinden 8 sütun üretiyor · 43/100 … Örnek sorguya bu tuzaklar bilerek konuldu" aynen duruyor; sonucun eski sorguya ait olduğunu söyleyen işaret yok.
Beklenen: "SQL değişti, haritayı yeniden çıkar" notu ya da sonucu soluklaştırma; yoksa eski sorgunun belgesi yeni sorgu için indirilebilir.

### P28 · Snowflake aşama dosyası takma adla okununca tablo ve sütunlar kayboluyor · Ciddiyet 2
Adım: Snowflake `SELECT d.$1 a, d.$2 b FROM @stage/x.csv d`.
Görülen: "0 tablodan 1 sütun üretiyor", sütun adı `d`, kaynak "sabit değer", 100/100 (atlanan 1 parça). Takma adsız yazımda 1 tablo, 2 sütun; ama kaynak yine "sabit".
Beklenen: 1 kaynak (@stage/x.csv), a ← $1, b ← $2.

### P29 · MERGE'de aynı hedef sütun iki kez sayılıyor, uydurma ad çıkıyor · Ciddiyet 1
Adım: `MERGE INTO h USING k ON h.i=k.i WHEN MATCHED THEN UPDATE SET h.a=k.a WHEN NOT MATCHED THEN INSERT (i,a) VALUES (k.i,k.a);` › Sütun kökeni.
Görülen: Sütunlar `a`, `i`, `a~2`. Dört kollu örnekte kutu "MERGE · 4 sütun" diyor; hedefte yazılan 3 farklı sütun var.
Beklenen: `a (UPDATE)`, `a (INSERT)`; sayı farklı sütunları saymalı.

### P30 · İngilizce arayüzde Türkçe kontrol sorgusu ve bozuk çoğul · Ciddiyet 1
Adım: `?lang=en`, T-SQL `SELECT m.ad, COUNT(m.tel) tel FROM musteri m LEFT JOIN siparis s ON s.mid=m.id WHERE s.tutar > 5 GROUP BY m.ad` › Document › Excel ve Markdown indir.
Görülen: İndirilen "Check query" içinde `AS kaybolan_satir`, `AS satir`, `AS dolu`. Ekranda "1 high risk findings", "produces 1 columns from 1 tables", "Only 1 notes".
Beklenen: `lost_rows`, `total_rows`, `filled`; tekil/çoğul ayrımı.

## Denetlendi, sorun bulunmadı
- Köken: çok CTE'li zincir, iç içe WITH'te aynı adın gölgelenmesi, korele alt sorguda aynı takma ad, özyinelemeli CTE, PIVOT/UNPIVOT, UNION'da konuma göre eşleşme, kolon adlı CTE, `#geçici` ve `@tablo` zinciri, Türkçe tırnaklı adlar, UPDATE … FROM.
- Risk: önceden toplanmış CTE ile join'de ve çok-bir boyut join'inde yanlış çift sayım alarmı yok; `OR k.id IS NULL` ve `OR s.iptal=1` yazımında yanlış INNER alarmı yok; birbirini bağlamayan ON, WHERE'siz DELETE/UPDATE, MERGE … DELETE bulunuyor.
- Dinamik SQL: sabit metin okunuyor; değişkenle kurulan bildiriliyor. 8 lehçede kendiliğinden tahmin doğru.
- 360 px: beş sekmede yatay taşma yok; sekmeler ok tuşuyla, harita kutuları Enter ile açılıyor. Dil değişince sorgu ve sekme korunuyor.

## Denenemeyenler
- Beklenen hata iletileri gerçek SQL Server, Oracle, PostgreSQL, BigQuery ya da Snowflake üzerinde çalıştırılmadı (ortamda yok); P3, P4, P12, P14, P15, P18 lehçe kuralına dayanır.
- Power BI / SSIS / SSRS / dbt dosyaları, VS Code eklentisi, MCP sunucusu; ekran okuyucu; gerçek telefon.
- BigQuery boru (`|>`) yazımı okunmuyor ve bunu bildiriyor; bulgu sayılmadı.
