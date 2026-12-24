#!/usr/bin/env bash
# Nöbetçinin kalp atışını kurar: nöbetçi her 10 dakikada /var/lib/ysf-kalp/nobetci.txt yazar, Caddy yalnız bu dosyayı
# https://app.ysfdurak.com/nobetci adresinde sunar, GitHub'daki kesinti izleme 30 dakikadan eskiyse "kesinti" issue'su açar
# (e-posta gelir; sabah kontrolü de okur).
#   bash ~/ysfdurak.com/sunucu/kurulum-kalp.sh     (yeniden çalıştırmak güvenli)
# Caddy ayarı önce sunucunun kendi Caddy imajıyla doğrulanır; geçersizse Caddy'ye dokunulmaz (bozuk ayar bütün siteleri düşürür).
set -euo pipefail
cd "$(dirname "$0")"
sudo test -x /usr/local/bin/ysf-nobetci || { echo "Önce nöbetçi: bash ~/ysfdurak.com/sunucu/kurulum-nobetci.sh" >&2; exit 1; }

echo "== 1/4 Nöbetçi güncelleniyor ve ilk kalp atışı yazılıyor =="
sudo install -m 755 nobetci.sh /usr/local/bin/ysf-nobetci
sudo /usr/local/bin/ysf-nobetci >/dev/null 2>&1 || true
sudo cat /var/lib/ysf-kalp/nobetci.txt

echo "== 2/4 Caddy ayarı doğrulanıyor =="
cd altyapi
sudo docker compose build -q caddy
if ! sudo docker compose run --rm --no-deps -T caddy caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile; then
  echo "Caddy ayarı GEÇERSİZ: Caddy'ye dokunulmadı, siteler çalışmaya devam ediyor. Yukarıdaki çıktıyı Claude'a yapıştır." >&2
  exit 1
fi

echo "== 3/4 Caddy yeni ayarla başlatılıyor =="
sudo docker compose up -d caddy
bash ../caddy-kur.sh isaretle
sleep 5

echo "== 4/4 Dışarıdan kontrol =="
for _ in 1 2 3 4 5 6; do
  if curl -fsS -m 10 https://app.ysfdurak.com/nobetci | grep -q '^nobetci '; then
    curl -fsS -m 10 https://app.ysfdurak.com/nobetci
    curl -fsS -m 10 https://app.ysfdurak.com/ | grep -q 'çalışıyor' && echo "Ana sunucu sayfası da çalışıyor."
    echo "Tamam: kalp atışı dışarıdan okunuyor."
    exit 0
  fi
  sleep 5
done
echo "Kalp atışı dışarıdan okunamadı: sudo docker logs --tail 30 caddy çıktısını Claude'a yapıştır." >&2
exit 1
