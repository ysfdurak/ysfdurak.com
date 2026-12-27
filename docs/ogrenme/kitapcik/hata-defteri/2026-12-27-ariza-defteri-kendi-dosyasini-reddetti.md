<!-- bolum: Ürün ve iş mantığı -->
### Bozuk CSV düzeltmesi, uygulamanın kendi dışa aktardığı dosyayı reddetti
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, server/csv-denetim.js (kaldırıldı), server/dosya-oku.js
**Ne oldu:** Açıklamasında satır sonu olan 9 kayıtlık dışa aktarma geri alınamadı (400). Ana dal aynı dosyayı alıyordu ama satır sonlarını boşluğa çeviriyordu. İlk denenen düzeltmede de sağlam 43 kısa dosyanın 12'si "ortadan alan eksik" diye reddedildi.
**Kök neden:** "Çok satırlı hücre kapanmayan tırnaktan ayırt edilemez" varsayımı; düzeltme yalnız bozuk dosyayla sınanmıştı.
**Nasıl yakalandı:** Zor veri turu, ikinci tur: dışa aktar, boş kuruma geri al; 300 sağlam dosyayla ana dal karşılaştırması.
**Düzeltme:** ariza-defteri #77: ortak şablon 2.1.0; hücre içinde satır sonu geçerli, yalnız kuşkulu satır onay ister; eksik alan uyarıyla okunur.
**Kural:** Okumayı katılaştıran her düzeltme, uygulamanın kendi çıktısını aynen geri alabildiğini ve sağlam dosyada ret olmadığını sınar.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (npm test): gidiş dönüş (11 zor metin, TR ve EN) ve sağlam kısa dosya · ortak: `sablonlar/ice-aktarma/vakalar.json` (bütün dillerde aynı vakalar).
**Türdeş:** Geçmiş, üretim ve tanım dosyaları tek kapıdan geçiyor.
**Anahtar:** CSV, çok satırlı hücre, gidiş dönüş, dışa aktarma, yanlış ret
