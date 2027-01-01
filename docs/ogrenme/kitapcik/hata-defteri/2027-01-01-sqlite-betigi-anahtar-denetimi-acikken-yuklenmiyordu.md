<!-- bolum: Ürün ve iş mantığı -->
### SQLite betiği anahtar denetimi açıkken yüklenmiyordu
**Etiket:** proje=sentetik-veri-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** `web/js/disa.js` › sql
**Ne oldu:** Orta İK verisinde FOREIGN KEY constraint failed; personel tablosu boş kaldı.
**Kök neden:** Kendi tablosuna bakan anahtar 500 satırlık parçada sonraki parçayı gösterebiliyor; test yalnız küçük veriyle koşuyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sentetik-veri-atolyesi#55: anahtar ertelendi, veri SAVEPOINT içinde yüklenir (BEGIN açık işlemde hata veriyordu).
**Kural:** Dışa aktarma testi, parça boyunu aşan veriyle de koşar.
**Koruma:** `sentetik-veri-atolyesi/tests/core.test.mjs` (CI)
**Türdeş:** yok: SQL yükleme betiği yazan tek proje Sentetik Veri Atölyesi
**Anahtar:** DEFERRABLE, foreign_keys, parça
