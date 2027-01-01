<!-- bolum: Ürün ve iş mantığı -->
### BY NAME birleşiminde sütunlar sıraya göre eşleniyor, köken uyarısız yanlış çıkıyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `web/js/parser.js` ve `web/js/analyze.js` (`setKolu`)
**Ne oldu:** `UNION ALL BY NAME` ve BigQuery `CORRESPONDING` yazılan sorguda sütunlar ada göre birleşir. Program sıraya göre eşliyor, `ad` sütununu öteki tablonun `tutar` sütununa bağlıyordu; uyarı da yoktu.
**Kök neden:** Sözcükler 0.9'da hata vermesin diye okunup atlanmıştı. "Tanınıyor" ile "anlamı uygulanıyor" ayrılmamıştı ve testler yalnız tablo adlarına bakıyordu.
**Nasıl yakalandı:** Köken çıkaran üç açık kaynak aracın kendi test soruları ilk kez koşuldu (1 Ocak 2027). `ON (…)` listesi ve `INNER` eksiği, yayından önce yarış farkları tek tek okunurken bulundu ve BigQuery belgesiyle doğrulandı.
**Düzeltme:** Ad eşleşmesi, `ON/BY` listesi, `INNER`, `LEFT`, `FULL` ve yalın `CORRESPONDING` uygulandı (sorgu-haritasi PR #109).
**Kural:** Anlamı değiştiren bir sözcük atlanarak okunuyorsa ya anlamı uygulanır ya da sonuçta uyarı çıkar. Söz dizimi testi yalnız "hata vermedi" demez, sütun kaynağını da yazar.
**Koruma:** `sorgu-haritasi/tests/rakip-kokeni.test.mjs` ve fark taraması (`tests/altin/fark.mjs`, her PR'da). ortak: yok: SQL anlamını yalnız bu proje çözer
**Türdeş:** `git grep -E "BY NAME|CORRESPONDING"`: ysfdurak.com@885a4f2b17: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@aeb73dcbfb: 0 dosya eşleşti · measure-sieve@23f8b53924: 0 dosya eşleşti · sirdas@f8f7d3b13a: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@b85532bfac: 0 dosya eşleşti
**Anahtar:** BY NAME, CORRESPONDING, UNION, köken, sütun
