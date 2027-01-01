<!-- bolum: Arayüz -->
### "maliyet %0 değişmiyor" cümlesi kaldı
**Etiket:** proje=tesvik-laboratuvari · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** Teşvik Laboratuvarı · web/js/core.js ozetCumle
**Ne oldu:** İkinci geçiş düzeltilmedi.
**Kök neden:** Düz metinle replace yalnız ilkini değiştirir.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** tesvik-laboratuvari#51: bütün geçişler değişir.
**Kural:** Cümle düzeltmesi, kalıbın iki kez geçtiği örnekle denenir.
**Koruma:** `tesvik-laboratuvari/tests/ucret.test.mjs`
**Türdeş:** Hazır cümledeki "%0" sözünü düz metinle değiştiren kod arandı. `git grep -E "\.replace\('[^']*%0[^']*'"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** replace, %0, cümle
