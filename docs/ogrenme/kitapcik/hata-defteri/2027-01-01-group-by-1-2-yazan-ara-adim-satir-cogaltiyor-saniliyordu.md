<!-- bolum: Ürün ve iş mantığı -->
### GROUP BY 1, 2 yazan ara adım satır çoğaltıyor sanılıyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/fanout.js` (`uniqueBy`)
**Ne oldu:** `GROUP BY 1, 2` ile gruplanmış ara adıma join yapılınca "çift sayım" uyarısı çıkıyordu; oysa ara adım o anahtarda tek satırdı.
**Kök neden:** Sıra numarası seçim listesindeki sütuna çözülmüyor, `1` sabiti anahtarın bağlanmamış parçası sayılıyordu.
**Nasıl yakalandı:** Hiç bakılmamış 83 depodan rastgele 60 uyarı kaynak kodda okununca.
**Düzeltme:** Sıra numarası sütununa çevrilir; `GROUP BY` ile bağ tablosu ve çarpılan eşik tablosu da hesaba katılır (sorgu-haritasi PR #111).
**Kural:** Gruplama anahtarını okuyan her hesap, sıra numarası ve takma adla yazılmış hâliyle de denenir.
**Koruma:** `sorgu-haritasi/tests/yersiz-uyari-014.test.mjs` (her PR'da; aynı sorgunun gerçekten çoğaltan hâli de testte). ortak: yok: satır çoğalmasını yalnız bu proje hesaplar
**Türdeş:** `git grep -E "groupBy"`: ysfdurak.com@ba21887738: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 4 dosya eşleşti (web/js/core.js, web/js/clean.js, web/js/pbix.js …) · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 1 dosya eşleşti (Web/js/core.js) · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 7 dosya eşleşti (n_ileri.js, kaynak/v2/n6/spark-dagitik.js, interview.js …) · kesit-powerbi@682cdc6630: 4 dosya eşleşti (app/dax.js, scratchpad/dax.pre.js, app/certdata_dp.js …) · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 8 dosya eşleşti (html/src/charts2.js, html/src/app.js, html/src/charts3.js …) · Değerlendirme: eşleşmeler gruplama işlevi ve ders metnidir, SQL sıra numarası çözen yoktur
**Anahtar:** GROUP BY 1, sıra numarası, çift sayım, fan-out
