#!/usr/bin/env bash
# Ortak ölçüm ve geri bildirim servisini kurar ya da günceller: https://olcum.ysfdurak.com
# Önce Cloudflare DNS'te "olcum" için A kaydı (sunucu IP'si, proxy açık) açılmış olmalı.
# yusuf kullanıcısıyla çalıştırılır. Tekrar çalıştırmak güvenlidir (günceller, .env'e dokunmaz).
set -euo pipefail
DIZIN=~/ysfdurak.com/sunucu/olcum

echo "== 1/4 Kod =="
# Betik kendi deposunu günceller. Bash çalışan dosyayı satır satır okur; çekilen yeni sürüm bu çalıştırmada görünmez,
# eski adımlar koşar (18 Aralık 2026: yeni anahtar adımı ilk çalıştırmada hiç çalışmadı). Çekince yeni sürümle baştan başla.
if [[ -z ${KURULUM_GUNCEL:-} ]]; then
  git -C ~/ysfdurak.com pull -q
  exec env KURULUM_GUNCEL=1 bash "$(realpath "$0")" "$@"
fi
cd $DIZIN

echo "== 2/4 Veritabanı ve ayarlar (.env) =="
if [[ ! -f .env ]]; then
  DB_SIFRE=$(openssl rand -hex 24)
  YONETIM_SIFRE=$(openssl rand -base64 18 | tr -d '/+=' | cut -c1-20)
  # Rol varsa yalnızca şifresi yenilenir; yoksa rol ve veritabanı oluşturulur.
  if sudo docker exec postgres psql -U admin -tAc "SELECT 1 FROM pg_roles WHERE rolname='olcum'" | grep -q 1; then
    sudo docker exec -i postgres psql -U admin -v ON_ERROR_STOP=1 -c "ALTER ROLE olcum PASSWORD '$DB_SIFRE';" >/dev/null
  else
    sudo docker exec -i postgres psql -U admin -v ON_ERROR_STOP=1 >/dev/null <<SQL
CREATE ROLE olcum LOGIN PASSWORD '$DB_SIFRE';
CREATE DATABASE olcum OWNER olcum;
REVOKE ALL ON DATABASE olcum FROM PUBLIC;
SQL
  fi
  umask 077
  sed -e "s|^DATABASE_URL=.*|DATABASE_URL=postgres://olcum:$DB_SIFRE@postgres:5432/olcum|" \
      -e "s|^YONETIM_SIFRE=.*|YONETIM_SIFRE=$YONETIM_SIFRE|" \
      .env.example > .env
  unset DB_SIFRE
  echo ".env oluşturuldu (yalnızca sen okuyabilirsin)."
  YENI=1
else
  echo ".env zaten var, dokunulmadı."
  YENI=0
fi

# Pusula'nın kendi ölçümünü ortak panele çekmek için okuma anahtarı (iki tarafa aynısı yazılır; tekrar çalıştırmak güvenli).
if ! grep -q '^PUSULA_ISTATISTIK_ANAHTARI=.\+' .env; then
  ANAHTAR=$(openssl rand -hex 32)
  sed -i '/^PUSULA_ISTATISTIK_ANAHTARI=/d' .env && echo "PUSULA_ISTATISTIK_ANAHTARI=$ANAHTAR" >> .env
  echo "Pusula okuma anahtarı üretildi."
fi
ANAHTAR=$(grep '^PUSULA_ISTATISTIK_ANAHTARI=' .env | cut -d= -f2)
PUSULA_ENV=~/pusula-is-takip/.env
# Pusula kendi geri bildirimini tutar; yeni görüş gelince haberi bu servis verir (iç ağ, aynı anahtar).
HABER_SATIRI=GERI_BILDIRIM_HABER_URL=http://olcum:8080/ic/geri-bildirim-haberi
if [[ -f $PUSULA_ENV ]] && ! { grep -qx "ISTATISTIK_OKUMA_ANAHTARI=$ANAHTAR" $PUSULA_ENV && grep -qx "$HABER_SATIRI" $PUSULA_ENV; }; then
  sed -i -e '/^ISTATISTIK_OKUMA_ANAHTARI=/d' -e '/^GERI_BILDIRIM_HABER_URL=/d' $PUSULA_ENV
  [[ -z $(tail -c1 $PUSULA_ENV) ]] || echo >> $PUSULA_ENV   # son satır satır sonuyla bitmiyorsa yapışmasın
  printf '%s\n' "ISTATISTIK_OKUMA_ANAHTARI=$ANAHTAR" "$HABER_SATIRI" >> $PUSULA_ENV
  (cd ~/pusula-is-takip/deploy && sudo docker compose -f docker-compose.ortak.yml up -d --build)
  echo "Pusula'ya okuma anahtarı ve geri bildirim haber adresi yazıldı, Pusula yeniden başlatıldı."
