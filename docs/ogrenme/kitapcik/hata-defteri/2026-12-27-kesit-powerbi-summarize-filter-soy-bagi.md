<!-- bolum: Ürün ve iş mantığı -->
### SUMMARIZE(FILTER(…)) grup sütununu adıyla arayıp yanlış tablodan aldı
**Etiket:** proje=kesit-powerbi · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** kesit-powerbi, `app/dax.js` (`FN.SUMMARIZE`, `groupBase`)
**Ne oldu:** `CALCULATE(COUNTROWS(Urunler), SUMMARIZE(FILTER(Satislar, Kanal = Web), Urunler[UrunNo]))` 40 verdi, doğrusu 37. Ek sütunlu yazımda grup yerine genel toplam geldi: 1.346.189,85, doğrusu 510.773.
**Kök neden:** Süzülmüş model tablosu, sütunları yalnız adıyla bilinen sanal tablo gibi işleniyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): denetçinin 69 ifadesi pandas ile karşılaştırıldı.
**Düzeltme:** kesit-powerbi #114: süzülmüş tabloda grup sütunu ilişkiyle kendi tablosundan okunur, ek sütun grubun satırlarında hesaplanır.
**Kural:** Sütun, adıyla değil tablo ve ad çiftiyle eşlenir; aynı adlı anahtar sütunlar (UrunNo) test verisinde mutlaka bulunur.
**Koruma:** kesit-powerbi `tests/genis_tablo_test.py` (`progress-quality.yml`: `python3 tests/genis_tablo_test.py`)
**Türdeş:** CALCULATETABLE, TOPN ve değişkendeki süzülmüş tablo aynı yoldan geçiyor, üçü de denendi.
**Anahtar:** dax, summarize, filter, soy bağı, lineage
