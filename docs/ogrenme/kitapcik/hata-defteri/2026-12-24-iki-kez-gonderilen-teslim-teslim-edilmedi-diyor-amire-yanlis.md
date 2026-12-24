<!-- bolum: Ürün ve iş mantığı -->
### İki kez gönderilen teslim "teslim edilmedi" diyor, amire yanlış engel düşüyordu
**Etiket:** proje=zimmet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** zimmet · `server/servis.js` `teslimAl`, `teslimOn` (24 Aralık 2026)
**Ne oldu:** Yanıt kaybolup teslim yeniden gönderilince zimmet iki kez yazılmadı ama ekran "teslim edilmedi: zaten sende" dedi, "kim neden alamadı" listesine engel yazıldı.
**Kök neden:** Çift kayıt engellenince iş bitmiş sayıldı; ikinci yanıtın kullanıcıya ne söylediğine bakılmadı.
**Nasıl yakalandı:** 24 Aralık 2026: aynı istek servise iki kez verildi.
**Düzeltme:** Kişinin son 10 dakikadaki kendi teslimi aynı yanıtla döner; kayıt ve engel yazılmaz. "Hayır" cevabı ve başkasının denemesi kapsam dışı.
**Kural:** Tekrar koruması iki şeyi sağlar: ikinci kayıt oluşmaz ve ikinci yanıt birincinin sonucunu söyler.
**Koruma:** zimmet `tests/kalan-24.test.js`
**Türdeş:** zimmet iadesi: ikinci istek "zaten iade edilmiş" der (doğru söz, değiştirilmedi). emanet `cagri_ac` (aynı turda).
**Anahtar:** çift gönderim, teslim, engel, yanıt kayboldu
