<!-- bolum: Ürün ve iş mantığı -->
### Eşleşme kontrolü eksi işaretli anahtarı listedeki artı sayıya güvenli düzeltme saydı
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/fx.js` (noktalama farkı kuralı) ve `excel/src/Otoformul.vba`
**Ne oldu:** Metin `-250`, `(250)`, `250-` ve `-123` anahtarları listedeki 250 ve 123'e "Noktalama farkı" nedeniyle güvenli (kendiliğinden düzeltilecek) sayıldı; iki motor da aynıydı. Aynı değer gerçek sayı -250 olunca ikisi de "Listede yok" diyordu.
**Kök neden:** Noktalama kuralı harf ve rakam dışı her işareti atıyordu; eksi ve muhasebe parantezi de noktalama sayılıyor, güvenli olmama koşulları (rakam kesim yeri, ondalık, iki aday) işareti kapsamıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): depodakinden ayrı tohumla üretilmiş 11 durum, 689 anahtar; tarayıcı ve eklenti (LibreOffice) aynı dosyayla koştu, tek sapma ikisinde de buydu.
**Düzeltme:** otopano #34: bir taraf eksi yazılmış sayıysa (`-250`, `−250`, `250-`, `(250)`) öbürü değilse öneri güvenli sayılmıyor (web `signNeg`, eklenti `SignNeg`).
**Kural:** K3: anahtarda işaret ya da üs asla "güvenli düzeltme" değildir; `-123` ile `123` ayrı değerlerdir.
**Koruma:** otopano `html/test/eslesme/durumlar.json` ortak durumları: `html/test/eslesme.js` (CI: `derleme.yml`) ve `excel/test/ar/eslesme.py` (CI: `derleme.yml`, eklenti işi). ortak: yok: kural bu projenin eşleşme sözlüğüne özgü.
**Türdeş:** Noktalama dışındaki kurallar (baştaki sıfır, kod parçası, telefon) yalnız rakam ya da harf-rakam öbekleriyle çalışıyor; eksi işaretli değer oralara girmiyor (yeni durumlar "Noktalama farkı" nedeniyle çıkıyor). `+45` değeri değiştirmediği için güvenli kaldı.
**Anahtar:** eşleşme kontrolü, noktalama farkı, eksi işareti, parantez, muhasebe yazımı, güvenli düzeltme, K3, signNeg
