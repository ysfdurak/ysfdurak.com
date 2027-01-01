<!-- bolum: Ürün ve iş mantığı -->
### PostgreSQL kipinde 'abc'::int iletisiz 0 verdi
**Etiket:** proje=kesit-sql · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-sql `dialect.js` › revType, revPgKosul
**Ne oldu:** Kirli veri temizleyen öğrenci bozuk satırı 0 sandı; eksi sayılı LEFT ve RIGHT boş döndü. İlk düzeltmede süzmeden önce yazılan çevirme, gerçek sunucuda çalışırken hata verdi.
**Kök neden:** SQLite CAST sayı olmayan metni 0 yapar. PostgreSQL koşulları ucuzdan pahalıya sınar, SQLite yazıldığı sırayla.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-sql#118 ve kesit-sql#117: çevirme PostgreSQL'in iletisiyle hata verir, LEFT ve RIGHT eksi sayıda onun gibi keser, koşullar onun sırasına alınır.
**Kural:** Motor taklidinde her tür dönüşümü bozuk, boş ve sınır dışı değerle gerçek sunucuda denenir. Hata verebilen işlev eklenince koşul sırası da karşılaştırılır.
**Koruma:** `kesit-sql/tests/sayi-cevirme.cjs`
**Türdeş:** yok: PostgreSQL'i SQLite üstünde taklit eden tek motor; SQL Atölyesi'nin T-SQL motorundaki benzer farklar "Sorgu motoru sıfıra bölmede" kaydında
**Anahtar:** PostgreSQL, ::int, CAST, SQLite, iletisiz 0, LEFT, RIGHT, koşul sırası
