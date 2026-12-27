<!-- bolum: Ürün ve iş mantığı -->
### Spark eklemelerinde (INSERT … TABLE kaynak, FROM kaynak INSERT …) kaynak tablo haritadan düştü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/parser.js` (insert, fromFirst, select, setTerm, create, objectName)
**Ne oldu:** `INSERT INTO hedef TABLE kaynak` ve `INSERT INTO hedef FROM kaynak SELECT …` yalnız hedefi gösteriyordu; `FROM kaynak INSERT INTO hedef SELECT …`, PostgreSQL `TABLE t` ve `CREATE TABLE … CLONE kaynak` hiç düğüm üretmiyordu; `IDENTIFIER('db.sema.tablo')` işlev sanılıyordu. Hiçbirinde bildirim yoktu. 75 dosyalık ölçümde birebir aynı dosya 52'den 56'ya çıktı.
**Kök neden:** Sorgu yalnız SELECT, WITH ya da VALUES ile başlar varsayılmıştı; tanınmayan kalan parça "öteki ifade" diye sessizce atlanıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): sqlfluff sparksql/insert_table, postgres/table_command, snowflake ve bigquery CLONE dosyaları; okunan ve yazılan tablolar sqlglot ile karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #73: bu yazımlar okunur; kaynağı okunamayan INSERT ve CREATE TABLE AS, devamı okunamayan FROM (boru yazımı) ve değişkenden gelen tablo adı bildirilir.
**Kural:** K5: ayrıştırıcının atladığı parça bir tablo okuyor olabilir; atlanan parça ifadenin devamıysa bildirilir.
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI: `cd mcp && npm test`). ortak: yok: SQL ayrıştırıcısı yalnız bu projede.
**Türdeş:** `TABLE t` sorgu yazılabilen her yerde arandı (alt sorgu, CTE, görünüm, CTAS, küme); `IDENTIFIER` hedef konumunda da okunur. `CREATE TABLE … LIKE` karar bekliyor.
**Anahtar:** INSERT TABLE, FROM INSERT, TABLE komutu, IDENTIFIER, CLONE, COPY, boru yazımı, dynamicTable, K5
