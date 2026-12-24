<!-- bolum: Arayüz -->
### Üst satıra düğme eklenince uzun ders adı ekrandan taştı
**Etiket:** proje=kesit-excel, kesit-istatistik · tarih=2026-12-24 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** Kesit Excel üst satırı, 360 px telefon (24 Aralık 2026, yayından önce)
**Ne oldu:** "‹ Kesit" düğmesi eklenince uzun adlı makro dersinde başlık ekrandan 10 px taştı.
**Kök neden:** Yeni gezinme testi her uygulamada iki kısa adlı dersle deneniyordu. Yer daraltan değişiklik en uzun başlıkla sınanmadı.
**Nasıl yakalandı:** Excel deposunun ekran testi PR'da kırmızı verdi.
**Düzeltme:** Telefonda yalnız ders adı kalır, sığmazsa üç noktayla kısalır.
**Kural:** Üst çubuğa öğe eklenince en uzun ders adı ve 360 px birlikte denenir.
**Koruma:** `kesit-excel/tests/ekran` her PR'da 360 px taşmasını arar.
**Türdeş:** İstatistik'te aynı yapı vardı, aynı düzeltme uygulandı. SQL, Power BI ve Python'ın üst satırında ders adı yok.
**Anahtar:** taşma, 360 px, üst çubuk, uzun başlık
