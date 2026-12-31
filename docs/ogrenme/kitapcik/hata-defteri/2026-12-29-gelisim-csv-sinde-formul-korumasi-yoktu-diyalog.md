<!-- bolum: Güvenlik ve gizlilik -->
### Gelişim CSV'sinde formül koruması yoktu (Diyalog)
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-29 · ciddiyet=dusuk · bulan=guvenlik-taramasi · uygulanir=hepsi
**Nerede:** diyalog-atolyesi · `web/app.js` `gelisimCsv`
**Ne oldu:** İndirilen gelişim tablosunda = + - @ ile başlayan metin Excel'de formül olarak çalışabilirdi. Tabloya tarih, senaryo adı ve puan yazıldığı için etkisi düşüktü; senaryo kimliği tarayıcı deposundan geldiğinden dışarıdan değiştirilebilirdi.
**Kök neden:** CSV üç satırlık yerel bir işlevle yazıldı, ortak paketin `csvHucre` kuralı bilinmeden. Haftalık tarama 28 Aralık'ta bulguyu yazdı, listede kayboldu.
**Nasıl yakalandı:** Haftalık güvenlik taraması (`csv-formul`).
**Düzeltme:** Metin hücrelerinin önüne kesme işareti gelir, sayılar değişmez.
**Kural:** CSV yazan her işlev formül koruması taşır; veri bugün zararsız görünse de.
**Koruma:** diyalog-atolyesi `tests/statik.test.js`. ortak: `araclar/guvenlik/tara.py` `csv-formul`; bulgusu artık raporun başında.
**Türdeş:** CSV yazan bütün depolar elle tarandı (İvme, Kalkan, Arıza Defteri, Emanet, Nabız, WDL, Destek, Kıyas, Aday): hepsi korumalı ortak işlevden geçiyor, başka eksik yok.
**Anahtar:** CSV, formül enjeksiyonu, dışa aktarma, csvHucre
