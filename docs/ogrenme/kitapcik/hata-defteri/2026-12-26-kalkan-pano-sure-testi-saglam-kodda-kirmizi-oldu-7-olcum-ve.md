<!-- bolum: Sunucu, yük ve yayın -->
### Kalkan: pano süre testi sağlam kodda kırmızı oldu; 7 ölçüm ve 4 kat sınır CI gürültüsüne dar geldi
**Etiket:** proje=kalkan · tarih=2026-12-26 · ciddiyet=dusuk · bulan=ci-test · uygulanir=vps
**Nerede:** kalkan › `tests/buyuk-veri.test.js` › "pano süresi bildirim sayısıyla büyümez (600 → 24 bin bildirim)"
**Ne oldu:** 0.8.2 ana dala girdiğinde `test` işi kırmızı bitti: "pano 600 bildirimde 0.95 ms, 24 binde 4.22 ms". Aynı commit PR'da yeşildi, sürüm pano koduna dokunmuyordu, kurum kiti ve canlı sürüm sorunsuzdu. Ana dal yaklaşık yarım saat kırmızı göründü.
**Kök neden:** Test iki süreyi oranlıyor (24 bin / 600 bildirim) ve 4 katı geçerse kırmızı oluyor. Süreler 1 ms dolayında; her biri yalnız 7 ölçümün en küçüğüydü. Paylaşılan CI makinesinde tek bir ölçüm dizisi yavaş kalınca oran 4,4'e çıktı. Yerelde sağlam kodun oranı ~2,4: sınır ile gerçek değer arasındaki pay, makinenin gürültüsünden küçüktü.
**Nasıl yakalandı:** Sürüm birleştirildikten sonra beş deponun ana dal denetimlerine bakılırken (`commits/main/check-runs`); iş günlüğünde hata satırı okundu.
**Düzeltme:** kalkan#84 (Sıradaki sürüm): ölçüm 25 tekrarın en küçüğü, sınır 6 kat. Sınır yerelde iki yönde denendi: dizinler yerindeyken oran ~2,4 (yeşil), liste dizinleri silinince ~10 (kırmızı, 0,69 → 6,87 ms).
**Kural:** Süre oranlayan testte sınır, sağlam ve bozuk durumun ölçülen oranlarının arasına konur ve ikisi de test yazılırken ölçülüp yanına yazılır. Milisaniye altı süreler birkaç ölçümle karşılaştırılmaz. Sürümden sonra ana dalın denetimleri de okunur; PR'ın yeşil olması yetmez.
**Koruma:** kalkan › `tests/buyuk-veri.test.js` (her PR'da `test` işi; sınırın gerekçesi satırın üstünde yazılı). Aynı dosyadaki sorgu planı testi (`EXPLAIN QUERY PLAN`) süreye bağlı olmadan tam taramayı yakalıyor. ortak: yok: süre oranı sınayan başka test yok (aşağıda).
**Türdeş:** Portföyde `performance.now` ile süre sınayan testler arandı: Destek Merkezi `tests/buyuk-puantaj.test.mjs` ve Sorgu Haritası `tests/buyuk-sorgu.test.mjs` 5 sn'lik mutlak sınır kullanıyor (yerel süre ~0,3 sn), oran yok. Başka örnek bulunmadı.
**Anahtar:** süre testi, oynak test, flaky, CI gürültüsü, performance.now, oran sınırı, ana dalda kırmızı, kalkan, pano
