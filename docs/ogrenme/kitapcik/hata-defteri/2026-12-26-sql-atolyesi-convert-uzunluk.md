<!-- bolum: Ürün ve iş mantığı -->
### SQL Atölyesi CONVERT(CHAR(7), tarih, 120) sonucunu yedi harfe kesmiyordu
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi · `motor.js`, `CONVERT` ve `DROP TABLE`
**Ne oldu:** Yıl-ay almak için çok kullanılan `CONVERT(CHAR(7), Tarih, 120)` “2026-03” yerine “2026-03-05 00:00:00” veriyordu. `DROP TABLE a, b` de yazım hatası sayılıyordu.
**Kök neden:** Stil numarası verilince hedef tipin uzunluğu hiç okunmuyordu; saatsiz tarih de saatli biçime çevriliyordu.
**Nasıl yakalandı:** Power BI denemesinin verisi uygulamanın motoruyla üretilirken YilAy sütunu yanlış çıktı.
**Düzeltme:** Sonuç tipin uzunluğuna kesiliyor, DATE değerinde saat yazılmıyor, DROP birden çok ad alıyor.
**Kural:** Desteklenen bir fonksiyonun yok sayılan parametresi hata sayılır: ya uygulanır ya “desteklenmiyor” denir.
**Koruma:** Gizli sql-atolyesi deposunda kayıtlı sorgu sonuçları testine iki sorgu eklendi; Cloudflare derleme komutunda (npm test) her yayından önce koşar.
**Türdeş:** Kesit SQL'de aynı hata vardı (sorgu sonucu ve lehçe çevirici); aynı gün düzeltildi, tests/ozyineleme.cjs içine T-SQL durumu eklendi.
**Anahtar:** SQL Atölyesi, CONVERT, stil 120, CHAR(7), DROP TABLE
