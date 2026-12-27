<!-- bolum: Güvenlik ve gizlilik -->
### Bölünmez boşluklu tek bir sayı bütün metnin maskelenmesini durdurdu
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (readNumber, numReadings, maskText)
**Ne oldu:** "22 123’555" (boşluğu bölünmez ya da dar) geçen metin hata verip hiç maskelenemiyordu.
**Kök neden:** `readNumber` içindeki ayraç sınıfında bölünmez ve dar boşluk düz boşluğa dönüşmüştü; göze aynı göründüğü için fark edilmedi. Sayıyı bulan ve okuyan desenler ayrı yazılmıştı.
**Nasıl yakalandı:** Yarış hakeminin rastgele metin koşusu.
**Düzeltme:** sirdas #71: ayraçlar kaçış koduyla (`\u00a0`, `\u2009`, `\u202f`) yazıldı; okunamayan yazı sayı sayılmıyor; hata veren parça bütünüyle gizleniyor.
**Kural:** Desende görünmez ya da benzer karakter kaçış koduyla yazılır. Bir parçanın hatası belgeyi durdurmaz; güvenli yön gizlemektir.
**Koruma:** sirdas `test/bozuk-sayi.test.js` (CI'da `npm test`; 20.000 rastgele girdi) · ortak: yok: desen ürüne özgü
**Türdeş:** `NUM_RE`, `numReadings`, `numbersIn` ve `readNumber` aynı ayraçlara geçirildi; metin, Word, tablo, JSON yolları sınandı.
**Anahtar:** bölünmez boşluk, dar boşluk, sayı okuma, çökme, readNumber
