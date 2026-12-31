<!-- bolum: Sunucu, yük ve yayın -->
### Gece yük kaydında düşen adım yalnız uyarı basıyordu (Nabız)
**Etiket:** proje=nabiz · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** nabiz `tests/yuk/senaryo.py` (`etiket_ac`); ysfdurak.com `sablonlar/kurum-paketi/yuk/`
**Ne oldu:** Tarayıcı kaydında "etiket aç" adımı incelenen dört gecenin hepsinde 30 sn takılıp düştü. İş her seferinde yeşil bitti; sabah kontrolü de bildirmedi.
**Kök neden:** Uygulama doğruydu: ekipman duruyorsa arıza türü zorunlu, senaryo türü seçmiyordu. Dal %30 × %10 olasılıkla deneniyordu; duman testi her PR'da aynı tohumları kullandığı için bu dal hiç denenmiyordu. Gece testi düşen adımı `::warning::` ile geçiyordu, günlükte ekranın iletisi de yoktu.
**Nasıl yakalandı:** Duruş düzeltmesinden sonra gecenin düşük seviyeli satırları tek tek açılınca.
**Düzeltme:** nabiz #110: senaryo arıza türünü de seçer.
**Kural:** Testteki olasılıklı dal şansa bırakılmaz, her PR'da zorla denenir. Tek kipte tekrarlayan düşüş uyarı değil kırmızıdır; düşen adımın kaydında ekranın kullanıcıya ne dediği de yazar.
**Koruma:** ortak: `senaryo_duman.py` sürüm 4 iki zorlamalı tur koşar (bütün dallar, hiçbir dal); `ozet.py` tek kipte iki kez düşen adımı kırmızı yapar; `tarayici.py` ekran iletisini yazar. Testler: `test_ayar_kontrol.py` → `DusenAdim`, `DalZorla`.
**Türdeş:** Dokuz Python senaryosu tarandı: olasılıklı dal yalnız Nabız'da var.
**Anahtar:** yük testi, senaryo, sessiz yeşil, uyarı, olasılıklı dal, tohum, etiket_ac, arıza türü
