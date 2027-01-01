<!-- bolum: Ürün ve iş mantığı -->
### API olmayan saat ve günü kabul ediyordu
**Etiket:** proje=destek-merkezi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** lib/domain.mjs (shifts, window), server/main.mjs
**Ne oldu:** 25:99 ve 31 Şubat kaydedildi, boş kullanıcı tanımı 500 döndü.
**Kök neden:** Dosyada doğru denetim vardı ama iki yerde yalnız biçime bakılıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** destek-merkezi#97: `validTime` ve `validDate` burada da kullanılır.
**Kural:** Saat ve gün için tek denetim işlevi kullanılır; yalnız biçime bakan düzenli ifade yazılmaz.
**Koruma:** `destek-merkezi/tests/kalan-ocak.test.mjs`, `destek-merkezi/tests/bozma.json` donem-takvim, vardiya-saat
**Türdeş:** Saat ve tarihi düzenli ifadeyle sınayan kod arandı. `git grep -E "\\d\{1?,?2\}:\\d\{2\}|\[0-2\]\\d:|\[01\]\\d\|2\[0-3\]"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 1 dosya eşleşti (hazır araç dosyası, HTTP tarih başlığı) · ivme-oneri-kaizen@bf89bbe4b1: 1 dosya eşleşti (hazır araç dosyası, HTTP tarih başlığı) · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 2 dosya eşleşti (saat 00-23 ve 00-59 ile sınırlı; gün ayrıca takvimle denetlenir) · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 2 dosya eşleşti (gün takvimle karşılaştırılır; 25:99 `Date.parse` ile geçersiz olur ve reddedilir (denendi)) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** 25:99, 31 Şubat, biçim denetimi
