<!-- bolum: Arayüz -->
### Form tarihi reddetti ama nedenini söylemedi
**Etiket:** proje=aday_atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** aday_atolyesi · `web/workspace-ux.js` (Hazırlığa başla formu), `web/core.js` (24 Aralık 2026)
**Ne oldu:** Hedef tarihi bir yıldan uzak seçilince plan oluşmadı; ileti "Pozisyonu, tarihi ve süreyi kontrol et" dedi. Bir yıl sınırı bu formda yazmıyordu.
**Kök neden:** `validProfile` yalnız evet/hayır döndürüyordu; form da bütün nedenler için tek genel cümle yazıyordu.
**Nasıl yakalandı:** Denetimde 31.12.2036 ve 31.03.2028 yazıldı.
**Düzeltme:** `deadlineProblem()` nedeni cümle olarak verir; alanda `max` ve "En çok 1 yıl sonrası" yazısı var.
**Kural:** Bir girişi reddeden sınır, formda önceden yazar ve ret iletisi hangi alanın neden reddedildiğini söyler.
**Koruma:** `tests/check-hedef-tarihi.cjs` (npm test)
**Türdeş:** Ayrıntılı hedef ayarları (`web/app.js`, `#profile`) bakıldı: iletisi bir yıl sınırını zaten söylüyor.
**Anahtar:** form, doğrulama, tarih sınırı, genel hata iletisi, max
