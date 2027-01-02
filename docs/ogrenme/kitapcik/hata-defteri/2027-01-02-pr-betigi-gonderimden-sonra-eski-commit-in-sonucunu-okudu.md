<!-- bolum: Claude'un çalışma ortamı -->
### PR betiği gönderimden sonra eski commit'in sonucunu okudu
**Etiket:** proje=claude-ortami · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `araclar/claude/pr.sh` (`gonder`, `bekle`)
**Ne oldu:** Duruş PR'ına yeni commit gönderildi; betik "Kırmızı: kontrol" yazıp durdu. Kırmızı, önceki commit'in sonucuydu; yeni koşu daha sürüyordu. Ters yönde de olabilirdi: eski yeşil, yeni kod için yeşil sanılırdı.
**Kök neden:** Gönderimden hemen sonra GitHub'ın PR bilgisi bir süre eski commit numarasını döndürüyor. Betik bekleyeceği commit'i oradan okuyordu.
**Nasıl yakalandı:** Betiğin kırmızı dediği işin GitHub'da hâlâ sürdüğü görülünce.
**Düzeltme:** `gonder` beklenecek commit'i yerel daldan verir.
**Kural:** Az önce gönderilen commit'in sonucu, commit numarası bilinerek sorulur; numara uzaktan yeniden okunmaz.
**Koruma:** `araclar/claude/test_pr.sh` (API eski commit'i döndürürken `gonder` yeni commit'i okur; eski betikte kırmızı), her PR'da.
**Türdeş:** `pr.sh birlestir` PR bilgisini okuyor ama birleştirmeyi okuduğu commit numarasıyla istiyor; commit eskiyse GitHub birleştirmeyi reddeder.
**Anahtar:** pr.sh, gonder, bekle, head.sha, eski commit, check-runs
