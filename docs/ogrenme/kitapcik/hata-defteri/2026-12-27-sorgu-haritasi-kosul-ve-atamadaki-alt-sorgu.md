<!-- bolum: Ürün ve iş mantığı -->
### SET, DECLARE, IF ve WHILE içindeki alt sorguların okuduğu tablo sessizce düştü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/parser.js`
**Ne oldu:** `SET @x = (SELECT MAX(id) FROM t)` ve `IF EXISTS (SELECT 1 FROM t)` yazımında t haritaya girmedi; bildirim koşuldaki sorguların okunduğunu söylüyordu. 436 gerçek dosyanın 30'unda 55 tablo eksikti.
**Kök neden:** Akış ve atama ifadeleri "tablo okumaz" diye toptan atlanıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): Microsoft örnek betiklerinde alt sorgulu koşul ve atamalar sayıldı, harita elle karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #77: koşul ve atamadaki alt sorgu ayrı ifade olarak haritaya girer; alt sorgu yoksa davranış aynı.
**Kural:** Atlanan bir ifade türü önce içinde okunması gereken parça var mı diye taranır; varsa okunur ya da bildirilir (K5).
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI'da `cd mcp && npm test`); ortak: yok: kural ayrıştırıcı mantığına özgü, metin taramasıyla yakalanmaz.
**Türdeş:** BigQuery, Snowflake, Databricks ve MySQL atamaları düzeldi. EXPLAIN SELECT, RETURN (SELECT …), PL/pgSQL `v := (SELECT …)` ve DO UPDATE SET içindeki alt sorgu hâlâ düşüyor (PR'da yazılı).
**Anahtar:** SET, DECLARE, IF EXISTS, WHILE, alt sorgu, sessiz kayıp, yordam
