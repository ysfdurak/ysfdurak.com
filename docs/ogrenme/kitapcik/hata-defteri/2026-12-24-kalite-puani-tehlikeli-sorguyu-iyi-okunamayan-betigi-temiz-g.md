<!-- bolum: Ürün ve iş mantığı -->
### Kalite puanı tehlikeli sorguyu iyi, okunamayan betiği temiz gösterdi
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/score.js`, `web/js/docgen.js` (`riskText`), `web/js/app.js`, `web/js/project.js`, `mcp/server.mjs` (24 Aralık 2026)
**Ne oldu:** WHERE'siz DELETE 80/100 aldı. İçinde okunamayan `EXEC('DROP TABLE …')` olan betik 100/100 ve "Risk bulunmadı" yazdı; atlanan parçalar kapalı kutudaydı. Proje taramasında da böyle dosya "temiz" sayılıyordu.
**Kök neden:** Puan bulguları toplayan bir ortalamaydı, en kötü durumu göstermiyordu. "Risk bulunmadı" cümlesi yalnız bulgu sayısına bakıyor, okumanın tamamlanıp tamamlanmadığına bakmıyordu.
**Nasıl yakalandı:** Alan uzmanı gözüyle denetim: puana bakan yönetici ne anlar sorusu.
**Düzeltme:** Yüksek riskte puan 50'yi geçmez. Tek sorguda puan yerine en yüksek risk yazılır. Okunamayan parça varken "Okunan kısımda risk yok, N parça okunamadı ya da atlandı" denir (ekran, belge, MCP). Proje özetinde "N dosyada okunamayan parça var" ayrı yazılır.
**Kural:** Özet rakam en kötü durumu örtemez. "Sorun yok" cümlesi yalnız girdinin tamamı okunduysa yazılır.
**Koruma:** `tests/puan-ve-sayim.test.mjs` (CI'da `npm test`)
**Türdeş:** Aynı depoda proje taraması özeti, Markdown belge, `riskleri_listele` ve `duzeltilmis_sql` araçlarına bakıldı; dördü de düzeltildi. MCP'nin "temiz değil" düzeltmesi (23 Aralık) yalnız MCP'yi kapsamıştı, ekran atlanmıştı.
**Anahtar:** puan, ortalama, risk bulunmadı, okunamayan parça, dinamik SQL, yanlış güven
