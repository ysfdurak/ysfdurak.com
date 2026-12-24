<!-- bolum: Arayüz -->
### Beş Kesit'te gezinme birbirinden ayrılmıştı
**Etiket:** proje=kesit-sql, kesit-powerbi, kesit-python, kesit-excel, kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Ders sonu, alt menü ve Menü ekranı (24 Aralık 2026)
**Ne oldu:** SQL ve Power BI'da önceki ders düğmesi yoktu, sonraki ders ancak ders bitince çıkıyordu; Python'da yalnız bir sekmedeydi. İstatistik'ten Kesit ana sayfasına dönülemiyor, Power BI menüsünde Excel görünmüyordu. Üç uygulamada iki ayrı yere "Ana sayfa" deniyordu.
**Kök neden:** Ortak ad denetimi yalnız kelimelere bakıyordu; hangi düğmenin her uygulamada bulunması gerektiği hiçbir yerde yazılı değildi.
**Nasıl yakalandı:** Kullanıcı önceki/sonraki ders ve ana sayfa geçişi var mı diye sorunca beşi telefon boyutunda açılıp karşılaştırıldı.
**Düzeltme:** Sol üstte "‹ Kesit", her dersin sonunda Önceki/Sonraki, alt menüde uygulamanın adı; ortak dosya `ortak-gezinme.js`.
**Kural:** Aynı aileden uygulamalarda ortak düğmeler listelenir ve hepsinde aynı testle aranır.
**Koruma:** `tests/ortak-sozluk.cjs` beş depoda her PR'da bu metinleri arar; `ysfdurak.github.io/tests/gezinme/gezinme.py` düğmelere gerçekten basar.
**Türdeş:** Beş uygulamanın hepsi düzeltildi.
**Anahtar:** ortak gezinme, önceki ders, sonraki ders, ana sayfa, tutarlılık
