<!-- bolum: Ürün ve iş mantığı -->
### İş vakası karar notları ilerleme yedeğine girmiyordu
**Etiket:** proje=kesit-istatistik · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-istatistik `docs/business-ui.js`, `docs/app.js` › yedekIndir
**Ne oldu:** Cihaz değiştiren kişi notlarını kaybediyordu.
**Kök neden:** Notlar ayrı bir anahtarda duruyor, yedek yalnız ana kaydı alıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-istatistik#59: yedeğe vaka notları eklendi; yüklemede yenisi kalarak birleşir.
**Kural:** Yeni bir depo anahtarı eklenince yedek, geri yükleme ve sıfırlama listesine de eklenir; test kullanıcının yazdığı her metni yedekte arar.
**Koruma:** `kesit-istatistik/tests/iki_sekme_test.py`
**Türdeş:** Kullanıcının kaydını yedek dosyasına yazan kod arandı, yedeğin neyi aldığına bakıldı. `git grep -E "yedekIndir|exportProgress|backupJSON|yedekMetni|exportState|progress-export|ilerleme-yedek"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · ysfdurak.github.io@883aef4f56: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · sentetik-veri-atolyesi@3ee50c6831: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 2 dosya eşleşti (kayıtları fotoğraflarıyla alır) · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@6287cbe2aa: 0 dosya eşleşti · kivilcim-zihin-oyunlari@01015d3717: 1 dosya eşleşti (kullanıcı kaydının tamamını alır) · kesit-sql@0e0b413a72: 1 dosya eşleşti (ilerlemenin tamamını alır; yarım sorgu taslakları bilerek dışarıda) · kesit-python@6178d0cbdf: 2 dosya eşleşti (ilerlemenin tamamını alır) · kesit-powerbi@682cdc6630: 2 dosya eşleşti (ilerlemenin tamamını alır; yalnız süren sınav ayrı, geçici kayıttır) · kesit-excel@7e82240139: 2 dosya eşleşti (kaydın tamamını alır) · ingilizce-ogrenme-atolyesi@4ec583b88c: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti · otopano@6b708fd5f6: 0 dosya eşleşti
**Anahtar:** yedek, karar notu, ayrı anahtar, cihaz değiştirme, eksik yedek
