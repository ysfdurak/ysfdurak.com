<!-- bolum: Ürün ve iş mantığı -->
### Cevap denetimi görevin istediği basamaktan kabaydı: korelasyon 1 doğru sayıldı
**Etiket:** proje=kesit-sql · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-sql `index.html` › norm, compare
**Ne oldu:** 3 basamak isteyen görevde 2 basamaklı cevap (1, doğrusu 0,995) "Doğru" aldı. İlk düzeltmede bir basamak fazla yazılan doğru cevap reddedildi; yayına çıkmadan giderildi.
**Kök neden:** Karşılaştırma duyarlılığı her görevde 2 basamaktı. Düzeltmede cevap iki kez yuvarlanıyordu (4, sonra 3 basamak).
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-sql#118 ve kesit-sql#117: çözümün ROUND basamağı ve beklenen sütunun basamağına göre, yuvarlama payıyla karşılaştırılır.
**Kural:** Cevap denetiminin duyarlılığı görevin istediğinden kaba olamaz. Yuvarlanmış iki değer yeniden yuvarlanarak değil, payla karşılaştırılır. Testte bir basamak az reddedilir, bir basamak fazla kabul edilir.
**Koruma:** `kesit-sql/tests/sekme_sinav_test.py`
**Türdeş:** yok: öğrencinin sorgu sonucunu basamağa göre karşılaştıran denetim Kesit SQL'in kendi kodunda; öteki eğitim projelerinin denetimi ayrı koddur
**Anahtar:** ROUND, korelasyon, 0,995, basamak, cevap denetimi, yuvarlama payı
