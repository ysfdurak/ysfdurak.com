#!/usr/bin/env bash
# Ortak çatı parçasını projeye kopyalar/günceller. Parça: arayuz, zaman, saat-dilimi, metin, mcp-kapisi, rol-yetki
#   bash sablonlar/ortak-cati/esitle.sh zaman ../kalkan src/cekirdek/ortak-zaman.js
#   bash sablonlar/ortak-cati/esitle.sh metin ../emanet emanet/ortak_metin.py
#   bash sablonlar/ortak-cati/esitle.sh arayuz ../otopano html/src/ortak-arayuz.js --klasik    # modülsüz sayfa: OrtakArayuz
# Kopya elle değiştirilmez; haftalık taramadaki "kopya-sapma" kuralı kaynaktan ayrılanı bildirir.
set -euo pipefail
k=$(cd "$(dirname "$0")" && pwd)
parca=${1:?parça ver}; proje=${2:?proje klasörü ver}; alt=${3:?hedef yol ver}
[ -d "$proje" ] || { echo "proje klasörü yok: $proje" >&2; exit 1; }
case "$alt" in
  *.py) dosya=$parca.py ;;
  *.js|*.mjs) dosya=$parca.mjs; [ "${4:-}" != --klasik ] || dosya=$parca.klasik.cjs ;;
  *) echo "hedef .py, .js ya da .mjs olmalı: $alt" >&2; exit 1 ;;
esac
[ -f "$k/$dosya" ] || { echo "$parca için $dosya yok" >&2; exit 1; }
mkdir -p "$(dirname "$proje/$alt")"; cp "$k/$dosya" "$proje/$alt"
if [ -f "$proje/tsconfig.json" ] && [ "${alt##*.}" = mjs ] && [ -f "$k/$parca.d.mts" ]; then cp "$k/$parca.d.mts" "$proje/${alt%.mjs}.d.mts"; fi
echo "$proje/$alt ← $dosya $(sed -nE "s/^((export )?const )?SURUM = '([^']+)'.*/\3/p" "$k/$dosya")"
