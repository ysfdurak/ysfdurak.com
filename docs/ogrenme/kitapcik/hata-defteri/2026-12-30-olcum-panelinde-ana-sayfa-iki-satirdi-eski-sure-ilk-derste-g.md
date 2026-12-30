<!-- bolum: Ürün ve iş mantığı -->
### Ölçüm panelinde ana sayfa iki satırdı, eski süre ilk derste görünüyordu
**Etiket:** proje=ysfdurak.com,kesit-python,kesit-powerbi,kesit-istatistik,kesit-sql · tarih=2026-12-30 · ciddiyet=orta · bulan=kullanici · uygulanir=statik
**Nerede:** `sunucu/olcum/src/depo.js` (`projeOzeti`, `siteOzeti`), `sunucu/olcum/src/yonetim.js` (`projeSayfasi`), `sunucu/olcum/projeler.json`
**Ne oldu:** Kesit Python panelinde iki "Ana sayfa" satırı vardı, kişi ve süre ikiye bölünüyordu. Huninin ortasında iki sıfır duruyor, ardından sayı yeniden 2'ye çıkıyordu. 24 Aralık'ta düzeltilen ders geçişinden önceki süre, dönem o günleri kapsayınca yine ilk açılan dersin süresi gibi görünüyordu.
**Kök neden:** Uygulama ilk açılışta "ana", menüden dönünce "home" gönderiyor; panel ham ada göre grupluyor, okunur adı sonra yazıyordu. Huni, ayrı bir giriş yolunu (Google'dan gelinen okuma sayfası) sıradaki adım gibi gösteriyordu. 24 Aralık'ta kod düzeltildi, eski kayıtların okunamayacağı yalnız belgeye yazıldı, panele yansıtılmadı.
**Nasıl yakalandı:** Kullanıcı ekran görüntüsünü gönderip "ölçümde hâlâ problem var" dedi. Beş Kesit uygulaması gerçek tarayıcıda gezildi. Boşta bekleme de denendi: dokunulmayan 170 saniyenin 59'u sayıldı, süre şişmiyor.
**Düzeltme:** Aynı okunur adı taşıyan menü ekranları sorguda birleşir (geçmiş kayıtlar da). `dersAyrimi` anından önceki ders kayıtları "Eski ders kayıtları" satırında toplanır, toplam süre değişmez. Okuma sayfası adımları huninin altında ayrı yolda. Ortalama süre dakika ve saniye yazılır.
**Kural:** Ölçüm hatası düzeltilince bozuk eski kayıt panelde de ayrılır; belgeye not yetmez. Herkesin geçmediği adım huninin sırasına konmaz.
**Koruma:** `sunucu/olcum/test/ekran-satirlari.test.js` (site kontrolü iş akışı, her PR'da; bütün projelerin ekran adlarını tarar)
**Türdeş:** Bütün projelerin kaydı tarandı: aynı ad ikiliği Power BI, İstatistik ve SQL'de de vardı, ortak panelde birlikte düzeldi. Excel'de tek ad var. Huni ayrımı beş Kesit uygulamasında uygulandı.
**Anahtar:** ekranEsleri, dersAyrimi, ana, home, huni, okuma sayfası, eski kayıt, ortalama süre
