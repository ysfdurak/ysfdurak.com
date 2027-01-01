<!-- bolum: Ürün ve iş mantığı -->
### Çok tablolu DELETE bağsız join diye bildiriliyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/parser.js` (`del`)
**Ne oldu:** `DELETE t1, t2 FROM t1 JOIN t2 ON …` için "join iki tabloyu bağlamıyor" ve "join kullanılmıyor" deniyordu.
**Kök neden:** İfade her hedef için bir kez çoğaltılırken koşul ağacı paylaşılıyordu; ikinci hedef çözülünce ilkinin sütunları ikincinin tablolarına bağlanıyordu.
**Nasıl yakalandı:** Hiç bakılmamış depolardan okunan 80 uyarıda.
**Düzeltme:** Kaynak ağacı derin kopyalanır; çok hedefli DELETE'te kullanılmayan join aranmaz (sorgu-haritasi PR #111).
**Kural:** Ağacın düğümü çoğaltılacaksa derin kopyalanır; yüzeysel kopya çözümlemede başka ifadenin bağını bozar.
**Koruma:** `sorgu-haritasi/tests/yersiz-uyari-014.test.mjs` (her PR'da). ortak: yok: SQL ağacı yalnız bu projededir
**Türdeş:** `git grep -E "kind: 'delete'"`: ysfdurak.com@ba21887738: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti · Değerlendirme: öteki projelerde SQL ifadesi ayrıştırılmaz
**Anahtar:** DELETE, çok tablolu, yüzeysel kopya, ağaç
