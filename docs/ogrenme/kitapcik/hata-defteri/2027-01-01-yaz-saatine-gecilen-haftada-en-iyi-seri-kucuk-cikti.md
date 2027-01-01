<!-- bolum: Ürün ve iş mantığı -->
### Yaz saatine geçilen haftada en iyi seri küçük çıktı
**Etiket:** proje=kesit-sql,kesit-powerbi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-sql `index.html` ve kesit-powerbi `app/app.js` › bestStreak
**Ne oldu:** 12 günlük seride "en iyi 10" yazdı.
**Kök neden:** Gün farkı milisaniyeyle tam 1 diye karşılaştırılıyordu; saatin ileri alındığı gün 23 saattir.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-sql#118, kesit-sql#117, kesit-powerbi#129 ve kesit-powerbi#128: fark yuvarlanarak gün sayılır.
**Kural:** Gün farkı milisaniye eşitliğiyle ölçülmez: yuvarlanır ya da takvim günüyle sayılır. Test yaz saati uygulayan bir saat diliminde de koşar.
**Koruma:** `kesit-sql/tests/sekme_sinav_test.py`, `kesit-powerbi/tests/olcu_iki_sekme_test.py` (Europe/Berlin)
**Türdeş:** İki an arasındaki farkı bir güne eşitleyen karşılaştırma arandı. `git grep -E "(864e5|86400000|864e\+?5)\)? ?(===?|!==?)|(===?|!==?) ?\(?(864e5|86400000)"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** yaz saati, seri, 86400000, 23 saat, gün farkı
