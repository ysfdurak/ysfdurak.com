<!-- bolum: Ürün ve iş mantığı -->
### Saati ileri istemcinin kaydı yazıldı, yanıt 404 döndü
**Etiket:** proje=ariza-defteri · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ariza-defteri · server/servis.js zamanOku
**Ne oldu:** İstemci yeniden denedi, listede iki kayıt oldu.
**Kök neden:** 5 dakikaya kadar ileri saat kabul ediliyor, okuma yalnız geçmişi gösteriyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ariza-defteri#88: ileri an şimdiye çekilir.
**Kural:** Kabul edilen değer, hemen ardından okunabilir olmalı: kabul sınırı ile görünürlük sınırı aynı tutulur.
**Koruma:** `ariza-defteri/tests/ileri-saat.test.js`, bozma ileri-saat. ortak: yok: saat payı projeye özgü
**Türdeş:** Kullanıcının ya da istemcinin verdiği ileri tarihi sınayan kod arandı. `git grep -E "gelecekte olamaz|gelecekte bitemez|tarihi? gelecekte|5 ?\* ?60_?000|FUTURE_DAYS"`: ysfdurak.com@49b5b15511: 5 dosya eşleşti (saat dilimi ve kilit süresi sabitleri) · aday_atolyesi@46b9f9460d: 1 dosya eşleşti (yalnız belge tarihi denetimi) · ivme-oneri-kaizen@bf89bbe4b1: 4 dosya eşleşti (içe aktarmada ileri tarih reddedilir; kalanı kilit ve dilim süresi) · pusula-is-takip@31cee8fae0: 4 dosya eşleşti (giriş belirtecinin süresi, özet zamanlayıcısı ve saat dilimi) · destek-merkezi@335e708afc: 3 dosya eşleşti (ileri tarih bilerek kabul edilir (planlanan destek, en çok 365 gün) ve listede görünür) · diyalog-atolyesi@2ecc7c54a6: 3 dosya eşleşti (oturum ömrü) · termin-olasiligi@ed9e8c8cc9: 3 dosya eşleşti (plan tarihi; ileri başlangıç uyarı verir) · nabiz@f7d902c549: 7 dosya eşleşti (ileri başlangıç ve bitiş reddedilir) · zimmet@6404e5b0d4: 4 dosya eşleşti (PIN kilidi süresi) · kalkan@32759aa76d: 4 dosya eşleşti (ileri kontrol ve önlem tarihi reddedilir; 5 dakika yalnız "bağlantısız yazıldı" işaretinin eşiği) · emanet@e890263feb: 5 dosya eşleşti (içe aktarmada ileri tarih reddedilir) · nabiz-analiz@4d4fe7c132: 1 dosya eşleşti (yalnız belge tarihi denetimi)
**Anahtar:** ileri saat, 404, çift kayıt
