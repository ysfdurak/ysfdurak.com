<!-- bolum: Arayüz -->
### Aydınlatma 749,99 lx için "750 lx, %100, biraz yetersiz" yazıyordu (tekrar)
**Etiket:** proje=ysfdurak.com · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** `public/js/hesaplayicilar.js` › isik
**Ne oldu:** Sayı ile karar çelişti.
**Kök neden:** Sınıra göre ondalık seçen `ss()` bu hesaplayıcıda kullanılmamıştı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ysfdurak.com#897: ortalama, oran ve düzgünlük `ss()` ile yazılır.
**Kural:** Kararla yan yana yazılan sayı sınıra göre ondalık alır.
**Koruma:** `ysfdurak.com/scripts/test_sayfa_davranisi.py` (CI)
**Türdeş:** yok: sınıra göre ondalık seçen `ss()` işlevi yalnız bu sitenin hesaplayıcılarında; hesaplayıcıların hepsi aynı dosyada, kalanları aynı testte sınır değerle denendi
**Anahtar:** yuvarlama, sınır, ss
