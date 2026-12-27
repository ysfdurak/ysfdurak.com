<!-- bolum: Ürün ve iş mantığı -->
### PostgreSQL kipinde tarih eksi tam sayı sütunu tarih yerine yıl farkı verdi
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`revDateArith`)
**Ne oldu:** PostgreSQL kipinde `order_date - order_id`, `order_date - CAST(3 AS INT)`, `order_date - rn::int` gerçek PostgreSQL'de `2023-04-26` verirken uygulamada `2022` verdi; ada (gaps and islands) sorgusu 0 yerine 99 satır döndürdü. Hata iletisi çıkmadı; öğrencinin doğru cevabı yanlış sayılıyordu.
**Kök neden:** Çeviri yalnız sağ taraf düz sayı ya da parantez olduğunda tarih işlemine dönüyordu. Sütun, CAST ya da işlev olduğunda ifade SQLite'a olduğu gibi gidiyor, SQLite tarih metnini sayıya çevirip yılı kullanıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): uygulamanın 81 tablolu verisi gerçek PostgreSQL 16.16'ya yüklendi, 117 zor sorgu motorla yan yana koşuldu (86 aynı, düzeltmeden sonra 100).
**Düzeltme:** kesit-sql #103: sağ tarafın türü bilinmiyorsa işlem `pgdsub_` / `pgdadd_` işlevine çevrilir, tür çalışırken belli olur; sorgunun kendi tarih takma adı (`order_date AS d`) ve `n * 2` zinciri de kapsanır.
**Kural:** Bir ürünü taklit eden motor, tanımadığı ifadeyi başka ürünün kuralıyla sessizce hesaplamaz; türü çalışırken denetler ya da hata verir, ve taklit gerçek ürünle yan yana koşan testle korunur.
**Koruma:** kesit-sql `tests/pg-tarih.cjs` (CI: `progress-quality.yml`, `node tests/pg-tarih.cjs`; beklenenler PostgreSQL 16.16'dan, araclar/denetim/pg_tarih_karsilastir.py yeniden alır). ortak: yok: yalnız Kesit SQL'in taklit motoruna özgü.
**Türdeş:** Oracle kipinde aynı hata duruyor (`order_date - order_id` 2022); gerçek Oracle ile doğrulanmadan dokunulmadı, PR'da karar olarak yazıldı. MySQL, SQL Server, BigQuery, SQLite kipleri değişmedi (aynı testte 15 sorgu).
**Anahtar:** tarih aritmetiği, date minus integer, gaps and islands, ada, ROW_NUMBER, PostgreSQL kipi, taklit motor, yıl farkı
