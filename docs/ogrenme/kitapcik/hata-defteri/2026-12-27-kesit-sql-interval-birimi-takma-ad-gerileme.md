<!-- bolum: Ürün ve iş mantığı -->
### Tarih düzeltmesi, tarih + INTERVAL '3' DAY sonucunu sessizce boşalttı ve iki denetimden kaçtı
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`revPgTur`), PostgreSQL ve Oracle kipi
**Ne oldu:** `SELECT order_date + INTERVAL '3' DAY FROM orders` yayındaki sürümde doğruydu; birleşmemiş PR 103 (PostgreSQL) ve PR 105 (Oracle) dallarında bütün sütun NULL oldu, ileti çıkmadı. Yayına çıkmadan yakalandı.
**Kök neden:** SELECT öğesinin son sözcüğü takma ad sanılıyordu; DAY hem aralığın birimi hem takma ad olarak iki kez yazıldı (`dateadd_('dayday', …)`), işlev tanımadığı birime NULL döndürdü.
**Nasıl yakalandı:** Tur 5 bağımsız denetimi, uygulamanın kendi `orders` tablosunda birimi tırnak dışında yazan sorguyla. Önceki iki denetim neden kaçırdı: (1) taban karşılaştırması ders çözümleriyle yapılıyordu ve hiçbir çözüm bu yazımı SELECT öğesinin sonunda kullanmıyor; (2) yeni sorgular düzeltilen konudan (tarih ± sayı) seçilmişti, önceden doğru çalışan komşu yazımlar listelenmemişti; (3) yazım denendiğinde hep `TO_CHAR(…)` içindeydi, takma ad kuralı orada çalışmıyordu.
**Düzeltme:** kesit-sql #103: birim takma ad sayılmaz; bir ifade kendi sınırının dışını okursa çeviri bırakılır. #104 ve #105 üstüne taşındı.
**Kural:** Bir çeviri kuralı değişince o sözdiziminin bütün yazımları, sorgudaki bütün yerlerle (takma adsız son öğe, takma ad, parantez, işlev, WHERE, CTE) çarpılarak tabanla karşılaştırılır; tabanda doğru olan sonuç dalda bozulamaz.
**Koruma:** kesit-sql `tests/gerileme-kumesi.cjs` (`progress-quality.yml`: `node tests/gerileme-kumesi.cjs`), 1.292 sorgu; beklenen değerler gerçek PostgreSQL ve gerçek Oracle'dan. Oracle değerleri `oracle-denetim.yml` içinde yeniden doğrulanır; çözüm karşılaştırması artık farkta kırmızıdır (`ora_fark_kontrol.py`).
**Türdeş:** MySQL, BigQuery, SQL Server ve SQLite kiplerinde 136 INTERVAL ve tarih sorgusu tabanla aynı.
**Anahtar:** interval, takma ad, alias, NULL, gerileme, regresyon, taban karşılaştırması
