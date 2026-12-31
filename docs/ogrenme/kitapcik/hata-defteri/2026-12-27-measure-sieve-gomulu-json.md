<!-- bolum: Ürün ve iş mantığı -->
### Süzgeç metni bozuk raporda kullanılan sütun uyarısız aday çıktı
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`readLegacyReport`, `walk`)
**Ne oldu:** Eski biçim report.json içindeki süzgeç metni çözülemeyince hiçbir uyarı yazılmadı, süzgeçteki sütun "kullanılmıyor" göründü.
**Kök neden:** JSON metni olarak saklanan alanlardan yalnız "config" denetleniyordu; ötekilerde çözme hatası null olup atlanıyordu.
**Nasıl yakalandı:** Zor veri turu, dördüncü tur: süzgeç metninin sonu kesildi.
**Düzeltme:** measure-sieve #61: Bütün gömülü alanlar tek işlevle açılır, çözülemeyenin yeri bildirilir.
**Kural:** K5: iç içe saklanan metin (JSON içinde JSON) çözülemezse sessizce atlanmaz, yeri yazılır.
**Koruma:** measure-sieve `tests/denetim-kalanlari.test.mjs`, 4-03 testi (12 alan) (CI: `npm test`, mcp klasörü). ortak: yok: kural biçime özgü.
**Türdeş:** query, dataTransforms, yer imi, uzantı ölçüsü ve pods aynıydı; hepsi düzeltildi.
**Anahtar:** filters, gömülü JSON, tryParse
