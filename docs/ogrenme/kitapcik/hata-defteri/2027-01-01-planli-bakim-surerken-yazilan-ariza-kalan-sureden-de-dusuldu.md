<!-- bolum: Ürün ve iş mantığı -->
### Planlı bakım sürerken yazılan arıza kalan süreden de düşüldü
**Etiket:** proje=ariza-defteri · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ariza-defteri · src/cekirdek/analiz.js planliSayaci, server/toplu.js
**Ne oldu:** 08-12 bakım içindeki 09-11 arızası vardiyayı %100 yerine %50 gösterdi.
**Kök neden:** Bakım planlı süreden, arıza da aynı dakikalarla duruştan düşülüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ariza-defteri#89 ve nabiz#117: duruş ile bakımın kesişimi duruştan çıkarılır; özet ve üretim aynı işlevi kullanır. Nabız listesi de aynı kurala geçti.
**Kural:** Paydadan çıkarılan süre, payda da sayılmaz.
**Koruma:** `ariza-defteri/tests/sayilar-ocak-2027.test.js` (dakika dakika sayım), bozma bakimda-ariza*. nabiz `ariza-defteri/tests/sayilar-ocak-2027.test.js`. ortak: yok: hesap projeye özgü
**Türdeş:** yok: planlı bakımı payda dışında tutan hesap Arıza Defteri'nde; aynı kuralı gösteren Nabız listesi aynı işte düzeltildi
**Anahtar:** planlı bakım, duruş, kullanılabilirlik, çift düşme
