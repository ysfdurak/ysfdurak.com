<!-- bolum: Ürün ve iş mantığı -->
### NOT VALID yazılmış kısıta ikinci kez NOT VALID öneriliyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/goc.js` (`var_`)
**Ne oldu:** 0.14.0'da `ADD CONSTRAINT c CHECK (ad IS NOT NULL) NOT VALID` doğru yazılmış olduğu hâlde "tablo kilitli taranır" deniyor ve sonuna bir `NOT VALID` daha ekleyen düzeltme öneriliyordu; önerilen satır çalışmaz.
**Kök neden:** Ardışık iki sözcük, ilk sözcüğün yalnız ilk geçtiği yerde aranıyordu. İlk `NOT`, `IS NOT NULL`'ın içindeydi.
**Nasıl yakalandı:** `SET NOT NULL` kuralı sütun bazına indirilirken yazılan kısa örneklerde.
**Düzeltme:** Sözcük dizisi bütün konumlarda aranır (sorgu-haritasi PR #112).
**Kural:** Art arda gelen sözcükler `indexOf` ile değil her konumda aranır; örnekte aynı sözcük iki kez geçirilir.
**Koruma:** `sorgu-haritasi/tests/proje-tekrar.test.mjs` ve fark taraması (her PR'da). ortak: yok: sözcük dizisi arayan kod yalnız bu projededir
**Türdeş:** `git grep -E "indexOf\(w\["`: ysfdurak.com@ca965499ac: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: öteki projelerde bu kalıp yok
**Anahtar:** NOT VALID, indexOf, sözcük dizisi, öneri
