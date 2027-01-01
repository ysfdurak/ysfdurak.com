<!-- bolum: Ürün ve iş mantığı -->
### Geçmiş 200 kayıtla kırpılınca oynanan senaryo "hiç oynanmadı" oldu (tekrar)
**Etiket:** proje=diyalog-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** `web/app.js` › gecmiseEkle
**Ne oldu:** 200 oturumdan sonra en eski ilk denemeler silindi; senaryo yeniden ilk deneme sayıldı.
**Kök neden:** Kırpma, sonradan karar verilen "ilk deneme" kaydını da siliyordu (Kıvılcım ve Ünite'deki sessiz üst sınırın türdeşi).
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** diyalog-atolyesi#98: ilk denemelerin hepsi kalır, yalnız tekrarların eskisi düşer.
**Kural:** Kırpılan listeden sayılan ya da karar üretilen bilgi varsa o bilgi kırpmanın dışında tutulur.
**Koruma:** `diyalog-atolyesi/tests/tarayici/yarim_test.py` (CI)
**Türdeş:** Kaydı sondan kırpan kod arandı. `git grep -E "\.slice\(-[0-9]{2,}\)"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 7 dosya eşleşti (son cevap ve olay dizileri; karar dizinin kendisinden değil ayrı özetten verilir) · ivme-oneri-kaizen@9755b7d09f: 1 dosya eşleşti (MCP yanıtında son 10 yorum, kayıt silinmez) · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 1 dosya eşleşti (kod uzunluğu kısaltma, kayıt değil) · nabiz@f7d902c549: 1 dosya eşleşti (gönderilmeyi bekleyen kuyruğun son 50 kaydı; karar üretmez) · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 1 dosya eşleşti ("gördüm" işaretinin son 200 kimliği) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** slice(-200), sessiz üst sınır, geçmiş
