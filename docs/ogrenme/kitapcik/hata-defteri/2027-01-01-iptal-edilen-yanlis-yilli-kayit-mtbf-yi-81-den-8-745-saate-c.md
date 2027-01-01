<!-- bolum: Ürün ve iş mantığı -->
### İptal edilen yanlış yıllı kayıt MTBF'yi 81'den 8.745 saate çıkardı
**Etiket:** proje=ariza-defteri · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ariza-defteri · server/store.js veriBaslangici, sayilar
**Ne oldu:** Bütün ekipmanın planlı süresi bir yıl geriye uzadı; ekrandan düzeltme yolu yoktu.
**Kök neden:** En eski kayıt sorgusunda iptal = 0 koşulu yoktu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ariza-defteri#89: koşul eklendi; sayılar ve ilk gün de iptali saymaz.
**Kural:** Silinmeyip işaretlenen kayıt, yardımcı sorgular (MIN, COUNT) dahil her hesaptan düşer.
**Koruma:** `ariza-defteri/tests/sayilar-ocak-2027.test.js`, bozma iptal-veri-basi. ortak: yok: iptal alanı projeye özgü
**Türdeş:** Silinmeyip iptal işareti alan kaydı okuyan sorgular arandı. `git grep -E "iptal (=|IS) |iptal IS NULL|veriBaslangici"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 1 dosya eşleşti (belge sorguları `iptal IS NULL` taşır) · kalkan@32759aa76d: 1 dosya eşleşti (kontrol sorguları `iptal IS NULL` taşır) · emanet@e890263feb: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 1 dosya eşleşti (iptali ayrı sayar, hesaba katmaz)
**Anahtar:** iptal, veri başlangıcı, MTBF, yanlış yıl
