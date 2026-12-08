#!/usr/bin/env bash
# Aylık geri yükleme provasını kurar: her ayın 1'inde 04:17 (Europe/Istanbul; sunucu saati ilk-kurulum.sh'ta İstanbul),
# gece yedeğinden (03:30) sonra. İlk provayı hemen çalıştırır.
#   bash ~/ysfdurak.com/sunucu/kurulum-prova.sh     (yeniden çalıştırmak güvenli)
# Önce: kurulum-3-veritabani.sh (yedek) ve kurulum-nobetci.sh (bildirim konusu) kurulu olmalı.
set -euo pipefail
cd "$(dirname "$0")"
for p in docker rclone python3 openssl; do command -v "$p" >/dev/null || { echo "Eksik program: $p" >&2; exit 1; }; done
sudo test -f /etc/ysf-yedek.env || { echo "Önce yedek kurulmalı: bash ~/ysfdurak.com/sunucu/kurulum-3-veritabani.sh" >&2; exit 1; }
# Sonuç telefona gitmezse prova sessiz kalır (8 Aralık ilk kurulumda "BİLDİRİM (adres yok)"): bildirim adresi şart.
if ! sudo grep -qs '^NOBETCI_URL=https://' /etc/ysf-nobetci.env; then
  echo "Bildirim adresi yok (/etc/ysf-nobetci.env). Önce nöbetçiyi kur, telefonda gösterdiği konuya abone ol:" >&2
  echo "  bash ~/ysfdurak.com/sunucu/kurulum-nobetci.sh" >&2
  exit 1
fi

sudo install -m 755 geri-yukleme-provasi.sh /usr/local/bin/ysf-prova
sudo install -m 755 nobetci.sh /usr/local/bin/ysf-nobetci   # yedek ve prova tazeliği denetimi nöbetçide
# 04:17 TR = 01:17 UTC; cron sunucu saatiyle (Europe/Istanbul) çalışır.
echo '17 4 1 * * root /usr/local/bin/ysf-prova >> /var/log/ysf-prova.log 2>&1' | sudo tee /etc/cron.d/ysf-prova >/dev/null
sudo chmod 644 /etc/cron.d/ysf-prova

echo "İlk prova çalışıyor (birkaç dakika sürebilir)..."
if sudo /usr/local/bin/ysf-prova 2>&1 | sudo tee -a /var/log/ysf-prova.log; then
  echo; echo "Kuruldu. Sonuç telefona da geldi. Son durum: sudo ysf-prova durum"
else
  echo; echo "Prova BAŞARISIZ: nedeni yukarıda. Bunu bana (Claude'a) olduğu gibi yapıştır." >&2; exit 1
fi
