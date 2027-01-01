<!-- bolum: Ürün ve iş mantığı -->
### Küçük özel boyutta depo tablosu boş, doluluk %NaN çıkıyordu
**Etiket:** proje=sentetik-veri-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** `web/js/uret.js` › tarifSorunlari; `depo.js`, `depo-intl.js`
**Ne oldu:** 10 satır istenince 0 satır üretildi, "kontrollerin hepsi geçti" yazdı.
**Kök neden:** Satırlar depo ve vardiyaya bölününce sıfıra yuvarlanıyor; alt sınır döneme bakmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sentetik-veri-atolyesi#55: gün başına en az 3 satır istenir; veri yokken doluluk "—".
**Kural:** Alt sınır, çıktının gerçekten oluştuğu en küçük değerle ölçülüp konur.
**Koruma:** `sentetik-veri-atolyesi/tests/tarama-bulgulari.test.mjs` (CI)
**Türdeş:** yok: istenen satır sayısını depo ve vardiyaya bölen üretici yalnız burada
**Anahtar:** NaN, alt sınır, depo
