<!-- bolum: Claude'un çalışma ortamı -->
### Kırmızı 2. dakikada belliydi, döngü en uzun iş bitene kadar bekledi (tekrar)
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** ysfdurak.com #840; `.github/workflows/site-kontrolu.yml`, `araclar/claude/pr.sh`
**Ne oldu:** Program yayındayken sitenin yöntem sayfasını güncelleyen PR yarım saati geçti. İki kez kırmızı oldu, her seferinde bütün denetimler baştan koştu.
**Kök neden:** (1) Eski kuralı arayan iddia testi ve üretilmemiş soru bankası göndermeden önce yerelde koşulmadı; ikisi de saniyeler sürer. (2) Bekleme döngüsü kırmızıya değil "süren iş kalmadı mı" sorusuna bakıyordu. (3) `altyapi` işi, sitenin testleriyle ortak araçların kendi sınavlarını arka arkaya koşuyordu.
**Nasıl yakalandı:** Kullanıcı "neden uzun sürdü yine" diye sordu; adım sürelerine bakıldı.
**Düzeltme:** İki denetim PR açma ve gönderme komutuna girdi, bekleme ilk kırmızıda duruyor, araç sınavları ayrı işte yan yana koşuyor.
**Kural:** Açık PR'a yeni commit `pr.sh gonder` ile gider; elle yazılan bekleme döngüsü kullanılmaz.
**Koruma:** ortak: `araclar/claude/test_pr.sh` "bekle" testleri; `araclar/claude/pr.sh` `on_kontrol` bütün depolarda çalışır.
**Türdeş:** `pr.sh` bütün depolarda ortak kullanılır; bölünen iş yalnız ysfdurak.com'da vardı.
**Anahtar:** bekleme, kırmızı, altyapi, uzun sürdü, soru bankası, iddia testi
