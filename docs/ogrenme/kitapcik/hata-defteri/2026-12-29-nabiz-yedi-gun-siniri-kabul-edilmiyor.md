<!-- bolum: Arayüz -->
### Nabız: formun izin verdiği en eski başlangıç saatini sunucu reddediyor
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › `durusSayfasi` (`baslangic` alanının `min` değeri), `server/servis.js` › duruş kaydı
**Ne oldu:** Süren duruşa başlangıç girilirken en eski seçilebilen saat (tam 7 gün öncesi) kullanıldı. Sunucu dört kez "en çok 7 gün geriye girilebilir" dedi; kayıt ancak gün değiştirilince geçti. Planlı bakım formu aynı alanı kullanıyor.
**Kök neden:** Sınır iki yerde ayrı hesaplanıyor. Formdaki alt sınır sayfa açılınca, dakikaya yuvarlanarak belirleniyor; sunucu ise gönderme anından 7 gün geriye bakıyor. Arada geçen saniyeler sınırdaki değeri geçersiz yapıyor.
**Nasıl yakalandı:** Kullanıcının kör testi (operatör rolü), istek kaydında dört kez 400.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Formda seçilebilen sınır değer, form bir süre açık kaldıktan sonra da sunucuda kabul edilir; sınır iki yerde hesaplanıyorsa sunucuya pay bırakılır.
**Koruma:** yok: düzeltmeyle birlikte form alt sınırıyla gönderilen kaydın kabul edildiğini deneyen test eklenecek.
**Türdeş:** Nabız'da aynı alan planlı bakımda da var. Öteki projeler düzeltmeyle birlikte aranacak.
**Anahtar:** Nabız, duruş, başlangıç, 7 gün, sınır değer, datetime-local, min
