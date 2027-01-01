<!-- bolum: Ürün ve iş mantığı -->
### Eski ekrandan alınan hasarlı iade, ekipmanı devralan başka kişinin adına yazılıyordu
**Etiket:** proje=zimmet · tarih=2027-01-01 · ciddiyet=kritik · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** zimmet `server/servis.js` › `iade`, `web/app.js` › `iadeFormu`
**Ne oldu:** Amir formu Kemal için açtı; Kemal iade etti, Okan aldı. Amir hasarı kaydedince Okan'ın zimmeti kapandı ve hasar Okan'a yazıldı.
**Kök neden:** İade isteği yalnız ekipman kodunu taşıyordu; sunucu o anki açık zimmeti kapattı. Kayıp kararı zimmet numarasıyla çalışıyordu, iade çalışmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** zimmet#95: ekran gördüğü zimmet numarasını gönderir. Açık zimmet o değilse 409 `el_degisti` döner ve ekipmanın şimdi kimde olduğu yalnız yetkiliye söylenir. Numarasız istek eskisi gibi çalışır.
**Kural:** Bir kişinin adına yazılan işlem, nesnenin koduna değil ekranda görülen kaydın numarasına bağlanır.
**Koruma:** zimmet `tests/iki-sekme.test.js` (`npm test`), `tests/tarayici/duman_test.py`, `tests/bozma.json` iade-ekrandaki-zimmet
**Türdeş:** Kaydı numarasıyla değil nesnenin koduyla bulup değiştiren sunucu yolları arandı. `git grep -E "WHERE (ekipman|kod|sicil|cihaz|no|email) ?= ?\?"`: ysfdurak.com@a66ae1f6a7: 0 dosya eşleşti · aday_atolyesi@3493ed4178: 0 dosya eşleşti · ivme-oneri-kaizen@ff18a5684e: 0 dosya eşleşti · pusula-is-takip@938b0f780c: 3 dosya eşleşti (kişinin kendi oturum ve bağlantı kayıtlarını e-postasıyla siler, el değiştiren nesne yok) · destek-merkezi@3ca3eea20c: 0 dosya eşleşti · diyalog-atolyesi@45a9ae4613: 0 dosya eşleşti · termin-olasiligi@f51e0f175f: 0 dosya eşleşti · nabiz@10ab4c03c5: 0 dosya eşleşti · kalkan@3f6cc98690: 0 dosya eşleşti · emanet@44ac526286: 5 dosya eşleşti (reçete ve cihaz satırları kişiye değil nesneye aittir; sahiplik değişimi eski sahibi de koşul yapar (`sahip=?`), doğru) · ariza-defteri@d812dbce44: 0 dosya eşleşti · nabiz-analiz@03f1f142f3: 0 dosya eşleşti. Kodla eşleşmeyenlerde işlemler kayıt numarasıyla gider: Nabız etiket ve duruş, Arıza Defteri kapatma, Kalkan faaliyet, İvme öneri, Destek Merkezi destek numarası
**Anahtar:** iki sekme, el değiştirme, adına iade, zimmet numarası, 409, hasar, Zimmet
