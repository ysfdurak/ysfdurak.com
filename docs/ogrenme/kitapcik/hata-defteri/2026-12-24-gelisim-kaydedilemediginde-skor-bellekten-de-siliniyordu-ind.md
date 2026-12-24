<!-- bolum: Ürün ve iş mantığı -->
### Gelişim kaydedilemediğinde skor bellekten de siliniyordu, indirme yolu yoktu
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** diyalog-atolyesi · `web/app.js` (`gecmisiOku`, `gecmiseEkle`, `gelisimBolumu`) (24 Aralık 2026)
**Ne oldu:** Uyarı 24 Aralık'ta rapor ekranına eklenmişti; ama ana ekran bir şey söylemiyor, kaydedilemeyen skor geçmiş yeniden okununca kayboluyordu. Dışa aktarma da yoktu.
**Kök neden:** Her okuma depodaki kopyayı belleğin üstüne yazıyor; yazma başarısızsa depodaki kopya eskidir.
**Nasıl yakalandı:** İndirme düğmesinin testi: dolu depoda oynanan ikinci oturum indirilen dosyada yoktu.
**Düzeltme:** Yazma başarısızken geçmiş bellekten okunur. "Raporu indir" (metin) ve "Gelişimimi indir" (Excel'e uygun CSV) eklendi; uyarı ana ekranda da çıkar.
**Kural:** Depoya yazılamayan veri bellekte korunur ve indirilebilir olur; uyarı, verinin gösterildiği her ekranda çıkar.
**Koruma:** `tests/tarayici/indir_test.py` (CI)
**Türdeş:** Grubumdaki dolu depo davranışları önceki turda ele alınmıştı; aynı "okurken bellek ezilir" kalıbı öteki depolarda aranmadı.
**Anahtar:** localStorage, dolu depo, bellek, dışa aktarma, CSV
