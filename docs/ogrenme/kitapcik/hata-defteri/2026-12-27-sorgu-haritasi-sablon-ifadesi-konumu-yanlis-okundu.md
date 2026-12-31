<!-- bolum: Ürün ve iş mantığı -->
### Şablon ifadesi bulunduğu konuma göre okunmadı: çarpmanın ardındaki makro sütun listesi sanıldı, tablolar düştü
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/jinja.js` (yerlestir), `web/js/parser.js` (metricSources)
**Ne oldu:** `x * {{ makro }} * 1.0` yazımında tablolar ve birleşim, Databricks ölçü görünümünde `source: |` altındaki SELECT'in tabloları kayboldu; ikincisi sessizdi.
**Kök neden:** "Tamamlanmış değer mi" sorusu yalnız son karaktere (`*`) bakıyordu; seçim yıldızı ile çarpma ayrılmıyordu. YAML kaynağı tek satırlık tablo adı varsayılıyordu, başka biçim bildirilmiyordu.
**Nasıl yakalandı:** Üçüncü sürüm yarışında daha önce görülmemiş gerçek dosyalar taranırken.
**Düzeltme:** sorgu-haritasi #77: ifade işlenen, işleç, ad parçası ya da yan tümce olarak konumundan okunur; ölçü görünümünün bütün kaynak biçimleri okunur, okunamayan söylenir.
**Kural:** Yer tutucuyu değiştiren kod, konum × ifade biçimi çarpımıyla üretilen girdide denenir; tanınan bir yapının okunamayan içeriği bildirilir.
**Koruma:** sorgu-haritasi `tests/yaris-kalanlari.test.mjs`: "dbt: şablon ifadesi hiçbir konumda deyimi bozmaz", "Databricks ölçü görünümü" (CI'da `cd mcp && npm test`). ortak: yok: ayrıştırıcıya özgü.
**Türdeş:** `{% %}` ve `{# #}` ile bölünen adlar, bitişik `${a}_${b}` değişkenleri.
**Anahtar:** dbt, jinja, metric view, yaml, sessiz kayıp
