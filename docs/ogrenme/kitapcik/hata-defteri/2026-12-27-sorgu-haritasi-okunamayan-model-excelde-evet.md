<!-- bolum: Ürün ve iş mantığı -->
### Okunamayan Power BI modeli Excel'de "kullanılıyor" göründü, komut satırı sustu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/xlsx.js`, `mcp/cli.mjs`, `web/js/project.js`
**Ne oldu:** Çakışma kalmış modelde Excel'in "Kullanılıyor mu" sütunu 73 öğenin 73'ünde "evet" yazdı; komut satırı "kullanılmayan 0 ölçü, 0 sütun" dedi.
**Kök neden:** "Okunamadı" bilgisi ekrana, MCP'ye ve Markdown'a eklenmişti; boş liste öteki iki çıktıda "hepsi kullanılıyor" diye yorumlandı.
**Nasıl yakalandı:** Sürüm yarışı (27 Aralık 2026): bozulmuş model bütün çıktı yüzeylerinde ayrı ayrı açıldı.
**Düzeltme:** sorgu-haritasi #77: tek bayrak (`noUsage`) bütün yüzeylerde kullanılır; Excel "hesaplanamadı", komut satırı okunamayan dosyayı yazar.
**Kural:** K5: "bilinmiyor" durumu tek yerde hesaplanır ve ekran, dosya, komut satırı, MCP çıktılarının hepsinde sınanır.
**Koruma:** sorgu-haritasi `tests/yaris-kalanlari.test.mjs` (CI'da `cd mcp && npm test`). ortak: yok: her projenin çıktı yüzeyleri farklı.
**Türdeş:** Ekran, MCP ve Markdown özet satırındaki "kullanılmayan: 0" da düzeldi.
**Anahtar:** okunamadı, hesaplanamadı, Excel, komut satırı, boş liste, K5
