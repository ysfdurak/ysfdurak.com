<!-- bolum: Ürün ve iş mantığı -->
### İki araç aynı depoya 2,8 kat farklı sorter yatırımı veriyordu
**Etiket:** proje=warehouse-decision-lab,sorter-studio · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** warehouse-decision-lab `src/core/concepts.js` ↔ sorter-studio `src/motor.js` (24 Aralık 2026)
**Ne oldu:** 50.000 adet/gün, 120 mağazada WDL montaj dahil 2.617 bin €, Sorter Studio 931 bin € dedi.
**Kök neden:** Birim fiyatlar aynıydı; WDL hattı sabit 250 m, şutu mağaza + 50 sayıyordu. İki kopya varsayımı karşılaştıran test yoktu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: aynı girdi iki araca verilerek.
**Düzeltme:** Fiyat, hız ve hat boyu tek dosyada (`src/ortak/sorter-varsayim.js`), iki depoda birebir aynı. Şut partideki mağazadan (en çok 40), hat boyu şuttan: 970 bin €.
**Kural:** İki araç aynı soruyu cevaplıyorsa varsayımı ortak dosyadan okur ve aynı girdiyle sonuç karşılaştırması testte durur.
**Koruma:** warehouse-decision-lab `tests/unit.test.js` (R23.13), sorter-studio `test/varsayim.test.js`
**Türdeş:** WDL Günlük Akış'ta ayrıştırma hızı elle girilir, sabit yatırım yok. Depo Karar Odası yapılırsa aynı dosyayı okumalı.
**Anahtar:** sorter, yatırım, varsayım, iki araç farklı, hat boyu, şut
