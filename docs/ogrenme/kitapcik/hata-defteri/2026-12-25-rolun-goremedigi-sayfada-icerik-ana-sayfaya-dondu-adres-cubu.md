<!-- bolum: Arayüz -->
### Rolün göremediği sayfada içerik ana sayfaya döndü, adres çubuğu eski sayfada kaldı
**Etiket:** proje=emanet · tarih=2026-12-25 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `web/app.js` `git()` (25 Aralık 2026)
**Ne oldu:** Çağrı açan (talep rolü) `#risk` ya da `#kullanicilar` adresine geri/ileri tuşuyla ya da adres çubuğundan gelince içerik doğru biçimde Kuyruk oldu, ama adres çubuğu `#risk` kaldı. Yenileyen ya da bağlantıyı paylaşan başka sayfada olduğunu sanıyor. Veri sızmadı: sunucu yetkiyi ayrıca denetliyor.
**Kök neden:** `git()` yetkisiz sayfayı rolün ana sayfasına çeviriyordu, ama geri/ileri (`popstate`) yolunda `_geri` iken `replaceState` atlanıyordu: çevrilen sayfa adrese hiç yazılmadı.
**Nasıl yakalandı:** Rol × ekran okuma testini Emanet'e yayarken (25 Aralık 2026) olumsuz deneme: çağrı açana `#risk` eklendi, test yeşil kaldı. İçerik Kuyruk'tu, adres `#risk`; test de adres değişmediği için ekranı açılmış saydı.
**Düzeltme:** Yönlendirme olduysa `_geri` iken de adres `replaceState` ile ana sayfaya yazılır (emanet #102, taslak "Sıradaki sürüm"; acil değil).
**Kural:** Uygulama bir adresi başka ekrana çevirirse adres de o ekrana döner; adres çubuğu her zaman gösterilen ekranı söyler.
**Koruma:** emanet `tests/test_cok_goz_ekran.py::test_rolun_goremedigi_sayfanin_adresi_ana_sayfaya_doner` (eski kodda kırmızı; CI'da `test.yml` pytest adımı). ortak: `sablonlar/kurum-paketi/yuk/rol_ekran.py` sürüm 2 ekran başka adrese dönerse kırmızı verir (`yonlendirildi`); rol × ekran testi olan her projede PR'da koşar.
**Türdeş:** Kalkan ve Zimmet yetkisiz ekranda adresi değiştirmeden "Bu sayfa bu rol için değil" kartı gösteriyor (adres doğru). Destek ve İvme'de rol menüsü dışı ekran adresle açılmıyor ya da adres yok. Nabız denenmedi (kopyası sürüm 1).
**Anahtar:** adres çubuğu, popstate, replaceState, yönlendirme, rol, yetkisiz sayfa, hash, geri tuşu
