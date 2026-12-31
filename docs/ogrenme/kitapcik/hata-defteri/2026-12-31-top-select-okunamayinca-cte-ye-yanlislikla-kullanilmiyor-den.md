<!-- bolum: Ürün ve iş mantığı -->
### TOP (SELECT …) okunamayınca CTE'ye yanlışlıkla kullanılmıyor deniyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi `web/js/parser.js` (seçim listesi, `TOP`)
**Ne oldu:** `SELECT TOP (SELECT sayi FROM #ayar) …` yazımında ayraç içindeki alt sorgu okunamıyor, ifade üçe bölünüyordu. Aynı ifadedeki CTE'lere "hiç kullanılmıyor" deniyordu: bir depoda 133 yanlış uyarı.
**Kök neden:** `TOP (` sonrasında yalnız ifade bekleniyordu. "Kullanılmayan CTE" kuralı, ifadenin bir parçası okunamadığında da kesin konuşuyordu.
**Nasıl yakalandı:** Hiç bakılmamış depolardaki uyarılar tek tek okunurken.
**Düzeltme:** Alt sorgu okunuyor ve tablosu haritaya giriyor. İfadenin bir parçası okunamadıysa ve ad başka yerde geçiyorsa kural susar.
**Kural:** "Yok" ya da "kullanılmıyor" diyen kural, okunamayan parça varken kesin konuşmaz.
**Koruma:** sorgu-haritasi `tests/tsql-kurallari-3.test.mjs` (unusedCte örnekleri; `test.yml`)
**Türdeş:** T-SQL okuyan başka proje yok. Aynı "yarım okununca kesin konuşma" ilkesi measure-sieve'de var: tam okunamayan modelde hiçbir öğe için "kullanılmıyor" denmiyor (`tests/okunamayan-parca.test.mjs`).
**Anahtar:** TOP SELECT, unusedCte, yanlış uyarı, okunamayan parça
