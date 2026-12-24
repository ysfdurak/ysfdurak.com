<!-- bolum: Arayüz -->
### Telefonda ders listesi 53, pratik listesi 74 ekran boyuydu
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql · `index.html` › `currList`, `prListHTML` (24 Aralık 2026)
**Ne oldu:** Telefonda ders bulmak yalnız aramayla mümkündü.
**Kök neden:** Liste bilgisayarda tasarlandı, içerik 297 derse ve 602 göreve büyüdü; telefonda sayfa boyunu ölçen bir denetim yoktu.
**Nasıl yakalandı:** 390×844'te sayfa yüksekliği ölçülerek.
**Düzeltme:** Dar ekranda bölümler kapalı, kaldığın bölüm açık (7 ve 8 ekran). Arama ya da konu seçimi varken liste düz: sonuç kapalı bölümde saklanmaz.
**Kural:** Büyüyen her listenin telefondaki boyu testte bir sınıra bağlanır (12 ekran). `<details open>` sayfaya eklenince `toggle` olayı kendiliğinden doğar; kullanıcının seçimi `click` ile kaydedilir.
**Koruma:** kesit-sql ve kesit-python `tests/tarayici_on_test.py` (telefonda liste adımı)
**Türdeş:** Kesit Python'da da vardı (60 ve 70 ekran), aynı işte düzeltildi (4 ve 9). Power BI'da ders listesi katlanıyor. Excel ve İstatistik'e bakmadım.
**Anahtar:** telefon, uzun liste, katlanan bölüm, details, toggle
