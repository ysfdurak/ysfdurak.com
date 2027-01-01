<!-- bolum: Ürün ve iş mantığı -->
### Kendi dışa aktardığı dosya geri alınınca kayıtlar ikinci kez yazıldı
**Etiket:** proje=ariza-defteri · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ariza-defteri · server/toplu.js gecmisCsvIce
**Ne oldu:** 08:00:20'de başlayan kayıt dosyada 08:00 yazdığı için yeni sayıldı.
**Kök neden:** Yinelenen denetimi milisaniyeyle, dosya dakikayla çalışıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ariza-defteri#89: dosyadaki dakika, kayıtlı saniyeli kaydın dakikasıyla da karşılaştırılır.
**Kural:** Dışa aktarılan dosya aynı kuruluma alındığında hiçbir şey eklememeli; test bunu saniyeli veriyle dener.
**Koruma:** `ariza-defteri/tests/sayilar-ocak-2027.test.js`, bozma saniyeli-yinelenen. ortak: yok: anahtar projeye özgü
**Türdeş:** İçe aktarmada yinelenen kaydı tanıyan kod arandı. `git grep -E "zaten kayıtlı|ikinci kez (aktarılmaz|alınabilir|alınınca)|duplicateOf|gecmisCsvIce"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 2 dosya eşleşti (ekran metni ve tek değerlendirme kuralı) · ivme-oneri-kaizen@bf89bbe4b1: 5 dosya eşleşti (öneri numarasıyla tanınır, saat kullanılmaz) · pusula-is-takip@31cee8fae0: 1 dosya eşleşti (yorum satırı, içe aktarma yok) · destek-merkezi@335e708afc: 4 dosya eşleşti (kişi, gün ve vardiya ile tanınır, saat kullanılmaz) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 2 dosya eşleşti (izin aralığı; bakım dökümü dosyanın bütünüyle yenilenir) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** dışa aktar, içe al, saniye, yinelenen
