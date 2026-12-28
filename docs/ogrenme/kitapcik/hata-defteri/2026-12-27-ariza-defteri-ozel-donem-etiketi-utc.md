<!-- bolum: Ürün ve iş mantığı -->
### Özel dönemin etiketi gece 00:00-03:00 arasında bir gün geri gösterdi
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, web/app.js (secimMetni)
**Ne oldu:** 24 Aralık 01:30'da 20-24 Aralık istenince "20.12.2026 – 23.12.2026" yazdı; 1 Ocak'ta bitiş bir yıl geride kaldı. Sayılar doğruydu.
**Kök neden:** Bitiş günü ekranda `toISOString().slice(0, 10)` ile (UTC günü) hesaplanıyordu.
**Nasıl yakalandı:** Zor veri turu, ikinci tur: sunucu saati oynatılarak gerçek tarayıcıda.
**Düzeltme:** ariza-defteri #77: sunucu istenen günleri `secim.basGun` ve `bitGun` olarak verir, ekran onları yazar.
**Kural:** K1: ekran günü yeniden hesaplamaz; sunucunun verdiği Türkiye gününü yazar.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` "K1" (npm test): dört an ve web/app.js'te UTC günü kalıbı yok · ortak: yok: tara.py'de toISOString kuralı önerilir, yazılmadı.
**Türdeş:** web/*.js içinde `toISOString`, `getDate`, `getHours` arandı; tek yer buydu.
**Anahtar:** UTC, Türkiye günü, özel dönem, etiket, gece yarısı, K1
