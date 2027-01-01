<!-- bolum: Ürün ve iş mantığı -->
### Doğru cevaptan hemen sonra yenilenen sayfada çözüm kayıtlı değildi
**Etiket:** proje=kesit-sql · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-sql `index.html` › save
**Ne oldu:** 150 ms içinde kapanan sayfada çözüm ve XP gitti.
**Kök neden:** Bekletilen kayıt sayfadan çıkarken yazılmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-sql#118 ve kesit-sql#117: `pagehide` olayında bekleyen kayıt yazılır.
**Kural:** Geciktirilen her kayıt `pagehide` olayında boşaltılır.
**Koruma:** `kesit-sql/tests/sekme_sinav_test.py`
**Türdeş:** Sayfadan çıkışta çalışan kod arandı, geciktirilen kaydın boşaltılıp boşaltılmadığına bakıldı. `git grep -E "pagehide|beforeunload"`: ysfdurak.com@49b5b15511: 1 dosya eşleşti (ölçüm kuyruğunu gönderir) · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 1 dosya eşleşti (kaydedilmemiş iş uyarısı) · sorgu-haritasi@bd1347fc2e: 1 dosya eşleşti (kaydedilmemiş yazı uyarısı) · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 1 dosya eşleşti (indirilmemiş anahtar uyarısı) · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 1 dosya eşleşti (video belleğini bırakır; kayıt geciktirilmez) · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 2 dosya eşleşti (demo çıkış uyarısı ve hazır kütüphane) · kivilcim-zihin-oyunlari@01015d3717: 0 dosya eşleşti · kesit-python@6178d0cbdf: 4 dosya eşleşti (bekleyen kaydı yazar, doğru) · kesit-powerbi@682cdc6630: 3 dosya eşleşti (bekleyen kaydı ve sınavı yazar, doğru) · kesit-istatistik@13f094d0c8: 1 dosya eşleşti (gezinme konumu; ilerleme hemen yazılır) · kesit-excel@7e82240139: 1 dosya eşleşti (gezinme konumu; ilerleme hemen yazılır) · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 1 dosya eşleşti (çıkış uyarısı) · warehouse-decision-lab@29b74115b5: 1 dosya eşleşti (kaydedilmemiş plan uyarısı) · otopano@6b708fd5f6: 0 dosya eşleşti. İngilizce Atölyesi, Kıvılcım ve Ünite'de geciktirilen kayıt zamanlayıcısı aranıp bulunmadı
**Anahtar:** pagehide, geciktirilen kayıt, XP, yenileme, 150 ms
