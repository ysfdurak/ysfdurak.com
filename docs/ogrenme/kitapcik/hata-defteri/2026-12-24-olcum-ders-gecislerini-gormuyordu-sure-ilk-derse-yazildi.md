<!-- bolum: Ürün ve iş mantığı -->
### Ölçüm ders geçişlerini görmüyordu, süre ilk derse yazıldı
**Etiket:** proje=kesit-python,kesit-powerbi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** `sablonlar/olcum-ders/olcum-ders.js` (kopyası beş Kesit deposunda ve ysfdurak.github.io'da)
**Ne oldu:** Kesit Python ve Power BI'da uygulama içinde ders değiştiren kişinin yeni dersi hiç kaydedilmedi. Panel "Python nedir" için 26 dakika ve "%100 tek ekranda çıkan" gösterdi; kişi başka dersler de okumuş olabilir. 21-24 Aralık verisi bu iki uygulamada ders bazında okunamaz.
**Kök neden:** Bağlayıcı yalnız `hashchange` dinliyordu. Bu iki uygulama adresi `history.pushState` ile değiştirir; tarayıcı bunda `hashchange` üretmez. Birim testi olayı elle tetiklediği için yeşildi.
**Nasıl yakalandı:** Kullanıcı "hangi derste vakit geçirildiği belli oluyor mu" diye sorunca beş uygulama gerçek tarayıcıda gezildi ve giden kayıtlar yan yana konuldu.
**Düzeltme:** `pushState` ve `replaceState` sarıldı, `popstate` eklendi; öğrenme yolundan açılan ders (`#ders-x@yol`) aynı ders sayılır. Beş uygulamada yeniden gezildi.
**Kural:** Tek sayfalı uygulamaya ölçüm bağlanınca gerçek uygulamada en az iki ekran geçilir ve iki ayrı kayıt gittiği görülür; olayı elle tetikleyen test yetmez.
**Koruma:** `sablonlar/olcum-ders/uret.test.mjs` (pushState ve replaceState); kopya sapması `araclar/portfoy/ders_adlari.py --kontrol` ile haftalık güvenlik taramasında
**Türdeş:** SQL ekranı kendi çiziminde bildirir, Excel ve İstatistik `hashchange` üretir: üçü de tarayıcıda doğru çıktı. `olcum.js`'in otomatik ekranı pushState'i zaten sarıyordu.
**Anahtar:** pushState, hashchange, olcum-ders.js, ekran süresi, ders süresi, tek sayfalı uygulama
