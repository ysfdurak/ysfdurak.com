<!-- bolum: Ürün ve iş mantığı -->
### Oracle betiğinde satırda tek başına duran / bölme işleci sanıldı, silinen tablo "okunan" göründü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/lexer.js`
**Ne oldu:** `/` satırından sonra gelen CREATE INDEX, DROP TABLE gibi komutlarda 205 denemenin 152'sinde gereksiz "okunamayan parça" çıktı (yayındaki sürümde 9); `DROP TABLE x` okunan tablo sayıldı.
**Kök neden:** Okuyucu `/` işaretini her yerde bölme sayıyordu. Yeni "kalan parça söylenir" güvencesi eski, sessiz yanlışı görünür kıldı; güvence yalnız tek ifadeyle sınanmıştı.
**Nasıl yakalandı:** Sürüm yarışı (27 Aralık 2026): yayındaki ve yeni sürüm aynı 1.231 girdide, sqlglot ve elle yazılmış beklenen değerlerle karşılaştırıldı.
**Düzeltme:** sorgu-haritasi #77: satırda tek başına `/`, ardından ifade ya da SQL*Plus komutu geliyorsa ifade sonudur; satırlara bölünmüş bölme bölme kalır.
**Kural:** Kalan parçayı bildiren bir güvence eklenirken arka arkaya ifadeler de denenir: her ifade ayracı × her ifade başlangıcı.
**Koruma:** sorgu-haritasi `tests/yaris-kalanlari.test.mjs` (CI'da `cd mcp && npm test`). ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** T-SQL ayraçsız betiklerde REVERT, RECEIVE ve ADD SIGNATURE aynı biçimde takılıyordu, düzeltildi. Oracle `#` içeren adlar, `&degisken` ve satır sonu `-` işareti de eklendi.
**Anahtar:** oracle, sqlplus, eğik çizgi, bölme, ifade sonu, gereksiz bildirim
