<!-- bolum: Sunucu, yük ve yayın -->
### Klasör taramasında aynı şema her dosyada yeniden okunuyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/analyze.js` (`Schema.addText`), `web/js/core.js` (açıklamalar)
**Ne oldu:** 522 dosyalık klasör 31 saniyede taranıyordu. Sürenin çoğu, 559 tablonun tanımını her dosyada baştan okumaya gidiyordu.
**Kök neden:** Tek dosya için yazılmış çağrı klasör taramasında döngüye girmiş; ortak girdi saklanmamıştı.
**Nasıl yakalandı:** Gerçek klasör denemesinde süre görülüp işlemci dökümü alınınca.
**Düzeltme:** Son şemanın okunmuş hâli saklanır; tablolar her dosya için yeniden kurulur (sorgu-haritasi PR #112). Aynı klasör 10–13 saniye.
**Kural:** Döngü içinde değişmeyen girdi bir kez okunur; klasör taraması gerçek boyda bir klasörle süre ölçülerek denenir.
**Koruma:** `sorgu-haritasi/tests/proje-tekrar.test.mjs`: otuz dosyalık klasörde şema en çok iki kez okunur (her PR'da). ortak: yok: şema okuyan tek proje
**Türdeş:** `git grep -E "addText\("`: ysfdurak.com@ca965499ac: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: öteki projelerde şema metni okuyan kod yok
**Anahtar:** yavaş, şema, önbellek, klasör taraması
