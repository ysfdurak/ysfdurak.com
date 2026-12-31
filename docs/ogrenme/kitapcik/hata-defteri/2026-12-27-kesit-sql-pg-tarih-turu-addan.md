<!-- bolum: Ürün ve iş mantığı -->
### Tarih düzeltmesi sütunun türüne değil adına baktı; öğrencinin kendi tablosunda PostgreSQL ve Oracle kipinde çalışmadı
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql, `dialect.js` (`DATE_COLS`, `revDateArith`) Oracle: `revPgTur` Oracle kuralları, `oratarih_`.
**Ne oldu:** Serbest ekranda `CREATE TABLE izin (baslangic DATE, gun INT)` kuran öğrenci `baslangic + gun` için 2024-03-02 yerine 2029 gördü; adı `gun` olan tam sayı sütunda `gun - 1` boş geldi. Hata iletisi yoktu. Oracle kipinde 44 sorgunun 38’i sessiz yanlıştı: `baslangic + gun` 2029, `bitis - baslangic` 0, `gun - 1` boş.
**Kök neden:** Tarih olduğu, uygulamanın kendi sütun adlarını taşıyan bir listeden anlaşılıyordu. İlk düzeltme aynı listeye yaslandı ve yalnız o adlarla sınandı. PostgreSQL kipindeki tür okuma Oracle kipine taşınmamıştı.
**Nasıl yakalandı:** Zor veri turu, ikinci tur (27 Aralık 2026): aynı 40 ifade başka sütun adlarıyla gerçek PostgreSQL 16.16'da koşuldu (2/40 aynı).
**Düzeltme:** kesit-sql #103: `revPgTur` türü tablo tanımından okur; alt sorgu, CTE, takma ad, birleşim ve işlev sonucuna taşır. Tür bilinmiyorsa işleme dokunmaz. kesit-sql #105: tür okuma Oracle kurallarıyla açıldı; DATE saat taşır, DATE - DATE kesirli gündür, 1/24 bir saattir.
**Kural:** Bir değerin türü adından tahmin edilmez; tanımdan okunur. Düzeltme, uygulamanın kendi adlarının dışında adlarla da sınanır. Bir lehçede yapılan düzeltme ötekine aynen kopyalanmaz: o lehçenin kendi kuralı yazılır ve bütün ders çözümleri taban ile karşılaştırılır.
**Koruma:** kesit-sql `tests/pg-tarih-tur.cjs` (CI: `node tests/pg-tarih-tur.cjs`, progress-quality.yml) · kesit-sql `tests/oracle-tarih-tur.cjs` (`progress-quality.yml`) ve gerçek Oracle ile araclar/denetim/ora_tarih_karsilastir.py (`oracle-denetim.yml`) · ortak: yok: taklit motor bu projeye özgü.
**Türdeş:** SQL Server, MySQL ve BigQuery kiplerinde tarih aritmetiği işlev ile yazılır; ada bakan bu kural yalnız Oracle ve PostgreSQL’de vardı.
**Anahtar:** postgresql, tarih, sütun adı, tür, DATE_COLS, serbest ekran, takma ad, oracle
