<!-- bolum: Ürün ve iş mantığı -->
### Bilinmeyen tek bir önek görünümün adını haritadan sessizce düşürdü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/parser.js` (createPrefix)
**Ne oldu:** `CREATE … SQL SECURITY INVOKER VIEW ad` yazımında görünümün adı bildirimsiz kayboldu; hakemin gündelik kümesindeki 42 sessiz yanlışın 38'i buydu. `DEFINER` ile yazılan okunuyordu.
**Kök neden:** CREATE ile nesne türü arasındaki önekler tek tek sayılıyordu; listede olmayan önek ifadeyi "başka komut" yapıyordu.
**Nasıl yakalandı:** Rövanş (27 Aralık 2026): mysql-sys deposunun görünümleri sqlglot'un bulduğu hedeflerle karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #77: önek ne olursa olsun nesne türüne kadar atlanır; başka nesne türü ya da yan tümce önce gelirse dokunulmaz.
**Kural:** Kapalı liste yerine sınır aranır: "bildiğim önekler" değil "nesne türüne kadar olan her şey".
**Koruma:** sorgu-haritasi `tests/yaris-kalanlari.test.mjs` (CI'da `cd mcp && npm test`). ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** VIEW, TABLE, PROCEDURE, FUNCTION, TRIGGER ve PACKAGE aynı kuraldan geçer; INDEX, TYPE, USER gibi türlerde davranış değişmedi.
**Anahtar:** CREATE VIEW, SQL SECURITY, INVOKER, DEFINER, önek, görünüm adı
