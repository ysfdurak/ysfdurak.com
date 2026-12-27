<!-- bolum: Ürün ve iş mantığı -->
### TMDL okuyucu dosya adına baktığı için başka dosyadaki ilişki, ölçü, sütun ve işlev okunmadı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`modelFromTmdl`), `web/js/clean.js` (`cleanupPlan`)
**Ne oldu:** İlişki model.tmdl ya da `relationships/<kimlik>.tmdl` içindeyken 2 anahtar sütunun 2'si "kullanılmıyor" çıktı. Tabular Editor'ın "nesne başına dosya" düzeninde ölçüler ayrı dosyadayken modelde ölçü görünmedi, tablo ve sütun "kullanılmıyor" oldu; hepsi ayrıyken sonuç boştu. Hiçbirinde uyarı yoktu.
**Kök neden:** Okuyucu ilişkiyi yalnız `relationships.tmdl`, işlevi yalnız `functions.tmdl` adlı dosyada arıyor, tablo dosyasında girintisiz `table` başlığı bekliyor, `ref table` ile başlayan dosyayı atlıyordu. TMDL'de dosya düzeni biçimin parçası değildir.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): aynı model olağan düzende ve Tabular Editor belgesine göre kurulan dağınık düzende okundu, sonuçlar karşılaştırıldı.
**Düzeltme:** measure-sieve #59: okuyucu her dosyanın girintisiz bloklarını türüne göre okur, `ref table` parçalarını tablosuna ekler. Dağınık düzende temiz kopya üretilmez (`splitLayout`), nedeni söylenir.
**Kural:** K5: nesne dosya adından değil içerikten tanınır; aynı model farklı dosya düzeninde aynı sonucu vermelidir.
**Koruma:** measure-sieve `tests/okunmayan-model-parcasi.test.mjs` (CI'da `npm test`): üç ilişki düzeni ve iki tablo düzeni aynı sonucu verir. ortak: yok: araca özgü model okuyucu.
**Türdeş:** `expressions.tmdl` ve veri kaynağı da ada bağlıydı, aynı düzeltmeyle içerikten okunuyor. Tek dosyada iki tablo (bulgu 04) okuma tarafında aynı düzeltmeyle çözüldü. `clean.js` hâlâ dosya adına göre çalışıyor; bu yüzden dağınık düzende kopya durduruldu.
**Anahtar:** TMDL, ref table, nesne başına dosya, Tabular Editor, relationships.tmdl, dosya düzeni, K5
