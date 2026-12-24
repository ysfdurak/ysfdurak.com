<!-- bolum: Belge ve içerik doğruluğu -->
### 2,6 katlık bakım aralığı değişimine "biraz" deniyordu
**Etiket:** proje=nabiz-analiz,nabiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz-analiz · `analiz/guvenilirlik.py` `en_iyi_aralik()` (24 Aralık 2026)
**Ne oldu:** 30 günden 79 güne öneride gerekçe "aralık biraz uzatılınca toplam duruş azalıyor" diyordu; kademeli geçiş notu yalnız üst sınırda çıkıyordu.
**Kök neden:** Cümle sabitti, büyüklüğü hesaptan almıyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: sayı ile cümle yan yana okundu.
**Düzeltme:** Gerekçe gün ve kat yazar; her uzatma önerisi kademeli geçiş ve emniyet muayenesi notunu taşır. Nabız'ın İngilizce kataloğu da eklendi.
**Kural:** Büyüklük anlatan sözcük (biraz, çok, az) sabit yazılmaz, sayı yazılır.
**Koruma:** nabiz-analiz `tests/test_denetim_24.py`; nabiz `tests/denetim-24.test.js` (çeviri)
**Türdeş:** nabiz Bakım ekranı özeti ve A3 cümlesi: ikisi de emniyet notunu taşıyor.
**Anahtar:** bakım aralığı, uzatma, gerekçe, kademeli
