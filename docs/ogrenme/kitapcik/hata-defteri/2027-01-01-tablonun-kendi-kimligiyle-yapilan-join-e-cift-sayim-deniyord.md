<!-- bolum: Ürün ve iş mantığı -->
### Tablonun kendi kimliğiyle yapılan join'e çift sayım deniyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/fanout.js`
**Ne oldu:** Müşteri başına sipariş toplamı gibi en sıradan doğru sorguya, şemada yalnız `email UNIQUE` yazıyorsa, yüksek önemle "çift sayım" deniyordu.
**Kök neden:** "Şemada anahtar var" bilgisi "bütün anahtarlar biliniyor" diye okunuyordu. Birincil anahtarı yazılmamış tabloda `id` anahtar değil sayıldı.
**Nasıl yakalandı:** Hiç bakılmamış depolardaki yüksek uyarılar okununca.
**Düzeltme:** Tablonun kendi kimliği, birleşik bir anahtarın parçası değilse tek satır sayılır (sorgu-haritasi PR #113).
**Kural:** Eksik olabilecek bilgiyle "kesin" denmez: bir şeyin yazılmış olması, yazılmayanın olmadığını göstermez.
**Koruma:** `sorgu-haritasi/tests/onem-016.test.mjs` (email UNIQUE ve birleşik anahtar eşi, her PR'da). ortak: yok: yalnız bu proje SQL anahtarı çözümler
**Türdeş:** `git grep -E "schemaKeys|keyByName"`: ysfdurak.com@ad777a990e: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: şema anahtarıyla join çözümleyen başka SQL aracı yok; Measure Sieve ilişkileri modelden okur
**Anahtar:** fanOut, çift sayım, UNIQUE, birincil anahtar, yersiz uyarı
