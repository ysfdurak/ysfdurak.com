#!/usr/bin/env bash
# Güncelleyici kurulumu: birleşen değişiklik 5 dakika içinde sunucuya kendiliğinden kurulur (sunucu/guncelle/).
#   cd ~/ysfdurak.com && git pull && bash sunucu/kurulum-guncelle.sh      (ilk kurulum ve guncelle/ değişince; yeniden çalıştırmak güvenli)
# Önkoşul: tetikçi (/etc/ysf-tetik.env, GitHub anahtarı) ve nöbetçi (/etc/ysf-nobetci.env, telefon bildirimi) kurulu.
# Bakım yaparken durdur: sudo ysf-guncelle durdur   Aç: sudo ysf-guncelle devam   Durum: sudo ysf-guncelle durum
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Eksik program: python3" >&2; exit 1; }
[[ $USER != root ]] || { echo "yusuf kullanıcısıyla çalıştır (root değil): kurulumlar senin adınla yapılır." >&2; exit 1; }
DOCKER=$(command -v docker) || { echo "Docker yok: önce kurulum-2-docker.sh" >&2; exit 1; }
python3 -c 'import importlib.util as u; s=u.spec_from_file_location("g","guncelle/guncelle.py"); m=u.module_from_spec(s); s.loader.exec_module(m); print(len(m.projeler_oku("guncelle/projeler.txt")), "proje okundu")'
sudo test -s /etc/ysf-tetik.env || echo "UYARI: /etc/ysf-tetik.env yok; test sonuçları anahtarsız okunur (saatte 60 istek sınırı). Önce: bash sunucu/kurulum-tetik.sh"
sudo test -s /etc/ysf-nobetci.env || echo "UYARI: nöbetçi kurulu değil; telefona bildirim gitmez. Önce: bash sunucu/kurulum-nobetci.sh"

echo "== 1/4 Program ve liste =="
sudo install -m 755 guncelle/guncelle.py /usr/local/bin/ysf-guncelle
sudo install -d -m 755 /usr/local/share/ysf-guncelle
sudo install -m 644 guncelle/projeler.txt /usr/local/share/ysf-guncelle/projeler.txt

echo "== 2/4 Kurulum betikleri için şifresiz 'sudo docker' =="
# Betikler 'sudo docker' çağırır; cron'da şifre soracak kimse yok. $USER zaten docker grubunda (docker = root yetkisi),
# yani bu satır yeni yetki açmaz, yalnız şifre sorusunu kaldırır. Başka komut şifresiz olmaz.
SATIR="$USER ALL=(root) NOPASSWD: $DOCKER"
GECICI=$(mktemp); echo "$SATIR" > "$GECICI"
sudo visudo -cqf "$GECICI" || { rm -f "$GECICI"; echo "sudoers satırı geçersiz; hiçbir şey yazılmadı." >&2; exit 1; }
sudo install -m 440 -o root -g root "$GECICI" /etc/sudoers.d/ysf-guncelle; rm -f "$GECICI"
sudo -n "$DOCKER" ps -q >/dev/null && echo "Şifresiz docker: tamam."

echo "== 3/4 Deneme =="
sudo GUNCELLE_KULLANICI="$USER" GUNCELLE_EV="$HOME" /usr/local/bin/ysf-guncelle dene || { echo "Yukarıdaki SORUN satırlarını Claude'a yapıştır; cron kurulmadı." >&2; exit 1; }

echo "== 4/4 Cron =="
# Tetikçiyle aynı dakikaya düşmesin diye 2, 7, 12 ... geçe. runuser /usr/sbin'de: PATH cron'un varsayılanından geniş.
sudo tee /etc/cron.d/ysf-guncelle >/dev/null <<CRON
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
GUNCELLE_KULLANICI=$USER
GUNCELLE_EV=$HOME
2-59/5 * * * * root /usr/local/bin/ysf-guncelle >> /var/log/ysf-guncelle.log 2>&1
CRON
sudo chmod 644 /etc/cron.d/ysf-guncelle
sudo tee /etc/logrotate.d/ysf-guncelle >/dev/null <<'ROT'
/var/log/ysf-guncelle.log {
  weekly
  rotate 8
  compress
  missingok
  notifempty
}
ROT
echo
sudo GUNCELLE_KULLANICI="$USER" GUNCELLE_EV="$HOME" /usr/local/bin/ysf-guncelle durum
echo
echo "Güncelleyici kuruldu. 5 dakikada bir GitHub'a bakar; birleşen ve testleri yeşil değişikliği kurar, bozuksa eskiye döner."
echo "Her kurulum telefona bildirilir. İlk turda geride kalan projeler de kurulur."
