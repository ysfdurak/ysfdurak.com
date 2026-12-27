<!-- bolum: Ürün ve iş mantığı -->
### Model tam okunamamışken "bozulan bir şey yok" yazıldı ve silme betiği verildi
**Etiket:** proje=measure-sieve · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, web/js/app.js, web/js/core.js, web/js/clean.js, mcp/server.mjs
**Ne oldu:** "Kontrol et" durumundaki öğe elle seçilince panel ve MCP silme_plani güvence cümlesini yazıyor, Tabular Editor betiği veriyordu. Ekranın başlığı da "0 tanesi kullanılmıyor" diyordu.
**Kök neden:** K5 yalnız aday listesine uygulanmıştı; elle seçim, plan ve betik aynı bilgiye bakmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): çözülmemiş git çakışması olan modelde öğe elle seçildi, 390 ve 1366 px ekran görüntüsü.
**Düzeltme:** measure-sieve #60: tek işlev (notFullyRead) panelde, betikte, Power Query adımında, kopyada ve MCP planında kullanılır; başlık ve tek satırlık not yeri, nedeni ve yapılacağı söyler.
**Kural:** "Bilinmiyor" durumu varken güvence cümlesi ve silme çıktısı hiçbir yoldan verilmez, elle seçim dahil (K5).
**Koruma:** measure-sieve `tests/tmdl-kalanlar.test.mjs` (CI: `npm test`) ve `tests/ekran/temizlik_testi.py` (CI: Temizlik listesi testi) · ortak: yok: model okuyucusu bu projeye özgü.
**Türdeş:** Raporun okunamayan parçasında da aynı açık vardı; aynı işlevle kapatıldı.
**Anahtar:** silme betiği, güvence cümlesi, elle seçim, MCP, not metni
