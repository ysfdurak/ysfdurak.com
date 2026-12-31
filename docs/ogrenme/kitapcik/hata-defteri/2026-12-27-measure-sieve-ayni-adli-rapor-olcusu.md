<!-- bolum: Ürün ve iş mantığı -->
### İki raporda aynı adlı ölçü olunca ikincisinin formülü okunmadı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`analyze`)
**Ne oldu:** İkinci raporun ölçüsünün kullandığı model ölçüsü "kullanılmıyor" çıktı, betik ve temiz kopya sildi.
**Kök neden:** Rapor ölçüleri model geneli tek ad dizinine yazılıyordu; ad varsa ikincisi atlanıyordu.
**Nasıl yakalandı:** Yarış (27 Aralık 2026), gündelik küme g144.
**Düzeltme:** measure-sieve #61: Formülü farklı olan her rapor için ayrı öğe tutulur; rapor kendi ölçüsünü kullanır.
**Kural:** Kapsamı dosya olan ad (rapor ölçüsü gibi) birleşik dizinde dosyasıyla birlikte anahtarlanır.
**Koruma:** measure-sieve `tests/denetim-kalanlari.test.mjs`, g144 testi (CI: `npm test`, mcp klasörü). ortak: yok: kural biçime özgü.
**Türdeş:** Modeldeki ölçüyle aynı adlı rapor ölçüsü de atlanıyordu; düzeltildi.
**Anahtar:** reportExtensions, modelExtensions, aynı ad
