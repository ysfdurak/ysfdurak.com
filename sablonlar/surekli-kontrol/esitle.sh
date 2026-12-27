#!/usr/bin/env bash
# Sürekli kontrolün ortak parçasını bir projeye kopyalar/günceller:
#   bash sablonlar/surekli-kontrol/esitle.sh ../video-zaman-etudu Web/tests/altin        # tarayıcı/Node uyarlayıcısı
#   bash sablonlar/surekli-kontrol/esitle.sh ../sorgu-haritasi tests/altin --python      # uyarlayici.py kullanan proje
# Yarış kodu hep güncellenir. İş akışı yalnız yoksa kurulur: kurulum adımları projeye göre düzenlenir.
set -euo pipefail
kaynak=$(cd "$(dirname "$0")" && pwd)
proje=${1:?proje klasörü ver}
alt=${2:?soru klasörünü ver (ör. tests/altin)}
[ -d "$proje" ] || { echo "proje klasörü yok: $proje" >&2; exit 1; }
[[ "$alt" =~ ^[A-Za-z0-9._/-]+$ ]] || { echo "klasör adında yalnız harf, rakam, . _ - / olabilir: $alt" >&2; exit 1; }
mkdir -p "$proje/$alt"
cp "$kaynak/yaris.mjs" "$proje/$alt/yaris.mjs"
if [ "${3:-}" = "--python" ]; then cp "$kaynak/yaris_isci.py" "$proje/$alt/yaris_isci.py"; uzanti=py; else uzanti=mjs; fi
surum=$(sed -nE 's/^export const SURUM = "([^"]+)".*/\1/p' "$kaynak/yaris.mjs")
echo "$proje/$alt ← sürekli kontrol $surum"
akis="$proje/.github/workflows/surekli-kontrol.yml"
if [ -e "$akis" ]; then echo "$akis var, dokunulmadı."; else
  mkdir -p "$(dirname "$akis")"
  sed -e "s#^  ALTIN: .*#  ALTIN: $alt#" -e "s#^  UYARLAYICI: .*#  UYARLAYICI: uyarlayici.$uzanti#" "$kaynak/surekli-kontrol.yml" > "$akis"
  echo "$akis kuruldu; projenin bağımlılıkları varsa 'Bağımlılıklar' adımını doldur."
fi
