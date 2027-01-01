#!/usr/bin/env bash
# İlan alarmı kurulumu: Upwork'te kurallara uyan yeni ilan çıkınca telefona (ntfy) haber verir (sunucu/ilan-alarm/).
# Yalnız resmî API ile ilan OKUR; teklif göndermez, hesapta işlem yapmaz.
#   cd ~/ysfdurak.com && git pull && bash sunucu/kurulum-ilan-alarm.sh        (ilk kurulum: anahtarı ve izni sorar)
#   bash ~/ysfdurak.com/sunucu/kurulum-ilan-alarm.sh                          (program değişince: anahtar ve izin korunur)
#   bash ~/ysfdurak.com/sunucu/kurulum-ilan-alarm.sh --anahtar                (Client ID / Secret'ı yenile)
# Anahtar: Upwork API Center → anahtarın ayrıntısı (Key = Client ID, Secret). Durumu "Active" olmalı.
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Eksik program: python3" >&2; exit 1; }
ORTAM=/etc/ysf-ilan-alarm.env
GERI_DONUS=https://ilan-alarm.ysfdurak.com/callback

echo "== 1/4 Program =="
python3 -m unittest -q ilan-alarm/test_ilan_alarm.py
sudo install -m 755 ilan-alarm/ilan_alarm.py /usr/local/bin/ysf-ilan-alarm

echo "== 2/4 Anahtar ve bildirim konusu =="
if [[ ${1:-} == --anahtar ]] || ! sudo test -s "$ORTAM"; then
  KONU=$(sudo grep -s '^ILAN_NTFY_URL=' "$ORTAM" | cut -d= -f2- || true)
  [[ -n $KONU ]] || KONU="https://ntfy.sh/ysf-ilan-$(openssl rand -hex 8)"
  read -rp "Upwork Key (Client ID): " CID; CID=${CID//[[:space:]]/}
  [[ $CID =~ ^[0-9a-f]{32}$ ]] || { echo "Client ID 32 haneli olmalı; hiçbir şey yazılmadı." >&2; exit 1; }
  echo "Upwork Secret'ı yapıştır (ekranda görünmez) ve Enter'a bas:"
  read -rs SEC; echo; SEC=${SEC//[[:space:]]/}
  [[ ${#SEC} -ge 8 ]] || { echo "Secret boş ya da çok kısa; hiçbir şey yazılmadı." >&2; exit 1; }
  printf 'ILAN_CLIENT_ID=%s\nILAN_CLIENT_SECRET=%s\nILAN_REDIRECT_URI=%s\nILAN_NTFY_URL=%s\n' "$CID" "$SEC" "$GERI_DONUS" "$KONU" \
    | sudo sh -c "umask 077; cat > $ORTAM"
  unset SEC
  echo "Anahtar $ORTAM dosyasına yazıldı (yalnız root okur)."
else
  echo "Var olan anahtar korunuyor (yenilemek için: --anahtar)."
fi
KONU=$(sudo grep '^ILAN_NTFY_URL=' "$ORTAM" | cut -d= -f2-)

echo "== 3/4 Deneme bildirimi ve Upwork izni =="
sudo /usr/local/bin/ysf-ilan-alarm dene
if ! sudo test -s /var/lib/ysf-ilan-alarm/token.json; then
  sudo /usr/local/bin/ysf-ilan-alarm yetki || { echo "İzin alınamadı; cron kurulmadı. Yeniden: sudo ysf-ilan-alarm yetki" >&2; exit 1; }
else
  echo "Upwork izni zaten var (yenilemek için: sudo ysf-ilan-alarm yetki)."
fi

echo "== 4/4 Cron =="
echo '*/10 * * * * root /usr/local/bin/ysf-ilan-alarm >> /var/log/ysf-ilan-alarm.log 2>&1' | sudo tee /etc/cron.d/ysf-ilan-alarm >/dev/null
sudo chmod 644 /etc/cron.d/ysf-ilan-alarm
echo
echo "İlan alarmı kuruldu: 10 dakikada bir yeni ilanlara bakar."
echo "Telefon: ntfy uygulamasında şu konuya abone ol → $KONU  (deneme bildirimi şimdi gönderildi)"
echo "Durum: sudo ysf-ilan-alarm durum    Kuralları denemek: sudo ysf-ilan-alarm kuru"
