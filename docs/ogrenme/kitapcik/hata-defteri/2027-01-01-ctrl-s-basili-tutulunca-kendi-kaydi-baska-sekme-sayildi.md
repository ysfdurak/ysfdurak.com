<!-- bolum: Ürün ve iş mantığı -->
### Ctrl+S basılı tutulunca kendi kaydı "başka sekme" sayıldı
**Etiket:** proje=warehouse-decision-lab · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** WDL · src/ui/store.js saveNow
**Ne oldu:** Yanlış uyarı ve hata durumu; veri kaydedilmişti.
**Kök neden:** Zaman damgası denetimi olan kayıtlar sıraya girmiyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** warehouse-decision-lab#57: plan kaydı sıraya girer, bekleyen istek son hâli yazar.
**Kural:** Sürüm denetimli her kayıt sıraya girer; biri düzeltilince öteki kayıt yolları da aranır (stokta düzelmiş, planda kalmıştı).
**Koruma:** `warehouse-decision-lab/tests/kayit_sirasi_test.py`
**Türdeş:** Kaydı sürümüyle karşılaştırıp yazan kod arandı. `git grep -E "updatedAt ?[!=]==|expectedUpdatedAt|saveChecked"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 2 dosya eşleşti (kayıtlar tek sırada yazılır, sürüm yazma anında okunur, doğru) · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-sql@0e0b413a72: 0 dosya eşleşti · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 0 dosya eşleşti · kesit-istatistik@13f094d0c8: 0 dosya eşleşti · kesit-excel@7e82240139: 0 dosya eşleşti · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** kayıt sırası, zaman damgası
