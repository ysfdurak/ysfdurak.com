<!-- bolum: Güvenlik ve gizlilik -->
### Alanı eksik API isteği ayar listesini boşalttı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/workflow.ts` (defineCampaigns, defineLocations, rewardSettings, leave)
**Ne oldu:** Alan göndermeyen istek 200 döndü, kampanya, lokasyon ya da ödül listesi silindi; 31 Şubat izin tarihi kabul edildi.
**Kök neden:** Eksik alan boş liste sayılıyordu; tarih yalnız biçimiyle denetleniyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: alan dizi değilse istek reddedilir; gün takvimde aranır.
**Kural:** Bütün listeyi yazan işlem, liste gelmediyse durur: eksik ile boş aynı şey değildir.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts` (CI: scripts/test.sh).
**Türdeş:** Gelmeyen listeyi boş liste sayan kod arandı. `git grep -E "\b(b|body|g|p|payload|govde|veri)\.[a-zA-Z]+ ?(\|\||\?\?) ?\[\]"`: ysfdurak.com@49b5b15511: 4 dosya eşleşti (tarayıcıdaki kendi kaydı ve derleme betikleri) · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 3 dosya eşleşti (hiyerarşi düzeyleri istekten gelir, boş liste reddedilir; kalanı kayıttan okur) · diyalog-atolyesi@2ecc7c54a6: 2 dosya eşleşti (model yanıtı ve rapor ekranı, kayıt yazmaz) · termin-olasiligi@ed9e8c8cc9: 5 dosya eşleşti (tarayıcıdaki proje ve bulgu listesi) · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 1 dosya eşleşti (cihaz dökümünde onay listesi, boşsa hiçbir şey kapanmaz) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** eksik alan, boş liste, defineCampaigns, geçersiz gün, API
