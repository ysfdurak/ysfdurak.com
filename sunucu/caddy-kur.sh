#!/usr/bin/env bash
# Ortak altyapıyı (Caddy yönlendirmesi, PostgreSQL ayarı) kurar. Caddy'ye dokunan tek betik budur (YSF-02, 24 Aralık 2026).
#   cd ~/ysfdurak.com && git pull && bash sunucu/caddy-kur.sh     (sunucu/altyapi/ değişince; yeniden çalıştırmak güvenli)
#   bash sunucu/caddy-kur.sh isaretle                             (kurmadan: duran sürüm kurulu sayılır; güncelleyici ilk turda kullanır)
#
# Neden ayrı: her projenin kurulum betiği son adımda siteyi çekip Caddy'yi yeniden başlatıyordu. Bir proje derlenirken birleşen
# Caddyfile değişikliği böylece doğrulanmadan ve habersiz devreye giriyordu; dosya bozuksa bütün siteler düşerdi. Uygulama
# güncellemesi Caddy'yi değiştirmez: Caddy kabın adresini her bağlantıda Docker'dan sorar, yeniden başlatmak gerekmez.
set -euo pipefail
SITE=${YSF_SITE:-$HOME/ysfdurak.com}
KAYIT=${YSF_ALTYAPI_KAYIT:-$HOME/.ysf-altyapi-surum}
surum=$(git -C "$SITE" rev-parse HEAD:sunucu/altyapi)
yaz() { printf '%s\n' "$surum" > "$KAYIT.yeni" && mv "$KAYIT.yeni" "$KAYIT"; }

if [[ "${1:-}" == isaretle ]]; then yaz; echo "Kurulu sayıldı: ${surum:0:7}"; exit 0; fi
if [[ "${1:-}" != zorla && -f "$KAYIT" && "$(cat "$KAYIT")" == "$surum" ]]; then
  echo "Altyapı ayarı değişmedi (${surum:0:7}); Caddy'ye dokunulmadı."
  exit 0
fi
if [[ "${1:-}" != zorla && ! -f "$KAYIT" ]]; then
  # Kayıt tutulmadan önce kurulmuş sunucu: çalışan altyapıya sessizce dokunma (PostgreSQL yeniden oluşabilirdi).
  yaz
  echo "Kurulu altyapı ilk kez kaydedildi (${surum:0:7}); Caddy'ye dokunulmadı. Caddyfile'ı şimdi değiştirdiysen: bash sunucu/caddy-kur.sh zorla"
  exit 0
fi

cd "$SITE/sunucu/altyapi"
echo "-- Caddy ayarı doğrulanıyor"
sudo docker compose build -q caddy
if ! sudo docker compose run --rm --no-deps -T caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile; then
  echo "Caddy ayarı GEÇERSİZ: Caddy'ye dokunulmadı, siteler çalışmaya devam ediyor. Yukarıdaki çıktıyı Claude'a yapıştır." >&2
  exit 1
fi
echo "-- Altyapı başlatılıyor"
sudo docker compose up -d
sudo docker compose restart caddy   # tek dosya bağlı: git yeni dosya yazınca kap eskisini görür, yeniden başlatmak gerekir
yaz
echo "Altyapı kuruldu (${surum:0:7})."
