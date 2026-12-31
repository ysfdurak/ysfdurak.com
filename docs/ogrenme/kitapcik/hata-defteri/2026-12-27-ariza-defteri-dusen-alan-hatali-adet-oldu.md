<!-- bolum: Ürün ve iş mantığı -->
### Alanı düşmüş satırda planlı süre hatalı adet diye yazıldı
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, `server/dosya-oku.js`
**Ne oldu:** "Hatalı" alanı düşen satır ve tırnağın yuttuğu satır yazılıyordu; aynı genel uyarı 19 sağlam dosyada da çıktığı için ayırt edilemiyordu.
**Kök neden:** Her kısa satır aynı kabul ediliyordu.
**Nasıl yakalandı:** Yarış (27 Aralık 2026): bozuk kümede 8 dosya iki sürümde de yanlıştı.
**Düzeltme:** ariza-defteri #77: kanıt varsa (öteki satırlarda hep dolu sütun, ayraç düzeni, sayı aralığı, hücrede yutulmuş satır) onay istenir; kanıt yoksa uyarı çıkmaz.
**Kural:** Her dosyada çıkan uyarı uyarı değildir; kuşku kanıta bağlanır.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (`npm test`) · ortak: yok: okuma ve yazma kapısı projenin kendi akışında.
**Türdeş:** Nabız'da kısa satır notu yalnız sonuç değişebilecekse çıkar.
**Anahtar:** kısa satır, kayma, tırnak, gereksiz uyarı
