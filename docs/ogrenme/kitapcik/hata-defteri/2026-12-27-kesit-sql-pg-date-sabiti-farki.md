<!-- bolum: Ürün ve iş mantığı -->
### PostgreSQL kipinde DATE sabitiyle çıkarma gün sayısı yerine 0 ya da 1 verdi
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`revDateLits`, `EXTRACT`, `ROUND`, `CAST` çevirisi)
**Ne oldu:** `DATE '2024-03-10' - DATE '2024-02-10'` gerçek PostgreSQL'de 29, uygulamada 0; `DATE '2024-12-31' - order_date` 614 yerine 1. Ayrıca `EXTRACT(DAY FROM zaman farkı)` 8 yerine NULL, `ROUND(2.5::double precision)` 2 yerine 3, `CAST('2024-02-30' AS DATE)` hata yerine 2024-03-01.
**Kök neden:** `DATE` sözcüğü aritmetik çevrilmeden önce atılıyordu; geriye kalan iki metni SQLite sayıya çevirip yılları çıkarıyordu. Aralık türü, double precision yuvarlaması ve tarih doğrulaması motorda hiç yoktu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): gerçek PostgreSQL 16.16 ile yan yana; denetçi sabit ile sütun farkının da yanlış olduğunu ekledi.
**Düzeltme:** kesit-sql #103: `DATE '…'` ile aritmetik sözcük atılmadan önce çevrilir; aralıktan gün ve saat okunur; double precision yarımı çifte yuvarlanır; takvimde olmayan tarih sabiti PostgreSQL'in iletisiyle hata verir.
**Kural:** Çeviri adımlarının sırası tür bilgisini silmemeli: bir sözcük atılmadan önce o türe bağlı bütün dönüşümler yapılmış olmalı.
**Koruma:** kesit-sql `tests/pg-tarih.cjs` (CI: `progress-quality.yml`, `node tests/pg-tarih.cjs`). ortak: yok: yalnız Kesit SQL'in taklit motoruna özgü.
**Türdeş:** Oracle kipinde `DATE '…' - DATE '…'` de 0 veriyor; dokunulmadı, PR'da karar olarak yazıldı. Kalan fark: `(tarih - tarih) / 7` tam sayı bölmesi yapmıyor, `tarih ± INTERVAL` zaman damgası yerine tarih dönüyor (PR'da "Kalan farklar").
**Anahtar:** DATE sabiti, tarih farkı, gün sayısı, EXTRACT DAY interval, ROUND double precision, banker yuvarlama, geçersiz tarih, PostgreSQL kipi
