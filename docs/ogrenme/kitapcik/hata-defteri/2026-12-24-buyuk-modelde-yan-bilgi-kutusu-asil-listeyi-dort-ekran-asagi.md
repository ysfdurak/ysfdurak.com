<!-- bolum: Arayüz -->
### Büyük modelde yan bilgi kutusu asıl listeyi dört ekran aşağı itti
**Etiket:** proje=measure-sieve · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/app.js` (`renderTop`) (24 Aralık 2026)
**Ne oldu:** 4.000 ölçülü dosyada 560 "aynı formül" grubunun hepsi açık yazıldı. İlk işaretlenebilir ölçü sayfanın 3.432. pikselindeydi; "neyi silebilirim" sorusunun cevabına uzun kaydırmayla ulaşılıyordu.
**Kök neden:** Liste 200'er satır gösteriyordu ama bilgi kutusunun sınırı yoktu. Örnek modelde tek grup olduğu için uzunluk hiç görünmedi.
**Nasıl yakalandı:** Denetimde 4.000 ölçülü üretilmiş dosyayla deneme.
**Düzeltme:** İlk 5 grup (grupta en çok 8 ad) yazılır, gerisi "Tümünü göster (560)" düğmesinin altında. Biçimi farklı gruplar kutusu da aynı işlevi kullanır (`groupsHtml`).
**Kural:** Sayısı dosyaya bağlı olan her liste sınırlı başlar; asıl işin üstündeki kutu bir ekrandan uzun olamaz.
**Koruma:** `tests/ekran/temizlik_testi.py` (CI'da, "Temizlik listesi testi" adımı)
**Türdeş:** Aynı ekrandaki öbür kutulara bakıldı: kırık formül ve modelde olmayan alan zaten 6 adla sınırlı, silme sırası kendi içinde kayan kutuda. Öbür depolara bakılmadı.
**Anahtar:** büyük model, uzun bilgi kutusu, aynı formül, sınırsız liste
