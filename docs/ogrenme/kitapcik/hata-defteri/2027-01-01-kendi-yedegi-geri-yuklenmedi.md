<!-- bolum: Ürün ve iş mantığı -->
### Kendi yedeği geri yüklenmedi
**Etiket:** proje=termin-olasiligi · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** Termin Olasılığı · src/web/depo.js
**Ne oldu:** 50 projeden büyük yedek reddedildi; alırken söylenmedi.
**Kök neden:** Yükleme sınırı yedek almayla karşılaştırılmamıştı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** termin-olasiligi#79: sınır 50 MB ve 5.000 proje.
**Kural:** Programın yazdığı en büyük yedek aynı programa geri yüklenerek denenir.
**Koruma:** `termin-olasiligi/tests/yedek-ve-geri-al.test.ts`
**Türdeş:** Yüklenen dosyaya boyut sınırı koyan kod arandı. `git grep -E "YEDEK_SINIRI|(f|file|dosya)\.size ?>"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 6 dosya eşleşti (yedek sınırı 16 MB, tarayıcı deposunun tamamından büyük) · ivme-oneri-kaizen@bf89bbe4b1: 1 dosya eşleşti (ek dosya sınırı, yedek değil) · pusula-is-takip@31cee8fae0: 1 dosya eşleşti (görsel sıkıştırma eşiği) · destek-merkezi@335e708afc: 1 dosya eşleşti (içe aktarma sınırı, yedek değil) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 1 dosya eşleşti (fotoğraf sınırı) · kalkan@32759aa76d: 1 dosya eşleşti (fotoğraf ve içe aktarma sınırı) · emanet@e890263feb: 1 dosya eşleşti (bakım dökümü sınırı, ileti ne yapılacağını söyler) · ariza-defteri@a643a6732e: 1 dosya eşleşti (tanım dosyası sınırı, kendi dışa aktardığı dosya bunun çok altında) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** yedek, sınır
