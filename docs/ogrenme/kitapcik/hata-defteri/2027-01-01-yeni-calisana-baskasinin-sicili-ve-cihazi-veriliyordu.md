<!-- bolum: Ürün ve iş mantığı -->
### Yeni çalışana başkasının sicili ve cihazı veriliyordu
**Etiket:** proje=emanet · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** emanet/otomasyon.py `ise_giris`
**Ne oldu:** Çıkıp yeniden giren kişiden sonra gelen çalışan aynı sicili aldı; sicil kimlik doğrulamada soruluyor.
**Kök neden:** Numara satır sayısından üretiliyordu; satır silinip yenisi eklenince sayı artmadı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** emanet#122: en büyük numaranın bir fazlası.
**Kural:** Kimlik numarası satır sayısından üretilmez; var olan en büyük numaradan ya da sayaçtan gelir.
**Koruma:** `emanet/tests/test_kalan_ocak.py`, `emanet/tests/bozma.json` S06
**Türdeş:** Sıradaki kimlik numarasını üreten kod arandı. `git grep -E "sonrakiId|COUNT\(\*\).{0,80}\+ ?1"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 3 dosya eşleşti (sayaç satırından, yoksa en büyük numaradan; satır sayısı kullanılmaz) · kalkan@32759aa76d: 2 dosya eşleşti (sayaç satırından, yoksa en büyük numaradan; satır sayısı kullanılmaz) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** sicil, COUNT, numara, yeniden giriş
