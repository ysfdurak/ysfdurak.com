<!-- bolum: Belge ve içerik doğruluğu -->
### Ekran testi her gece 00-03 arasında bugünü yanlış bekliyordu
**Etiket:** proje=termin-olasiligi · tarih=2026-12-29 · ciddiyet=orta · bulan=ci-test · uygulanir=hepsi
**Nerede:** termin-olasiligi `tests/ekran/ekran.json`, 67 adımdaki `gun()` yardımcısı.
**Ne oldu:** Yalnız belge ve test ekleyen PR'da "durum seçilince veri tarihi bugünle dolar" denetimi kırmızı çıktı. Koşu Türkiye saatiyle 00:36'daydı.
**Kök neden:** Sayfa bugünü kişinin cihaz saatinden okur (bilerek). Test ise "UTC + 3 saat" ile hep Türkiye gününü bekliyordu. CI'daki tarayıcı UTC'de olduğundan Türkiye'de gece yarısı ile 03:00 arasında iki gün farklıdır.
**Nasıl yakalandı:** Kırmızı günlük okundu, koşu saati ile beklenen tarih karşılaştırıldı.
**Düzeltme:** Test bugünü sayfayla aynı yerden, cihazın saat diliminden hesaplar (termin-olasiligi #69).
**Kural:** Testteki "bugün", programın kullandığı saat diliminden hesaplanır: sayfada cihaz saati, sunucuda kurumun saati. Sabit saat farkı eklenmez.
**Koruma:** `tests/ekran/ekran.json`, her PR'da; düzeltme kırıldığı saat aralığında (21:00-24:00 UTC) koşularak denendi. ortak: yok: hangi saatin doğru olduğu projeye göre değişir (cihaz ya da kurum), tarama kuralı ikisini ayıramaz.
**Türdeş:** Aynı yardımcı yalnız Kalkan'ın ekran testinde var; orada program kurumun saatini kullanıyor, beklenen değer doğru.
**Anahtar:** saat dilimi, gece yarısı, ekran testi, CI, Termin
