<!-- bolum: Ürün ve iş mantığı -->
### Sorgu Haritası: yeni kurallar dbt ve BigQuery kodunda yanlış alarm verdi
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/logic.js`, `web/js/rules.js`, `web/js/jinja.js`, `web/js/analyze.js`
**Ne oldu:** 28 açık kaynak projede 300'den çok yanlış alarm çıktı: dbt değişkeni NULL sanıldı, BigQuery yapı alanları (`a.b`, `a.c`) aynı sütun sayıldı, Postgres'te 'i' ile 'I' aynı dal kabul edildi. Uzun şablon listesi olan bir dosya 33 saniyede okundu.
**Kök neden:** Kurallar bizim yazdığımız örneklerle ve çoğu T-SQL olan dosyalarla denenmişti. Şablonda bilinmeyen değerin yerine konan NULL, dosyada yazan NULL'dan ayrılmıyordu. Yavaşlık, uzun boşlukta karesel büyüyen `/\s+$/` düzenli ifadesindendi.
**Nasıl yakalandı:** Açık kaynak projelerde hata ararken her bulgu kaynak kodla okundu.
**Düzeltme:** sorgu-haritasi #91 (0.10.2). Aynı dosyalarda yanlış alarmlar düştü, yeni bulgu gelmedi.
**Kural:** Yeni denetim kuralı yayımlanmadan önce desteklediğini söylediği her veritabanının gerçek projelerinde koşulur ve bulguların tamamı ya da örneği elle okunur. Yer tutucu değer, kullanıcının yazdığı değerden ayrı tutulur.
**Koruma:** sorgu-haritasi `tests/mantik.test.mjs`, son yedi test (CI: `npm test`, mcp klasörü). ortak: yok: koruma bu çözümleyicinin kendi kurallarına özgü.
**Türdeş:** Measure Sieve'in 15 sağlık kuralı 26 gerçek modelde denenmişti; SQL okuyucusu yok.
**Anahtar:** yanlış alarm, dbt, Jinja, STRUCT, BigQuery, NULL, düzenli ifade, trimEnd
