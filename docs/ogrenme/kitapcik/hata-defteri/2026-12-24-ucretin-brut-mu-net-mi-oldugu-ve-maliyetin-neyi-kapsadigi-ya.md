<!-- bolum: Ürün ve iş mantığı -->
### Ücretin brüt mü net mi olduğu ve maliyetin neyi kapsadığı yazmıyordu
**Etiket:** proje=tesvik-laboratuvari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** tesvik-laboratuvari, `web/index.html`, `web/js/i18n.js`, `kural.js`, `core.js` (`ozetCumle`), `olcut.js`, `rapor.js`, `mcp/server.mjs` (24 Aralık 2026)
**Ne oldu:** Taban alanı "Taban ücret (₺/ay)" diyordu; sonuç "iş birimi başına maliyet %9 düşüyor" yazıyor, SGK payının dahil olmadığını söylemiyordu. Örnek taban 30.000 ₺, 2026 brüt asgari ücretin (33.030 ₺, ÇSGB) altında.
**Kök neden:** Terimleri kodu yazan taraf kendi varsayımıyla kullandı. Para tutarının tanımı (brüt, net, işveren maliyeti) hiçbir testte ve belgede aranmıyordu.
**Nasıl yakalandı:** İK uzmanı gözüyle denetim: ilk soru "bu brüt mü?".
**Düzeltme:** Alan, okunuş ve özet "brüt" yazar. İsteğe bağlı işveren maliyet katsayısı eklendi; boşsa sonuç SGK payının dahil olmadığını söyler. Alanın altında yılıyla brüt asgari ücret notu var; bilinmeyen yılda gizlenir. Rapordaki sürüm de paketten geri kalmıştı, eşitlendi. Örnek taban değiştirilmedi (ürün kararı).
**Kural:** Ekranda para yazan her alan ne olduğunu söyler: brüt mü net mi, KDV ya da SGK dahil mi. Yıla bağlı resmî rakam yılı ve kaynağıyla yazılır, yılı geçince görünmez.
**Koruma:** `tests/ucret.test.mjs` (CI'da `npm test`)
**Türdeş:** Sentetik Veri'nin asgari ücret tablosuna bakıldı (`ASGARI_BRUT`, 2026 = 33.030 doğru; 2027 = 42.966 henüz yok). Öbür depolardaki ücret alanlarına bakılmadı.
**Anahtar:** brüt, net, SGK, işveren maliyeti, asgari ücret, katsayı, etiket
