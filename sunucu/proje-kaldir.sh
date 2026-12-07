#!/usr/bin/env bash
# Bir compose projesini adıyla kaldırır ve gerçekten gittiğini sayarak doğrular.
#
# Neden (hata defteri: "compose down hiçbir şey yapmadan bitti", 7 Aralık 2026): compose proje adını klasör
# adından türetir. Başka adla kurulmuş bir projede `cd <klasör> && docker compose down` hatasız biter ama hiçbir
# şeyi kaldırmaz. Bu betik adı `docker compose ls` listesinde arar, yoksa durur; kaldırdıktan sonra kap, ağ ve
# birim sayar, kalan varsa hata verir.
#
# Kullanım:
#   bash sunucu/proje-kaldir.sh <proje-adi>              # kap ve ağ gider, birimler (veri) kalır
#   bash sunucu/proje-kaldir.sh <proje-adi> --birimler   # birimler de gider: VERİ SİLİNİR, adı yazarak onaylarsın
#   bash sunucu/proje-kaldir.sh <proje-adi> --birimler --evet   # onaysız (yalnız deneme kurulumları için)
# Ad: `docker compose ls -a` çıktısındaki NAME sütunu. Docker grubunda değilsen başına sudo ekle.
set -euo pipefail
DOCKER=${DOCKER:-docker}
AD=${1:-}
BIRIM=0; EVET=0
for a in "${@:2}"; do
  case $a in
    --birimler) BIRIM=1 ;;
    --evet) EVET=1 ;;
    *) echo "Bilinmeyen seçenek: $a" >&2; exit 2 ;;
  esac
done
if [[ -z $AD ]]; then
  echo "Kullanım: bash sunucu/proje-kaldir.sh <proje-adi> [--birimler] [--evet]" >&2
  echo "Projeler (NAME sütunu):" >&2; $DOCKER compose ls -a >&2 || true
  exit 2
fi

ADLAR=$($DOCKER compose ls -a --format json | python3 -c 'import json,sys; print("\n".join(p["Name"] for p in json.load(sys.stdin)))')
if ! grep -qx -- "$AD" <<<"$ADLAR"; then
  echo "\"$AD\" adlı compose projesi yok. Klasör adı proje adı olmayabilir; NAME sütunundan birini ver:" >&2
  printf '  %s\n' $ADLAR >&2
  exit 1
fi

say() { # $1: container|network|volume
  local f="label=com.docker.compose.project=$AD"
  case $1 in
    container) $DOCKER ps -aq --filter "$f" ;;
    network) $DOCKER network ls -q --filter "$f" ;;
    volume) $DOCKER volume ls -q --filter "$f" ;;
  esac | grep -c . || true
}

echo "== $AD: kap $(say container), ağ $(say network), birim $(say volume)"
if (( BIRIM )); then
  echo "!! --birimler: bu projenin birimleri (veritabanı dahil) silinecek. Önce yedek: sudo ysf-yedek"
  if (( ! EVET )); then
    read -rp "Onaylamak için proje adını yaz ($AD): " ONAY
    [[ $ONAY == "$AD" ]] || { echo "Onay yok, hiçbir şey yapılmadı."; exit 1; }
  fi
  $DOCKER compose -p "$AD" down -v --remove-orphans
else
  $DOCKER compose -p "$AD" down --remove-orphans
fi

KAP=$(say container); AG=$(say network); BR=$(say volume)
echo "== Sonra: kap $KAP, ağ $AG, birim $BR"
if (( KAP || AG )) || (( BIRIM && BR )); then
  echo "HATA: kaldırma tamamlanmadı; yukarıdaki sayılara bak (docker ps -a, docker network ls, docker volume ls)." >&2
  exit 1
fi
(( BIRIM )) || { (( BR )) && echo "Not: $BR birim (veri) duruyor; silmek için --birimler."; }
echo "Tamam: $AD kaldırıldı."
