<!-- bolum: Arayüz -->
### İki gözlemci karşılaştırmasında eşleşme yokken boş sayılı cümle çıkıyordu
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-25 · ciddiyet=dusuk · bulan=claude · uygulanir=statik, masaustu
**Nerede:** video-zaman-etudu · `Web/js/app.js`, `Desktop/MainWindow.Observers.cs` (Windows 2.9.0)
**Ne oldu:** Eşleşen ölçümü olmayan adımda "B, adımı ortalama  sn farkla başlatıyor,  sn farkla bitiriyor" yazıyordu.
**Kök neden:** Fark yoksa sayı yerine boş metin konuyor, cümle yine de kuruluyordu. Testler yalnız eşleşmesi olan demo çiftini deniyordu.
**Nasıl yakalandı:** Windows denemesinde pencere, kullanıcının birbiriyle ilgisiz iki etüdüyle açıldı.
**Düzeltme:** Eşleşme olmadığını ve neye bakılacağını yazan ayrı cümle (video-zaman-etudu #79, taslak "Sıradaki sürüm").
**Kural:** Sayı içeren cümle, sayı yokken kurulmaz; yerine sayının neden olmadığı yazılır. Karşılaştırma ekranı ortak kaydı olmayan iki girdiyle de denenir.
**Koruma:** video-zaman-etudu/Web/tests/gozlemci-eslesme-yok.test.mjs
**Türdeş:** Tarayıcı ve Windows sürümünün ikisinde vardı, ikisi de düzeldi. Öteki depolara bakılmadı.
**Anahtar:** boş sayı, eşleşme yok, iki gözlemci, karşılaştırma
