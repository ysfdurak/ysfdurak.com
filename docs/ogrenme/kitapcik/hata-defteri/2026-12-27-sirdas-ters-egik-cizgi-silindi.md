<!-- bolum: Güvenlik ve gizlilik -->
### Etiketin önündeki ters eğik çizgi geri açmada silindi, dosya yolu bozuldu
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (geri açma, BRACKET)
**Ne oldu:** `C:\Users\Ali Yılmaz\Belgeler` maskelenip geri açılınca `C:\UsersAli Yılmaz\Belgeler` oluyordu; `HOLDING\Ayşe Demir` de aynı (sirdas-tesvik-2-03).
**Kök neden:** Markdown kaçışı `\[AD_1\]` temizlenirken yalnız baştaki çizgiye bakılıyordu; yolun parçası olan çizgi de kaçış sanılıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): Windows yolu ve etki alanı adı taşıyan metinle, geri açılan metin özgünüyle bayt bayt karşılaştırıldı.
**Düzeltme:** sirdas #70: çizgi ancak kapanışta da varsa kaçış sayılır; yoksa yerinde kalır.
**Kural:** Kaçış karakteri ancak iki ucu da kaçışlıysa temizlenir; geri dönüştürme testinde dosya yolu örneği bulunur.
**Koruma:** sirdas `test/ikinci-tur.test.js` (CI: `npm test`). ortak: yok: geri açma yalnız Sırdaş’ta var.
**Türdeş:** Çok etiketli köşe (`[AD_1, AD_2]`) kolunda çizgi zaten korunuyordu.
**Anahtar:** sırdaş, ters eğik çizgi, dosya yolu, markdown, geri açma
