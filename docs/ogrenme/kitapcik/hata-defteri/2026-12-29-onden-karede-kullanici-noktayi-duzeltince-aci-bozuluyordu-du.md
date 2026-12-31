<!-- bolum: Ürün ve iş mantığı -->
### Önden karede kullanıcı noktayı düzeltince açı bozuluyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `postureCompute`, nokta taşıma (`A3_NOKTA`)
**Ne oldu:** Önden ya da çaprazdan çekilmiş karede kullanıcı noktayı doğru yere taşıyınca açı kötüleşiyordu. Bir karede üç piksellik düzeltme üst kolu 38°'den −62°'ye götürdü. 474 önden karede bütün noktalar doğru yere konunca üst kol hatası 24°'den 50°'ye çıkıyordu.
**Kök neden:** Nokta taşınınca o noktaya bağlı üç boyutlu okuma siliniyor, açı yalnız çizimden okunuyordu. Önden çizimde derinlik yoktur.
**Nasıl yakalandı:** "Kullanıcı düzelttikten sonra sonuç daha mı iyi?" sorusu, doğru cevabı bilinen karelerde ilk kez ölçülünce.
**Düzeltme:** durus-ergonomi #114 (2.0.27): modelin üç boyutlu noktaları kayıtta kalır; taşınan noktanın yeri kullanıcıdan, derinliği modelden alınır.
**Kural:** Otomatik sonucu kullanıcının düzeltebildiği her yerde üç durum ayrı ölçülür: dokunulmadan, kısmen düzeltilmiş, tamamı düzeltilmiş. Düzeltilmiş hâl dokunulmamıştan kötüyse özellik yayımlanmaz.
**Koruma:** `test_nokta_duzeltme_derinlik` önden karede küçük düzeltmenin açıyı sıçratmadığını ve eski kuralın sıçrattığını sınar. ortak: yok: başka projede görüntüden açı okunmuyor.
**Türdeş:** Video İş Etüdü'nde kullanıcı düzeltmesi zaman sınırlarındadır, açı yok; aynı hata olamaz.
**Anahtar:** kullanıcı düzeltmesi, derinlik, önden çekim, düzeltince kötüleşme
