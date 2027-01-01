<!-- bolum: Ürün ve iş mantığı -->
### TOP (SELECT …) okunamayınca CTE'ye yanlışlıkla kullanılmıyor deniyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi `web/js/parser.js` (seçim listesi, `TOP`)
**Ne oldu:** `SELECT TOP (SELECT sayi FROM #ayar) …` yazımında ayraç içindeki alt sorgu okunamıyor, ifade üçe bölünüyordu. Aynı ifadedeki CTE'lere "hiç kullanılmıyor" deniyordu: bir depoda 133 yanlış uyarı.
**Kök neden:** `TOP (` sonrasında yalnız ifade bekleniyordu. "Kullanılmayan CTE" kuralı, ifadenin bir parçası okunamadığında da kesin konuşuyordu.
**Nasıl yakalandı:** Hiç bakılmamış depolardaki uyarılar tek tek okunurken.
**Düzeltme:** Alt sorgu okunuyor ve tablosu haritaya giriyor. İfadenin bir parçası okunamadıysa ve ad başka yerde geçiyorsa kural susar.
**Kural:** "Yok" ya da "kullanılmıyor" diyen kural, okunamayan parça varken kesin konuşmaz.
**Koruma:** `sorgu-haritasi/tests/tsql-kurallari-3.test.mjs` (unusedCte örnekleri; `test.yml`)
**Türdeş:** T-SQL okuyan başka proje yok. Aynı "yarım okununca kesin konuşma" ilkesi measure-sieve'de var: tam okunamayan modelde hiçbir öğe için "kullanılmıyor" denmiyor (`tests/okunamayan-parca.test.mjs`). Arama `unusedCte`: ysfdurak.com@a66ae1f6a7: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@e857595c6a: 0 dosya eşleşti · measure-sieve@aefe9f80a0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@bdc5f3bd50: 0 dosya eşleşti · sirdas@98dbaad9d3: 0 dosya eşleşti · durus-ergonomi@f5f832ccf2: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@dc3b22457e: 0 dosya eşleşti · kesit-python@68f4056c26: 0 dosya eşleşti · kesit-powerbi@7dfab783c2: 0 dosya eşleşti · kesit-istatistik@ad6183c544: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@f9078bf968: 0 dosya eşleşti · warehouse-decision-lab@8f9e5b354b: 0 dosya eşleşti · otopano@f80ecbd63d: 0 dosya eşleşti
**Anahtar:** TOP SELECT, unusedCte, yanlış uyarı, okunamayan parça
