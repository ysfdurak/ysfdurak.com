<!-- bolum: Belge ve içerik doğruluğu -->
### Kitapçıktaki rezervasyon tablosu SQL Server'da yüklenmiyordu
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** SQL + Power BI Kitapçığı Kısım 3 (Bölüm 14–19) ve SQL Atölyesi'nin aynı bölümleri
**Ne oldu:** `INSERT INTO ders.SporRezervasyon` “Conversion failed when converting date and/or time from character string” hatası veriyor, tablo boş kalıyordu. Kitapçığı izleyen biri view bölümlerinde boş sonuç görürdü.
**Kök neden:** Değerler `'2026-02-03T09:15'` diye saniyesiz yazılmıştı. SQL Server, T harfli yazımı DATETIME için yalnız saniyesiyle kabul eder. SQLite kabul ettiği için uygulamada fark edilmedi.
**Nasıl yakalandı:** Bölümlerin kurulum kodu gerçek SQL Server 2019'da çalıştırıldı.
**Düzeltme:** Kitapçıkta 364, uygulamada 90 değere saniye eklendi (`T09:15:00`); düzeltilen kurulum sunucuda hatasız çalıştı.
**Kural:** “SSMS'te çalışır” denen kod, yazıldığı gün gerçek SQL Server'da çalıştırılır; taklit motorda çalışması kanıt sayılmaz.
**Koruma:** Otomatik değil: gerçek SQL Server gerekiyor ve yalnız kullanıcının bilgisayarında var. Kurulum kodu değişirse deneme dosyası yeniden üretilip orada çalıştırılır. ortak: yok: kitapçık bir depoda durmuyor.
**Türdeş:** Kitapçığın öteki kısımlarında ve uygulamada aynı yazım arandı; yalnız Kısım 3'te vardı.
**Anahtar:** kitapçık, SQL Server, DATETIME, ISO 8601, saniye, Msg 241
