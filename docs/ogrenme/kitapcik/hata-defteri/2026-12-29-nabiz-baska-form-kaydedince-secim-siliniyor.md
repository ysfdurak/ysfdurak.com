<!-- bolum: Arayüz -->
### Nabız: etikette bir form kaydedilince öteki formdaki seçim siliniyor, sayfa başa dönüyor
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › `etiketSayfasi` (iş durumu, sorumlu ve hedef formları), `sayfa` (`scrollTo(0, 0)`)
**Ne oldu:** Teknisyen bekleme nedenini "Diğer" seçti, sonra "Beklet" yerine sorumlu formunun "Kaydet" düğmesine bastı. "Sorumlu ve hedef kaydedildi" yazdı, seçtiği neden silindi, iş beklemeye geçmedi. Her kayıttan sonra sayfa en üste atladığı için kullanıcı "sürekli diğer ekrana geçiyor" dedi.
**Kök neden:** Her işlem bütün sayfayı yeniden çiziyor; öteki formlarda yazılı değer ve kaydırma konumu korunmuyor. Bir sayfada ayrı ayrı kaydedilen formların düğmeleri de benzer adlı.
**Nasıl yakalandı:** Kullanıcının kör testi (teknisyen rolü), tıklama ve istek kaydı.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Bir form kaydedilince aynı sayfadaki öteki formların kaydedilmemiş değerleri ve kaydırma konumu korunur; düğme adı neyi kaydettiğini söyler.
**Koruma:** yok: düzeltmeyle birlikte bir formu doldurup ötekini kaydeden ve değerle konumun kaldığını deneyen ekran testi eklenecek.
**Türdeş:** Sayfayı baştan çizen `sayfa` düzenini kullanan öteki projeler düzeltmeyle birlikte aranacak.
**Anahtar:** Nabız, etiket, form, yeniden çizim, scrollTo, bekleme nedeni, kaybolan seçim
