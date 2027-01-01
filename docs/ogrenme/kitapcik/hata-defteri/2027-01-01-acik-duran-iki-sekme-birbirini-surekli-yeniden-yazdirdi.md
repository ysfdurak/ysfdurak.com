<!-- bolum: Ürün ve iş mantığı -->
### Açık duran iki sekme birbirini sürekli yeniden yazdırdı
**Etiket:** proje=kesit-python · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-python `app.js` › writeNow
**Ne oldu:** Hiçbir şey yapılmazken sekme başına saniyede 3-4 kayıt yazıldı.
**Kök neden:** Kayıt yazıldıktan sonra zamanlayıcı işareti boşaltılmıyordu; öbür sekmenin her kaydı yeni kayıt doğurdu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-python#102 ve kesit-python#101: writeNow işareti boşaltır.
**Kural:** storage olayına cevap olarak kayıt yazılmaz; iki sekme boştayken yazma sayısı testte 0 olur.
**Koruma:** `kesit-python/tests/iki_sekme_test.py` (boşta yazma sayısı)
**Türdeş:** Öteki sekmenin kaydını dinleyen kod arandı, dinleyicinin kayıt yazıp yazmadığına bakıldı (kod okundu). `git grep -E "addEventListener\(['"]storage['"]"`: ysfdurak.com@49b5b15511: 2 dosya eşleşti (ortak dinleyici kaydı yalnız okur; kalite araçları ekranı birleştirir) · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 1 dosya eşleşti (bekleyen kaydı iptal edip yeniden okur) · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 2 dosya eşleşti (yalnız okur ve çizer) · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 1 dosya eşleşti (bellekte birleştirir, yazmaz) · kesit-sql@0e0b413a72: 1 dosya eşleşti (ortak dinleyici yalnız okur) · kesit-powerbi@682cdc6630: 2 dosya eşleşti (kayıt okunur; süren sınav yalnız içerik değiştiyse birleşir) · kesit-istatistik@13f094d0c8: 2 dosya eşleşti (bellekte birleştirir) · kesit-excel@7e82240139: 1 dosya eşleşti (ortak dinleyici yalnız okur) · ingilizce-ogrenme-atolyesi@4ec583b88c: 1 dosya eşleşti (bellekte birleştirir, yazmaz) · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 1 dosya eşleşti (sahneyi yeniler, aynı içerikte hemen döner) · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** storage olayı, döngü, boşta yazma, iki sekme, writeNow
