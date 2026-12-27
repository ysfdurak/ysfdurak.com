<!-- bolum: Ürün ve iş mantığı -->
### Snowflake çok tablolu eklemede hedef "all" diye yazıldı, gerçek hedefler ve kaynak haritadan düştü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/parser.js` (statement, insert, insertMulti)
**Ne oldu:** `INSERT ALL INTO t1 INTO t2 … SELECT … FROM src` tek düğüm üretiyordu: hedef "all". t1, t2 ve src yoktu, bildirim 0. Aynı kalıpta hedef "TOP" (T-SQL `INSERT TOP (n)`), "LOW_PRIORITY" (MySQL `REPLACE LOW_PRIORITY`), "into" (Snowflake `INSERT OVERWRITE INTO`) yazılıyordu.
**Kök neden:** Çok tablolu ekleme yalnız Oracle lehçesinde okunuyordu; öteki lehçelerde INSERT'ten sonraki ilk sözcük sorgusuz sualsiz tablo adı sayılıyor, kaynağı bulunamayan INSERT sessizce geçiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): sqlfluff'un INSERT, MERGE, CREATE TABLE AS içeren dosyalarında okunan ve yazılan tablolar sqlglot ile karşılaştırıldı (önceki ölçüm yalnız SELECT dosyalarına bakıyordu).
**Düzeltme:** sorgu-haritasi #73: çok tablolu ekleme her lehçede okunur; INSERT'in baştaki seçenekleri tanınır; kaynağı okunamayan INSERT "okunamayan parça" bildirir.
**Kural:** K5: türü tanınan bir ifadenin hedefi ya da kaynağı bulunamadıysa sonuç "kaynak yok" değil "okunamadı" olur. Bir ölçüm yalnız okuyan ifadeleri kapsıyorsa yazanlar için ayrıca koşulur.
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI: `cd mcp && npm test`); ölçüm tools/lehce-olcum/yazan.mjs + `yazan-karsilastir.py` (elle koşulur, sqlfluff dosyaları depoya konmaz). ortak: yok: SQL ayrıştırıcısı yalnız bu projede.
**Türdeş:** Aynı kalıp INSERT'in bütün seçeneklerinde arandı; yedi yazım daha düzeldi (PR'da liste). Oracle `ON COMMIT DELETE ROWS` içindeki DELETE'in ayrı ifade sanılması bulundu, düzeltilmedi.
**Anahtar:** INSERT ALL, INSERT FIRST, çok tablolu ekleme, hedef all, sessiz düşen tablo, K5, sqlglot, yazan ifade
