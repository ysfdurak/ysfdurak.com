<!-- bolum: Belge ve içerik doğruluğu -->
### Belgedeki test sayısı ve MCP paketinin sürümü eskimişti
**Etiket:** proje=sirdas · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sirdas, `README.md`, `mcp/package.json`, `mcp/package-lock.json`, `docs/GELISTIRME.md` (pdf.js sürümü) (24 Aralık 2026)
**Ne oldu:** README "çekirdek (23), ofis (6)" diyordu; 157 çekirdek, 64 MCP/ofis testi koşuyordu. Proje 1.3.10 iken MCP paketi 1.3.5'te kalmıştı. GELISTIRME pdf.js için 3.11.174 yazıyordu, depodaki 4.10.38.
**Kök neden:** Aynı bilgi elle birkaç yerde tutuluyordu. `durum-kontrol.mjs` yalnız kökteki `package.json`'a bakıyor; sürüm çıkarma tarifinde "iki package.json" yazsa da bunu zorlayan test yoktu.
**Nasıl yakalandı:** Portföy denetiminde belge ile kod karşılaştırıldı. Yeni test eski hâlde 2 kırmızı verdi.
**Düzeltme:** Sayı README'den çıktı; sürümler eşitlendi. Test, çekirdek, iki package.json, kilit dosyası, DURUM.md ve önbellek adını karşılaştırıyor.
**Kural:** Değişen sayı belgede durmaz. İkinci bir package.json olan depoda sürüm eşitliği testle denetlenir.
**Koruma:** `test/belge.test.js` (`npm test` içinde).
**Türdeş:** video-zaman-etudu README (VZE-05) ve butce-sapmasi README (BUT-04) aynı PR turunda düzeltildi. Sentetik Veri ve Teşvik README'leri bu turda bakılmadı.
**Anahtar:** README, test sayısı, sürüm, mcp/package.json, eskimiş belge
