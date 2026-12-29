<!-- bolum: Ürün ve iş mantığı -->
### Yalnız CR satır sonlu TMDL dosyası tek satır sayıldı, tablosu kayboldu
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`tmdlLines`), `web/js/clean.js` (`applyTmdlFile`)
**Ne oldu:** Satır sonu yalnız CR olan tablo dosyası uyarısız yok sayılıyordu: 5 öğe yerine 2 öğe görünüyor, o dosyadan kullanılan sütun "kullanılmıyor" çıkıyordu. Gerçek Sales modelinde 55 CR denemesinin 6'sında uyarısız yeni aday, 27'sinde öğe sayısı eksikti.
**Kök neden:** Okuyucu `\r` karakterini silip `\n`'den bölüyordu; yalnız CR'li dosyada bölünecek `\n` kalmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026), ikinci tur: aynı içerik LF, CRLF ve CR ile yazıldı; içerik aynı olduğu için sonuç aynı olmalıydı.
**Düzeltme:** measure-sieve #59: satırlar `\r\n`, `\r` ve `\n` üçünden de bölünür; temiz kopya CR'li dosyayı CR ile geri yazar.
**Kural:** Metin dosyası okuyan her okuyucu üç satır sonunu da tanır (LF, CRLF, yalnız CR); `replace(/\r/g, '')` ile silmek CR'li dosyayı tek satıra indirir.
**Koruma:** measure-sieve `tests/tmdl-okuma.test.mjs` ("Sağlam model: ... LF, CRLF, yalnız CR, karışık, BOM" ve "yalnız CR satır sonlu dosyanın temiz kopyası"; CI'da `npm test`). ortak: yok: tarama kuralı adayı (`replace(/\r/g, '').split('\n')` kalıbı) ysfdurak.com `araclar/guvenlik/tara.py` için önerilir, bu turda eklenmedi.
**Türdeş:** Depoda aynı kalıp `clean.js` içinde iki yerde bulundu ve düzeltildi; `core.js` `dedent` yalnız ifade metninde, sonucu etkilemiyor.
**Anahtar:** CR, satır sonu, eski Mac, tek satır, TMDL, tablo kayboldu
