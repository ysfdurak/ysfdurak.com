<!-- bolum: Sunucu, yük ve yayın -->
### İvme: D1'in birleşik sorgu sınırı testte görünmedi, sunucu açılmadı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=worker
**Nerede:** ivme-oneri-kaizen › `lib/veri/arsiv.ts` (tetikleyici)
**Ne oldu:** Yeni tabloları dolduran tetikleyici bütün birim ve entegrasyon testlerinden geçti; gerçek D1 ortamında şema kurulamadı ve giriş dahil her istek 500 verdi. Yayına çıkmadan, yerel kurum denemesinde görüldü.
**Kök neden:** Entegrasyon testleri D1'i `node:sqlite` ile taklit eder; D1'in SQLite'tan dar sınırları (birleşik `SELECT … UNION`'da en çok 5 parça) orada yok. Tetikleyicide 9 parça vardı. Ayrıca giriş ucu hatayı günlüğe yazmıyordu, neden ilk bakışta görünmedi.
**Nasıl yakalandı:** 10.000 önerilik veriyle yerel kurum denemesi (`tools/yuk-testi/buyuk-veri`).
**Düzeltme:** ivme-oneri-kaizen#133: tek UNION yerine ayrı INSERT komutları; giriş ucu hatanın nedenini sunucu günlüğüne yazar.
**Kural:** Şema, tetikleyici ya da yeni SQL kalıbı eklenince uygulama gerçek D1 çalışma zamanında (wrangler) en az bir kez açılmadan iş bitmiş sayılmaz. Taklit veritabanı yalnız mantığı sınar, sınırları sınamaz.
**Koruma:** ivme-oneri-kaizen › `tests/buyuk-veri.integration.cjs` çalışan bütün SQL'lerde birleşik sorgu parçasını ve uzunluğu sayar; `tests/ekran/arsiv_testi.py` kurum alanını wrangler'da açar (ikisi de her PR).
**Türdeş:** D1 kullanan öteki depo Aday Atölyesi tarandı: UNION kullanmıyor.
**Anahtar:** D1, SQLite sınırı, compound SELECT, UNION, tetikleyici, node:sqlite, taklit veritabanı, wrangler, ivme
