<!-- bolum: Ürün ve iş mantığı -->
### NUMERIC sütunda tam değer tam sayıya bölününce sonuç kesildi
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`carp`)
**Ne oldu:** `500000 / 12` 41666 verdi, doğrusu 41666,67; aynı tabloda 500000,50 olan satır doğruydu. Hiçbir ileti yoktu. PostgreSQL ve SQL Server kipi.
**Kök neden:** SQLite ondalık sütundaki tam değeri tam sayı saklar ve tam sayı bölmesi yapar; motor sütunun bildirilen türüne bakmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): öğrencinin kendi tablosuyla yazılan sorgular gerçek PostgreSQL 16.16 ile karşılaştırıldı.
**Düzeltme:** kesit-sql #104: bir taraf ondalık türdeyse bölme ondalık yapılır; tam sayı / tam sayı olduğu gibi kalır. CASE, COALESCE ve UNION türü ondalığa yükselir.
**Kural:** Başka bir veritabanını taklit eden motor, değerin saklandığı biçime değil sütunun bildirilen türüne göre hesaplar.
**Koruma:** kesit-sql `tests/pg-tarih-tur.cjs` (`progress-quality.yml`: `node tests/pg-tarih-tur.cjs`)
**Türdeş:** MySQL, Oracle ve BigQuery kipi bölmeyi zaten ondalık yapıyor. `%` işleminde aynı kesme sürüyor (kalanlar).
**Anahtar:** numeric, decimal, bölme, tam sayı bölmesi, SQLite, affinity
