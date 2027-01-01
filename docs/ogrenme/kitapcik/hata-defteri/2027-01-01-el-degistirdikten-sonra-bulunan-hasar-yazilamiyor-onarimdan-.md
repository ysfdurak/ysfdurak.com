<!-- bolum: Ürün ve iş mantığı -->
### El değiştirdikten sonra bulunan hasar yazılamıyor, onarımdan sonraki aynı not atlanıyordu
**Etiket:** proje=zimmet · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** zimmet `server/servis.js` › hasarEkle, `web/app.js` › hasarFormu
**Ne oldu:** Önceki zimmet kapanmış, şimdiki kişi ilgisizken bulunan hasar sicile giremiyordu. Yeni yolun ilk hâlinde, geri açılan ekipmana 10 dakika içinde aynı notla yazılan hasar atlandı, ekran "yazıldı" dedi; yayına çıkmadan giderildi.
**Kök neden:** Hasar yalnız iade sırasında, kişinin zimmetine bağlı yazılabiliyordu. Tekrar denetimi de yalnız süreye ve metne bakıyor, aradaki geri açılışı görmüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** zimmet#98: hasar kişi adı olmadan ekipmana yazılır; kullanım dışı, İSG onayı ve geri açma kuralları aynıdır. Arada geri açılış varsa kayıt yenidir.
**Kural:** Yeni kayıt yolu, aynı olayı yazan eski yolun bütün yan kurallarını (durum, yetki, saklama süresi, sayımlar) taşır. Tekrar sayılan isteğin arasında kaydın durumu değiştiyse istek tekrar değildir.
**Koruma:** `zimmet/tests/sonradan-hasar.test.js`, zimmet `tests/bozma.json` sonradan-hasar kuralları
**Türdeş:** yok: hasarı teslim eden kişiye bağlayan sicil yalnız Zimmet'te; Nabız'ın etiketi ve Arıza Defteri'nin kaydı baştan ekipmana yazılır
**Anahtar:** sonradan bulunan hasar, kişi adı yok, tekrar denetimi, 10 dakika, geri açılış, İSG onayı
