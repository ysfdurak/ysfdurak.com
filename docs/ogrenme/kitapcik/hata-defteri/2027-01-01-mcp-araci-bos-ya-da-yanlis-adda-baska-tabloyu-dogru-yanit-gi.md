<!-- bolum: Ürün ve iş mantığı -->
### MCP aracı boş ya da yanlış adda başka tabloyu doğru yanıt gibi verdi
**Etiket:** proje=measure-sieve,sentetik-veri-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=mcp
**Nerede:** measure-sieve `mcp/server.mjs` › soyagaci; sentetik-veri-atolyesi `mcp/server.mjs` › veri_onizle
**Ne oldu:** Ölçü Elek'te boş ad, istenmeyen bir tablonun soy zincirini döndürdü. Sentetik Veri'de "personal" yazınca personel tablosu değil ana tablo geldi; ikisinde de uyarı yoktu.
**Kök neden:** Boş metin "içerir" aramasında her şeye uyar. Öteki araçta bulunamayan ad için varsayılana düşülüyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** measure-sieve#83: boş ad reddedilir. sentetik-veri-atolyesi#55: verilen ad yoksa geçerli adları sayan hata döner.
**Kural:** MCP aracı verilmiş ama bulunamayan değeri varsayılanla değiştirmez; "içerir" araması boş metinle çalıştırılmaz. Hata iletisi geçerli adları sayar.
**Koruma:** `measure-sieve/tests/ortak-model.test.mjs`; `sentetik-veri-atolyesi/tests/mcp.test.mjs`
**Türdeş:** MCP sunucularında ada göre arayan kod arandı. `git grep -E "\.includes\(|LIKE "`: ivme-oneri-kaizen@bf89bbe4b1: 2 dosya eşleşti (boş ad süzgeç sayılmaz, bulunamayan ad geçerli adları sayan hata verir) · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 1 dosya eşleşti (boş süzgeç uygulanmaz, liste döner) · termin-olasiligi@ed9e8c8cc9: 1 dosya eşleşti (çizim öğesi adı) · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti · kiyas@32c1064ab0: 0 dosya eşleşti · sorgu-haritasi@bd1347fc2e: 2 dosya eşleşti (boş görsel adı aranmaz; bulunamayan tabloda benzer adlar yazılır) · tesvik-laboratuvari@2ad70545bb: 1 dosya eşleşti (uyarı kodu listesi) · sirdas@e257551d69: 1 dosya eşleşti (gizli sütun listesi) · kesit-excel@7e82240139: 1 dosya eşleşti (arama aracı, boş aramada bütün liste istenir) · warehouse-decision-lab@29b74115b5: 1 dosya eşleşti (geçersiz değer, geçerli değerleri sayan hata verir)
**Anahtar:** MCP, boş ad, yanlış ad, varsayılan tablo, içerir araması, sessiz yanlış yanıt
