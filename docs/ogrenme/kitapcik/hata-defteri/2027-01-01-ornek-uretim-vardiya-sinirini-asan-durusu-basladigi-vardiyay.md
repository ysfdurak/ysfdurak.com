<!-- bolum: Ürün ve iş mantığı -->
### Örnek üretim, vardiya sınırını aşan duruşu başladığı vardiyaya yazdı
**Etiket:** proje=ariza-defteri · tarih=2027-01-01 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ariza-defteri · src/cekirdek/uretici.js vardiyaUretimi
**Ne oldu:** Demoda özet ile vardiya üretimi, Nabız'da kart ile liste ayrıştı.
**Kök neden:** Hesap kuralı değişince örnek veri üreticisi eski kuralda kaldı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ariza-defteri#89: duruş kesişime göre dağıtılır; üretici sürümü 8.
**Kural:** Hesap kuralı değişince aynı kuralı taşıyan örnek veri üreticisi de değişir; test ikisini satır satır karşılaştırır.
**Koruma:** `ariza-defteri/tests/sayilar-ocak-2027.test.js`, bozma ornek-vardiya-payi. ortak: yok: üretici projeye özgü
**Türdeş:** yok: duruştan vardiya üretimi türeten örnek veri üreticisi yalnız Arıza Defteri'nde; Nabız ve Nabız Analiz örnek veriyi oradan okur
**Anahtar:** sentetik veri, üretici, vardiya payı
