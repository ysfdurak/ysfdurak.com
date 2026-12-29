<!-- bolum: Ürün ve iş mantığı -->
### Anahtar tahmini üç turda üç ayrı yanlış üretti, her seferinde sessiz kaldı
**Etiket:** proje=kiyas · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kiyas, `web/js/core.js` pickKey, contest, keyRival; `web/js/i18n.js` keyLine
**Ne oldu:** Kalemi tanımayan kural düzeltildi, sonra zaman damgası, sonra solda duran "Teslimat" anahtar oldu; stok listesinde 125 yerine 16 değişen satır göründü, uyarı çıkmadı.
**Kök neden:** Belirsiz bir tahmine her seferinde yeni ad kuralı eklendi; ikinci adayın başka sonuç verdiği kullanıcıya söylenmedi.
**Nasıl yakalandı:** Üçüncü yarış ve tuzak başlık sondası (27 Aralık 2026).
**Düzeltme:** kiyas #54: adaylar kararlılık puanıyla yarışır; hangi sütunlarla eşleştirildiği ve ikinci adayla kaç satırın değişeceği tek satırda yazar, Değiştir düğmesi ve hatırlama var.
**Kural:** Kesin olamayan otomatik seçim gösterilir, tek tıkla değiştirilir ve hatırlanır; ikinci aday başka sonuç veriyorsa farkı sayıyla söylenir. İkinci kez aynı yerde yanlış çıkınca yeni kural eklemek yerine bu yapılır.
**Koruma:** kiyas `tests/anahtar-satiri.test.mjs` (`npm test`); ortak: yok: seçim ekranları projeye özgü
**Türdeş:** Kıyas'ta sayı yazımı ve ölçü türü zaten soruluyor; sayfa eşleme ve sütun eşleme ayar panelinde gösteriliyor.
**Anahtar:** otomatik seçim, tahmin, anahtar, ikinci aday, sessiz yanlış, hatırlama
