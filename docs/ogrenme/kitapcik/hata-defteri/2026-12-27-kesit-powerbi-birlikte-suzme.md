<!-- bolum: Ürün ve iş mantığı -->
### Düzeltmenin testi yanlış sayıyı bekledi: tablo filtresi boyutları ayrı ayrı süzdü
**Etiket:** proje=kesit-powerbi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-powerbi, `app/dax.js` (`tableToFilter`, `visible`), `tests/genis_tablo_test.py`
**Ne oldu:** `CALCULATE(SUM(Hedefler[Hedef]), Satislar)` 318.200 yerine 871.900 verdi. `CALCULATE([Toplam Satış], FILTER(CROSSJOIN(kategori, ay), …))` 722.135 yerine genel toplamı (1.346.189,85) verdi.
**Kök neden:** Filtre her boyuta ayrı küme olarak uygulanıyordu (kategori kümesi x gün kümesi). Testin beklediği değer de aynı mantıkla yazılmıştı, bu yüzden yeşildi.
**Nasıl yakalandı:** Zor veri turu, ikinci tur (27 Aralık 2026): pandas ile (Kategori, Tarih) çiftinden birleştirme.
**Düzeltme:** kesit-powerbi #113: filtre parçaları ortak bir grupla bağlanır, satırlar birleşim olarak süzülür (`jointFilter`); test elle toplanan 34 satırla yeniden yazıldı.
**Kural:** Beklenen değer, kodla aynı mantığı ikinci kez yazarak bulunmaz; kuraldan elle, adım adım hesaplanır ve hesap testin yanına yazılır.
**Koruma:** kesit-powerbi `tests/genis_tablo_test.py` (CI: progress-quality.yml) · ortak: yok: taklit motor bu projeye özgü.
**Türdeş:** Birden çok tabloya yayılan sanal tablo filtresinde aynı hata vardı, aynı PR'da düzeltildi. Ders metinlerinde ve cevaplarda yanlış sayı bulunmadı.
**Anahtar:** dax, tablo filtresi, genişletilmiş tablo, çapraz çarpım, crossjoin, test beklentisi
