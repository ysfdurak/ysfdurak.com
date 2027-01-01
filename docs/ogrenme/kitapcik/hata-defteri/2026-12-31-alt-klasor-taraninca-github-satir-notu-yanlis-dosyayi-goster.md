<!-- bolum: Ürün ve iş mantığı -->
### Alt klasör taranınca GitHub satır notu yanlış dosyayı gösteriyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi `mcp/cli.mjs`
**Ne oldu:** Komut `sql` klasörüyle çalıştırılınca GitHub'a verilen satır notu dosyayı o klasöre göre yazıyordu (`a.sql`). GitHub yolu depo köküne göre aradığı için not PR'da ilgili satırda görünmüyordu. Belgede "satırda görünür" yazıyordu.
**Kök neden:** Rapor için kısaltılan ad, GitHub notunda da kullanıldı. Test yalnız notun yazıldığına bakıyordu, yolun doğruluğuna değil.
**Nasıl yakalandı:** SARIF çıktısı eklenirken yol yeniden okundu.
**Düzeltme:** Not ve SARIF, çalışma klasörüne göre yol yazar; ad `:` ve `,` için kaçışlanır.
**Kural:** Başka bir sisteme verilen dosya yolu, o sistemin kök saydığı klasöre göre denenir.
**Koruma:** `sorgu-haritasi/tests/cli.test.mjs` ("GitHub satır notu ve SARIF") ve `test.yml` → `eylem` işi: eylem gerçek GitHub'da alt klasörle koşar, dosya yolu denetlenir
**Türdeş:** 36 depoda `::error file=` arandı: yalnız sorgu-haritasi yazıyor. measure-sieve'in yeni komut satırı baştan doğru yazıldı ve aynı `eylem` işiyle denetleniyor. Arama `::error file=`: ysfdurak.com@a66ae1f6a7: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@e857595c6a: 0 dosya eşleşti · measure-sieve@aefe9f80a0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@bdc5f3bd50: 0 dosya eşleşti · sirdas@98dbaad9d3: 0 dosya eşleşti · durus-ergonomi@f5f832ccf2: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@dc3b22457e: 0 dosya eşleşti · kesit-python@68f4056c26: 0 dosya eşleşti · kesit-powerbi@7dfab783c2: 0 dosya eşleşti · kesit-istatistik@ad6183c544: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@f9078bf968: 0 dosya eşleşti · warehouse-decision-lab@8f9e5b354b: 0 dosya eşleşti · otopano@f80ecbd63d: 0 dosya eşleşti
**Anahtar:** GitHub Actions, satır notu, annotation, SARIF, göreli yol
