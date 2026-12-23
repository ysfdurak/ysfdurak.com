<!-- bolum: Belge ve içerik doğruluğu -->
### Şıklar karıştırılıyor sanılıyordu, doğru cevap düzenli dönüyordu
**Etiket:** proje=kesit-istatistik · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Kesit İstatistik `docs/app.js` › `optionsFor`, vaka ve ilk adım ekranları (23 Aralık 2026)
**Ne oldu:** Üç şık ders sırasına göre kaydırılıyordu. Doğru cevap C, B, A, C, B, A diye dönüyordu; iki soru çözen örüntüyü görebilirdi.
**Kök neden:** Kaydırma, karıştırma sayıldı. Denetim yalnız şıkların metnine bakıyordu, ekrandaki yerine bakmıyordu.
**Nasıl yakalandı:** "Sürekli sabit şık" geri bildirimi üzerine yedi uygulamanın ekran sırası tek tek okundu.
**Düzeltme:** Sıra, sorunun metninden türeyen `sikSirasi` ile belirleniyor. Aynı soru her açılışta aynı düzende, sorular arasında örüntü yok.
**Kural:** Doğru cevabın ekrandaki yeri de ölçülür: her yer şansa yakın oranda düşer, düzenli tekrar olmaz.
**Koruma:** `kesit-istatistik/tests/soru-denetimi.cjs` yer dağılımını ve art arda tekrarı her PR'da denetler.
**Türdeş:** Kesit SQL, Power BI, Python, Excel, Aday ve İngilizce Atölyesi ekranda gerçekten karıştırıyor; kodları okundu, düzeltme gerekmedi.
**Anahtar:** şık sırası, karıştırma, kaydırma, doğru cevabın yeri, örüntü, Kesit İstatistik
