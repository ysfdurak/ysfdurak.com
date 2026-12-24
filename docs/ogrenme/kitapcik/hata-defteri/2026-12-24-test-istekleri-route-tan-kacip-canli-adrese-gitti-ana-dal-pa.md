<!-- bolum: Ürün ve iş mantığı -->
### Test istekleri `route`'tan kaçıp canlı adrese gitti, ana dal Page.goto zaman aşımıyla düştü
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kivilcim-zihin-oyunlari · `tests/ingilizce_test.py`, `dogru_yanit_test.py`, `tekrar_test.py` (ve yeni `ana_ekran_test.py`) (24 Aralık 2026)
**Ne oldu:** Main koşusu 51556178313, 30 sn'de `?lang=en&oyun=chainmath` açılmadığı için kırmızı bitti; yeniden koşunca geçebilecek, kararsız bir hata.
**Kök neden:** Testler canlı adresi (`https://kivilcim.ysfdurak.com/`) `context.route` ile depodaki dosyalara bağlıyor. Sayfa service worker kaydedince worker'ın kendi istekleri `route`'a uğramıyor, gerçek ağa çıkıyor. Bu bağımlılık testi hem yavaşlığa açık bırakıyor hem de depodaki değil yayındaki dosyayı sınama tehlikesi doğuruyor.
**Nasıl yakalandı:** Tarayıcıya kayıt tutan yerel vekil verildi. Worker serbestken 1 kayıt ve altı açılışta 14 canlı bağlantı; `service_workers='block'` ile 0 kayıt ve açılış başına 1 (gezinmenin ön bağlantısı, sayfa yine depodan geldi). *Doğrulanmayan:** 30 sn'lik zaman aşımının kendisi yerelde üretilemedi; burada canlı adrese erişim kapalı ve sahte sertifikada worker kurulmuyor. Kaçış kanıtlı, zaman aşımına yol açtığı güçlü çıkarımdır.
**Düzeltme:** Dört testte `new_context(..., service_workers='block')`. Worker'ı sınayan `sw_guncelleme_test.py` değişmedi.
**Kural:** `route` ile adres taklit eden her tarayıcı testi service worker'ı engeller; yalnız worker'ın kendisini sınayan test engellemez.
**Koruma:** `tests/ingilizce_test.py`, `tests/dogru_yanit_test.py`, `tests/tekrar_test.py` (CI: Kontroller). Yeni testte unutulmasını yakalayan ayrı bir tarama yok; ortak taramaya kural önerilir.
**Türdeş:** Aday ve Diyalog'da service worker yok. İngilizce Atölyesi worker'ı yalnız `https:` adreste kaydediyor, `route` kullanan `bos_sinav_test.py` yerel http ile çalışıyor: etkilenmiyor. Grup dışındaki depolara bakılmadı.
**Anahtar:** service worker, Playwright, route, Page.goto, zaman aşımı, kararsız test, canlı adres
