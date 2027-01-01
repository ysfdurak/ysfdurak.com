<!-- bolum: Arayüz -->
### Öteki sekme kaydedince yazılan alanın odağı ve harfleri düştü
**Etiket:** proje=durus-ergonomi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** Duruş · uygulama.js acikEsitle
**Ne oldu:** Form yeniden çizilirken basılan tuşlar boşa gitti.
**Kök neden:** Form innerHTML ile yenileniyor, odak geri verilmiyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** durus-ergonomi#131: odakKoru: alan ve imleç geri verilir.
**Kural:** Arka plandan gelen olayla form yeniden çizilirse odak ve imleç korunur.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` › test_yazarken_harf_dusmez
**Türdeş:** Form yeniden çizilirken odağı koruyan kod arandı. `git grep -E "odakKoru|activeElement"`: ysfdurak.com@49b5b15511: 3 dosya eşleşti (kalite araçları odağı ve imleci geri verir; kalanı pencere odağı) · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · destek-merkezi@335e708afc: 2 dosya eşleşti (pencere odağı; form açıkken ekran yenilenmez) · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 1 dosya eşleşti (ortak pencere odağı) · tesvik-laboratuvari@2ad70545bb: 1 dosya eşleşti (ortak pencere odağı) · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 2 dosya eşleşti (sütun panelinde odak geri verilir) · video-zaman-etudu@670abf1337: 2 dosya eşleşti (kısayol ve pencere odağı) · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 2 dosya eşleşti (yeniden çizimde alan kimliğiyle odak geri verilir) · kivilcim-zihin-oyunlari@01015d3717: 1 dosya eşleşti (kısayol denetimi) · kesit-sql@0e0b413a72: 2 dosya eşleşti (deneme betikleri) · kesit-python@6178d0cbdf: 0 dosya eşleşti · kesit-powerbi@682cdc6630: 7 dosya eşleşti (düzenleyici düğmesi; kalanı deneme betikleri) · kesit-istatistik@13f094d0c8: 1 dosya eşleşti (kısayol denetimi) · kesit-excel@7e82240139: 2 dosya eşleşti (kısayol ve öneri listesi) · ingilizce-ogrenme-atolyesi@4ec583b88c: 1 dosya eşleşti (ortak pencere odağı) · ShiftFlow@d670d94b41: 2 dosya eşleşti (pencere odağı) · warehouse-decision-lab@29b74115b5: 3 dosya eşleşti (görünüm yenilenince odak geri verilir) · otopano@6b708fd5f6: 1 dosya eşleşti (ortak pencere odağı)
**Anahtar:** odak, iki sekme
