<!-- bolum: Ürün ve iş mantığı -->
### Adında büyük Türkçe harf olan tabloda sütun türü okunmadı
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`pgAd`, `tableCols`)
**Ne oldu:** `Çalışan` tablosunda `baslangic + gun` 2029 verdi, doğrusu 2 Mart 2024. Tırnaklı `"Ücret"` sütunu için de 'column does not exist' çıktı.
**Kök neden:** Ad JavaScript `toLowerCase` ile küçültülüyordu; SQLite yalnız A-Z harflerinde büyük küçük ayırmaz, `çalışan` adıyla tabloyu bulamadı.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): öğrencinin kendi tablosuyla yazılan sorgular gerçek PostgreSQL 16.16 ile karşılaştırıldı (Çalışan, Ödünç, Şube_Üretim).
**Düzeltme:** kesit-sql #104: ad yalnız A-Z için küçültülür; sütun denetimi adı olduğu gibi sorar.
**Kural:** Bir veritabanına ad sorulurken ad, o veritabanının kendi büyük küçük harf kuralıyla küçültülür; dilin genel küçültmesi kullanılmaz.
**Koruma:** kesit-sql `tests/pg-tarih-tur.cjs` (`progress-quality.yml`: `node tests/pg-tarih-tur.cjs`)
**Türdeş:** `toLowerCase` ile PRAGMA sorgusu kurulan iki yer bulundu, ikisi de düzeltildi.
**Anahtar:** Türkçe harf, toLowerCase, PRAGMA, tablo adı, Çalışan
