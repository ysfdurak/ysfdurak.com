<!-- bolum: Ürün ve iş mantığı -->
### Aykırıları çıkaran düğme yanlış basılan kısa kaydı yapılmış iş saydı
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** video-zaman-etudu, `Web/js/app.js` exclude-outliers, `Desktop/MainWindow.Advanced.cs`
**Ne oldu:** Düğme bütün aykırılara tek işaret veriyordu; 0,15 ile 0,6 sn'lik yanlış basma tekrara girdi, 200 gündelik etüdün 9'unda standart süre fazla çıktı.
**Kök neden:** Toplu işlem iki ayrı nedeni (iş uzadı, yanlış basıldı) tek sonuca bağlıyordu ve ne yaptığını kayıt türüyle söylemiyordu.
**Nasıl yakalandı:** Rövanş (27 Aralık 2026): düğmeye basan kullanıcı benzetimi, doğru değer senaryodan.
**Düzeltme:** video-zaman-etudu #82: uzun ve kısa kayıt ayrı işaret alır, çevrimdeki tekrar kanıtına bakılır, onayda sayıyla yazar, geri alınır.
**Kural:** Toplu düzeltme düğmesi kaydın nedenine göre ayrılır, yapmadan önce ne yapacağını sayıyla söyler ve geri alınabilir; belirsiz kayıtta eski davranış kalır.
**Koruma:** video-zaman-etudu `Web/tests/v30.test.mjs` (`npm test`) ve `Checks/ExtraChecks.cs` (Windows işi)
**Türdeş:** Depoda başka toplu işaretleme yalnız elle seçilen satırlarda var, etkilenmiyor.
**Anahtar:** aykırı, IQR, yanlış basma, toplu işlem, geri al, süresi güvenilmez
