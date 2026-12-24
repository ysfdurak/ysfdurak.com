<!-- bolum: Ürün ve iş mantığı -->
### Birbirinden farklı aylar grafikte aynı sayı yazıyordu
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, Özet › aylık grafik ve kartlar (`html/src/ozet.js`, `ozxl.js`) (24 Aralık 2026)
**Ne oldu:** 1.028.137 "1 Mn", 1.147.155 "1,1 Mn"; üç ayrı ay "1,3 Mn" yazıyordu. Yönetici farkı okuyamıyordu.
**Kök neden:** Kısaltma her zaman tek ondalıktı; milyonlarda bir ondalık 100 bin demektir.
**Nasıl yakalandı:** Portföy denetiminde grafik etiketleri gerçek değerlerle karşılaştırıldı.
**Düzeltme:** Aynı grafikte iki farklı değer aynı yazıya düşüyorsa özetin bütün milyonları iki ondalıkla yazılır (kart, cümle, grafik, inen Excel). Ayırt ediliyorsa tek ondalık kalır.
**Kural:** Kısaltılmış sayı, yan yana durduğu değerlerden ayırt edilebilmeli.
**Koruma:** `html/test/tarih_ve_etiket.js` (TR ve EN).
**Türdeş:** Eklentinin özeti (`Otooz.vba › OzTxtC`, `OzFN`) hâlâ tek ondalık; değiştirilmedi, kullanıcı kararı.
**Anahtar:** milyon, ondalık, etiket, yuvarlama, grafik
