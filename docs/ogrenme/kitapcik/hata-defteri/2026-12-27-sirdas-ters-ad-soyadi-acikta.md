<!-- bolum: Güvenlik ve gizlilik -->
### Ters yazılmış adın soyadı açıkta kaldı, ekran "açık kalan yok" dedi
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (find, analyzeString)
**Ne oldu:** "Elif Su Koç" gizliyken "Koç, Elif Su geldi." metni `Koç, [AD_1] geldi.` çıktı, ekran yeşil yazdı, MCP de sustu (sirdas-4-01). Denetçinin 45.000 koşusunda 370 gizli kayıt.
**Kök neden:** İki harfli sözcük (Su, Er, Öz) taşıyan ters yazılış "belirsiz" sayılıyordu. Otomatik bulma aynı yerde "Elif Su"yu ayrı ad diye gizleyince belirsiz eşleşme bütünüyle atıldı; altında kalan soyadı hiçbir listeye geçmedi. Dört ve beş sözcüklü adın ters yazılışı hiç aranmıyordu.
**Nasıl yakalandı:** Zor veri turu, dördüncü tur (27 Aralık 2026): denetçi, sahipliği üreticiden bilinen 9.000 metinle açık kalan her harfi uyarı listesiyle karşılaştırdı.
**Düzeltme:** sirdas #71: tam "Soyad, Ad" yazılışı öteki bütün kurallardan sonra yerleşir ve gizli parçanın yerini ancak onu bütünüyle örtüyorsa alır; komşu sözcük başka ada ait olabiliyorsa gizlenmez, açıkta kalan parça bildirilir.
**Kural:** Bir bulgu başka bir kuralla çakıştığı için atılıyorsa örtülmeyen kısmı yeniden değerlendirilir; atılan bulgu sessizce kaybolmaz.
**Koruma:** sirdas `test/ters-ad.test.js`, `mcp/sunucu.test.mjs` (CI: `npm test`). ortak: yok: ad maskeleme yalnız Sırdaş'ta var.
**Türdeş:** Metin, tablo, Word, JSON, XML ve MCP yolları aynı 9.000 girdiyle karşılaştırıldı; sessiz kalan 0.
**Anahtar:** sırdaş, ters ad, soyad ad, iki harfli ad, belirsiz eşleşme, yeşil yazı
