<!-- bolum: Ürün ve iş mantığı -->
### 7 / 2 || ' koli' yazımında metin sessizce kayboldu
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`ifadeler`)
**Ne oldu:** PostgreSQL kipi 3 gösterdi, doğrusu "3 koli"; Oracle kipinde `no + 2 || '. sefer'` 3 çıktı.
**Kök neden:** SQLite'ta `||` aritmetikten önce, PostgreSQL'de sonra gelir; `2 || ' koli'` önce birleşip sayıya çevriliyordu.
**Nasıl yakalandı:** Tur 5 bağımsız denetimi; 34 sorgu gerçek PostgreSQL 16.16, 10 sorgu gerçek Oracle 23 ile.
**Düzeltme:** kesit-sql #104 ve #105: aritmetik parça ayraç içine alınır.
**Kural:** Bir dili başka motora çeviren araçta işlem önceliği tablosu iki taraf için karşılaştırılır; fark olan her çift için sorgu yazılır.
**Koruma:** kesit-sql `tests/gerileme-kumesi.cjs` (`progress-quality.yml`), "birlestirme" kümesi
**Türdeş:** Oracle'da `||` ile + aynı öncelikte, soldan sağadır; ayrı kural yazıldı ve gerçek Oracle ile sınandı.
**Anahtar:** birleştirme, öncelik, ||, metin kaybı
