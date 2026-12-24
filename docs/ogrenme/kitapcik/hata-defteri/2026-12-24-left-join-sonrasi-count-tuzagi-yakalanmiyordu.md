<!-- bolum: Ürün ve iş mantığı -->
### LEFT JOIN sonrası COUNT(*) tuzağı yakalanmıyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/rules.js` (yeni kural `countStarOuter`), `web/js/fanout.js` (24 Aralık 2026)
**Ne oldu:** Müşteri LEFT JOIN Sipariş, GROUP BY müşteri, COUNT(*) sorgusu 100/100 ve "risk yok" aldı. Siparişi olmayan müşteri 0 yerine 1 sayılır.
**Kök neden:** Kural yoktu. Kurallar satır kaybını (LEFT → INNER) ve çoğalmayı arıyordu, "boş satırın sayılması" hiç düşünülmemişti.
**Nasıl yakalandı:** Alan uzmanı gözüyle, işte sık yapılan hataların listesiyle deneme.
**Düzeltme:** 41. SQL kuralı: boş kalabilen taraf satırı çoğaltıyorsa COUNT(*) yerine COUNT(o tarafın sütunu) önerilir, kontrol sorgusu verilir. İlk hâli 101 gerçek sorguda 3 yanlış alarm verdi; IS NULL ile ayırma ve takma ada göre gruplanan alt sorgu ayıklandı.
**Kural:** Yeni uyarı kuralı, bulması gereken örnekler kadar susması gereken örnekle ve eldeki gerçek sorgularla denenmeden eklenmez.
**Koruma:** `tests/puan-ve-sayim.test.mjs` (5 bulmalı, 11 bulmamalı sorgu, şemalı ve şemasız)
**Türdeş:** Portföydeki 94 dosyada LEFT JOIN + COUNT(*) geçen 101 sorgu tarandı. Gerçek hata çıkmadı; kalan tek uyarı Kesit SQL'in bilerek yazdığı yanlış cevap örneği (`c37.js`).
**Anahtar:** LEFT JOIN, COUNT(*), 0 yerine 1, yanlış alarm, çift sayım
