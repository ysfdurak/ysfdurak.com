<!-- bolum: Ürün ve iş mantığı -->
### Gün sütunu sıra numarası sanılıp anahtar dışında kalıyordu
**Etiket:** proje=kiyas · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `web/js/core.js` › `pickKey`, `isSequence`
**Ne oldu:** 3 depo × 31 günlük tabloda her satır 7 arttı; sonuç 39 yeni, 39 kalkan satır gösterdi.
**Kök neden:** 1'den 31'e giden Gün sütunu sıra numarası sayılıyordu; sayı sütunu ancak adında kod/no varsa anahtar olabiliyordu.
**Nasıl yakalandı:** Portföy denetiminde doğru cevabı bilinen depo-gün tablosu üretildi.
**Düzeltme:** Gün, ay, yıl, hafta ve vardiya sütunu bileşik anahtara girebilir; anahtar benzersiz değilse özet "Kesin değil" der (kiyas PR #48).
**Kural:** Satırları tek tek tanıyamayan karşılaştırma kesin konuşmaz.
**Koruma:** Deponun dosya okuma testi, her PR'da.
**Türdeş:** Otopano fark aracı henüz bakılmadı.
**Anahtar:** anahtar, gün, sıra numarası, karşılaştırma
