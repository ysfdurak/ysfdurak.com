<!-- bolum: Ürün ve iş mantığı -->
### Kıyas anahtarı sütun adına bakarak seçti, satırlar ilgisiz satırlarla eşlendi
**Etiket:** proje=kiyas · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kiyas `web/js/core.js` (`byContent`, `contest`)
**Ne oldu:** Kalemi silinip yeniden numaralanan siparişte satırlar başka ürünlerle eşlendi; sipariş × durum özetinde 600 tablonun 600'ü yanlıştı. Her onarım turu yeni bir açık bıraktı: adı değişen ürün, kodu düzeltilen parti, bedenli sipariş, "İş Emri" başlığı.
**Kök neden:** Anahtar ada ve benzersizliğe bakılarak seçiliyordu. İlk onarımlar her açık için sabit öncelik kuralı ekledi; kural çoğaldıkça başka tablo türü bozuldu.
**Nasıl yakalandı:** Eski ve yeni sürümün yarışında yalnız eskinin doğru bildiği dosyalar sayılarak; yapan ve ölçen ayrı ajanlardı, her denetçi kendi üreticisini yazdı.
**Düzeltme:** kiyas #57 (0.7.0): aday anahtarlar satırların geri kalan içeriğiyle yarışır. Eşi kopan satırların geri kalanı tutuyorsa sütun kimlik değil değişen bilgidir.
**Kural:** Tahmin eden kuralda yeni istisna eklemeden önce ortak ölçü aranır. Onarım turuna baştan durma sınırı konur; kalan türler sıklığıyla yazılıp kullanıcıya sorulur.
**Koruma:** kiyas `tests/anahtar-icerik.test.mjs` (CI). ortak: yok: anahtar tahmini yalnız Kıyas'ta var.
**Denetimin bulduğu:** 8.598 uydurma dosyanın 36'sında eski sürümlerden biri doğru, yeni yanlış; 23'ü uyarısız (çoğu sicil numarası değişen bordro). Sürüm notunda yazılı. Aylık puantajda başlık satırı bütün sürümlerde yanlış bulunuyor.
**Türdeş:** Otopano'nun eşleştirmesi listedeki kodla yapılır, satır anahtarı tahmin etmez.
**Anahtar:** anahtar, eşleştirme, kalem, yeniden numaralama, lot, varyant, bordro, içerik
