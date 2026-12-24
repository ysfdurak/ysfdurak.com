<!-- bolum: Arayüz -->
### Beş haftalık oyunlar "YENİ OYNANIŞ" diye duruyordu
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kivilcim-zihin-oyunlari · `app.js` (`card`), `content.js` (`renderHome`) (24 Aralık 2026)
**Ne oldu:** Ana ekranda dört "yeni" işareti vardı, hiçbiri tarih taşımıyordu.
**Kök neden:** Etiket kalıcı bir bayrağa (`featured`) bağlıydı; bayrağı kaldıracak bir an tanımlı değildi.
**Nasıl yakalandı:** İlk kez gelen gözüyle ana ekran okundu.
**Düzeltme:** `yeniMi(g)`: etiket yalnız eklenme tarihi son 30 günde olan oyunda. "Yeni: …" cümlesi tarihten bağımsız bir açıklamaya döndü.
**Kural:** "Yeni" yazısı tarihe bağlanır ve kendiliğinden düşer.
**Koruma:** `tests/ana_ekran_test.py` (CI: Kontroller)
**Türdeş:** Aynı depoda bütün "yeni" metinleri tarandı. Öteki depolarda aranmadı.
**Anahtar:** yeni etiketi, rozet, ana ekran, tarih
