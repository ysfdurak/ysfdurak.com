<!-- bolum: Ürün ve iş mantığı -->
### Fotoğraf temizliği yön bilgisini de siliyordu: dik fotoğraf yan görünüyordu
**Etiket:** proje=zimmet, kalkan · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** `zimmet/server/foto.js`, `kalkan/server/foto.js` (kurum kurulumunda fotoğraf yükleme; demoda yükleme yok)
**Ne oldu:** Telefonla dik çekilen fotoğraf yüklenince yan görünüyordu.
**Kök neden:** Telefon görüntüyü yan kaydedip yönünü EXIF bölümüne yazar. Konum ve cihaz bilgisini silen temizlik bütün EXIF'i atıyordu, yön de onunla gidiyordu.
**Nasıl yakalandı:** Kâğıtsız kapsamı yazılırken fotoğraf kodunun yeniden kullanılıp kullanılamayacağına bakıldı; yönü 6 olan örnek dosya temizlikten yönsüz çıktı. Testler yalnız konumun silindiğine bakıyordu.
**Düzeltme:** Yön (1–8 arası tek sayı) okunur ve yalnız onu taşıyan 36 baytlık bölüm geri yazılır. Zimmet #68, Kalkan #68. Önceden yüklenmiş fotoğrafların yönü geri gelmez.
**Kural:** Gizlilik için silinen veride görüntüyü ya da anlamı belirleyen alan var mı diye bakılır; temizlik testi "kötü olan gitti" yanında "gereken kaldı"yı da sınar.
**Koruma:** `zimmet/tests/foto-yon.test.js` ve `kalkan/tests/foto-yon.test.js`, her PR'da.
**Türdeş:** İki uygulamada aynı kod vardı, ikisi birlikte düzeltildi (zimmet #68, kalkan #68). 34 depoda fotoğraf kodu arandı: Nabız, Pusula, İvme ve Duruş görüntüyü tarayıcıda yeniden çizdiği için yön korunuyor. Klonlanamayan: unite-atolyesi, istatistik, sorter-studio.
**Anahtar:** EXIF, yön, orientation, fotoğraf, JPEG, dik, yan
