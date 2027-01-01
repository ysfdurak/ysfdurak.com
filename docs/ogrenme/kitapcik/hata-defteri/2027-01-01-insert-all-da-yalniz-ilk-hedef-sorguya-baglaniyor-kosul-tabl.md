<!-- bolum: Ürün ve iş mantığı -->
### INSERT ALL'da yalnız ilk hedef sorguya bağlanıyor, koşul tablosu kayboluyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/parser.js`, `web/js/analyze.js` (çok hedefli INSERT)
**Ne oldu:** `INSERT ALL INTO h1 INTO h2 SELECT …` yazımında öteki hedeflerin sütun kaynağı boş kalıyor, `WHEN` koşulundaki tablo haritada görünmüyordu. Koşulu olan birleşime de "koşulsuz birleşim" (yüksek) uyarısı çıkıyordu.
**Kök neden:** Sorgu ilk hedefe bağlanıyor, ötekiler aynı düğümü sütunsuz paylaşıyordu; uyarı kuralı bu yarım düğüme bakıyordu.
**Nasıl yakalandı:** Rakip sınavı ve 14.000 gerçek dosyada eski sürümle karşılaştırma.
**Düzeltme:** Sorgu her hedef için ayrı okunur, `WHEN` koşulundaki tablolar bağlanır (sorgu-haritasi PR #109).
**Kural:** Bir ifade birden çok hedefe yazıyorsa test her hedefin sütununu ve uyarı listesini ayrı ayrı yazar.
**Koruma:** `sorgu-haritasi/tests/rakip-kokeni.test.mjs`. ortak: yok: SQL anlamını yalnız bu proje çözer
**Türdeş:** `git grep -E "INSERT (ALL|FIRST)"`: ysfdurak.com@885a4f2b17: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 1 dosya eşleşti (web/js/disa.js), Oracle için çıktı yazar, köken okumaz · tesvik-laboratuvari@aeb73dcbfb: 0 dosya eşleşti · measure-sieve@23f8b53924: 0 dosya eşleşti · sirdas@f8f7d3b13a: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 7 dosya eşleşti (c8.js, araclar/paket/paket.js, c14.js …), ders metni, sorgu çözümlemez · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@b85532bfac: 0 dosya eşleşti
**Anahtar:** INSERT ALL, WHEN, hedef, koşulsuz birleşim
