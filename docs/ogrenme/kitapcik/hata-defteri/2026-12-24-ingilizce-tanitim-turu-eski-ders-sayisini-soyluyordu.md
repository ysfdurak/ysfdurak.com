<!-- bolum: Arayüz -->
### İngilizce tanıtım turu eski ders sayısını söylüyordu
**Etiket:** proje=kesit-powerbi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-powerbi, `app/build/gh/static/en-tour.js` (24 Aralık 2026)
**Ne oldu:** "158 lessons, 1,438 exercises" yazıyordu; içerikte 161 ve 1.459 var.
**Kök neden:** Sayı elle yazılmıştı; README içerikten üretiliyor ama bu dosya üretim zincirinin dışındaydı.
**Nasıl yakalandı:** Sayılar içerikle karşılaştırılırken.
**Düzeltme:** Derleme sayıları içerikten yazar (`app/build/en-sayi.cjs`), kalıp bulunamazsa durur.
**Kural:** İçerik sayısı elle yazılmaz; yazılacaksa testi olur.
**Koruma:** kesit-powerbi main `tests/govde.cjs`
**Türdeş:** kesit-excel `docs/js/en.js` 167 / 607: içerikle aynı (elle). kesit-istatistik'te `tests/sayilar.cjs` var.
**Anahtar:** sayı, İngilizce tur, eskiyen metin
