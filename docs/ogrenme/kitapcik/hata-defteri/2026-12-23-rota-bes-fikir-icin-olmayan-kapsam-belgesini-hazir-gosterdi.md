<!-- bolum: Belge ve içerik doğruluğu -->
### Rota beş fikir için olmayan kapsam belgesini hazır gösterdi
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** `src/data/rota.json`: Kâğıtsız, Netleştir, Yordam, Damla, Tatbikat (26 Kasım 2026)
**Ne oldu:** Rota sayfası bu fikirler için "Kapsam belgesi hazırlandı" diyordu; yalnız birer paragraflık fikir metni vardı.
**Kök neden:** Belgelerin yazıldığı söylenince not, belge açılıp bakılmadan toplu yazıldı.
**Nasıl yakalandı:** Kâğıtsız ve Netleştir hazırlanmak istenince belge arandı, bulunamadı.
**Düzeltme:** Kâğıtsız ve Netleştir için belge yazıldı (`docs/kapsam/`). Yordam, Damla ve Tatbikat notu kullanıcının kararını bekliyor (`docs/YAPILACAKLAR.md`).
**Kural:** "Hazırlandı" diyen durum notu, belgenin bağlantısı görülmeden yazılmaz.
**Koruma:** Otomatik koruma yok: kapsam belgelerinin çoğu claude.ai'de özel duruyor, CI erişemez.
**Türdeş:** Rota'daki beş fikir ile Vekil ve DAX Kural Defteri arandı; Vekil ve DAX'ın belgesi var, beşinin yoktu. İkisi yazıldı, üçü karar bekliyor.
**Anahtar:** Rota, kapsam belgesi, durum notu, doğrulama
