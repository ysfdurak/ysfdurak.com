<!-- bolum: Sunucu, yük ve yayın -->
### Tek dosyalı sürümde tarayıcının ilk indirmesi organik sayıldı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** `araclar/istatistik/arsiv.py` (`toplu_release`); gece raporu ve telefona giden özet
**Ne oldu:** Video İş Etüdü'nün organik indirmesi 13 görünüyordu, düzeltilince 2 kaldı; bütün portföyün organik toplamı 58'den 47'ye indi. 30 Aralık'ta aynı gün çıkan 2.10.0 ve 2.11.0 birer kez indi ve "organik +2" yazıldı.
**Kök neden:** Her yeni sürümün bütün dosyalarını birer kez çeken, kim olduğu bilinmeyen bir tarayıcı var: 19–30 Aralık'ta çıkan 204 sürümün 198'inde bütün dosyalar ilk kayıtta en az bir kez inmişti. Çok dosyalı sürümde sürüm içi kural bunu ayırıyordu. Tek dosyalı sürümde ortak sayı olmadığı için dokunulmuyordu; tarama kuralı da ancak üç sürüm birden inince çalışıyordu.
**Nasıl yakalandı:** Kullanıcı yeni organik indirmelerin kaynağını, ardından bunun Glama'nın botu olup olmadığını sordu; yeni sürümlerin ilk kayıttaki sayıları bütün depolarda karşılaştırıldı.
**Düzeltme:** Tek dosyalı sürümün ilk indirmesi toplu sayılıyor. Tarama kuralı aynı ilk indirmeyi ikinci kez düşmüyor. Gerçek bir ilk kullanıcı da düşebilir; organik bilerek düşük tutuluyor.
**Kural:** Bir örüntü çok dosyalı sürümlerde görülüyorsa, örüntünün görünmediği tek dosyalı sürümde de var sayılır. "Ayırt edilemiyor" diye organik yazmak sayıyı şişirir.
**Koruma:** `araclar/istatistik/test_arsiv.py` › `test_yeni_surumun_ilk_indirmesi_toplu_ikincisi_organik`, `test_ilk_indirme_tarama_ile_iki_kez_dusulmez`, her PR'da.
**Türdeş:** Sürüm çıkaran iş akışı (`gh release create|upload`) arandı, her deponun arşivdeki sürüm başına dosya sayısına bakıldı: destek-merkezi@ceb8222382: temiz, sürüm başına en az 2 dosya · durus-ergonomi@f5f832ccf2: temiz, en az 2 · video-zaman-etudu@670abf1337: 14 sürümün hepsi tek dosyalı, bu düzeltmeyle ayrılıyor · butce-sapmasi-rapor-otomasyonu@d24af936c0: temiz, en az 5 · ShiftFlow@f9078bf968: temiz, en az 2 · otopano@f80ecbd63d: temiz, en az 3. Arşivdeki öteki depolarda da tek dosyalı sürüm yok. Önceki kayıt "Sürüm doğrulaması Release indirme sayacını şişirdi".
**Anahtar:** organik indirme, Release, tek dosyalı sürüm, tarayıcı, bot, toplu, Glama
