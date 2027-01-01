<!-- bolum: Sunucu, yük ve yayın -->
### Düzeltme yalnız üretilen dosyaya yazıldı, sonraki derleme geri alacaktı
**Etiket:** proje=kesit-python · tarih=2027-01-01 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-python kaynak dalı, `app.js` ve `kaynak/app.js`
**Ne oldu:** build.py koşunca kökteki app.js eski hâline dönüyordu. Yayına çıkmadan bulundu.
**Kök neden:** Kök app.js'in `kaynak/` altından kopyalandığı gözden kaçtı; manifest denetimi iki kopyayı karşılaştırmıyordu.
**Nasıl yakalandı:** Düzeltmeyi yazmayan ikinci göz, yayına çıkmadan buldu.
**Düzeltme:** kesit-python#102 ve kesit-python#101: değişiklik `kaynak/app.js` dosyasına taşındı; derleme çıktısı commit ile aynı.
**Kural:** Üretilen dosya depoda duruyorsa CI derleyip farkın boş olduğunu denetler.
**Koruma:** kesit-python kaynak dalı progress-quality iş akışı, "Kökteki dosyalar kaynak/ derlemesiyle aynı" adımı
**Türdeş:** yok: çalışan sayfa kodunun iki kopyasını kökte ve `kaynak/` altında tutan tek proje Kesit Python; Kesit SQL ve Power BI kaynak dalında tek kopya tutar
**Anahtar:** üretilen dosya, kaynak/app.js, build.py, derleme farkı, geri alındı
