<!-- bolum: Ürün ve iş mantığı -->
### Bölümün veri kapsamı ifadesi okunmadı, orada geçen sütun "kullanılmıyor" çıktı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`modelFromBim`, `modelFromTmdl`), `web/js/pbix.js`
**Ne oldu:** Karma tabloda DirectQuery bölümünün `dataCoverageDefinition` ifadesinde geçen 1 sütun (1 başvuru) "kullanılmıyor" çıktı ve Power Query'den kaldırma adımı önerildi; TMDL ve model.bim'de aynı.
**Kök neden:** Bölümden yalnız `source` okunuyordu; bölümün DAX taşıyan ikinci özelliği okuyucuda yoktu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): sentetik karma tablo (model.bim ve TMDL); başvuru elle okundu.
**Düzeltme:** measure-sieve #59: ifade üç biçimde okunur, içindeki öğeler yapısal kullanım (`coverage`) sayılır.
**Kural:** K5: bir nesnenin ifade taşıyan bütün özellikleri okunur; okunmayan özellik "kullanılmıyor" sonucu doğurmaz.
**Koruma:** measure-sieve `tests/okunmayan-model-parcasi.test.mjs` (CI'da `npm test`). ortak: yok: araca özgü model okuyucu.
**Türdeş:** Bölüm altındaki öteki `ad = ifade` satırları: bilinmeyen çıkarsa artık uyarı verir. Gerçek karma tablolu model bulunamadı; TMDL yazımı belgeden doğrulanmadı.
**Anahtar:** dataCoverageDefinition, karma tablo, bölüm, partition, kullanılmıyor, K5
