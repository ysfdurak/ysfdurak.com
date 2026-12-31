<!-- bolum: Sunucu, yük ve yayın -->
### Sınırı kaldırılan Excel çıktısı 100.000 etikette sunucuyu düşürdü
**Etiket:** proje=nabiz · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** nabiz, server/servis.js (disaEtiketler, olgunluk), server/store.js
**Ne oldu:** 20.000 satır sınırı kaldırılınca etiketler.csv ve olgunluk 320 MB'lık kapta (yığın 208 MB) 100.000 etikette "heap out of memory" ile süreci düşürdü.
**Kök neden:** Sınır kaldırılırken bütün satırlar diziye, dosya tek metne alınıyordu; bellek kap ayarıyla ölçülmemişti.
**Nasıl yakalandı:** Zor veri turu, ikinci tur (27 Aralık 2026): 100.000 etiketli veritabanı, kabın yığın ayarıyla açılan sunucu, VmHWM.
**Düzeltme:** nabiz #103: önce kimlikler, sonra 500'lük sayfalar akışa yazılır; olgunluk GROUP BY ile sayılır. Tepe 148 MB. İlk yazımda sayfa sorgusu alan dizinini tarıyor ve süreyi 12 kat uzatıyordu; kimlik dizinine çevrildi. Altıncı turda bulundu: hızlı istemcide drain aynı turda geldiği için sıra başka isteklere verilmiyor, 5 eşzamanlı aktarmada /healthz 44,7 sn bekliyordu; her parçada `setImmediate` ile 1,2 sn (Arıza Defteri'nde de).
**Kural:** Üst sınır kaldırılan her okuma akışla ya da veritabanında hesapla yapılır ve kabın gerçek bellek ayarıyla ölçülür (K2).
**Koruma:** nabiz `tests/zor-veri-27.test.js` (npm test): dosya akışla gider, bir parça en çok 500 satırdır, her parçada sıra verilir. Bellek sınırı CI'da ölçülmez: ortak: yok: ölçüm makineye bağlı.
**Türdeş:** Özet açık etiketlerin yalnız sayılan alanlarını okur (176 → 135 MB). Sabah özeti açık etiketleri hâlâ satır olarak okur; Arıza Defteri aynı turda ele alındı.
**Anahtar:** bellek, heap, csv, akış, sayfa, sınırsız, mem_limit
