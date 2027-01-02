<!-- bolum: Ürün ve iş mantığı -->
### Aralık çelişkisi sınır değerde yanlış uyarı verdi
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `web/js/is-hatasi.js` (`clash`), yayından önce
**Ne oldu:** `x = 0 && x < 4` için "hiçbir zaman sağlanmaz" uyarısı çıktı; koşul x = 0 iken sağlanır.
**Kök neden:** İki aralığın ortak ucu tek noktaya inince, ucun dahil olup olmadığı o uca ait olmayan aralıktan da okunuyordu.
**Nasıl yakalandı:** Kural 76 binden çok gerçek ölçüde koşulup çıkan bulgular tek tek okunurken.
**Düzeltme:** Ortak nokta iki aralıkta da gerçekten var mı diye sorulur.
**Kural:** Yeni uyarı kuralı yayınlanmadan binlerce dokunulmamış dosyada koşulur ve bulgular gözle okunur; yalnız yerleştirilmiş hatayla sınamak yanlış uyarıyı göstermez.
**Koruma:** `tests/is-hatasi.test.mjs` → "Koşul mantığı: uç değerler, ters yazım…" (eşit uç, dahil ve hariç sınırlar).
**Türdeş:** Sorgu Haritası'nın aynı denetimi altı sınır yazımıyla koşuldu, hepsi doğru.
**Anahtar:** aralık, sınır, uç değer, çelişki, yanlış uyarı, Measure Sieve
