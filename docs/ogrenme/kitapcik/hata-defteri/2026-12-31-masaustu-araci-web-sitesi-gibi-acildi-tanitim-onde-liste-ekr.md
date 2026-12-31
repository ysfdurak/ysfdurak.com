<!-- bolum: Arayüz -->
### Masaüstü aracı web sitesi gibi açıldı: tanıtım önde, liste ekran dışında
**Etiket:** proje=measure-sieve · tarih=2026-12-31 · ciddiyet=orta · bulan=kullanici · uygulanir=masaustu
**Nerede:** measure-sieve `desktop-dugmesi/measure-sieve.ps1`, `web/js/app.js`, `web/app.css`
**Ne oldu:** Power BI düğmesine her basışta yeni bir tarayıcı penceresi açılıyordu. İlk ekranda büyük başlık, dosya seçme kutusu ve açıklama vardı; asıl liste ekranın altında kalıyordu. Silmek için betiği başka programa taşımak gerekiyordu. Karar motoru doğru olduğu hâlde araç yorucuydu.
**Kök neden:** Web sitesinin sayfası olduğu gibi masaüstü aracına konmuştu. "Doğru sonuç veriyor mu" sınandı, "işi kaç adımda bitiriyor, ilk ekranda ne görünüyor" sınanmadı.
**Nasıl yakalandı:** Kullanıcı kendi bilgisayarında kullanınca tarayıcıya gidip gelmenin yorucu olduğunu, rakibin gösteriminin daha iyi olduğunu söyledi.
**Düzeltme:** Kendi penceresi (WebView2), ilk ekranda sıralanabilir liste, açık pencereyi yenileyen ikinci basış, onayla açık modelden silme ve geri alma, silmeden önce kazanılacak yer.
**Kural:** Web sayfası bir programın içine konurken tanıtım bölümü taşınmaz; ilk ekranda işin kendisi görünür. İş, başka programa taşınmadan aynı pencerede biter. Karşılaştırma yalnız sonucun doğruluğuyla değil, adım sayısı ve ilk ekranla da yapılır.
**Koruma:** measure-sieve `tests/ekran/desktop_dugmesi_testi.py` (DD-07: liste iki ekran boyutunda ilk ekranda, onaysız silme yok) ve `desktop-dugmesi/test/windows-denemesi.ps1` (gerçek Power BI Desktop'ta silme, geri alma, değişmiş model; `desktop-dugmesi.yml`)
**Türdeş:** `git grep -E "webbrowser|--app=|open_new|startfile|WebView|webview"`: destek-merkezi@ceb8222382: 0 dosya eşleşti · durus-ergonomi@f5f832ccf2: 2 dosya eşleşti; açıldı, web görünümü sınıf adı, pencere açmıyor · video-zaman-etudu@670abf1337: 1 dosya eşleşti; video oynatıcı programın kendi penceresinde · butce-sapmasi-rapor-otomasyonu@d24af936c0: 2 dosya eşleşti; program açılışta bir kez tarayıcıda açılıyor (python/app.py), her işte yeniden açmıyor; kendi penceresine geçiş kullanıcıya soruldu · ShiftFlow@f9078bf968: 6 dosya eşleşti; üretilen dosyayı açan düğme, arayüz kendi penceresinde · otopano@f80ecbd63d: 0 dosya eşleşti
**Anahtar:** pencere, tarayıcı, WebView2, ilk ekran, liste, geri alma, kullanım kolaylığı, rakip
