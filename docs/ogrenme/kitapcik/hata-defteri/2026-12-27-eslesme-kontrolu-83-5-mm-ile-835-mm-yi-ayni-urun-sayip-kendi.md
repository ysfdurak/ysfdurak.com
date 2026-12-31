<!-- bolum: Ürün ve iş mantığı -->
### Eşleşme kontrolü "83,5 mm" ile "835 mm"yi aynı ürün sayıp kendiliğinden birleştirdi
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/fx.js` (`classifyMis`), `excel/src/Otoformul.vba` (`ClassifyOne`)
**Ne oldu:** Yalnız işareti farklı olan başka ürünler (`83,5 mm` ile `835 mm`, `6/9"` ile `69"`, `C++` ile `C`) "güvenli düzeltme" oldu; toplamlar yanlış çıkardı.
**Kök neden:** Karşılaştırma harf ve rakam dışındaki her işareti atıyordu; zararlı işaretler tek tek sonradan ekleniyordu.
**Nasıl yakalandı:** Zor veri turu, altıncı tur denetimi (27 Aralık 2026): 1.200 kadar bilinen farklı ürün çifti.
**Düzeltme:** otopano #35: yalnız sayılan zararsız işaretler (boşluk, tire, nokta, tırnak) atılır; geri kalan her işaret iki yanda aynı yerde olmalı.
**Kural:** Normalleştirmede atılacak işaretler sayılır, atılmayacaklar değil; tanınmayan işaret farkı "aynı" demek için neden olmaz (K3).
**Koruma:** otopano `html/test/eslesme.js` ve `excel/test/ar/eslesme.py` (ortak 58 durum, CI) ortak: yok: kural bu ürünün eşleşme ve okuma koduna özgü.
**Türdeş:** Baştaki sıfır kuralında da vardı (`8,05` ile `8,5`), düzeltildi.
**Anahtar:** ondalık virgül, kesir, inç, noktalama farkı, güvenli düzeltme, ISTANBUL
