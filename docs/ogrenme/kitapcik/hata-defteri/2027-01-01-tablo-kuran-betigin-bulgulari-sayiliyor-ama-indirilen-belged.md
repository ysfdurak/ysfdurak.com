<!-- bolum: Belge ve içerik doğruluğu -->
### Tablo kuran betiğin bulguları sayılıyor ama indirilen belgede listelenmiyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/docgen.js`
**Ne oldu:** Haritası çıkmayan ifadenin (`CREATE TABLE`, `ALTER TABLE`) bulgusu özet sayıya giriyor, belgede hiçbir satırda yazmıyordu. Okuyan "3 bulgu" görüyor, üçüncüyü bulamıyordu.
**Kök neden:** Belge yalnız haritalanan ifadelerin üstünden dönüyordu; kurallar sonradan tablo kuran ifadelere de genişledi.
**Nasıl yakalandı:** Yeni PostgreSQL kuralları eklenirken belge çıktısı okununca.
**Düzeltme:** Haritalanmayan ifadelerin bulguları da belgeye yazılır (sorgu-haritasi PR #111).
**Kural:** Özetteki sayı, belgede listelenen satır sayısına eşit olmalı; test ikisini karşılaştırır.
**Koruma:** `sorgu-haritasi/tests/rakip-yazim.test.mjs` (haritası çıkmayan ifadenin bulgusu belgede de yazar). ortak: yok: belge biçimi bu projeye özgü
**Türdeş:** `git grep -E "mappable"`: ysfdurak.com@ba21887738: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** belge, bulgu sayısı, CREATE TABLE, liste
