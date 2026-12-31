<!-- bolum: Ürün ve iş mantığı -->
### Başka sorguların kullandığı tek değerlik sorgunun sütunu silme adayı çıktı
**Etiket:** proje=measure-sieve · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`powerQueryUse`)
**Ne oldu:** Microsoft'un Finance raporunda `IsCloseIncomeStmtUpgraded` sorgusu doğru/yanlış döndürüyor ve üç sorgu buna bakıyor. Tablo korunuyordu ama tek sütunu aday çıkıyor, üretilen `Table.RemoveColumns` adımı yenilemeyi bozuyordu.
**Kök neden:** Sütunun kullanımı yalnız öteki sorgularda adının geçmesine bakılarak aranıyordu; sorgunun bütün olarak kullanılması sütunu korumuyordu.
**Nasıl yakalandı:** Üç aracın aynı 26 modelde ayrıştığı kararlar tek tek ham dosyada incelendi.
**Düzeltme:** Başka sorgunun kullandığı tek sütunlu tablonun sütunu Power Query kullanımı sayılır.
**Kural:** Bir bütün korunuyorsa, çıkarılınca bütünü boşaltan son parça da korunur.
**Koruma:** measure-sieve `tests/kullanim-kurallari.test.mjs`, dördüncü test (CI: `npm test`, mcp klasörü). ortak: yok: kural ürüne özgü.
**Türdeş:** Hesaplanmış tablolar bu yoldan geçmez, sütunları ayrıca silinmez.
**Anahtar:** Power Query, RemoveColumns, tek sütun, skaler sorgu
