<!-- bolum: Ürün ve iş mantığı -->
### Tablonun ayrıntı satırları ifadesi okunmadı, orada geçen ölçü ve sütun "kullanılmıyor" çıktı ve temiz kopyadan silindi
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`modelFromBim`, `modelFromTmdl`), `web/js/pbix.js` (`modelFromMetadata`)
**Ne oldu:** Yalnız tablonun `defaultDetailRowsDefinition` ifadesinde geçen 3 öğenin 3'ü (veri sütunu, hesaplanmış sütun, ölçü) "kullanılmıyor" çıktı; gerçek AdventureWorks modelinde 5 sütunun 5'i aday oldu. Temiz kopya ölçüyü ve hesaplanmış sütunu sildi, ifade bozuk kaldı, kopya doğrulaması 6 denetimin 6'sında "sorun yok" dedi.
**Kök neden:** Okuyucu ayrıntı satırları ifadesini yalnız ölçü düzeyinde (`detailRowsDefinition`) okuyordu; tablo düzeyindeki karşılığı hiç yazılmamıştı. Doğrulama da aynı okuyucuyu kullandığı için aynı körlüğü taşıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): otykier/training AdventureWorks modeli (TMDL ve .bim) ve en küçük sentetik model; başvurular ham metinden regex ile ve elle sayıldı.
**Düzeltme:** measure-sieve #59: ifade üç biçimde okunur, içindeki öğeler yapısal kullanım (`detailRows`) sayılır, temiz kopya seçilse bile silmez.
**Kural:** K5: okuyucunun okumadığı bir ifade "kullanılmıyor" sonucu doğurmaz; bir özelliğin ölçü düzeyindeki hâli okunuyorsa tablo ve bölüm düzeyindeki karşılıkları da aranır.
**Koruma:** measure-sieve `tests/okunmayan-model-parcasi.test.mjs` (CI'da `npm test`, `mcp/` klasöründe). ortak: yok: kural araca özgü bir model okuyucuya ait, `tara.py` ile yakalanamaz.
**Türdeş:** DAX taşıyan bütün model özellikleri okuyucuyla karşılaştırıldı (PR #59'daki tablo): eksik çıkan öteki özellik bölümün `dataCoverageDefinition`ı (ayrı kayıt). Sorgu Haritası'ndaki `web/js/ortak/` kopyasında aynı hata duruyor (eşitleme bekliyor).
**Anahtar:** defaultDetailRowsDefinition, ayrıntı satırları, kullanılmıyor, temiz kopya, K5
