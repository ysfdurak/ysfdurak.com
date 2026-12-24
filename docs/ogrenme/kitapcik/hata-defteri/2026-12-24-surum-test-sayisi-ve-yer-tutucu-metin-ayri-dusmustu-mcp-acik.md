<!-- bolum: Belge ve içerik doğruluğu -->
### Sürüm, test sayısı ve yer tutucu metin ayrı düşmüştü; MCP açıklamaları yalnız Türkçeydi
**Etiket:** proje=tesvik-laboratuvari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** tesvik-laboratuvari, `web/js/model.js`, README.md, `mcp/server.mjs` (24 Aralık 2026)
**Ne oldu:** DURUM ve paket 0.1.2 iken MCP ve rapor 0.1.0 yazıyordu; README eski test sayısını ve "[alan adı bağlanınca]" yer tutucusunu taşıyordu. Bunlar 0.1.3'te düzelmişti ama yalnız paket–rapor eşitliği testliydi.
**Kök neden:** Aynı bilginin birden çok elle yazılan kopyası, aralarında denetim yok.
**Nasıl yakalandı:** Portföy denetimi (tutarlılık gözü); açıklama dili SIR-04 türdeş taramasında.
**Düzeltme:** Sürüm altı yerde testle eşit; README'de test sayısı ve "bağlanınca" yer tutucusu testle yasak; MCP açıklamaları İngilizce. 0.1.4.
**Kural:** Sürüm bir yerde tanımlanır, öteki kopyalar testle ona bağlanır.
**Koruma:** `tests/ucret.test.mjs` (TSV-04), `tests/mcp.test.mjs` (açıklama dili; eski sunucuda kırmızı)
**Türdeş:** Sırdaş'ta aynı denetim var (`test/belge.test.js`).
**Anahtar:** sürüm eşitliği, README, yer tutucu, MCP açıklaması
