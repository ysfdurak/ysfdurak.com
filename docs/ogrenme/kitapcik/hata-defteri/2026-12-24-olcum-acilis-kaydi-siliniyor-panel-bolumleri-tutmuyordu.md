<!-- bolum: Ürün ve iş mantığı -->
### Ölçümde açılış kaydı siliniyor, panel bölümleri birbirini tutmuyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** `sunucu/olcum/public/olcum.js` (`gonder`, `tik`), `sunucu/olcum/src/depo.js` (`projeOzeti`, `siteOzeti`); ortak ölçümü kullanan bütün projeler
**Ne oldu:** Aynı sayfada huni 1 kişi, ekranlar 2 kişi / 1 görüntülenme, cihaz 2 oturum, giriş 1 oturum yazdı. Ortalama süre bir yerde 26, bir yerde 13 dakika çıktı.
**Kök neden:** "Sekme gizlendi" olayı "sayfa kapandı" sayıldı: dokunmadan başka sekmeye geçince bekleyen açılış kaydı silindi, dönünce yalnız süre yazıldı. Ulaşmayan paket (servis güncellenirken 502) de atılıyordu. Panelde ise açılışı dönemden önce kalan oturum bazı bölümlerde sayılıp bazılarında sayılmıyor, giriş bölümü takvim günü yerine kayan 24 saat kullanıyordu. Hangisinin o günkü kaydı ürettiği veritabanına bakılmadan ayrılamaz.
**Nasıl yakalandı:** Kullanıcı panel ekran görüntüsünün yorumlanmasını istedi; dört bölümün sayıları yan yana konunca tutmadı. Kayıp Chromium'da yeniden üretildi.
**Düzeltme:** olcum.js 14: kuyruk gizlenince silinmez, ulaşmayan paket yeniden denenir, gizlenme anına kadarki süre sayılır. Panel: süresi olan oturum en az bir görüntülenme sayılır, bütün bölümler aynı dönemi kullanır.
**Kural:** `visibilitychange: hidden` sayfanın kapandığı anlamına gelmez; orada veri gönderilir, silinmez. Aynı sayfadaki bölümler aynı dönem ve aynı oturum tanımıyla hesaplanır.
**Koruma:** `sunucu/olcum/test/tutarli-panel.test.js` ve `sunucu/olcum/test/tarayici_acilis_test.py` (site kontrolü iş akışı, her PR'da)
**Türdeş:** Betik tek kaynaktan sunulur; düzeltme ölçülen bütün projelere birlikte ulaşır. Pusula kendi sunucu ölçümünü kullanır, kapsam dışı.
**Anahtar:** visibilitychange, açılış kaydı, oturum:basla, görüntülenme, olcum.js 14, panel tutarlılığı, dönem
