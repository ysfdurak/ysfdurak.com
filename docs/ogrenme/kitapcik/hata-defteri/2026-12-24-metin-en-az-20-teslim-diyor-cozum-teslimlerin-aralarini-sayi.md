<!-- bolum: Ürün ve iş mantığı -->
### Metin "en az 20 teslim" diyor, çözüm teslimlerin aralarını sayıyordu
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql · `c24.js`, `lag-lead` dersi 5. görev (24 Aralık 2026)
**Ne oldu:** 20 ara 21 teslim demek: tam 20 teslimi olan kurye metne göre girer, çözüme göre girmezdi. Bugünkü veride tam 20 teslimli kurye yok, bu yüzden kimse yanlış sonuç görmedi.
**Kök neden:** `LAG` sonrası ilk satır (`onceki IS NULL`) süzülüyor, `COUNT(*)` süzülmüş satırları sayıyordu.
**Nasıl yakalandı:** Sınır senaryosu üretirken metin ile çözümü yan yana okuyarak (KSQ-01).
**Düzeltme:** Süzme kaldırıldı: `AVG` boş farkı zaten saymaz, `COUNT(*)` artık teslimleri sayar. Sınır senaryosu yeniden üretildi.
**Kural:** "En az N …" diyen görevde `COUNT` metindeki şeyi sayar; `LAG`/`LEAD` ve `IS NOT NULL` satır eksiltir, sayım ondan önce yapılır.
**Koruma:** `kesit-sql/araclar/denetim/sinir_denetle.js` (senaryo `lag-lead#5`)
**Türdeş:** `*.js` içinde LAG/LEAD + HAVING COUNT + "en az" taraması: bir tane daha var (`c39.js` "Hızlı denemeler"), metni zaten satırları sayıyor, doğru.
**Anahtar:** LAG, HAVING, COUNT, sınır, metin ile çözüm farkı
