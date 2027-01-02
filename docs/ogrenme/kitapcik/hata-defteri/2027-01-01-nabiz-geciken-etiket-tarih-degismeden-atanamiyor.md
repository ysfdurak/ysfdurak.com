<!-- bolum: Arayüz -->
### Nabız: geciken etiket, hedef tarihi değiştirilmeden başkasına atanamıyor
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › `etiketSayfasi` (`ataHedef`, `min: bugunGun()`)
**Ne oldu:** Yönetici hedefi 27 Aralık'ta geçmiş etikette yalnız sorumluyu değiştirip "Kaydet"e bastı, istek sunucuya gitmedi. Tarihi bugüne çekince kaydoldu ve bu bir erteleme olarak sayıldı. Formun altında ise "değiştirmezsen kuralın verdiği tarih kalır" yazıyor.
**Kök neden:** Tarih alanı mevcut hedefle dolu geliyor, en erken değeri bugün. Hedef geçmişteyse alan baştan geçersiz olduğu için tarayıcı formu göndermiyor. Sınır yalnız yeni seçilen tarih için düşünülmüş; kod değişmeyen tarihi zaten göndermiyor.
**Nasıl yakalandı:** Kullanıcının kör testi (mühendislik yöneticisi rolü); tıklama kaydında "Kaydet" var, istek yok.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Alanın sınırı, kullanıcının dokunmadığı kayıtlı değeri geçersiz kılmaz; sınır yalnız değişen değere uygulanır.
**Koruma:** yok: düzeltmeyle birlikte gecikmiş etikette yalnız sorumluyu değiştiren ve hedefin aynı kaldığını deneyen ekran testi eklenecek.
**Türdeş:** `git grep -E "type(=|: )["']date["'][^>}]*min"`: ysfdurak.com@ca965499ac: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 1 dosya eşleşti (tarih alanında alt sınır yok, eşleşme item sözcüğünden) · destek-merkezi@95b5b77901: 1 dosya eşleşti (hata yok: günü geçen talepte Düzenle düğmesi gizli, form eski tarihle açılmıyor) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · zimmet@6404e5b0d4: 1 dosya eşleşti (hata yok: yeni kayıt formu, kayıtlı değer gelmiyor) · kalkan@32759aa76d: 1 dosya eşleşti (hata yok: termin değiştirme alanı boş açılıyor, ötekiler yeni kayıt) · emanet@e890263feb: 1 dosya eşleşti (hata yok: sınırlı iki alan ileri tarihle ya da boş açılıyor) · ariza-defteri@a643a6732e: 0 dosya eşleşti · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** Nabız, etiket, sorumlu, hedef tarih, min, geciken, form gönderilmiyor, erteleme
