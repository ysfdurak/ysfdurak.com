<!-- bolum: Claude'un çalışma ortamı -->
### Yük testi birleştirme istenince başlıyordu, kullanıcı 26 dakikayı baştan bekledi (tekrar)
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=orta · bulan=kullanici · uygulanir=vps
**Nerede:** `araclar/claude/pr.sh` (`ac`, `gonder`, `yuk_kapisi`)
**Ne oldu:** #843 yeşildi, kullanıcı "birleştir" dedi; yük kapısı durdurdu ve test o anda başlatıldı. Tek kip 17, komşu kipi 26 dakika sürdü. Kullanıcı "bunlar için aksiyon almadık mı" diye sordu.
**Kök neden:** Test takılmadı, önceki koşularda da 25-26 dakika sürüyordu. Önceki önlemler takılan, sırada bekleyen ve sınırsız işler içindi; bu iş gerekçeli uzun iş olarak ayrı tutulmuştu. Kapı ise testin gerektiğini ancak birleştirirken söylüyordu.
**Nasıl yakalandı:** Kullanıcı sordu; önceki koşuların süresiyle karşılaştırıldı.
**Düzeltme:** `pr.sh ac` ve `gonder`, kapının isteyeceği yük testini kendisi başlatır; öteki kontrollerle yan yana koşar. Taslakta ve yalnız belge değişen PR'da başlamaz. Kapı gevşetilmedi.
**Kural:** Birleştirme için gerekecek uzun denetim, gerektiği belli olduğu anda (PR açılırken) başlar; birleştirme anına bırakılmaz.
**Koruma:** `araclar/claude/test_pr.sh` "erken yük testi" denemeleri (site kontrolü iş akışı)
**Türdeş:** Betik bütün depolarda kullanılıyor, düzeltme hepsine birlikte ulaşır. Taban kapısı seyrek ve bütün hedefleri koştuğu için elle başlatılmaya devam eder.
**Anahtar:** yük testi, yük kapısı, bekleme, komşu kipi, birleştir, erken başlatma
