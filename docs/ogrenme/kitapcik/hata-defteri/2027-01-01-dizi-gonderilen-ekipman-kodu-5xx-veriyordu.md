<!-- bolum: Ürün ve iş mantığı -->
### Dizi gönderilen ekipman kodu 5xx veriyordu
**Etiket:** proje=zimmet · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** src/cekirdek/katalog.js `kodGecerli`
**Ne oldu:** ["T-01"] denetimden geçti, veritabanı sorgusu düştü.
**Kök neden:** Denetim değeri metne çevirip bakıyor, sorguya çevrilmemişi gidiyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** zimmet#98: tür de denetlenir.
**Kural:** Denetlenen değer ile kullanılan değer aynıdır: denetim çeviri yapıyorsa çevrilmiş değeri döndürür ya da türü şart koşar.
**Koruma:** `zimmet/tests/kod-turu.test.js`, `zimmet/tests/bozma.json` kod-turu
**Türdeş:** Değeri metne çevirip deseni sınayan, sonra ham değeri kullanan kod arandı. `git grep -E "String\([a-z.]+\)\)? ?&&|kodGecerli|\.test\(String\("`: ysfdurak.com@49b5b15511: 10 dosya eşleşti (ölçüm sunucusunda sürüm ve kimlik sınanır; kalanı hata iletisi) · aday_atolyesi@46b9f9460d: 2 dosya eşleşti (hata iletisi ve tarih yazımı) · ivme-oneri-kaizen@9755b7d09f: 2 dosya eşleşti (hata iletisi) · pusula-is-takip@31cee8fae0: 2 dosya eşleşti (istek başlığı, hep metindir) · destek-merkezi@335e708afc: 2 dosya eşleşti (yanıt başlığı) · diyalog-atolyesi@2ecc7c54a6: 2 dosya eşleşti (yanıt başlığı ve dil kodu) · termin-olasiligi@ed9e8c8cc9: 3 dosya eşleşti (sınanan değer çevrilmiş hâliyle kullanılır) · nabiz@f7d902c549: 4 dosya eşleşti (istek başlığı ve adres satırındaki sayı) · kalkan@32759aa76d: 2 dosya eşleşti (istemci kimliği sınanır, sonra metne çevrilerek kullanılır) · emanet@e890263feb: 1 dosya eşleşti (dil kodu) · ariza-defteri@a643a6732e: 3 dosya eşleşti (sınanan adet sayıya çevrilerek kullanılır) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** tür denetimi, String(), dizi, 5xx
