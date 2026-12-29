<!-- bolum: Ürün ve iş mantığı -->
### Bölme kuralı düzelince sistem görünümündeki yanlış sütun türü ortaya çıktı
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `sis.js` (`sys_query_store_runtime_stats`, `msdb_backupset`)
**Ne oldu:** SQL Server kipinde `AVG(avg_duration) / 1000` 4,02 yerine 4 verdi, ileti yoktu. Yalnız birleşmemiş PR 104 ve 105'te; yayına çıkmadı.
**Kök neden:** Örnek veride tam sayılar olduğu için sütun INT bildirilmişti, gerçek görünümde float. Motor türe bakmadığı sürece hata görünmüyordu.
**Nasıl yakalandı:** Tur 7 bağımsız denetimi: ders metinlerindeki 1.258 sorgu `kaynak` ile karşılaştırıldı.
**Düzeltme:** kesit-sql #104: 9 sistem sütunu belgelenmiş türüne alındı (4 float, 5 numeric), hazır veritabanı yeniden üretildi. İlk onarım SQLite türünü REAL yaptığı için `CAST(… AS VARCHAR)` "4020.0" yazmaya başladı (kesit-8-01); tür NUMERIC yapıldı.
**Kural:** Motor bir bilgiye (sütun türü) dayanmaya başlayınca o bilginin bütün kaynakları aynı işte denetlenir; bildirilen tür örnek veriye değil gerçek ürünün belgesine göre yazılır.
**Koruma:** kesit-sql `tests/sistem-turleri.cjs` (`progress-quality.yml`: `node tests/sistem-turleri.cjs`)
**Türdeş:** 81 tablo, 481 sütun tarandı: tam sayı bildirilip kesirli değer taşıyan sütun 0. Ayrıca `sql-kontrol.yml` yalnız tabanı `kaynak` olan PR'da koşuyordu, üst üste binen PR'larda hiç koşmamıştı; süzgeç kaldırıldı.
**Anahtar:** sütun türü, float, int, sys, query store, backupset, stacked PR
