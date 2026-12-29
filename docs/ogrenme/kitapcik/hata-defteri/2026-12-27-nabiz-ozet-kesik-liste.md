<!-- bolum: Ürün ve iş mantığı -->
### Yönetici özeti dönem etiketini ve kapanma süresini 20.000'de kesilmiş listeden hesapladı
**Etiket:** proje=nabiz · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** nabiz, server/servis.js (ozet), server/store.js (ETIKET_AZAMI)
**Ne oldu:** 30 günde 30.063 etiket varken özet kırmızı 7.882, beyaz 12.118 (toplam tam 20.000) gösterdi; doğrusu 10.979 ve 19.084. Ortalama kapanma 32,4 / 34,4 sa çıktı (doğrusu 32,2 / 34,7). Yanıtta kesildiğini söyleyen alan yoktu.
**Kök neden:** Özet, sınırlı liste sorgusunun sonucunu sayıyordu. NB-09 (24 Aralık 2026) düzeltmesi sınırı kaldırmamış, 2.000'den 20.000'e çekmişti; koruma testi 2.500 etiketle yazıldığı için yeni sınırın bir üstü hiç denenmedi.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 30.063 ve 25.000 etiketli alanla, aynı SQLite dosyasında COUNT ve AVG bağımsız hesabıyla.
**Düzeltme:** nabiz #103: dönem sayısı ve kapanma ortalaması veritabanında hesaplanıyor (etiketDonemOzeti); açık etiket, sabah özeti, olgunluk, yerel duruş ve kontrol okumaları sınırsız.
**Kural:** K2: özet (sayı, ortalama) kesilmiş listeden hesaplanmaz, veritabanında sayılır; bir sınırı büyütmek düzeltme değildir, koruma testi sınır + 1 kayıtla yazılır.
**Koruma:** nabiz `tests/zor-veri-27.test.js` (CI'da `npm test`)
**Türdeş:** Depoda LIMIT, AZAMI ve slice(0 taraması: açık etiket sayıları, sabah özeti, olgunluk, duruşlar (1.000), kontroller (100.000 ve 5.000) aynı PR'da sınırsız yapıldı. Ekran listesi ve MCP zaten toplam/kesildi ile söylüyor.
**Anahtar:** sessiz sınır, LIMIT, özet, COUNT, AVG, NB-09, ETIKET_AZAMI, K2
