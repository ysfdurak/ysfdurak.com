<!-- bolum: Ürün ve iş mantığı -->
### Düzenli ifade tire dolu açıklama satırında kilitleniyordu (yayından önce)
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `web/js/rules.js` (`varMi`)
**Ne oldu:** "`SELECT x INTO v … LIMIT 1; IF v IS NOT NULL`" kalıbını arayan yeni desen, çizgi çizgi tireli bir açıklama satırında hiç bitmiyordu. 30 saniyelik depo ölçümü 10 dakikada tamamlanmadı; yayına çıksa düzenleyici donardı.
**Kök neden:** `(?:--[^\n]*\s*)*`: içteki ve dıştaki tekrar aynı karakterleri paylaşıyor. `-----` çok sayıda farklı biçimde bölünebildiği için deneme sayısı üstel büyür.
**Nasıl yakalandı:** Yayından önce, 153 depoluk ölçüm beklenen sürede bitmeyince.
**Düzeltme:** Her tekrar satır sonuyla bitmek zorunda: `(?:--[^\n]*\n\s*)*` (sorgu-haritasi PR #113).
**Kural:** İç içe tekrarda iki parça aynı karakteri yiyemez. Serbest metin okuyan her yeni desen uzun ve tekrarlı girdiyle süre testinden geçer.
**Koruma:** `sorgu-haritasi/tests/onem-016.test.mjs` ("yeni desenler kötü girdide kilitlenmez", her PR'da). ortak: yok: aynı kalıp öteki projelerde yok; genel kilitlenmeyi hoyrat testi arıyor
**Türdeş:** `git grep -E "\(\?:[^()]*\\s\*\)\*"`: ysfdurak.com@ad777a990e: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@38b6d2d79a: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti · Değerlendirme: öteki projelerde bu kalıp yok
**Anahtar:** regex, ReDoS, kilitlenme, üstel geri izleme, açıklama satırı
