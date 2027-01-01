<!-- bolum: Ürün ve iş mantığı -->
### "Bulundu" denince ekipmanın açık hasarı ve bildireni unutuluyordu
**Etiket:** proje=zimmet · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** zimmet `server/servis.js` › ekipman durumu, `acikHasar`
**Ne oldu:** "Bulundu, hasarlı" iadesini alan amir ekipmanı kendisi yeniden açabildi. Yayımlanmamış "sonradan bulunan hasar" ile kemer, terminal ve telsiz "kayıp, sonra bulundu" yoluyla onarımsız uygun oldu.
**Kök neden:** "Bulundu" olayı onarım gibi sayılıyordu. Açık arıza denetimi yalnız araçlardaydı ve durumu yedi ayrı yer yazıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** zimmet#97: durumu tek işlev yazar; açık hasar her türde son geri açılışa göre olay geçmişinden hesaplanır.
**Kural:** Güvenlik engelini kaldıran tek olay onarım ya da geri açma onayıdır; yer bilgisi değiştiren olay (bulundu, devredildi) engeli silmez. Bir durumu birden çok yer yazıyorsa önce tek işleve toplanır.
**Koruma:** `zimmet/tests/acik-hasar.test.js`, zimmet `tests/bozma.json` acik-hasar-uygun ve bulundu-onarim-degil
**Türdeş:** Aynı durum alanını birden çok yerden yazan kod arandı. `git grep -E "UPDATE (ekipman|ariza|dof|cagri|etiket|cihaz) SET (durum|asama|status)"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 1 dosya eşleşti (kapatma, aşama ve geri çevirme ayrı ama durumu aynı depo katmanı yazar; engel silen yan yol yok) · kalkan@32759aa76d: 1 dosya eşleşti (yeniden açma, iptal geri alma ve kapatma; kapatma tek yerden, kanıt denetiminden sonra) · emanet@e890263feb: 5 dosya eşleşti (kapatma üç yerden; aşama veritabanı tetikleyicisiyle durumla birlikte yazılır) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** kayıp bulundu, açık hasar, uygun, onarımsız, durum yazımı, kemer, terminal
