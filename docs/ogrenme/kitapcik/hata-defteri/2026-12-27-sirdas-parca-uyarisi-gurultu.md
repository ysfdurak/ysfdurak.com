<!-- bolum: Arayüz -->
### Sızıntıyı kapatan "ad parçası" uyarısı temiz listede yüzlerce kez çıktı, haklı olanı gömdü
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sirdas, src/core.js (pieceLog), src/app.js, eklenti/eklenti.js, mcp/islemler.mjs
**Ne oldu:** 300 satırlık temiz müşteri listesinde uyarı 0 → 783, 2.000 satırda 3.942; %4'ü haklıydı, 200'de kesilen listede 171 haklıdan 7'si görünüyordu.
**Kök neden:** Düzeltme yalnız kendi testiyle sınandı; eklenen uyarının gerçekçi temiz veride kaç kez çıktığı ölçülmedi. Uyarı, sözcüğün sahibinin o satırda olup olmadığına bakmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): ikinci tur denetçisinin açık temsilci sütunlu müşteri listesiyle, haklı uyarıyı üreticinin satır türünden sayarak.
**Düzeltme:** sirdas #70: parça yalnız sahibi aynı satırda gizliyken sayılır; ötekiler sözcük başına tek özet; ekranda tek satır, ayrıntı kapalı ve kesilmeden (783 → 37, 3.942 → 245; haklıların hepsi listede).
**Kural:** Yeni uyarı eklenince temiz ve gerçekçi veride kaç kez çıktığı sayılır; uyarı listesi kesiliyorsa haklı olan önce gelir ve toplam yazar (K2).
**Koruma:** sirdas `test/ikinci-tur.test.js` (CI'da `npm test`); ortak: yok: yanlış alarm sayımı projeye özgü üretici ister.
**Türdeş:** maskBook, maskText, maskTexts, JSON/XML denetimi: dördünde aynı ayrım uygulandı.
**Anahtar:** uyarı gürültüsü, yanlış alarm, ad parçası, pieceSum, 200 sınırı