elif [[ ! -f $PUSULA_ENV ]]; then
  echo "Not: Pusula kurulu değil; panelde 'ulaşılamadı' görünür. Pusula'yı kurduktan sonra bu betiği yeniden çalıştır."
fi
unset ANAHTAR

# Ölçüm sağlığı testinin anahtarı (.github/workflows/olcum-saglik.yml). Boşsa üretilir; aynı değer GitHub sırrına yazılmalı.
# Değer ekrana basılmaz: bir kez okumak için  grep '^OLCUM_SENTETIK_ANAHTARI=' ~/ysfdurak.com/sunucu/olcum/.env | cut -d= -f2
if ! grep -q '^OLCUM_SENTETIK_ANAHTARI=.\+' .env; then
  sed -i '/^OLCUM_SENTETIK_ANAHTARI=/d' .env
  [[ -z $(tail -c1 .env) ]] || echo >> .env
  echo "OLCUM_SENTETIK_ANAHTARI=$(openssl rand -hex 32)" >> .env
  echo "Ölçüm sağlığı anahtarı üretildi. GitHub sırrına (ysfdurak.com → OLCUM_SENTETIK_ANAHTARI) eklemeyi unutma."
fi

# Haber kanalı boşsa nöbetçinin telefon konusu kullanılır (kullanıcı zaten abone): görüş gelince sessiz kalmasın.
if ! grep -q '^KURULUM_HABER_URL=.\+' .env; then
  NOBETCI=$(sudo grep -s '^NOBETCI_URL=https://' /etc/ysf-nobetci.env | cut -d= -f2- || true)
  if [[ -n $NOBETCI ]]; then
    sed -i '/^KURULUM_HABER_URL=/d' .env
    [[ -z $(tail -c1 .env) ]] || echo >> .env
    echo "KURULUM_HABER_URL=$NOBETCI" >> .env
    echo "Haber kanalı: nöbetçinin telefon konusu kullanılacak."
  fi
  unset NOBETCI
fi

echo "== 3/4 Ölçüm servisi derleniyor ve başlatılıyor =="
sudo docker compose up -d --build

echo "== 4/4 Caddy yönlendirmesi =="
bash ~/ysfdurak.com/sunucu/caddy-kur.sh   # yalnız sunucu/altyapi değiştiyse; önce doğrular

for i in {1..30}; do
  sudo docker exec olcum wget -qO- http://127.0.0.1:8080/saglik >/dev/null 2>&1 && break
  sleep 2
done
sudo docker logs --tail 5 olcum
echo
echo "== Haber kanalı denemesi (telefona/e-postaya 'Deneme' gelmeli) =="
sudo docker exec olcum node src/haber-dene.js || echo "UYARI: geri bildirim gelince HABER GELMEZ. Kayıtlar yine yönetim sayfasında. Çözüm: bash ~/ysfdurak.com/sunucu/kurulum-nobetci.sh, sonra bu betiği yeniden çalıştır."
echo
echo "TAMAM. Yönetim sayfası: https://olcum.ysfdurak.com/yonetim"
if [[ $YENI == 1 ]]; then
  echo "Kullanıcı adı: yusuf"
  echo "Şifre: $YONETIM_SIFRE"
  echo "Şifreyi şimdi bir şifre yöneticisine kaydet. Unutursan: grep YONETIM_SIFRE $DIZIN/.env"
fi
