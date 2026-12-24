#!/usr/bin/env bash
# Zimmet'ı ortak altyapıya kurar: https://zimmet.ysfdurak.com
# yusuf kullanıcısıyla çalıştırılır. Tekrar çalıştırmak güvenlidir (günceller, .env'e dokunmaz).
# Ayrıntı: github.com/ysfdurak/zimmet → docs/SUNUCU_KURULUMU.md
set -euo pipefail
DIZIN=~/zimmet

echo "== 1/4 Kod =="
if [[ -d $DIZIN/.git ]]; then bash ~/ysfdurak.com/sunucu/cek.sh $DIZIN; else git clone -q https://github.com/ysfdurak/zimmet.git $DIZIN; fi
cd $DIZIN

echo "== 2/4 Ayarlar (.env) =="
if [[ ! -f .env ]]; then
  # Demo modu: ziyaretçi başına sentetik alan, giriş ve PIN yok. MCP anahtarı burada üretilir, ekrana yazılmaz.
  umask 077
  sed -e "s|^MCP_ENABLED=.*|MCP_ENABLED=true|" \
      -e "s|^MCP_ANAHTARLARI=.*|MCP_ANAHTARLARI=$(openssl rand -hex 32)|" \
      .env.example > .env
  echo ".env oluşturuldu (yalnızca sen okuyabilirsin). MCP anahtarı: grep MCP_ANAHTARLARI ~/zimmet/.env"
else
  echo ".env zaten var, dokunulmadı."
fi

echo "== 3/4 Zimmet derleniyor ve başlatılıyor =="
cd deploy && sudo docker compose -f docker-compose.ortak.yml up -d --build

echo "== 4/4 Caddy yönlendirmesi =="
bash ~/ysfdurak.com/sunucu/caddy-kur.sh   # yalnız sunucu/altyapi değiştiyse; önce doğrular

for i in {1..30}; do
  sudo docker exec zimmet node -e "fetch('http://127.0.0.1:8080/healthz').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))" 2>/dev/null && break
  sleep 2
done
sudo docker logs --tail 10 zimmet
echo
echo "TAMAM. 1-2 dakika sonra aç: https://zimmet.ysfdurak.com (\"Deneme alanını aç\")"
