<!-- bolum: Sunucu, yük ve yayın -->
### “Yeni sürüm hazır” bildirimi kurulum erken başlayınca kaçıyordu
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** Kıvılcım `pwa.js` ve SQL Atölyesi `site/pwa.js` (gizli depo sql-atolyesi)
**Ne oldu:** Service worker’ın yeni sürümü inip kurulduğu hâlde sayfada güncelleme bildirimi çıkmayabiliyordu; kullanıcı bir sonraki açılışa kadar eski sürümde kalıyordu.
**Kök neden:** Bildirim yalnız `updatefound` olayına bağlıydı. Tarayıcı kurulumu `register()` yanıtı sayfaya ulaşmadan başlatabilir; olay dinleyici eklenmeden geçer. O anda `reg.installing` doludur ama kimse izlemez.
**Nasıl yakalandı:** SQL Atölyesi’nin çevrimdışı testi art arda koşulunca kimi koşu bildirimi bulamadı; neden aranırken kodun bu durumu izlemediği görüldü. Kıvılcım’da aynı kalıp bulundu ve hata testle üretildi.
**Düzeltme:** Kayıt yanıtı gelince `reg.installing` ayrıca izleniyor. SQL Atölyesi’nde açılışta `reg.update()` çağrılıyor, sürüm açık sayfanın altında değişirse yine bildirim çıkıyor.
**Kural:** Service worker kaydında üç hâl birlikte ele alınır: bekleyen (`waiting`), o an kurulan (`installing`) ve sonradan gelen (`updatefound`). Test yeşil olsa da art arda en az birkaç kez koşulur; bir geçip bir düşen test önce açıklanır, sonra düzeltilir.
**Koruma:** kivilcim-zihin-oyunlari `tests/sw_guncelleme_test.py` › erken kurulum senaryosu (kontroller.yml, her PR’da; #46 ile girer). SQL Atölyesi’nde ayrı bir çevrimdışı test var, elle koşulur (gizli depoda Actions başlamıyor).
**Türdeş:** Service worker kullanan dokuz uygulamaya bakıldı. Bildirim gösteren yalnız Kıvılcım; Duruş, Sırdaş, beş Kesit ve İngilizce Atölyesi bildirim göstermiyor, bu hata onlarda yok.
**Anahtar:** service worker, updatefound, installing, güncelleme bildirimi, PWA, yarış durumu
