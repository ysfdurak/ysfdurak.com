<!-- bolum: Belge ve içerik doğruluğu -->
### On soruda uygulama yanlış cevabı doğru sayıyordu
**Etiket:** proje=unite-atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** unite-atolyesi · `icerik/sik/*_cikti.json` (Python 7, Yapay Zekâya Giriş 2, Matematik 1) (24 Aralık 2026)
**Ne oldu:** Doğru şıkkı seçen "yanlış" aldı; açıklama ise doğruyu anlatıyordu. 23 Aralık 2026'dan önceki sürümlerde de vardı.
**Kök neden:** Şık yaması yalnız metin listesi taşır, `dogru` indeksi ham soruda kalır. Yamayı yazarken doğru şık başka sıraya konmuş; `sik_dogrula.py` yalnız boy ve sayı denetliyordu.
**Nasıl yakalandı:** 24 Aralık 2026, şıklar gözle okunurken u7-22'de açıklama ile anahtarın çelişmesi; sonra bütün yamalar taranarak.
**Düzeltme:** On soruda doğru metin anahtarın gösterdiği sıraya döndü.
**Kural:** Şık değiştiren her yama, yamadan önceki doğru metinle karşılaştırılır. Çok sayıda soru düzenlenince açıklama ile anahtar birlikte okunur.
**Koruma:** unite-atolyesi `testler/uretim_test.py` (eski veride on soruyu da adıyla yazdı)
**Türdeş:** Beş kitabın bütün yamaları tarandı, başka kayma yok. Kesit (SQL, Python, Power BI, Excel, İstatistik) ve İngilizce Atölyesi sorularının geçmişi de tarandı: doğru şıkkın metni hiçbir soruda başka bir şıkla yer değiştirmemiş.
**Anahtar:** cevap anahtarı, kayan indeks, yanlış cevap doğru sayılıyor, şık yaması
