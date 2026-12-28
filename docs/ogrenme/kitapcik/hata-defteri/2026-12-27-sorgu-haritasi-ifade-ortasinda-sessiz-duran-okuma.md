<!-- bolum: Ürün ve iş mantığı -->
### Ayrıştırıcı ifadenin ortasında durunca kalan tablolar bildirimsiz düşüyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/parser.js`
**Ne oldu:** `a !> 3 AND b IN (SELECT b FROM kuyruk)` gibi geçerli sorguda kuyruk haritada yoktu, bildirim de yoktu; 931 bozulmuş sorgunun 51'inde harita eksik ve sessizdi.
**Kök neden:** Okunan ifadeden sonra kalan parça "başka ifade" sayılıp atlanıyordu; ifadenin gerçekten bittiği hiç denetlenmiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 48 geçerli koşulun ardına konan alt sorgu tablosu elle sayıldı.
**Düzeltme:** sorgu-haritasi #77: ifade bitince ayraç ya da yeni ifade başlangıcı aranır, yoksa yer bildirilir; geçerli işleçler okunur.
**Kural:** Ayrıştırıcı bir parçayı bitirdiğinde sırada beklenen şeyin geldiğini denetler; gelmiyorsa bildirir (K5).
**Koruma:** sorgu-haritasi `tests/gercek-soz-dizimi.test.mjs` (CI'da `cd mcp && npm test`) · ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** Bütün okunan ifade türleri (select, insert, update, delete, merge, ctas, view) ortak denetimden geçer. `SET @x = (SELECT …)`, `DECLARE @x = (SELECT …)` ve `EXPLAIN SELECT` türü hiç tanınmadığından hâlâ sessiz: açık iş.
**Anahtar:** ayrıştırıcı, sessiz, unexpected, leftover, tablo düşüyor
