<!-- bolum: Ürün ve iş mantığı -->
### Gövdesi null olan istek 500 dönüyordu
**Etiket:** proje=aday_atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** aday_atolyesi `server/pilot-service.mjs` › json
**Ne oldu:** Dokuz işlem null gövdede 500 döndü.
**Kök neden:** `JSON.parse` başarılı olunca değerin nesne olduğu varsayılıyordu; null da geçerli JSON'dur.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** aday_atolyesi#114: nesne olmayan gövde 400 alır.
**Kural:** Gövde okuyucu nesne olmayan JSON'u tek yerde reddeder; testte null, sayı ve metin denenir.
**Koruma:** `aday_atolyesi/tests/check-pilot.mjs` (CI)
**Türdeş:** İstek gövdesini okuyan her uç arandı. `git grep -E "JSON\.parse\((govde|raw|metin|ham|Buffer|req\.)|await (req|request)\.json\(\)"`: ysfdurak.com@49b5b15511: 4 dosya eşleşti (araç, OIDC yanıtı ve istemci kuyruğu; istek gövdesi değil) · ivme-oneri-kaizen@9755b7d09f: 11 dosya eşleşti (aynı hata iki uçta var: `app/api/notify/route.ts` ve `app/api/raporlarim/route.ts`. Projenin test düzeneğinde denendi: null gövdede yakalanmayan TypeError; giriş, kurulum ve komut uçları 400 döndü. Yeni bulgu olarak yazıldı) · pusula-is-takip@31cee8fae0: 3 dosya eşleşti (aynı hata geri bildirim ucunda var: çalışan sunucuda `/api/feedback` 500, `/api/workspace` 400 döndü. Yeni bulgu olarak yazıldı) · destek-merkezi@335e708afc: 1 dosya eşleşti (nesne olmayan gövde reddedilir) · diyalog-atolyesi@2ecc7c54a6: 1 dosya eşleşti (null 400 alır) · termin-olasiligi@ed9e8c8cc9: 2 dosya eşleşti (null ağır hesap sayılmadan MCP katmanına gider; kalanı tarayıcı deposu (kod okundu)) · nabiz@f7d902c549: 1 dosya eşleşti (nesne olmayan gövde 400) · zimmet@6404e5b0d4: 2 dosya eşleşti (nesne olmayan gövde 400) · kalkan@32759aa76d: 2 dosya eşleşti (nesne olmayan gövde 400) · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 1 dosya eşleşti (nesne olmayan gövde 400) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti. Eşleşmeyen Emanet'te gövdeyi çatı doğrular
**Anahtar:** null gövde, 500, JSON.parse, istek doğrulama, 400
