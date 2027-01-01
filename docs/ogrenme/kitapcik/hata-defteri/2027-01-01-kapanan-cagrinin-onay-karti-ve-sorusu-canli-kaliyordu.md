<!-- bolum: Ürün ve iş mantığı -->
### Kapanan çağrının onay kartı ve sorusu canlı kalıyordu: vazgeçilen yetki verildi
**Etiket:** proje=emanet · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** emanet `emanet/otomasyon.py` ve `emanet/usta.py` › onay kartı, soru cevabı, aşama
**Ne oldu:** Çağrı "vazgeçti" diye kapatıldı, kart şefin listesinde kaldı; onaylanınca kişi role eklendi. Kapalı çağrıda eski soru cevaplanınca aşama "İşlemde" oldu: durum kapalı, aşama açık kaldı, kimse ilerletemedi.
**Kök neden:** Bekleyen kart ve soru yalnız kendi cevabına bakıyor, bağlı olduğu çağrının kapandığına bakmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** emanet#121: kapalı çağrının soru ve onay kartı geçersizdir, listeden düşer, cevaplanamaz; çağrı yeniden açılırsa geri gelir. Eskiden kalan kayıtlar üç günde kapanır.
**Kural:** Bir kayda bağlı bekleyen iş (onay, soru, hatırlatma) uygulanmadan hemen önce ana kaydın hâlâ açık olduğuna bakar. Durum ve aşama gibi iki alan aynı yerde birlikte yazılır.
**Koruma:** `emanet/tests/test_hesap_ve_yanit.py`, emanet `tests/bozma.json` S04
**Türdeş:** Ana kayıt kapandıktan sonra da uygulanabilen bekleyen onay arandı. `git grep -E "onayBekleyen|acikDof|bekleyenOnay|asama ?=== ?'onay'|decidedAt"`: ysfdurak.com@49b5b15511: 0 dosya eşleşti · aday_atolyesi@46b9f9460d: 0 dosya eşleşti · ivme-oneri-kaizen@bf89bbe4b1: 3 dosya eşleşti (karar tarihi; ödül kararı ödülün kendi durumuna bağlı) · pusula-is-takip@31cee8fae0: 1 dosya eşleşti (onay bekleyen sayacı; onay işin kendi durumu, ayrı kart yok) · destek-merkezi@335e708afc: 3 dosya eşleşti (karar kaydın kendi alanı; iptal edilen kayıt yeniden onaylanmaz) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 1 dosya eşleşti (onay etiketin kendi aşaması; kapanışta durum ve aşama aynı sorguda yazılır) · zimmet@6404e5b0d4: 0 dosya eşleşti · kalkan@32759aa76d: 4 dosya eşleşti (açık faaliyet sayacı; karar faaliyetin kendi kaydında) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** kapalı çağrı, onay kartı, bekleyen onay, yetki verildi, aşama işlemde, vazgeçti
