<!-- bolum: Ürün ve iş mantığı -->
### dbt projesinde şablona özel susturmalar klasör taramasında çalışmıyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/project.js`, `web/js/core.js`
**Ne oldu:** Tek dosyada susan uyarılar (ör. `{{ var('n') }}` ile karşılaştırmaya "= NULL" denmesi) dbt klasörü taranınca yüksek önemle çıkıyordu.
**Kök neden:** Klasör taraması şablonu önceden çözüp kurallara yalnız çözülmüş SQL'i veriyordu. Kuralların "burada şablon vardı" diye baktığı ham metin gelmiyordu.
**Nasıl yakalandı:** Hiç bakılmamış 54 depodaki bütün yüksek uyarılar tek tek okununca.
**Düzeltme:** Ham metin, aynı konumlarla birlikte kurallara iletilir (sorgu-haritasi PR #113).
**Kural:** Aynı kuralı iki yoldan (tek dosya, klasör) çalıştıran programda susturma testleri iki yolda da koşar.
**Koruma:** `sorgu-haritasi/tests/onem-016.test.mjs`: dbt örneği klasör taramasıyla denenir (her PR'da). ortak: yok: dbt okuyan tek proje
**Türdeş:** `git grep -E "dbtJinja|JINJA_RE"`: ysfdurak.com@ad777a990e: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: dbt şablonu çözen başka proje yok
**Anahtar:** dbt, jinja, ham metin, klasör taraması, yersiz uyarı
