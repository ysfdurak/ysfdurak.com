<!-- bolum: Ürün ve iş mantığı -->
### Copilot doğrulanmış yanıtında kullanılan ölçü "kullanılmıyor" çıkıyordu
**Etiket:** proje=measure-sieve · tarih=2026-12-30 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/core.js` (`extractGroup`)
**Ne oldu:** Modelin `Copilot/VerifiedAnswers` klasöründeki görseller okunmuyordu. Yalnız orada kullanılan ölçü uyarısız silme adayıydı.
**Kök neden:** Kullanım yalnız rapor klasöründe aranıyordu; biçime sonradan eklenen klasör ne okundu ne de bildirildi.
**Nasıl yakalandı:** Açık kaynak rakiplerle aynı dosyalarda karşılaştırma ve klasör düzeninin belgeyle karşılaştırılması.
**Düzeltme:** Doğrulanmış yanıtlar gezilir, geçen öğeler yapısal kullanım sayılır; okunamayan yanıt dosyası varsa aday verilmez.
**Kural:** Okunan dosya biçiminin klasör listesi belgesiyle karşılaştırılır; okunmayan klasör ya kullanım kaynağı değildir diye yazılır ya da okunur.
**Koruma:** measure-sieve `tests/kullanim-kurallari.test.mjs`, ilk üç test (CI: `npm test`, mcp klasörü). ortak: yok: kural biçime özgü.
**Türdeş:** `schema.json` alan seçimidir, bilerek kullanım sayılmaz. Kayıtlı DAX sorguları rapor değildir.
**Anahtar:** Copilot, VerifiedAnswers, Prep data for AI, PBIP
