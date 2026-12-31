<!-- bolum: Ürün ve iş mantığı -->
### İki rapordan biri açılamadığında silme önerisi sürdü
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`extractGroup`, `buildProjects`), `web/js/app.js`, `mcp/files.mjs`
**Ne oldu:** "Rapor okunamadı" notu çıktı ama yalnız o raporda kullanılan ölçü aday kaldı ve betik verildi.
**Kök neden:** "Tam okunamadı" kararı yalnız açılabilen raporun parçalarına bakıyordu; açılamayan rapor listeye hiç girmiyordu.
**Nasıl yakalandı:** Zor veri turu, dördüncü tur: ikinci report.json yarıda kesildi.
**Düzeltme:** measure-sieve #61: Okunamayan rapor bağlı olduğu modeli kapatır; bağı bilinmiyorsa her modeli.
**Kural:** K5: hiç açılamayan girdi, bir parçası açılamayan girdiden daha hafif sayılmaz.
**Koruma:** measure-sieve `tests/denetim-kalanlari.test.mjs`, 4-02 testleri (üç test) (CI: `npm test`, mcp klasörü). ortak: yok: kural biçime özgü.
**Türdeş:** Bozuk definition.pbir ve açılamayan PBIX aynı yoldan geçiyor; ikisi de düzeltildi.
**Anahtar:** report.json, kesik dosya, silme betiği
