<!-- bolum: Arayüz -->
### Özet düzeltmesi testte vardı, gerçek veride ve gerçek Excel'de görünmüyordu (tekrar)
**Etiket:** proje=otopano, butce-sapmasi-rapor-otomasyonu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano 1.1.2 "Ciro (TL) / Adet" kartı, Bütçe Sapma'nın Power Query özeti (24 Aralık 2026)
**Ne oldu:** Adet başına ciro kartı kuruşlu tutarda hiç çıkmıyordu; aynı gün "düzeltildi" denmişti. Power Query özetinde eşik aşan kalem yokken yazı "Önemlilik eşiğini aşan kale" diye yarım kalıyordu.
**Kök neden:** Oran kuralı ana ölçünün tam sayı olmasını istiyordu ve test verisinin cirosu tam sayıydı. Yandaki hücre boş görünse de formüllüydü; Excel taşan metni böyle bir hücrenin üstüne yazmaz.
**Nasıl yakalandı:** Birleştirmeden sonra üç dosya gerçek Excel'de, kuruşlu 9.852 satırlık satış verisi ve tek ay seçimiyle açıldı.
**Düzeltme:** Otopano #31: tam sayı koşulu para tutarında aranmıyor. Bütçe #77: metin, sağı gerçekten boş olan başlık satırına alındı.
**Kural:** Para ölçüsüne dokunan kural kuruşlu tutarla denenir. Formülle yazılan uzun metnin sağındaki hücre boş olmalı; boş metin döndüren formül boş sayılmaz.
**Koruma:** `otopano/html/test/ozet_gorunum.js` (kuruşlu tutar) ve `butce-sapmasi-rapor-otomasyonu/python/tests/test_grafik_yerlesimi.py` (eşik metninin sağı boş, iki dilde).
**Türdeş:** Otopano'da web ve eklenti birlikte düzeltildi. Bütçe'nin Python raporu ve makrosu sabit değer yazdığı için etkilenmiyor; makroda gerçek Excel'de tam okundu.
**Anahtar:** kuruşlu tutar, yarım metin, taşan metin, gerçek Excel, yönetici özeti
