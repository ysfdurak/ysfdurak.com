<!-- bolum: Arayüz -->
### İngilizce ayarlı MCP sunucusu Türkçe konuşuyordu
**Etiket:** proje=sirdas,tesvik-laboratuvari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sirdas, `mcp/islemler.mjs`, `mcp/sunucu.mjs` (24 Aralık 2026)
**Ne oldu:** `SIRDAS_DIL=en` iken talimat, hata, uyarı ve sütun türleri ("metin", "sayı") Türkçe geliyordu; yalnız etiket adları İngilizceydi.
**Kök neden:** Dil ayarı çekirdeğe geçiyordu ama iletiler işlem kodunun içine düz Türkçe yazılmıştı; MCP'nin bir çeviri sözlüğü yoktu, web'inkine de bağlı değildi.
**Nasıl yakalandı:** Sürüm eşitliği denetimi: aynı işler iki dil ayarıyla çağrıldı.
**Düzeltme:** `mcp/metin.mjs` sözlüğü (iki dil), bütün iletiler oradan. Yolda: yanlış parolada ham "OperationError", kısa parolada "short_password" görünüyordu; ne yapılacağını söyleyen ileti kondu. 1.3.11.
**Kural:** Dil ayarı olan her yüzeyin (web, eklenti, MCP) iletileri sözlükten gelir; koda düz metin yazmak testle yasaklanır.
**Koruma:** `mcp/dil.test.mjs` (eski kodda 3 kırmızı): iki dilde 14 çağrı, sözlük anahtar eşitliği, işlem kodunda düz Türkçe ileti taraması
**Türdeş:** Teşvik MCP'sinin araç açıklamaları ve talimatı Türkçeydi, aynı işte İngilizceye çevrildi (yanıt dili zaten `dil` ile seçiliyor). Sentetik Veri'de açıklamalar İngilizce, hata iletileri iki dilli: düzeltme gerekmedi. Öteki MCP'lere bakılmadı.
**Anahtar:** MCP, dil, i18n, OperationError, parola
