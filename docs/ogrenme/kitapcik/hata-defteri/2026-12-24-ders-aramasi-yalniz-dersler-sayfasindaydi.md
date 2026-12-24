<!-- bolum: Arayüz -->
### Ders araması yalnız Dersler sayfasındaydı
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python · `kaynak/app.js` (yan menü), `kaynak/index.html` (24 Aralık 2026)
**Ne oldu:** Ders açıkken Ctrl+K tepki vermedi; 159 ders arasında başka derse geçmek için önce Dersler'e gitmek gerekti.
**Kök neden:** Arama Kesit SQL'e yan menü parçası olarak eklenmiş, öteki uygulamalara taşınmamıştı.
**Nasıl yakalandı:** Beş Kesit'te aynı kısayolu deneyerek.
**Düzeltme:** Yan menüye arama kutusu ve her sayfada Ctrl+K. Telefonda yan menü yok, kısayol Dersler aramasına gider.
**Kural:** Ortak gezinme parçası bir uygulamaya eklenince aynı işte ötekilere de bakılır.
**Koruma:** `tests/tarayici_on_test.py` 5. adım
**Türdeş:** Kesit SQL'de var. Kesit Power BI'da bulgu aynı eksiği yazıyor; ben o depoya dokunmadım. Excel ve İstatistik'e bakmadım (bulgu "/ var" diyor).
**Anahtar:** Ctrl+K, arama, yan menü, kısayol
