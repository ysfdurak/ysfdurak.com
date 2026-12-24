<!-- bolum: Arayüz -->
### Hiç ders açmayan kişiye son ders gösterilecekti
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** Kesit ana sayfasındaki İstatistik kartı (24 Aralık 2026, yayından önce)
**Ne oldu:** İstatistik'i açıp ders seçmeden çıkan kişide kart "Son ders" diyerek ilk dersi gösteriyordu.
**Kök neden:** İstatistik'te son ders alanı boş değil, ilk dersle başlıyor. Yeni kod bu alanı kullanıcının seçimi sandı.
**Nasıl yakalandı:** Biten dersten sonraki kart sınanırken beklenmeyen ders adı görüldü.
**Düzeltme:** Son ders ilk ders ise ve cevap yoksa kart devam düğmesi göstermez.
**Kural:** Kayıttaki değer kullanıcının yaptığı iş sayılmadan önce o alanın başlangıç değerine bakılır.
**Koruma:** `ysfdurak.github.io/tests/gezinme/gezinme.py`: beş uygulamaya girip çıkan kişide "Devam et" çıkarsa kırmızı.
**Türdeş:** Beş uygulama aynı testle denendi; yalnız İstatistik'te vardı.
**Anahtar:** başlangıç değeri, varsayılan, son ders, ilk ziyaret
