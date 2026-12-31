<!-- bolum: Güvenlik ve gizlilik -->
### Girdide zaten duran köşesiz AD_1 geri açmada kişi adına çevrildi
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (reserve, BARE_TOKEN, geri açma)
**Ne oldu:** `SELECT AD_1 FROM MUSTERI` gibi sütun adı taşıyan metin maskelenip geri açılınca sütun adı gizli kişinin adına dönüşüyordu (sirdas-tesvik-2-02).
**Kök neden:** Yeni etiket adı seçilirken yalnız köşeli `[AD_1]` ayrılmış sayılıyordu; geri açma ise yapay zekânın köşesini düşürdüğü etiketi de açtığı için girdideki aynı söz etiket sanılıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): SQL ve pandas parçaları maskelenip geri açıldı, özgün metinle karşılaştırıldı.
**Düzeltme:** sirdas #70: girdideki köşesiz etiket benzeri söz yeni etikete verilmez; ad önceden verilmişse söz anahtara yazılır ve geri açma ona dokunmaz.
**Kural:** Yer tutucu üreten araç, girdide aynı biçimde duran her sözü (süssüz hâliyle de) önceden ayırır; gidiş dönüş testi kod ve sorgu metniyle de yapılır.
**Koruma:** sirdas `test/ikinci-tur.test.js` (CI: `npm test`). ortak: yok: etiket biçimi Sırdaş’a özgü.
**Türdeş:** Tablo, metin, Word ve JSON/XML yolları aynı `reserve` işlevine geçirildi.
**Anahtar:** sırdaş, etiket, köşesiz, geri açma, sütun adı, SQL
