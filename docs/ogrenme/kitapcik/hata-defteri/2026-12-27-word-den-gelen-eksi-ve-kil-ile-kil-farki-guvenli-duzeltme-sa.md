<!-- bolum: Ürün ve iş mantığı -->
### Word'den gelen eksi ve KIL ile KİL farkı "güvenli düzeltme" sayıldı
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/fx.js`, `excel/src/Otoformul.vba`
**Ne oldu:** 2.000 çiftte 142 eksi değer artıya "güvenli" diye çevrilecekti; KİL listedeki KIL'e düzeltilecekti.
**Kök neden:** İlk düzeltme yalnız klavyedeki tireyi ve U+2212'yi tanıyordu; harf farkı ayrı sınanmamıştı.
**Nasıl yakalandı:** Zor veri turu, ikinci tur (27 Aralık 2026): 26 anahtar yazımı x 7 liste yazımı.
**Düzeltme:** otopano #34: bütün tireler, çift işaret ve köşeli ayraç; yalnız I/İ farkı "kontrol et".
**Kural:** İşaret tanıyan kural Word, PDF ve Excel'in ürettiği bütün tireleri tanır (K3).
**Koruma:** otopano `html/test/eslesme.js` ve `excel/test/ar/eslesme.py` (ortak 49 durum, CI) ortak: yok: kural bu ürünün eşleşme ve okuma koduna özgü.
**Türdeş:** Noktalama ve baştaki sıfır dalları da denetlendi. LibreOffice düzeneği modül metni sınırında (yaklaşık 64 bin) sessizce yanlış sonuç veriyor, sonra çöküyor.
**Anahtar:** eksi, kısa çizgi, uzun çizgi, I İ, güvenli düzeltme
