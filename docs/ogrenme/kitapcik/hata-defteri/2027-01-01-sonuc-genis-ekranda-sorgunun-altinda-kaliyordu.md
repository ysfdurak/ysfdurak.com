<!-- bolum: Arayüz -->
### Sonuç geniş ekranda sorgunun altında kalıyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/app.css`, `web/js/app.js`
**Ne oldu:** 1440×900 ekranda sorguyu çalıştıran kişi sonucu görmek için kaydırıyordu; bulguyu okurken satırı ekranda değildi. Aynı işi yapan üç sayfada sonuç ya yanda ya da hemen görünürdü.
**Kök neden:** Telefon için sonuca kaydırma yapılmıştı, geniş ekran hiç ölçülmemişti.
**Nasıl yakalandı:** Aynı dört hatalı sorgu rakip sayfalarda ve bizde adım adım denenince.
**Düzeltme:** 1180 pikselden geniş ekranda sorgu solda, sonuç sağda; yapıştırınca kendiliğinden okunur (sorgu-haritasi PR #111).
**Kural:** Girdi ile sonucu olan ekranda, çalıştırdıktan sonra ilk sonuç satırının kaydırmadan göründüğü denenir.
**Koruma:** `sorgu-haritasi/tests/ekran/yan_yana_testi.py` (her PR'da). ortak: yok: hangi öğenin sonuç olduğu projeye göre değişir
**Türdeş:** `git grep -E "textarea id="`: ysfdurak.com@ba21887738: 1 dosya eşleşti (sunucu/olcum/public/olcum.js) · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 1 dosya eşleşti (web/js/app.js) · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 1 dosya eşleşti (python/web/app.js) · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 2 dosya eşleşti (app.js, kaynak/app.js) · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 5 dosya eşleşti (docs/v9-app.js, docs/workshops.js, docs/app.js …) · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 1 dosya eşleşti (app.js) · ShiftFlow@d670d94b41: 1 dosya eşleşti (web/app.js) · warehouse-decision-lab@29b74115b5: 3 dosya eşleşti (src/ui/simViews.js, src/ui/dataLab.js, src/ui/labViews.js) · otopano@6b708fd5f6: 0 dosya eşleşti · Değerlendirme: metin yapıştırıp sonuç okunan başka çözümleme ekranı yok; eşleşmeler not, yorum ve alıştırma kutularıdır. measure-sieve dosyayla çalışır, sonuç ilk ekranda açılır
**Anahtar:** yan yana, kaydırma, yapıştırma, geniş ekran
