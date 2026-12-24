<!-- bolum: Ürün ve iş mantığı -->
### Liste 200 satırda sessizce kesiliyordu, en eski iş kayboluyordu
**Etiket:** proje=aday_atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Aday Atölyesi değerlendirme kuyruğu ve kullanıcılar (24 Aralık 2026)
**Ne oldu:** Yeniden eskiye sıralı 200 satır geliyordu: en uzun bekleyen teslim ekranda hiç görünmüyordu. 200 aday kaydolunca İK kişileri atama kutusundan düşüyordu.
**Kök neden:** Sınır performans için konmuş, kesildiği söylenmemişti. Sıralama kuyruğun amacına tersti.
**Nasıl yakalandı:** 1.500 aday ve teslimle denenince.
**Düzeltme:** Bekleyen önce, en eskisi başta; değerlendiriciler ayrı ve eksiksiz; kesilen liste toplamı söyler ve devamı yüklenir.
**Kural:** LIMIT olan her liste toplamı döndürür. Kuyruk en uzun bekleyenden başlar. Seçim kutusu sayfalı listeden beslenmez.
**Koruma:** `aday_atolyesi` tests/check-kuyruk-buyuk.mjs.
**Türdeş:** Emanet, Kalkan, Zimmet, Pusula, Nabız ve Arıza Defteri'nin sorguları arandı: iş kuyruğunu kesen başka sınır görülmedi. Denetim izi listeleri sınırlı.
**Anahtar:** LIMIT 200, kuyruk, sayfalama, atama kutusu
