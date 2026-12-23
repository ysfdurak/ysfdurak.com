<!-- bolum: Ürün ve iş mantığı -->
### Yer imi olan Power BI raporu okunamadı sayılıyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `web/js/project.js`, `web/js/powerbi.js`, `mcp/server.mjs` › `riskleri_listele`
**Ne oldu:** Yer imli PBIR raporda kullanılmayan ölçü listesi kapanıyor, rapor ölçüsü "modelde yok" sayılıyordu. MCP okuyamadığı SQL için "risk bulunmadı" diyordu.
**Kök neden:** Dosya türü içinde geçen bir sözcüğe ("sections") göre tanınıyordu. Boş sonuç ile okunamayan girdi ayrılmıyordu.
**Nasıl yakalandı:** Portföy denetiminde aynı rapor Ölçü Eleği ile karşılaştırıldı.
**Düzeltme:** Tür dosya adı ve kök alanla tanınır, rapor ölçüleri okunur, okunamayan SQL hata döner (sorgu-haritasi PR #63).
**Kural:** Dosya türü adı ve yapısıyla tanınır, içindeki sözcükle değil. Okunamayan girdi "temiz" sayılmaz.
**Koruma:** `tests/powerbi.test.mjs`, her PR'da.
**Türdeş:** Ölçü Eleği aynı raporu doğru okuyor.
**Anahtar:** PBIR, yer imi, bookmark, reportExtensions, risk
