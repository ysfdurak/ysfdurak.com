<!-- bolum: Ürün ve iş mantığı -->
### Metin türündeki sütuna ve Oracle'a tarih aralığı öneriliyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/rules.js` (`nonSargable` önerisi)
**Ne oldu:** Sütun `varchar` iken ya da lehçe Oracle iken `YEAR(g) = 2026` yerine düz metinli tarih aralığı öneriliyordu; Oracle'da bir örnek "güvenli" diye işaretliydi. Metin aralığı tarih aralığı değildir, Oracle'da düz metin tarih oturum ayarına bağlıdır.
**Kök neden:** Öneri yalnız ifadenin biçimine bakıyor, şemadaki türü ve lehçeyi sormuyordu.
**Nasıl yakalandı:** Yayındaki sürümle fark taramasında kaybolan 22 öneri tek tek okununca.
**Düzeltme:** Tür metinse ve lehçe Oracle ise öneri verilmez (sorgu-haritasi PR #111).
**Kural:** "Güvenli" öneri, sütun türü ve lehçe bilinerek verilir; bilinmiyorsa kararı yazana bırakılır.
**Koruma:** `sorgu-haritasi/tests/duzeltme-sonuc.test.mjs` ve fark taraması (her PR'da). ortak: yok: SQL anlamını yalnız bu proje çözer
**Türdeş:** `git grep -E "YEAR\("`: ysfdurak.com@ba21887738: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 1 dosya eşleşti (web/js/sample.js) · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 16 dosya eşleşti (c5.js, dialect.js, cx.js …) · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 95 dosya eşleşti (app/dash_new1.js, app/dash_new2.js, app/c22.js …) · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 1 dosya eşleşti (docs/motor/vba.js) · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 4 dosya eşleşti (html/src/ozxl.js, html/src/extra.js, html/src/fx.js …) · Değerlendirme: öteki projeler sorguya düzeltme uygulamaz; kesit eşleşmeleri ders ve örnek motorudur
**Anahtar:** varchar tarih, Oracle, güvenli öneri, tür
