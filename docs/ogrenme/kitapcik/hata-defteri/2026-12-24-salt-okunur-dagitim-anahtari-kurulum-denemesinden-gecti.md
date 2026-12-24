<!-- bolum: Sunucu, yük ve yayın -->
### Salt okunur dağıtım anahtarı kurulum denemesinden geçti
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** `sunucu/istatistik/ysf-istatistik.sh` (`dene`), `sunucu/kurulum-istatistik.sh`
**Ne oldu:** Kurulum "tamam" dedi; ilk gerçek koşu 34 depoyu topladı ama `git push` "marked as read only" ile düştü. Arşiv depoya yazılmadı.
**Kök neden:** Dağıtım anahtarı GitHub'a "Allow write access" işaretlenmeden eklendi. Deneme adımı yalnız okumayı (`git ls-remote`) sınıyordu; bu, salt okunur anahtarla da geçer.
**Nasıl yakalandı:** Kullanıcı ilk koşunun çıktısını yapıştırdı; telefona da bildirim gitti.
**Düzeltme:** `dene` ve kurulum artık `git push --dry-run` ile yazma iznini sınar (depoya bir şey yazmaz) ve düşerse anahtarın silinip izinle yeniden ekleneceğini söyler.
**Kural:** Kurulum denemesi, işin gerçekte kullanacağı en yüksek izni sınar: yazacak iş için okuma denemesi yetmez.
**Koruma:** `sunucu/test/istatistik.test.sh` (site kontrolü iş akışı): salt okunur anahtarla deneme kırmızı, yazabilenle yalnız `--dry-run` gönderimi
**Türdeş:** Sunucudaki öteki betiklerde git'e yazan yok (`git grep "git push" sunucu`).
**Anahtar:** deploy key, dağıtım anahtarı, read only, Allow write access, git push, dry-run, istatistik arşivi
