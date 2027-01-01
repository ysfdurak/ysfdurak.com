<!-- bolum: Ürün ve iş mantığı -->
### Sorgusu olmayan dosyalara temiz dendi
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Sorgu Haritası · web/js/project.js
**Ne oldu:** Sorgu içermeyen klasörde "3 dosya temiz" yazdı.
**Kök neden:** Bulgu yokluğu temizlik sayıldı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sorgu-haritasi#110: sorgusuz dosya ayrı sayılır.
**Kural:** "Temiz" yalnız bakılan şey için söylenir.
**Koruma:** `sorgu-haritasi/tests/ekran/proje_testi.py` (CI)
**Türdeş:** yok: dosyaya "temiz" damgası vuran tek ekran bu; aynı kök nedenin Ölçü Elek hâli "Yalnız model taşıyan dosyada" kaydında
**Anahtar:** temiz, boş dosya
