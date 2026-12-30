#!/usr/bin/env bash
# İstatistik arşivi kurulumu (24 Aralık 2026): her gece 00:43 TR'de sunucu toplar, gizli istatistik deposuna yazar.
# Önceden GitHub Actions'ta koşuyordu; gizli depo dakikaları ödeme sınırına takılınca iş hiç başlamadı (23 Aralık).
#   cd ~/ysfdurak.com && git pull && bash sunucu/kurulum-istatistik.sh      (ilk kurulum: anahtar sorar, dağıtım anahtarı üretir)
#   bash ~/ysfdurak.com/sunucu/kurulum-istatistik.sh --anahtar               (GitHub anahtarını yenile, ör. süresi dolunca)
# GitHub anahtarı: https://github.com/settings/personal-access-tokens/new
#   Repository access: All repositories · Permissions → Repository → Administration: Read-only, Actions: Read-only
#   (Metadata kendiliğinden gelir). Yazma izni gerekmez: depoya yalnız aşağıda üretilen dağıtım anahtarı yazar.
set -euo pipefail
cd "$(dirname "$0")"
for p in python3 git curl ssh-keygen timeout; do command -v $p >/dev/null || { echo "Eksik program: $p" >&2; exit 1; }; done

echo "== 1/5 Program =="
sudo install -m 755 istatistik/ysf-istatistik.sh /usr/local/bin/ysf-istatistik
sudo install -d -m 700 /etc/ysf-istatistik /var/lib/ysf-istatistik

echo "== 2/5 GitHub anahtarı (salt okunur) =="
if [[ ${1:-} == --anahtar ]] || ! sudo test -s /etc/ysf-istatistik.env; then
  echo "GitHub anahtarını yapıştır (ekranda görünmez) ve Enter'a bas:"
  read -rs TOK; echo
  TOK=${TOK//[[:space:]]/}
  [[ $TOK =~ ^(github_pat_|ghp_)[A-Za-z0-9_]+$ ]] || { echo "Anahtar biçimi tanınmadı (github_pat_ ile başlamalı); hiçbir şey yazılmadı." >&2; exit 1; }
  printf 'GH_TRAFIK=%s\n' "$TOK" | sudo sh -c 'umask 077; cat > /etc/ysf-istatistik.env'
  unset TOK
  echo "Anahtar /etc/ysf-istatistik.env dosyasına yazıldı (yalnız root okur)."
else
  echo "Var olan anahtar korunuyor (yenilemek için: --anahtar)."
fi

echo "== 3/5 Dağıtım anahtarı (yalnız istatistik deposuna yazar) =="
if ! sudo test -s /etc/ysf-istatistik/anahtar; then
  sudo ssh-keygen -q -t ed25519 -N '' -C "ysf-istatistik@$(hostname)" -f /etc/ysf-istatistik/anahtar
fi
if ! sudo /usr/local/bin/ysf-istatistik yazma >/dev/null 2>&1; then
  echo
  echo "Bu anahtarı istatistik deposuna ekle: https://github.com/ysfdurak/istatistik/settings/keys/new"
  echo "  Title: sunucu · Key: aşağıdaki satır · 'Allow write access' İŞARETLİ"
  echo "  Anahtar zaten listede ama 'Read-only' yazıyorsa önce sil (izin sonradan değişmez): https://github.com/ysfdurak/istatistik/settings/keys"
  echo
  sudo cat /etc/ysf-istatistik/anahtar.pub
  echo
  read -rp "Ekledikten sonra Enter'a bas... " _
fi

echo "== 4/5 Deneme =="
sudo /usr/local/bin/ysf-istatistik dene || { echo "Yukarıdaki satırı Claude'a yapıştır; zamanlayıcı kurulmadı." >&2; exit 1; }

echo "== 5/5 Zamanlayıcı =="
# 21:43 UTC = 00:43 TR (GitHub gününü UTC'ye göre kapatır). 01:43 UTC yedek: o günün kaydı varsa kendini atlar.
# Persistent: sunucu o saatte kapalıysa açılınca koşar.
sudo tee /etc/systemd/system/ysf-istatistik.service >/dev/null <<'BIRIM'
[Unit]
Description=GitHub istatistik arşivi (ysfdurak.com/sunucu/istatistik)
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/local/bin/ysf-istatistik --varsa-atla
TimeoutStartSec=50min
BIRIM
sudo tee /etc/systemd/system/ysf-istatistik.timer >/dev/null <<'BIRIM'
[Unit]
Description=İstatistik arşivi her gece

[Timer]
OnCalendar=*-*-* 21:43:00 UTC
OnCalendar=*-*-* 01:43:00 UTC
Persistent=true

[Install]
WantedBy=timers.target
BIRIM
sudo systemctl daemon-reload
sudo systemctl enable --now ysf-istatistik.timer >/dev/null
systemctl list-timers ysf-istatistik.timer --no-pager | head -3
echo
echo "Kuruldu. Hemen bir koşu: sudo systemctl start ysf-istatistik && journalctl -u ysf-istatistik -n 30 --no-pager"
echo "Her gece organik indirme özeti, bir de düşen koşu telefona (nöbetçinin ntfy konusu) bildirilir."
