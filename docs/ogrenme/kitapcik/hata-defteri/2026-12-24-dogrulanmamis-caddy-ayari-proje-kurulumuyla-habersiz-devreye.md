<!-- bolum: Sunucu, yük ve yayın -->
### Doğrulanmamış Caddy ayarı proje kurulumuyla habersiz devreye giriyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sunucu/kurulum-*.sh (24 Aralık 2026)
**Ne oldu:** "Altyapı değişince otomatik kurulum durur" kuralı deliniyordu: her proje betiği son adımda siteyi çekip Caddy'yi yeniden başlatıyordu. Derleme sırasında birleşen bozuk bir Caddyfile bütün siteleri kapatabilirdi. Canlıda yaşanmadı.
**Kök neden:** Kural güncelleyiciye konmuş, betiklerin aynı işi yapan satırları unutulmuştu.
**Nasıl yakalandı:** Gerçek betikler sahte docker ile, derleme ortasında bozuk ayar birleştirilerek çalıştırılınca.
**Düzeltme:** Caddy'ye dokunan tek betik `caddy-kur.sh`: önce doğrular, sonra kurar, sürümü yazar.
**Kural:** Ortak parçaya tek kapıdan dokunulur; koruma o kapıya konur, çağıranlardan birine değil.
**Koruma:** `sunucu/test/caddy-kur.test.sh` (CI).
**Türdeş:** Öteki ortak parçalar (PostgreSQL, yedek) proje betiklerinde yeniden başlatılmıyor.
**Anahtar:** Caddy, validate, altyapı, otomatik kurulum
