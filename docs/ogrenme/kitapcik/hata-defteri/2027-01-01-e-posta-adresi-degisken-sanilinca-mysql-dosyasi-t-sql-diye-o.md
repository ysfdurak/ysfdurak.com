<!-- bolum: Ürün ve iş mantığı -->
### E-posta adresi değişken sanılınca MySQL dosyası T-SQL diye okunuyordu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/lexer.js` (`detectDialect`)
**Ne oldu:** Lehçesi seçilmeyen MySQL dosyası, içindeki `kim@example.com` adresleri yüzünden T-SQL sayılıyordu. Yanlış lehçe yanlış uyarı getiriyor: `UPDATE … JOIN … SET` WHERE'siz, `WHILE … DO` BEGIN'siz deniyordu.
**Kök neden:** T-SQL izi `@\w+` idi; adresin ortasındaki `@` de sayılıyordu. MySQL'e özgü kesin yazımlar (`SET @x :=`, `END WHILE`, `SET NAMES utf8`) ise hiç iz değildi.
**Nasıl yakalandı:** Hiç bakılmamış 83 depodan rastgele 60 uyarı kaynak kodda okununca.
**Düzeltme:** `@` ancak önünde harf yokken değişken sayılır; kesin MySQL yazımı tek başına yeter (sorgu-haritasi PR #111). 4.684 dosyada 197 tahmin değişti.
**Kural:** Tahmin izi, aynı işaretin günlük metindeki kullanımıyla da denenir.
**Koruma:** `sorgu-haritasi/tests/yersiz-uyari-014.test.mjs` (her PR'da). ortak: yok: SQL lehçesini yalnız bu proje tahmin eder
**Türdeş:** `git grep -E "@\\w\+"`: ysfdurak.com@ba21887738: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 1 dosya eşleşti (web/js/redact.js) · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti · Değerlendirme: measure-sieve redact.js eşleşmesi değer yerine yazılmış @parametre adını tanır, lehçe tahmini değildir
**Anahtar:** lehçe tahmini, e-posta, değişken, MySQL
