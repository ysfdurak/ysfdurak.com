#!/usr/bin/env bash
# Nöbetçi kurulumu: 10 dakikada bir her kabın belleğini, yeniden başlamasını ve /healthz cevabını kaydeder;
# çöküş, kesinti, bellek dolması, durmuş kap ve dolan disk için telefona (ntfy) haber verir.
#   bash ~/ysfdurak.com/sunucu/kurulum-nobetci.sh      (yeniden çalıştırmak güvenli: kayıtlar ve bildirim konusu korunur)
set -euo pipefail
cd "$(dirname "$0")"
for p in docker curl python3 numfmt; do command -v "$p" >/dev/null || { echo "Eksik program: $p" >&2; exit 1; }; done

sudo install -m 755 nobetci.sh /usr/local/bin/ysf-nobetci

# Bildirim konusu: tahmin edilemez bir ntfy konusu (konuyu bilen herkes bildirimi okuyabilir; içinde parola yok).
if ! sudo test -f /etc/ysf-nobetci.env; then
  echo "NOBETCI_URL=https://ntfy.sh/ysf-nobetci-$(openssl rand -hex 8)" | sudo tee /etc/ysf-nobetci.env >/dev/null
  sudo chmod 600 /etc/ysf-nobetci.env
fi

# İlk ölçüm bildirimsiz: bugüne kadar durmuş eski kaplar ve mevcut sayaçlar "bilinen" olarak işaretlensin,
# kurulum anında eski olaylar için telefon çalmasın.
sudo env NOBETCI_URL= /usr/local/bin/ysf-nobetci 2>/dev/null || true

echo '*/10 * * * * root /usr/local/bin/ysf-nobetci >> /var/log/ysf-nobetci.log 2>&1' | sudo tee /etc/cron.d/ysf-nobetci >/dev/null
sudo chmod 644 /etc/cron.d/ysf-nobetci
sudo ysf-nobetci dene

KONU=$(sudo grep ^NOBETCI_URL /etc/ysf-nobetci.env | cut -d/ -f4)
echo
echo "Nöbetçi kuruldu: 10 dakikada bir ölçüm (kayıt: /var/lib/ysf-nobetci/kayit.csv, 120 gün saklanır)."
echo "Telefon: ntfy uygulamasında şu konuya abone ol → $KONU  (deneme bildirimi şimdi gönderildi)"
echo "Özet:    sudo ysf-nobetci ozet        (son 14 gün; 'sudo ysf-nobetci ozet 3' son 3 gün)"
echo "Olaylar: sudo ysf-nobetci olaylar     (her çöküşün nedeni ve o anki günlük satırları)"
