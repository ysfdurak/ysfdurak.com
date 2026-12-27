<!-- bolum: Ürün ve iş mantığı -->
### Satır sonunda bölünen ON CONFLICT … DO UPDATE ayrı bir UPDATE sanıldı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/parser.js` (`skipStatement`)
**Ne oldu:** `ON CONFLICT (gun) DO` satırından sonra `UPDATE SET …` alt satırdaysa haritaya "set" adlı uydurma tablo, "WHERE'siz UPDATE" uyarısı ve 100 yerine 50 puan çıktı. MySQL `ON DUPLICATE KEY⏎UPDATE` da aynı.
**Kök neden:** Atlanan parçanın sonu "satır başındaki ifade sözcüğü" ile bulunuyordu; aynı sözcüğün yan tümcenin devamı olabileceği düşünülmemişti.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 375 sorgu altı ayrı satır düzeninde yazılıp sonuçlar karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #77: çakışma yan tümcesinde DO / KEY'den sonraki UPDATE, ardından gelen SET ve CASE'in ELSE / END'i devam sayılır.
**Kural:** Satır başı, anlam sınırı değildir: satır başındaki sözcükle bölen ayrıştırıcı, bir önceki sözcüğe de bakar ve aynı girdi farklı satır düzenleriyle sınanır.
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI'da `cd mcp && npm test`); ortak: yok: kural ayrıştırıcı mantığına özgü, metin taramasıyla yakalanmaz.
**Türdeş:** MySQL `INSERT … SET … ON DUPLICATE KEY` aynı hatayı taşıyordu, düzeldi. `CREATE EVENT … DO UPDATE` gerçek UPDATE'tir, testle korundu.
**Anahtar:** ON CONFLICT, ON DUPLICATE KEY, upsert, satır düzeni, uydurma tablo, puan
