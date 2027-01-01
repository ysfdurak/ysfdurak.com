<!-- bolum: Ürün ve iş mantığı -->
### Bitişik yazılan "oran<@k" başka lehçenin işleci sanılıyor, olmayan sütun haritaya giriyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/lexer.js` (işleç listesi, `@` dalı; #83)
**Ne oldu:** SQL Server'da `WHERE oran<@k` yazılınca haritaya olmayan `satis.k` sütunu uyarısız giriyordu. `oran < @k` ve `oran<=@k` doğruydu. Aynı hata MySQL, BigQuery, SQLite, Snowflake, Databricks ve Oracle seçiliyken de vardı. PostgreSQL'de `oran=@k` (Npgsql yazımı) aynı sonucu veriyordu; `vektor@@to_tsquery(…)` içindeki `@@` değişken öneki sanılıyordu. MySQL'de `a=!~b` yarım okunuyordu (orada bildirim çıkıyordu).
**Kök neden:** İki imli işleçler tek listede, lehçeye bakılmadan aranıyordu. `<@` yalnız PostgreSQL'in işlecidir; öteki lehçelerde `<` ile parametrenin `@` imi yan yanadır. PostgreSQL'de tersine, birden çok imli her yazım tek işleç sayılıyordu. Testlerde işleçlerin hepsi boşlukluydu.
**Nasıl yakalandı:** PR 83'ün bağımsız ölçümünde, yeni yazılan bitişik bir T-SQL örneğinde.
**Düzeltme:** sorgu-haritasi #83 (0.9.0): `<@` PostgreSQL dışında, ardından ad geliyorsa `<` ve parametredir (boşluklu `a <@ b` lehçe yanlış tahmin edilse de eskisi gibi okunur). PostgreSQL'de karşılaştırma ya da aritmetik işlecin sonundaki `@` ardından ad geliyorsa parametredir; `<@`, `^@` ve `@@` işleç kalır.
**Kural:** Belirteç okuyucuda işleç listesi lehçeye bağlıdır. Yeni işleç eklenince her lehçenin parametre yazımıyla (`@k`, `:k`, `?`, `$1`, `&k`) bitişik hâli de denenir.
**Koruma:** sorgu-haritasi `tests/lehce-isleci.test.mjs`: sekiz lehçe, 11 karşılaştırma ve 6 aritmetik yazım, lehçenin her parametre yazımıyla bitişik; gerçek işleçler ayrıca. Eski okuyucuda 30 testin 8'i kırmızı. ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** `@>`, `?`, `?|`, `->`, `->>`, `<=>`, `&&`, `!<`, `!>` lehçe lehçe denendi, sessiz yanlış yok. Okunmayan ama bildirim çıkan üç seyrek yazım kaldı: Oracle `^=` ve `~=`, SQLite `$k`, PostgreSQL `??` (JDBC). PostgreSQL'de `oran<@k` işleç sayılmayı sürdürür: veritabanı da öyle okur. Kesit SQL'in okuyucusuna bakılmadı.
**Anahtar:** <@, işleç, lehçe, parametre, bitişik yazım, T-SQL, Npgsql, sessiz yanlış köken
