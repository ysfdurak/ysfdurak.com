<!-- bolum: Ürün ve iş mantığı -->
### Sorgu Haritası: Unicode kaydedilen .sql dosyası boş gibi okunuyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/readers.js`, `web/js/app.js`, `mcp/cli.mjs`, `mcp/server.mjs`
**Ne oldu:** SSMS'in "Unicode" seçeneğiyle kaydettiği UTF-16 dosya Windows-1254 sanılıyor, harflerin arasına sıfır bayt giriyordu. Sorgu okunmuyor, dosyada risk yokmuş gibi görünebiliyordu.
**Kök neden:** Metin çözme kuralı dört yerde ayrı yazılmıştı ve hiçbiri UTF-16'yı bilmiyordu. Ortak içe aktarma şablonu biliyordu ama bu proje onu kullanmıyor.
**Nasıl yakalandı:** SSMS menü komutu yazılırken SSMS'in kaydettiği biçimler tek tek denendi.
**Düzeltme:** sorgu-haritasi #93 (0.12.0). Dört yer tek `cozMetin` işlevini kullanıyor.
**Kural:** Dosya okuyan araç, o dosyayı üreten programın bütün kaydetme seçenekleriyle denenir: UTF-8, imzalı UTF-8, UTF-16, yerel kod sayfası. Çözme kuralı projede tek yerde durur.
**Koruma:** sorgu-haritasi `tests/ssms.test.mjs` (CI: `npm test`, mcp klasörü) altı biçimin aynı metni verdiğini denetler. ortak: yok: ortak içe aktarma şablonunun vakaları UTF-16'yı zaten içeriyor; bu proje SQL metni okuduğu için şablonu kullanmıyor.
**Türdeş:** Termin Olasılığı ve Kesit Excel ortak şablonu kullanıyor, UTF-16 okuyor. Eldeki öteki depolarda aynı çözme kalıbı yok.
**Anahtar:** UTF-16, Unicode, SSMS, kodlama, Windows-1254, BOM
