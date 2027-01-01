<!-- bolum: Arayüz -->
### Nabız: onay bekleyen etiket "Kapalı" listesinde kalıyor, onaylayacak kişi göremiyor
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › `etiketlerSayfasi` (Göster süzgeci), `ekipmanSayfasi` (satır rozetleri), Özet; `server/store.js` › `etiketKapat`
**Ne oldu:** Mühendislik yöneticisi onaylayacağı etiketi Etiketler ekranında bulamadı, ana ekrandan ekipman kartına girip "Son kapanan etiketler" altında yakaladı. Açık, Geciken ve Bana atanan listelerinde onay bekleyen etiket yok. Ana ekrandaki satırda ve Özet'teki sayılarda da işareti yok.
**Kök neden:** Teknisyen çözünce etiketin durumu hemen `kapali` oluyor, onay yalnız `asama` alanında tutuluyor. Listeler ve sayılar `durum`a göre süzdüğü için onay adımı biten iş gibi görünüyor.
**Nasıl yakalandı:** Kullanıcının kör testi (mühendislik yöneticisi rolü), tıklama kaydı ve kod okuması.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Birinin onayını bekleyen iş kapanmış sayılmaz: onaylayacak kişinin ilk ekranında ve iş listesinde ayrı, sayısıyla görünür.
**Koruma:** yok: düzeltmeyle birlikte onaya gönderilen etiketin yöneticinin ve açan kişinin listesinde göründüğünü deneyen ekran testi eklenecek.
**Türdeş:** `git grep -E "[Oo]nay ?[Bb]ekl|onay_bekl|onayBekl|cozuldu|dogrulama"`: ysfdurak.com@ca965499ac: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 3 dosya eşleşti (onay bekleyen işler ekip panosu istatistiğinde ayrı sayılıyor) · destek-merkezi@95b5b77901: 2 dosya eşleşti (hata yok: onaylar ayrı sayfada, kararı verecek kişinin bekleyenleri ilk ekranda) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · zimmet@6404e5b0d4: 2 dosya eşleşti (hata yok: İSG uzmanının ilk menüsü Araç onayı ekranı) · kalkan@32759aa76d: 16 dosya eşleşti (hata yok: Masam ekranında "Onay bekleyen faaliyetler" bölümü ve sayısı var) · emanet@e890263feb: 2 dosya eşleşti (hata yok: "Çözüldü, onay bekleniyor" ayrı durum, kuyrukta süzgeci, Ölçüler ekranında sayısı var) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** Nabız, etiket, onay bekliyor, kapalı, durum, aşama, süzgeç, Özet, bulunabilirlik
