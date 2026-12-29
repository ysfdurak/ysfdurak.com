<!-- bolum: Ürün ve iş mantığı -->
### "Kesin farkı düzelt" karışık türlü barkodda eşleşen 50.141 satırı bozdu
**Etiket:** proje=otopano · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** otopano `excel/src/Otoformul.vba` ve `html/src/fx.js` (düzeltilecek tarafın seçimi)
**Ne oldu:** 100.000 satırda barkodun yarısı sayı, yarısı metindi. Program metin olan listeyi sayıya çevirdi: eşleşmeyen 49.859 satır eşleşti, eşleşen 50.141 satır eşleşmez oldu. İşlem 2-3 dakika sürdü.
**Kök neden:** Düzeltilecek taraf yalnız eşleşmeyen satırlara bakılarak seçiliyordu; şu an eşleşenlere etkisi hesaplanmıyordu.
**Nasıl yakalandı:** Gerçek Excel denemesi, karışık türlü büyük kurgusal kitap.
**Düzeltme:** otopano #35: listedeki değer bir satırla eşleşiyorsa liste değişmez, karışık olan taraf düzelir; hesaplama yazarken elle moda alınır (50 saniyenin altı).
**Kural:** Toplu düzeltme, düzelttiği kadar bozduğunu da sayar; şu an doğru olanı bozan düzeltme "kesin" sayılmaz.
**Koruma:** otopano `html/test/eslesme/karisik.json` (12 durum; `html/test/eslesme.js` ve `excel/test/ar/eslesme.py`, CI: `derleme.yml`).
**Türdeş:** Kullanıcının hücresini toplu düzelten başka proje yok. ShiftFlow (Eşleştir) ve Kıyas karşılaştırır; karışık türlü barkodla ayrıca denenmedi.
**Anahtar:** eşleşme, karışık tür, barkod, net kazanç, DÜŞEYARA
