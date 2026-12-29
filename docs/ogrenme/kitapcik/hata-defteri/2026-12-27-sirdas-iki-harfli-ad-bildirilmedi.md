<!-- bolum: Güvenlik ve gizlilik -->
### İki harfli ad sözcüğü açıkta kaldı, uyarı listesine girmedi
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (makeFinder)
**Ne oldu:** `Su Tan` gizliyken notta tek başına duran `Su` açıkta kalıyor, hiçbir yerde söylenmiyordu (sirdas-tesvik-2-05).
**Kök neden:** Ad parçası araması gürültü olmasın diye 3 harf ve üstüyle sınırlanmıştı; Su, Er, Öz gibi gerçek adlar dışarıda kaldı.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): kısa adlı ve kısa soyadlı kişilerle.
**Düzeltme:** sirdas #70: iki harfli sözcük, büyük harfle ve eksiz yazılmışsa bildirilir; `su istedi`, `Erken`, `Erin` bildirilmez.
**Kural:** Uzunluk sınırı koyan ad kuralı gerçek kısa adlarla (Su, Er, Öz, Can) denenir; sınır yerine yazılış koşulu aranır.
**Koruma:** sirdas `test/ikinci-tur.test.js` (CI: `npm test`). ortak: yok: ad arama yalnız Sırdaş’ta var.
**Türdeş:** Üç harfli adlar zaten bildiriliyordu.
**Anahtar:** sırdaş, kısa ad, iki harfli, Su, Er, uyarı
