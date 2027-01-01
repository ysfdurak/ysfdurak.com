<!-- bolum: Ürün ve iş mantığı -->
### Gizlenmiş görseller sayfadaki görsel sayısına katılıyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-01 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** `web/js/core.js` (`countVisual`)
**Ne oldu:** Seçim bölmesinde gizlenen görsel de "sayfada çok görsel var" sayısına giriyordu. Gizli görsel sorgu göndermediği için uyarı yersizdi.
**Kök neden:** Görsel sayımı dosyadaki kutuları sayıyor, gizlilik alanına bakmıyordu.
**Nasıl yakalandı:** PBI Inspector'ın kendi örnek raporu ve beklenen cevabıyla karşılaştırmada.
**Düzeltme:** İki rapor biçiminde de gizli görsel sayılmaz (measure-sieve PR #84).
**Kural:** Yavaşlık uyarısı yalnız açılışta gerçekten çalışan öğeyi sayar.
**Koruma:** `measure-sieve/tests/rapor-sinirlari.test.mjs`. ortak: yok: rapor dosyası yalnız bu motorda okunur
**Türdeş:** `git grep -E "pageVisuals|visualContainers"`: ysfdurak.com@885a4f2b17: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@95700f32e0: 3 dosya eşleşti (web/js/ortak/core.js, web/js/powerbi.js, web/js/ortak/health.js), aynı motorun kopyası, PR #109 ile eşitlendi; powerbi.js görsel saymaz · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@aeb73dcbfb: 0 dosya eşleşti · sirdas@f8f7d3b13a: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@b85532bfac: 0 dosya eşleşti
**Anahtar:** gizli görsel, görsel sayısı, PBI Inspector
