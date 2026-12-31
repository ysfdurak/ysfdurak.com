<!-- bolum: Ürün ve iş mantığı -->
### Yapıştırılmış virgüllü tabloda ad tek etikette birleşti, sütun kaydı
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (tagsFor, piece)
**Ne oldu:** "Soyad,Ad,Birim" tablosu metin olarak yapıştırılınca "Koç,Elif Su,Depo" satırı `[AD_1],Depo` oldu; yapay zekâ kaymış satır gördü, geri açılan dosyada sütun eksildi. 155 virgüllü girdinin main'de 82'si, ters ad düzeltmesinden sonra 131'i bozuldu (sirdas-5-01).
**Kök neden:** "Soyad, Ad" yazılışı virgülüyle birlikte tek değer sayılıyordu. Virgülün cümlede ayraç, tabloda sütun sınırı olduğu düşünülmemişti; ters ad kuralı genişleyince bozulma da arttı.
**Nasıl yakalandı:** Zor veri turu, beşinci tur (27 Aralık 2026): denetçi satır başına sütun sayısını girdi, maskeli metin ve geri açılmış metinde karşılaştırdı.
**Düzeltme:** sirdas #71: soyadı ve ad ayrı etiketlenir, aradaki ayraç yerinde kalır, her parça kendi yazılışına döner.
**Kural:** Metnin bir parçasını değiştiren araç, parçanın içindeki virgül, sekme ve satır sonunu yutmaz; test satır başına ayraç sayısını girdiyle karşılaştırır.
**Koruma:** sirdas `test/virgullu-tablo.test.js` (CI: `npm test`). ortak: yok: etiketleme yalnız Sırdaş'ta var.
**Türdeş:** Sekmeli metinde aynı kayma vardı (162 girdide 79), birlikte düzeldi; noktalı virgülde yoktu.
**Anahtar:** sırdaş, virgül, CSV, sütun kayması, ters ad, geri açma, SON, ILK
