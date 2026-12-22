<!-- bolum: Ürün ve iş mantığı -->
### ABD'den gelen CSV hücre hücre okunduğu için sessizce yanlış sayıldı
**Etiket:** proje=ShiftFlow, otopano, kiyas, emanet, termin-olasiligi, destek-merkezi · tarih=2026-12-22 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Dosya okuyan altı proje, içe aktarma (22 Aralık 2026)
**Ne oldu:** ShiftFlow'da 533 gerçek CSV'nin 638 sütunu pandas'tan farklı okundu: "1,234" 1,234 oldu; "1/2/2024" 1 Şubat, bir alt satırdaki "1/25/2024" 25 Ocak sayıldı. Otopano ABD'nin aylık listesini (1/1, 2/1 … 12/1) on iki gün sandı. Destek Merkezi ayın ilk 12 gününü reddetti.
**Kök neden:** Karar her hücre için ayrı veriliyordu. Hücre iki türlü okunabilir; sütunun bütünü çoğu zaman tek türlü okunur.
**Nasıl yakalandı:** Gerçek CSV'ler bağımsız okuyucuyla (pandas) karşılaştırılınca. Türkçe örneklerle yapılan testler yeşildi.
**Düzeltme:** Ondalık ayraç ve gün/ay sırası sütundaki kesin hücrelerden bulunur; kanıt yoksa dosyanın öbür sütununa, sonra arayüz diline bakılır (ShiftFlow #55: 638 → 2 sütun; otopano #10, kiyas #41, emanet #83, termin-olasiligi #53, destek-merkezi #72).
**Kural:** İki türlü okunabilen değer tek başına yorumlanmaz; sütunun kanıtı aranır, yoksa kullanıcıya söylenir.
**Koruma:** `kiyas/tests/abd-tarih.test.mjs`, `otopano/html/test/ingilizce.js`, `destek-merkezi/tests/ingilizce-gercek.test.mjs`, her PR'da.
**Türdeş:** Dosya okuyan bütün projelerde arandı. Zimmet, Nabız, Arıza Defteri ve Kalkan yalnız kendi şablonunu okuyor, orada çıkmadı.
**Anahtar:** CSV, ABD, ay gün, binlik, ondalık, sütun, içe aktarma
