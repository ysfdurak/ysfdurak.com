# Kıyas: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** kiyas #34, #35, #37, #39, #40

| Kaynak | Dosya | Depoya kondu mu |
|---|---|---|
| Excel iş kitapları (#35) | 606 (1.086 sayfa) | Hayır |
| Enron iş kitapları, eski `.xls` (SheetJS/enron_xls, CC0) | 300 + 70 çift | Hayır, kişisel bilgi var |
| Kamu birim fiyat cetveli, istatistik yayını, satın alma kitabı, sağlık ve güvenlik listeleri | 11 çift | Hayır |
| ÇEM cetveli 2013, 2025, 2026; HUD kira tablosu FY2025, FY2026; ABD gümrük tarifesi 2026 | 4 çift | Hayır |

**Bağımsız doğru:** 5 çiftte pandas/openpyxl ile ayrı hesap, 300 dosyada cevabı bilinen değişiklik (bir satır silindi, bir hücre değişti).
**Bulunan:** 300 satırı aşan ön bölümden sonra başlık, sayfa başı tekrarı, "Sıra No"nun anahtar olması, `101.1` ile `101.10`, `20260315` tarihi, toplanan kod sütunları, "Totals" ve bölge toplamı, anahtarsız tabloda silinen satır (191 dosyanın 133'ünde doğruydu, şimdi hepsinde), eski `.xls`. Hepsi düzeltildi; örnekler `kiyas/tests/gercek-dosya.test.mjs` ve `gercek-veri.test.mjs` içinde, liste `kiyas/docs/GERCEK_DOSYA_TESTLERI.md`.
**Büyük sürüm değişimi (0.3.1):** cevabı bilinen 216 ağır değişimde (Türkçe ve İngilizce) doğru sonuç 137'den 216'ya çıktı; 4 gerçek yıllık çift pandas hesabıyla aynı.
**Sonraki sürümler (0.4.0, 0.5.0):** sütun türü 284 gerçek iş kitabında denendi; filtre HUD tablosunda, fiyat/miktar ayrımı 120 dosyada ayrı hesapla aynı çıktı. Gerçek çiftlerde bir çökme bulundu, yayından önce düzeltildi.
**Açık kalan:** 70 MB'lık iki dosya yaklaşık 2 dakika sürüyor.
**İngilizce ve masaüstü (22 Aralık 2026):** 25 gerçek dosya çifti İngilizcede temiz. ABD tarihli CSV ile Excel karşılaştırması düzeltildi (#41).
**Aylar ekranı (0.6.0, kiyas #43):** 795 kalemlik gerçek listeye yerleştirilen 826 sıçramanın 825'i bulundu; Dünya Bankası aylık emtia fiyatlarında Mart 2022'nin sıçramaları (ayçiçek yağı, kömür, nikel) öne çıktı. Canlıda örnek veriyle denendi.
**Büyük veri (23 Aralık 2026):** 84.711 ve 254.133 satır karşılaştırıldı: silinen, eklenen, değişen 1.500'er kayıt tam bulundu, toplamlar aynı, satırlar karışıkken de. Süre 20 saniye, hata yok.
