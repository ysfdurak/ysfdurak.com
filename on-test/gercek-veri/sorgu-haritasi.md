# Sorgu Haritası: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** sorgu-haritasi #55

**Kaynak:** sqlfluff ve sqlglot projelerinin 2.605 SQL ifadesi, sekiz diyalekt.
**Bağımsız doğru:** sqlglot ayrıştırıcısı.
**Bulunan:** 99 sorguda tablo, bildirim verilmeden haritadan düşüyordu; struct alanı yanlış sütuna bağlanıyordu. Düzeltildi, aynı tablo kümesi 2.431 → 2.543.
**Açık kalan:** kalan 62 ifade nadir söz dizimi.
**İngilizce ve masaüstü (22 Aralık 2026):** 25 gerçek SQL dosyası İngilizcede temiz.
**Büyük veri (23 Aralık 2026):** 8.000 deyim, 2.000 CTE, 50.000 satırlık VALUES, 2.000 dosyalık proje. Uzun koşul zinciri betiği düşürüyor, büyük VALUES 15 saniye sürüyordu; düzeltildi (#61).
**Geniş sınama (30 Aralık 2026, #91):** 38.841 SQL örneği, sekiz lehçe, dört düzey (sqlfluff örnekleri, Kaggle Learn ve LeetCode dersleri, örnek veritabanları ve belgeler, üretimdeki dbt ve bakım betikleri). Bir parçası okunamayan 3.124 → 632; kalan uyarıların hepsi okunmadı, lehçe ve kural başına rastgele örnek okundu. Okunan tablolar 6.107 sorguda sqlglot ile %99,2 aynı. Ayrıntı: sorgu-haritasi `docs/DESTEK_MATRISI.md`.
