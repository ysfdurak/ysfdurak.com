<!-- bolum: Ürün ve iş mantığı -->
### Bağımsız referans tablosu da aynı yanlışı taşıyordu (RULA)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** `index.html` › `RULA_A`, `tools/e2e/referans.mjs`
**Ne oldu:** RULA Tablo A'da bir hücre 4 yerine 3 yazılmıştı; tekrarlı paketleme 7 yerine 6 çıkıyordu. 20.000 duruşluk karşılaştırma testi farkı 0 gösteriyordu.
**Kök neden:** Referans tablo uygulamadakiyle aynı elden çıkmıştı ve aynı yanlışı taşıyordu. Test bilek dönüşünü hiç denemiyordu.
**Nasıl yakalandı:** Portföy denetiminde tablo iki yayımlanmış çalışma kâğıdıyla hücre hücre karşılaştırıldı.
**Düzeltme:** Hücre iki yerde düzeltildi, test bilek dönüşünü ve orta hattı da deniyor (durus-ergonomi PR #87).
**Kural:** Referans, koddan kopyalanmaz; yayımlanmış kaynaktan yazılır ve en az bir örnek elle hesaplanır. Rastgele test bütün girdileri dener.
**Koruma:** `tools/e2e/puan-karsilastir.mjs` içindeki elle hesaplanmış örnek, her PR'da.
**Türdeş:** Sitedeki RULA geçen sayfalarda puan tablosu taranmadı.
**Anahtar:** RULA, referans tablo, bağımsız test, ergonomi
