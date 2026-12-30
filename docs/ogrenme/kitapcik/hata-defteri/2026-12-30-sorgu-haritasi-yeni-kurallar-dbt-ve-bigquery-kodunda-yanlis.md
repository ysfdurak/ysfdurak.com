<!-- bolum: Ürün ve iş mantığı -->
### Sorgu Haritası: yeni kurallar dbt ve BigQuery kodunda yanlış alarm verdi
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/logic.js`, `web/js/rules.js`, `web/js/jinja.js`, `web/js/analyze.js`
**Ne oldu:** Açık kaynak projelerde yanlış alarmlar çıktı: dbt değişkeni NULL sanıldı, BigQuery yapı alanları (`a.b`, `a.c`) aynı sütun sayıldı, `lower(e) AS e … GROUP BY lower(e)` için "GROUP BY'da yok" denildi, `UNNEST` ve MySQL `UPDATE a JOIN b` bağlantısız birleşim sayıldı. 38.841 örneğin 3.124'ünde bir parça okunamadı.
**Kök neden:** Sınamalar "SQL okunuyor mu, tablolar doğru mu" sorusunu ölçüyordu; "uyarı doğru mu" sorusu yalnız bizim yazdığımız örneklerle ve çoğu T-SQL olan dosyalarla denenmişti. Şablonda bilinmeyen değerin yerine konan NULL, dosyada yazan NULL'dan ayrılmıyordu.
**Nasıl yakalandı:** Açık kaynak projelerde hata ararken bulgular kaynak kodla okundu; kullanıcı "neden daha önce göremedik" diye sorunca sekiz lehçe ve dört düzeyde geniş tarama yapıldı. İlk düzeltmelerden biri `FROM siparis s, musteri m WHERE s.durum = 'A'` gibi gerçek bir hatayı da susturmuştu; ana dalla fark taraması okunurken görülüp geri alındı.
**Düzeltme:** sorgu-haritasi #91 (0.10.2). Aynı örneklerde bir parçası okunamayan 3.124'ten 632'ye indi, önemli uyarı yarıdan aza düştü.
**Kural:** Yeni denetim kuralı yayımlanmadan önce desteklediğini söylediği her veritabanının gerçek projelerinde koşulur ve bulguların tamamı ya da örneği elle okunur. Uyarıyı susturan her düzeltmenin yanına, susmaması gereken en yakın örnek de test olarak yazılır. Yer tutucu değer, kullanıcının yazdığı değerden ayrı tutulur.
**Koruma:** sorgu-haritasi `tests/genis-ornekler.test.mjs` ve `tests/mantik.test.mjs` (CI: `npm test`, mcp klasörü); tarama aracı aynı deponun geniş-tarama klasöründe. ortak: yok: koruma bu çözümleyicinin kendi kurallarına özgü.
**Türdeş:** Measure Sieve'in 15 sağlık kuralı 26 gerçek modelde denenmişti; SQL okuyucusu yok.
**Anahtar:** yanlış alarm, dbt, Jinja, STRUCT, BigQuery, NULL, düzenli ifade, trimEnd
