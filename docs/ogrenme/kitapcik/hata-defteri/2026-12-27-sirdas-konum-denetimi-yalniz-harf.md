<!-- bolum: Güvenlik ve gizlilik -->
### Sızıntı testi yalnız harfe baktı, açıkta kalan rakam ve @ testten geçerdi
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sirdas, `test/acikta-parca.test.js`
**Ne oldu:** Etiketler arasındaki boşluk yanlış alarm vermesin diye denetim yalnız harfe indirildi. Rakam, telefon parçası, @ ve kesme açıkta kalsa test yeşil kalırdı; dört bilinçli hata (M2, M3, M9, M10) da bütün testlerden geçti (sirdas-4-05).
**Kök neden:** Koşul, dışarıda bırakılacak tek şey (boşluk) yerine içeride kalacak tek şey (harf) ile yazıldı; üretici de yalnız ad ürettiği için fark görünmedi.
**Nasıl yakalandı:** Zor veri turu, dördüncü tur (27 Aralık 2026): denetçi kodu bilerek bozup testlerin kırmızıya dönüp dönmediğine baktı.
**Düzeltme:** sirdas #71: koşul `\S`; üreticiye telefon, sayı, e-posta, kod ve kesmeli ad eklendi; dört bilinçli hatanın her birine test yazıldı.
**Kural:** Bir testin koşulu daraltılınca, dışarıda kalan her tür için bilinçli bir hata denenir; test kırmızıya dönmüyorsa koşul fazla daralmıştır.
**Koruma:** sirdas `test/acikta-parca.test.js`, `test/ters-ad.test.js` (CI: `npm test`). ortak: yok: her projenin denetim koşulu kendine özgü.
**Türdeş:** `test/ucuncu-tur.test.js` bütün çıktıyı karşılaştırıyor, aynı açık orada yok.
**Anahtar:** sırdaş, test gücü, bilinçli hata, mutasyon, konum denetimi, rakam
