<!-- bolum: Belge ve içerik doğruluğu -->
### SELECT INTO ile alınan kopyaya birincil anahtar konamıyordu
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** SQL + Power BI Kitapçığı ve SQL Atölyesi, Bölüm 59 (artımlı yükleme), hedef tablonun kurulumu
**Ne oldu:** Kurulum `Msg 8111: Cannot define PRIMARY KEY constraint on nullable column` ile durdu. Yükleme kaydı tablosu da aynı parçada olduğu için kurulmadı; bölümün yükleme yordamı çalışmadı.
**Kök neden:** IDENTITY kopyaya geçmesin diye anahtar `CAST(GirisID AS INT)` ile alınmıştı. Sütun ifadeye dönünce NULL kabul eder hâle gelir, SQL Server da böyle bir sütuna birincil anahtar koymaz.
**Nasıl yakalandı:** Kitapçığın 427 örneği ve kurulum kodları gerçek SQL Server 2019'da çalıştırılıp yazılı beklenen sonuçla karşılaştırıldı.
**Düzeltme:** `ISNULL(CAST(GirisID AS INT), 0)`. Konu anlatımına nedeni de yazıldı. İkinci koşuda kurulum ve bölümün bütün örnekleri beklenen sonucu verdi.
**Kural:** Anahtar olacak sütun SELECT INTO'da bir ifadeden geliyorsa ISNULL ile sarılır. Kurulum kodunun beklenen sonucu elle yazılmaz, sunucudan alınır.
**Koruma:** Otomatik değil: gerçek SQL Server gerekiyor ve yalnız kullanıcının bilgisayarında var. ortak: yok: kitapçık bir depoda durmuyor.
**Türdeş:** Aynı kalıp kitapçığın öteki bölümlerinde arandı; Bölüm 40–44 zaten ISNULL kullanıyor.
**Anahtar:** SQL Server, SELECT INTO, IDENTITY, CAST, ISNULL, PRIMARY KEY, Msg 8111
