<!-- bolum: Ürün ve iş mantığı -->
### MCP yanlış yazılan alanı sessizce varsayılanla değiştiriyordu
**Etiket:** proje=tesvik-laboratuvari · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `mcp/server.mjs` › `BLOK`, `EKIP`, `ORTAM_S`
**Ne oldu:** `hedef: 18000` yazılan prim 13.500 ile hesaplandı, sonuç hatasız geldi.
**Kök neden:** Şema bilinmeyen alanı geçiriyor, çekirdek de eksik saydığı alanı varsayılanla dolduruyordu.
**Nasıl yakalandı:** Portföy denetiminde bilerek yanlış alan adıyla istek gönderildi.
**Düzeltme:** Bilinmeyen alan ve aralık dışı değer reddedilir, ileti geçerli alanları yazar (tesvik-laboratuvari PR #33).
**Kural:** MCP girdi şeması kapalıdır (`strictObject`). Varsayılan kullanıldıysa çıktıda yazar.
**Koruma:** `tests/mcp.test.mjs`, her PR'da.
**Türdeş:** Öteki MCP sunucularının şemaları henüz taranmadı.
**Anahtar:** MCP, zod, strictObject, varsayılan
