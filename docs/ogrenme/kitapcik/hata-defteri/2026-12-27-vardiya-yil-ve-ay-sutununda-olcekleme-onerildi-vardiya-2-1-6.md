<!-- bolum: Ürün ve iş mantığı -->
### Vardiya, yıl ve ay sütununda ölçekleme önerildi: vardiya 2 → 1,62
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sirdas `src/core.js` `suggestAction` (web, JSON/XML alanları, MCP `onerilen_islem`); eklentide uyarı yoktu
**Ne oldu:** Vardiya, Yıl, Ay, Hafta, Gün, Saat, Sıra, Kat, Hat sütunu seçilince "katsayıyla ölçekle" öneriliyordu. Vardiya 2 yerine 1,62, yıl 2025 yerine 1640,25 gidiyordu. Geri açınca doğru dönüyordu, ama yapay zekâ anlamsız sayıyla çalışıyordu.
**Kök neden:** Öneri "sayıların çoğu sayıysa ölçü" diyordu. Ölçü olmayan sayılardan yalnız kod başlıkları (No, Kod, ID) ve ardışık numaralar ayrılıyordu.
**Nasıl yakalandı:** Kural listesi hazırlanırken öneri işlevine küçük sütunlar verilip sonuç okundu.
**Düzeltme:** `olcekleme-sinif-sutunu` dalı, sürüm 1.4.0. `classColumn`: başlığın son sözcüğü türü söyler, değerlerin en az %95'i o türün aralığında tam sayı olmalı (yıl 1900-2100, ay 1-12 ya da 202601). "Vardiya Süresi", "İzin Günü", "Yıl Toplamı", altında 412 yazan "Vardiya" ölçüdür.
**Kural:** Sayı yazılı sütun ölçü sayılmadan önce başlığa ve değere birlikte bakılır; tek başına başlık ya da tek başına değer yetmez.
**Koruma:** `test/sinif-sutunu.test.js` (sınıf ve ölçü listeleri, TR/EN), `mcp/sizinti.test.mjs`, `test/tarayici/duman_test.py`, `test/eklenti/iki_bolme_test.py`; hepsi CI'da koşar. ortak: yok: karar bu ürünün öneri kuralına özgü.
**Yolda bulunan:** `test/acik-kalan.test.js` M6 testi ana dalda da 19.502 katsayının 97'sinde boşuna kırılıyordu: rastgele katsayıyla çarpılan tutarın içindeki "777"yi sızıntı sayıyordu. Artık bütün sayı aranıyor, 19.502 katsayıda kırılan 1 (1,2: 412.345 × 1,2 gerçekten 494.814 eder). İlk düzeltme virgülü de sayının parçası sayıp testi körleştirmişti; gizlemeyi kapatarak denenince görüldü, düzeltildi.
**Türdeş:** Otopano ve öteki tablo okuyan projelerde vardiya ya da yıl sütununun toplanıp toplanmadığına bakılmadı. Sırdaş'ta yüzde işareti olmayan oran ("Doluluk" 0,80) ve yalnız "Sipariş" başlıklı numara hâlâ ölçekleniyor.
**Anahtar:** suggestAction, classColumn, ölçekleme, vardiya, yıl, sınıf sütunu, takvim
