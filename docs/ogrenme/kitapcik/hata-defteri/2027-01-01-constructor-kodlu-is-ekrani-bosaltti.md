<!-- bolum: Arayüz -->
### "constructor" kodlu iş ekranı boşalttı
**Etiket:** proje=termin-olasiligi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** Termin Olasılığı · src/web/ekranlar/Nasil.jsx
**Ne oldu:** Nasıl ekranı hiç açılmadı.
**Kök neden:** Kullanıcı metni düz nesnede anahtar oldu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** termin-olasiligi#79: kalıtımsız nesne ve Object.hasOwn.
**Kural:** Kullanıcının yazdığı metin düz {} içinde anahtar olmaz.
**Koruma:** `termin-olasiligi/tests/e2e/uc_durum.py`
**Türdeş:** Kullanıcının yazdığı ad ya da kodu düz nesnede anahtar yapan kod arandı (tek satırlık kalıp). `git grep -E "\{\}[,;].*\[[a-z]+\.(ad|kod|name|code|id)\] ?="`: ysfdurak.com@49b5b15511: 2 dosya eşleşti (form alanlarının sabit kimliği, kullanıcı metni değil) · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@335e708afc: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · nabiz@f7d902c549: 0 dosya eşleşti · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 0 dosya eşleşti · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** constructor, prototip
