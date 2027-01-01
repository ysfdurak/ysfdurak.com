<!-- bolum: Ürün ve iş mantığı -->
### Yeni kural MERGE'de iki kez atanan sütun diye 41 boşuna uyarı verdi
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** `web/js/rules.js` (`dupAssign`)
**Ne oldu:** Aynı sütun `MERGE`'in iki ayrı `WHEN` kolunda atanınca "iki kez atanıyor" uyarısı çıkıyordu. Kollar aynı satırda birlikte çalışmadığı için yazım doğruydu.
**Kök neden:** Kural bütün atamaları tek listede topluyordu, kolları ayırmıyordu.
**Nasıl yakalandı:** Yayından önce 14.000 gerçek dosyada koşunca; 41 uyarının hepsi yersizdi.
**Düzeltme:** Kural yalnız `UPDATE`'e bakar (sorgu-haritasi PR #111).
**Kural:** Yeni kural yayına girmeden gerçek dosyalarda koşulur ve çıkan uyarılar okunur.
**Koruma:** `sorgu-haritasi/tests/rakip-yazim.test.mjs`. ortak: yok: SQL anlamını yalnız bu proje çözer
**Türdeş:** `git grep -E "dupAssign"`: ysfdurak.com@ba21887738: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** MERGE, UPDATE, yanlış alarm, yeni kural
