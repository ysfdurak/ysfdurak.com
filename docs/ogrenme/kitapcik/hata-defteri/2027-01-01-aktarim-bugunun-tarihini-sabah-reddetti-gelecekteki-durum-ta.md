<!-- bolum: Ürün ve iş mantığı -->
### Aktarım bugünün tarihini sabah reddetti, gelecekteki durum tarihini kabul etti
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/proposal-import.ts`
**Ne oldu:** Saat 12'den önce bugünün tarihi "gelecekte" sayıldı; 01.01.2099 durum tarihi kabul edildi.
**Kök neden:** Tarih öğlen saatiyle saklanıp anla karşılaştırılıyordu; ikinci tarih alanı hiç denetlenmiyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: karşılaştırma kurulumun gününe göre yapılır, iki alan da denetlenir; bugünün kaydı şu andan ileri yazılmaz.
**Kural:** Gün, günle karşılaştırılır. Tarih denetimi testi sabah saatine alınmış saatle de koşar.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts` (CI: scripts/test.sh).
**Türdeş:** İleri tarihi reddeden kod arandı, günün günle mi anla mı karşılaştırıldığına bakıldı. `git grep -E "gelecekte olamaz|gelecekte bitemez|tarihi? gelecekte|FUTURE_DAYS|ileri tarih"`: ysfdurak.com@49b5b15511: 3 dosya eşleşti (yalnız belge tarihi denetimi, bir gün pay bırakır) · aday_atolyesi@46b9f9460d: 1 dosya eşleşti (yalnız belge tarihi denetimi) · pusula-is-takip@31cee8fae0: 2 dosya eşleşti (giriş belirtecinin süresi; kalanı belge tarihi) · destek-merkezi@335e708afc: 2 dosya eşleşti (ileri tarih bilerek kabul edilir, gün günle karşılaştırılır) · diyalog-atolyesi@2ecc7c54a6: 1 dosya eşleşti (yalnız belge tarihi denetimi) · termin-olasiligi@ed9e8c8cc9: 2 dosya eşleşti (plan tarihi, gün günle) · nabiz@f7d902c549: 3 dosya eşleşti (saatli başlangıç anla karşılaştırılır, doğru) · zimmet@6404e5b0d4: 1 dosya eşleşti (yalnız belge tarihi denetimi) · kalkan@32759aa76d: 3 dosya eşleşti (gün başı gün başıyla karşılaştırılır, doğru) · emanet@e890263feb: 4 dosya eşleşti (içe aktarma bir gün pay bırakır, bugünü reddetmez) · ariza-defteri@a643a6732e: 4 dosya eşleşti (saatli kayıt anla, üretim günü günle karşılaştırılır) · nabiz-analiz@4d4fe7c132: 1 dosya eşleşti (yalnız belge tarihi denetimi)
**Anahtar:** tarih, gelecekte, öğlen, gün karşılaştırma, aktarım
