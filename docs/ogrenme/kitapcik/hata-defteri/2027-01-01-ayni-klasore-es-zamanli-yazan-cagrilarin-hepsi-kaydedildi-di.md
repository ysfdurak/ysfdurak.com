<!-- bolum: Ürün ve iş mantığı -->
### Aynı klasöre eş zamanlı yazan çağrıların hepsi "Kaydedildi" diyordu
**Etiket:** proje=sentetik-veri-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=mcp
**Nerede:** `mcp/server.mjs` › klasorAc
**Ne oldu:** 20 çağrının 20'si başarı döndü, tek set kaldı.
**Kök neden:** Önce bakıp sonra oluşturuyordu; arada üretim sürüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sentetik-veri-atolyesi#55: klasör mkdir ile açılır, varsa reddedilir.
**Kural:** Var mı denetimi ile oluşturma tek işlemde yapılır.
**Koruma:** `sentetik-veri-atolyesi/tests/mcp.test.mjs` (CI)
**Türdeş:** MCP sunucularında hedefin varlığına bakıp sonra yazan kod arandı. `git grep -E "existsSync\(|\.exists\(|fs\.access\("`: ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti · kiyas@32c1064ab0: 1 dosya eşleşti (hedef dosya önce sınanır, sonra yazılır; iki çağrı aynı adı aynı anda verirse sonuncusu kalır, adı kullanıcı seçer (kod okundu)) · sorgu-haritasi@bd1347fc2e: 0 dosya eşleşti · tesvik-laboratuvari@2ad70545bb: 0 dosya eşleşti · measure-sieve@15931d2789: 0 dosya eşleşti · sirdas@e257551d69: 1 dosya eşleşti (anahtar ve şablon klasörü; dosya adı çakışırsa yeni ad üretilir) · kesit-excel@7e82240139: 0 dosya eşleşti · warehouse-decision-lab@29b74115b5: 0 dosya eşleşti
**Anahtar:** yarış, mkdir, EEXIST
