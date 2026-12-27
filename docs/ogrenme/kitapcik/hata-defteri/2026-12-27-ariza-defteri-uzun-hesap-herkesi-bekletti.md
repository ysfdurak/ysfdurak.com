<!-- bolum: Sunucu, yük ve yayın -->
### Beş pano isteği sunucuyu bir dakika yanıtsız bıraktı
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** ariza-defteri ve nabiz, `server/servis.js`, `server/sira.js`
**Ne oldu:** 28 günde 100.000 kayıtta beş eşzamanlı pano sürerken `/healthz` yüklü makinede 60 sn, Nabız özetinde 43 sn bekledi.
**Kök neden:** Hesap tek seferde koşuyordu; ayrıca pano aynı bakım sorgusunu dört kez, her seferinde bütün tabloyu tarayarak çalıştırıyordu.
**Nasıl yakalandı:** Güçlendirme turu (27 Aralık 2026): ağır istekler sürerken `/healthz` 50 ms'de bir ölçüldü.
**Düzeltme:** ariza-defteri #77, nabiz #103: hesaplar üreteç oldu, 15 ms'lik parçalarla sırayla koşar; iki dizin eklendi. En uzun bekleme 1,1 sn ve 0,55 sn.
**Kural:** Bir isteğin hesabı 50 ms'yi aşabiliyorsa sıra verir; eşzamanlı hesaplar her olay döngüsünde toplam bir parça koşar.
**Koruma:** iki depoda `tests/sira.test.js` (`npm test`)
**Türdeş:** Nabız'da ekipman listesi ve olgunluk da çevrildi. İçe aktarma ve sabah özeti tek seferde koşar, bırakıldı.
**Anahtar:** healthz, olay döngüsü, setImmediate, üreteç, pano
