<!-- bolum: Ürün ve iş mantığı -->
### PostgreSQL kipi TO_DATE ile 30 Şubat'ı 1 Mart yaptı, tarih - 1.5 işlemini kabul etti
**Etiket:** proje=kesit-sql · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** kesit-sql, `dialect.js` (`TO_DATE`, `TO_CHAR`, `EXTRACT`)
**Ne oldu:** `TO_DATE('2024-02-30','YYYY-MM-DD')` 2024-03-01, `TO_CHAR(tarih,'ID')` I5, `EXTRACT(HOUR FROM (zaman - tarih))` boş, `tarih - 1.5` tarih verdi; gerçek sunucu hata, 4 ve 23 veriyor.
**Kök neden:** Taklit işlevler geçerli girdiye göre yazılmıştı; hata vermesi gereken girdi denenmemişti.
**Nasıl yakalandı:** Zor veri turu, ikinci tur (27 Aralık 2026): gerçek PostgreSQL 16.16 ile yan yana.
**Düzeltme:** kesit-sql #103: `pgto_date_`, `ID` ve `IDDD` kalıpları, türü bilinen aralıktan `EXTRACT`, tarih ± ondalık için PostgreSQL iletisi.
**Kural:** Taklit bir motor, gerçeğin reddettiği girdiyi de reddetmeli; testte hata beklenen örnek bulunur.
**Koruma:** kesit-sql `tests/pg-tarih-tur.cjs` (CI: progress-quality.yml)
**Türdeş:** 1.858 çözüm PostgreSQL kipinde önce ve sonra koşuldu: yeni hata 0.
**Anahtar:** postgresql, to_date, to_char, ID, extract, numeric
