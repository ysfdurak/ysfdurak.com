#!/usr/bin/env bash
# Sorgu bütçesi şablonunu bir projeye kopyalar/günceller:
#   bash sablonlar/sorgu-butcesi/esitle.sh ../kalkan tests/sorgu-butcesi.mjs      # Node (node:test)
#   bash sablonlar/sorgu-butcesi/esitle.sh ../emanet tests/sorgu_butcesi.py       # Python (unittest/pytest)
# Hedef .py ise Python eşi, değilse sorgu-butcesi.mjs kopyalanır. Kopya elle değiştirilmez; "kopya-sapma" kuralı bildirir.
# Bütçe dosyası (tests/sorgu-butcesi.json) ve test (tests/sorgu-butcesi.test.*) projenin kendisidir: README.md.
set -euo pipefail
kaynak=$(cd "$(dirname "$0")" && pwd)
proje=${1:?proje klasörü ver}
alt=${2:?hedef yol ver (ör. tests/sorgu-butcesi.mjs ya da tests/sorgu_butcesi.py)}
[ -d "$proje" ] || { echo "proje klasörü yok: $proje" >&2; exit 1; }
case "$alt" in
  *.py) dosya=sorgu_butcesi.py ;;
  *.js|*.mjs) dosya=sorgu-butcesi.mjs ;;
  *) echo "hedef .py, .js ya da .mjs olmalı: $alt" >&2; exit 1 ;;
esac
hedef="$proje/$alt"
mkdir -p "$(dirname "$hedef")"
cp "$kaynak/$dosya" "$hedef"
surum=$(sed -nE "s/^(export const )?SURUM = ['\"]([^'\"]+)['\"].*/\2/p" "$kaynak/$dosya")
echo "$hedef ← sorgu bütçesi $surum ($dosya)"
