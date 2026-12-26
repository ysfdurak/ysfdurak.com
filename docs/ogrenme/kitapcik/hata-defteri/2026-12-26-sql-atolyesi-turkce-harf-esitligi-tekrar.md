<!-- bolum: Ürün ve iş mantığı -->
### SQL Atölyesi Türkçe harfli metni SQL Server gibi karşılaştırmıyordu (tekrar)
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** SQL Atölyesi · `motor.js`: `=`, `IN`, `BETWEEN`, `ORDER BY`, `DISTINCT`, `MIN`/`MAX`, `UNION`/`INTERSECT`/`EXCEPT`
**Ne oldu:** `Paket = N'YILLIK'` SQL Server'da “Yıllık” satırlarını da getirir, uygulama getirmiyordu. Sıralamada “Üç Aylık”, “YILLIK”tan sonra geliyordu. Birleştirilmiş sorguda da sütun başlıkları ilk sorgudan değil sonuncudan alınıyordu.
**Kök neden:** SQLite'ın harf duyarsız karşılaştırması yalnız İngilizce harfleri tanır. Bir gün önce aynı neden GROUP BY'da bulunmuş, yalnız orada düzeltilmişti.
**Nasıl yakalandı:** İleri bölümlerin 487 sorgusu gerçek SQL Server 2019'da çalıştırılıp uygulamanın sonucuyla karşılaştırıldı; motorun kendi kayıtlı sonuçlarına bakan testler bunu göremiyordu.
**Düzeltme:** Metin tarafları Türkçe alfabeye göre üretilen bir anahtara çevrilip öyle karşılaştırılıyor ve sıralanıyor. Ardından ı/I, i/İ, ç, ğ, ö, ş, ü, â ve sondaki boşluk için yazılan ek sorgular da sunucuyla aynı çıktı.
**Kural:** Aynı kök neden bir işlemde bulunduysa düzeltme o işlemle sınırlı kalmaz; aynı veriyi karşılaştıran bütün işlemler (eşitlik, sıralama, tekilleştirme, küme işlemleri) aynı gün denenir.
**Koruma:** Gizli sql-atolyesi deposunda kayıtlı 1.805 sorgu sonucu, içlerinde Türkçe harf sorguları da var; Cloudflare derleme komutunda (npm test) her yayından önce karşılaştırılır.
**Türdeş:** Kesit SQL'e bakıldı: harmanlama orada seçilebilir bir ayar, ayrı motor kullanıyor.
**Anahtar:** SQL Atölyesi, harmanlama, Turkish_CI_AS, ı, İ, ORDER BY, UNION, tekrar
