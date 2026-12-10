#!/usr/bin/env bash
# Tetikçi kurulumu: gece testleri ve diğer zamanlanmış GitHub iş akışları sunucudan, takvimdeki saatte başlar
# (sunucu/tetik/takvim.txt, Türkiye saati). GitHub'ın kendi zamanlayıcısı 7–14 saat gecikiyordu (Aralık 2026).
#   cd ~/ysfdurak.com && git pull && bash sunucu/kurulum-tetik.sh             (ilk kurulum: anahtarı sorar)
#   bash ~/ysfdurak.com/sunucu/kurulum-tetik.sh                               (takvim değişince: anahtar korunur)
#   bash ~/ysfdurak.com/sunucu/kurulum-tetik.sh --anahtar                     (anahtarı yenile, ör. süresi dolunca)
# Anahtar: GitHub → Settings → Developer settings → Fine-grained tokens → Generate new token.
#   Repository access: All repositories · Permissions → Repository → Actions: Read and write (başka izin gerekmez).
set -euo pipefail
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Eksik program: python3" >&2; exit 1; }
python3 -c 'from zoneinfo import ZoneInfo; ZoneInfo("Europe/Istanbul")' 2>/dev/null \
  || { echo "Saat dilimi verisi yok: sudo apt-get install -y tzdata" >&2; exit 1; }
TETIK_TAKVIM=tetik/takvim.txt python3 -c 'import importlib.util as u; s=u.spec_from_file_location("t","tetik/tetik.py"); m=u.module_from_spec(s); s.loader.exec_module(m); print(len(m.takvim_oku()), "takvim satırı okundu")'

echo "== 1/4 Program ve takvim =="
sudo install -m 755 tetik/tetik.py /usr/local/bin/ysf-tetik
sudo install -d -m 755 /usr/local/share/ysf-tetik
sudo install -m 644 tetik/takvim.txt /usr/local/share/ysf-tetik/takvim.txt

echo "== 2/4 Anahtar =="
if [[ ${1:-} == --anahtar ]] || ! sudo test -s /etc/ysf-tetik.env; then
  echo "GitHub anahtarını yapıştır (ekranda görünmez) ve Enter'a bas:"
  read -rs TOK; echo
  TOK=${TOK//[[:space:]]/}
  [[ $TOK =~ ^(github_pat_|ghp_)[A-Za-z0-9_]+$ ]] || { echo "Anahtar biçimi tanınmadı (github_pat_ ile başlamalı); hiçbir şey yazılmadı." >&2; exit 1; }
  printf 'GITHUB_TOKEN=%s\n' "$TOK" | sudo sh -c 'umask 077; cat > /etc/ysf-tetik.env'
  unset TOK
  echo "Anahtar /etc/ysf-tetik.env dosyasına yazıldı (yalnız root okur)."
else
  echo "Var olan anahtar korunuyor (yenilemek için: --anahtar)."
fi

echo "== 3/4 Okuma denemesi (anahtar her iş akışını görüyor mu) =="
sudo /usr/local/bin/ysf-tetik dene || { echo "Yukarıdaki SORUN satırlarını Claude'a yapıştır; cron kurulmadı." >&2; exit 1; }

echo "== 4/4 Yazma denemesi ve cron =="
# İş izleme zararsızdır (günde bir koşar, yalnız okur ve gerekirse issue açar): anahtarın başlatma izni burada denenir.
sudo /usr/local/bin/ysf-tetik simdi ysfdurak.com is-izleme.yml || { echo "Başlatma izni yok: anahtarda Actions 'Read and write' olmalı. Cron kurulmadı." >&2; exit 1; }
echo '*/5 * * * * root /usr/local/bin/ysf-tetik >> /var/log/ysf-tetik.log 2>&1' | sudo tee /etc/cron.d/ysf-tetik >/dev/null
sudo chmod 644 /etc/cron.d/ysf-tetik
echo
sudo /usr/local/bin/ysf-tetik durum
echo
echo "Tetikçi kuruldu: 5 dakikada bir takvime bakar. Başlatılamayan iş telefona (nöbetçinin ntfy konusu) bildirilir."
echo "Durum: sudo ysf-tetik durum    Elle: sudo ysf-tetik simdi <depo> <iş-akışı.yml>"
