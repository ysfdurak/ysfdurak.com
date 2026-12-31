<!-- bolum: Ürün ve iş mantığı -->
### Noktalı kod sütunu, tek kodun sıfırı düşünce sayı okundu ve hiçbir satır eşleşmedi
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/data.js` (looksNumeric, parseNum, buildColumn), `excel/src/Otopano.vba` (LooksNumeric, ParseNum, ConvertColumn)
**Ne oldu:** `Hesap`, `Material` başlıklı sütunda `150.6.19.177` 150619177 okundu; uyarı yoktu. 50 gündelik setin 13'ünde 113.303 satır listeye bağlanmadı. `14..75` 1475, `4.5.6,7` 456,7 oldu.
**Kök neden:** Birden çok ayraçlı her yazı sayı kabul ediliyordu; öbeklerin üç haneli olduğuna bakılmıyordu. Kod olduğu yalnız bütün değerler aynı uzunluktaysa anlaşılıyordu.
**Nasıl yakalandı:** Üçüncü yarış (27 Aralık 2026): beklenen birleşme üreticinin kaydından, hepsi kendi koduyla.
**Düzeltme:** otopano #35: çok ayraçlı yazı yalnız geçerli binlikse sayı; uymayan noktalı değer taşıyan noktalı sütun kod; sayı sütunundaki bozuk yazım boş sayılıp satırıyla yazılıyor; hepsi üçlü öbekliyse tür seçiminin yanında not.
**Kural:** Ayraçları silip sayıya çevirmeden önce öbekleri denetle. Sütunun türü tek bir bozuk değerle sessizce değişmez.
**Koruma:** otopano `html/test/eslesme.js` ve `excel/test/ar/eslesme.py` (ortak `sayi_yazimi.json`, `kod_sutunu.json`; CI) ortak: yok: kural bu ürünün eşleşme ve okuma koduna özgü.
**Türdeş:** 27 Aralık 2026 taraması: Kıyas, ShiftFlow, Bütçe Sapma, Kesit İstatistik, Teşvik, Sırdaş (sütun okuması) ve ortak CSV şablonunda yok. Sırdaş'ın serbest metin okumasında `4.5.6,7` 456,7 olarak var. Hepsi üçlü öbekli kod (`150.100.200`) hepsinde sayı okunuyor.
**Anahtar:** nokta, binlik, hesap kodu, malzeme kodu, sütun türü
