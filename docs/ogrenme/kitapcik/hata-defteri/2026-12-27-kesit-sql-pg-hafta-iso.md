<!-- bolum: Ürün ve iş mantığı -->
### PostgreSQL kipinde hafta işlevleri ISO haftası yerine pazar başlangıçlı hafta verdi
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`EXTRACT`, `DATE_PART`, `DATE_TRUNC` çevirisi; `datepart`, `datetrunc`)
**Ne oldu:** `EXTRACT(WEEK FROM DATE '2023-01-01')` gerçek PostgreSQL'de 52, uygulamada 1; `DATE_TRUNC('week', DATE '2024-05-15')` 2024-05-13 (pazartesi) yerine 2024-05-12 (pazar). 2023 siparişlerinin haftalık gruplaması 52 yerine 51 satır. `EXTRACT(ISOYEAR)` NULL, `TO_CHAR(…, 'IYYY')` `I23Y`. Ders "hafta başına yuvarlar" diye öğretiyordu.
**Kök neden:** Motorda ISO haftası hesabı vardı ama PostgreSQL kipi `week` parçasını SQL Server ve MySQL ile ortak, pazar başlangıçlı hesaba gönderiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): yıl başı ve yıl sonu tarihleriyle gerçek PostgreSQL 16.16 karşılaştırması.
**Düzeltme:** kesit-sql #103: PostgreSQL kipinde `week` ISO haftasına gider, `DATE_TRUNC('week')` pazartesiye yuvarlar; `isoyear` parçası ve `IYYY` biçimi eklendi.
**Kural:** Hafta numarası ve hafta başı ürüne göre değişir; her kip kendi ürününün kuralını kullanır ve yıl başı ile yıl sonu tarihleri (1 Ocak pazar, 30 Aralık pazartesi, 53 haftalı yıl) testte bulunur.
**Koruma:** kesit-sql `tests/pg-tarih.cjs` (CI: `progress-quality.yml`, `node tests/pg-tarih.cjs`). ortak: yok: yalnız Kesit SQL'in taklit motoruna özgü.
**Türdeş:** Oracle `TRUNC(tarih, 'IW')` pazar veriyor (gerçek Oracle'da pazartesi olmalı); dokunulmadı, PR'da karar olarak yazıldı. BigQuery `DATE_TRUNC(…, WEEK)` ve SQL Server `DATEPART(week)` pazar başlangıcı o ürünlerde doğru, değişmedi.
**Anahtar:** ISO hafta, EXTRACT WEEK, DATE_TRUNC week, DATE_PART, pazartesi, hafta başı, ISOYEAR, IYYY, PostgreSQL kipi
