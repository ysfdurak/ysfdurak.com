<!-- bolum: Ürün ve iş mantığı -->
### SQL Atölyesi saatli tarihi ve büyük küçük harfi SQL Server'dan farklı sayıyordu
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi · `motor.js` tarih karşılaştırması ve GROUP BY
**Ne oldu:** Saatli bir sütunda `<= '2026-02-28'` ve `= '2026-02-28'` koşulları tam gece yarısındaki kaydı dışarıda bırakıyordu; SQL Server onu sayar. Ayrıca metin sütununa göre gruplamada “Üsküdar” ile “ÜSKÜDAR” iki ayrı grup çıkıyordu; Türkçe harmanlamalı SQL Server tek grup verir.
**Kök neden:** Tarih metin olarak saklanıyor; “2026-02-28 00:00:00” metni “2026-02-28” metninden büyük. SQLite'ın harf duyarsız harmanlaması da yalnız İngilizce harfleri tanıyor.
**Nasıl yakalandı:** Yeni bölümlerin alıştırmaları çalıştırılıp açıklamadaki sayı ile sonuç karşılaştırıldı.
**Düzeltme:** Saatli sütunla karşılaştırılan saatsiz tarih 00:00:00 sayılıyor; metin gruplaması Türkçe küçük harfe çevrilmiş değer üzerinden yapılıyor.
**Kural:** Bir veritabanını başka bir motorla taklit eden araçta tarih türü ve harmanlama sınır değerlerle (gece yarısı, Ü/ü, İ/i) ayrıca denenir.
**Koruma:** Gizli sql-atolyesi deposunda `tests/motor_test.mjs` (1.777 kayıtlı sonuç) ve `tests/icerik_test.mjs`, Cloudflare derleme komutunda (npm test) her yayından önce koşar.
**Türdeş:** Kesit SQL başka bir motor kullanıyor; türdeş taraması bu oturumda yapılmadı.
**Anahtar:** SQL Atölyesi, tarih, gece yarısı, harmanlama, GROUP BY, Türkçe harf
