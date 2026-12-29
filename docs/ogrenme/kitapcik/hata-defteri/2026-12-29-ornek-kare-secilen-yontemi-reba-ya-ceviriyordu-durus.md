<!-- bolum: Ürün ve iş mantığı -->
### Örnek kare seçilen yöntemi REBA'ya çeviriyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, "Kareyi seç" adımındaki `#sampleBtn`
**Ne oldu:** Kullanıcı "Çok sayıda duruş" (OWAS) seçip "Örnek kareyle dene"ye basınca program sormadan kaldırma işine geçiyor, sonuç REBA çıkıyordu.
**Kök neden:** Örnek düğmesi iş türü adımından önce yazılmıştı ve iş türünü kendisi "kaldırma" yapıyordu. İş türü adımı eklenince bu satır kaldı.
**Nasıl yakalandı:** OWAS uzmanına yazılacak mail için "ilk açılışta ne görür?" diye onun yolu denenince.
**Düzeltme:** durus-ergonomi #117 (2.0.29): örnek kare seçilmiş iş türünü korur.
**Kural:** Örnek veri kullanıcının önceki adımda seçtiğini değiştirmez; yalnız boş olanı doldurur.
**Koruma:** `test_ornek_yontemi_korur` beş iş türünü TR ve EN dener. ortak: yok: örnek veri akışı her projede farklı.
**Türdeş:** Ana ekrandaki "1 dakikada örnekle dene" iş türü seçilmeden açılır ve REBA olduğunu söyler; değişmedi.
**Anahtar:** örnek veri, seçilen yöntem, OWAS, sessiz değişiklik
