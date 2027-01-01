<!-- bolum: Ürün ve iş mantığı -->
### Çoğaltılan sekme aynı oturumu gelişime iki kez yazıyordu
**Etiket:** proje=diyalog-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** `web/app.js` › gecmiseEkle, raporEkrani
**Ne oldu:** Aynı konuşma iki sekmede bitince iki satır yazıldı; ikinci tahminin sayılmadığı söylenmedi.
**Kök neden:** Gelişim kaydında oturum kimliği yoktu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** diyalog-atolyesi#98: kimlik yazılır, aynı kimlik eklenmez; başka tahminle gelen raporda not çıkar.
**Kural:** Dışarıdan gelen sonuç kaydı, kaynağının kimliğini taşır.
**Koruma:** `diyalog-atolyesi/tests/tarayici/yarim_test.py` (CI)
**Türdeş:** Dışarıdan gelen oturum sonucunu tarayıcıda biriktiren kod arandı. `git grep -E "sonTaban|gecmiseEkle|oturumKimligi"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti. Sunucudan gelen sonucu tarayıcıda geçmişe ekleyen tek proje Diyalog
**Anahtar:** çift kayıt, sekme çoğaltma
