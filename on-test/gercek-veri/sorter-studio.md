# Sorter Studio: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **Sürüm:** v7 · **Depo:** ysfdurak/sorter-studio

Dış dosya indirilmedi; yayımlanmış dört ölçü kullanıldı: Politecnico di Milano satır süresi, Pallite tekstil toplama hızı, PLG tilt-tray (7.200 parça/saat), BEUMER Witt-Gruppe (günde 180.000 parça, 10 besleme noktası).
**Bulunan:** Dört ölçü de modelle uyumlu. Sınama sırasında dört hata çıktı ve düzeltildi: günlük hacmin vardiyayla iki kez çarpılması, çeşit sayısının girilene uymaması, kalabalık partinin göze sığmaması, kapatma döngüsünde ezilen sayaç.
**Açık kalan:** Tedarikçi fiyatı doğrulanamadı; tek bir tesisin tam günü denenmedi.
**Büyük veri (24 Aralık 2026, #3 dalı):** Windows-1254 CSV ile 120.000, 500.000 ve 1.000.000 satır (uydurma; ürün ve mağaza dağılımı eşit değil). Satır sayısı, toplam adet, ürün ve mağaza sayısı üçünde de bağımsız sayımla aynı. Okuma 1,4 / 8 / 17 saniye, çökme yok. 500.000 ve üstü saklanmıyor, ekranda yazıyor. 420 mağaza 400 göz sınırını aştığı için bütün adaylar nedeni yazılarak elendi. **Denenmedi:** bu boyutta tasarımın sonuna kadar gidilmedi.
