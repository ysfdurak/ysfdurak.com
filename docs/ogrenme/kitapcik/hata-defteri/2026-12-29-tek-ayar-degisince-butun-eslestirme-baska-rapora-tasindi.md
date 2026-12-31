<!-- bolum: Ürün ve iş mantığı -->
### Tek ayar değişince bütün eşleştirme başka rapora taşındı, ekran "satır farkı yok" dedi
**Etiket:** proje=kiyas · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kiyas `web/js/app.js`, `web/js/core.js` (0.7.0 ve öncesi, yayında)
**Ne oldu:** Tolerans değiştirilip ardından bambaşka bir rapor açılınca önceki dosyanın sütun eşleştirmesi ve ölçüsü kullanıldı; sonuç "satır farkı yok" çıktı.
**Kök neden:** Bir ayara dokununca o an otomatik seçilmiş her şey de "elle seçildi" diye ayara yazılıyordu.
**Nasıl yakalandı:** Bağımsız denetimde ayar değiştirip art arda ilgisiz raporlar açılarak.
**Düzeltme:** kiyas #58 (0.8.0): ayara yalnız dokunulan alan yazılır; yeni dosyaya uymayan ayar bırakılır ve ekranda söylenir.
**Kural:** Ayar kaydı yalnız kullanıcının seçtiğini tutar, programın o anki tahminini tutmaz.
**Koruma:** kiyas `tests/arayuz_test.py` (tolerans, harf, ölçü, eşleştirme ve ayar dosyasından sonra başka rapor açılır; CI).
**Türdeş:** Kıyas'ın MCP'sinde olmayan anahtar ve ölçü adı sessizce atlanıyordu, Aylar'da olmayan ölçü kalıyordu; ikisi de düzeldi. Otopano, ShiftFlow ve Teşvik tarifleri bu gözle bakılmadı.
**Anahtar:** ayar, tolerans, taşınan eşleştirme, satır farkı yok, localStorage, tahmin
