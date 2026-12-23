<!-- bolum: Ürün ve iş mantığı -->
### Büyük dosyada grafik çizilmiyordu: diziyi yaymak yığını taşırdı
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano medyan, eğilim çizgisi, yoğunluk eğrisi; Sorgu Haritası uzun OR ve UNION zinciri (23 Aralık 2026)
**Ne oldu:** 254.133 satırlık gerçek satışta üç grafik türü ve iki dönüştürme aracı hiç çalışmadı. Sorgu Haritası'nda 2.400'den uzun koşul zinciri betikteki öteki deyimleri de okunmaz yaptı.
**Kök neden:** `Math.max(...dizi)` ve `push(...dizi)` her elemanı ayrı bağımsız değişken yapar; 125-130 bin elemandan sonra çağrı yığını taşar. Zincirde aynı sonucu soldan iç içe ağacı özyinelemeyle gezmek verdi. Testlerin en büyük dosyası bu sayının altındaydı.
**Nasıl yakalandı:** Kullanıcı "yük testi mantığıyla öteki projeleri de zorla" dedi; bütün grafik türleri ve araçlar büyük dosyayla tek tek çalıştırıldı.
**Düzeltme:** Döngülü `enBuyuk`, `enKucuk`, `hepsiniEkle` (otopano #21); 1.500 halkayı aşan deyim atlanıp bildirilir (sorgu-haritasi #61).
**Kural:** Satır sayısı kadar büyüyebilen dizi `...` ile yayılmaz. Dosya okuyan ürünün testinde en az 150 bin satırlık bir dosya bulunur.
**Koruma:** `otopano/html/test/buyuk_veri.js` (150 bin satır, bütün grafik önerileri, 114 araç) ve `sorgu-haritasi/tests/buyuk-sorgu.test.mjs`, her PR'da. Tarama kuralı yazılmadı: yayma çoğu yerde birkaç elemanlı dizide ve doğru, kural yüzlerce yanlış uyarı verirdi.
**Türdeş:** Bütün depolar tarandı. Kesit Excel motoru 125 bin satırdan sonra aynı hatayı verir ama oraya dosya yüklenemiyor, dersler birkaç yüz satır. Kıyas 254 bin satırda denendi, temiz. Ortak içe aktarma paketini kullananlarda sınır 100 bin satır.
**Anahtar:** Maximum call stack size exceeded, Math.max, spread, yığın, büyük dosya, Otopano, Sorgu Haritası
