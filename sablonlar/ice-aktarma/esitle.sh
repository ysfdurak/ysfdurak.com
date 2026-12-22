#!/usr/bin/env bash
# İçe aktarma paketini bir projeye kopyalar/günceller (ortak çatı paket 1):
#   bash sablonlar/ice-aktarma/esitle.sh ../kiyas web/js/ice-aktarma.js       # tarayıcı ya da Node (ESM)
#   bash sablonlar/ice-aktarma/esitle.sh ../shiftflow shiftflow/engine/ice_aktarma.py
#   bash sablonlar/ice-aktarma/esitle.sh ../warehouse-decision-lab src/core/ice-aktarma.js --klasik   # modülsüz sayfa: IceAktarma
# Hedef .py ise Python eşi, değilse ice-aktarma.mjs kopyalanır (ad ve uzantı projeye göre seçilebilir: .js, .mjs).
# Kopya elle değiştirilmez; haftalık taramadaki "kopya-sapma" kuralı kaynaktan ayrılan kopyayı bildirir.
set -euo pipefail
kaynak=$(cd "$(dirname "$0")" && pwd)
proje=${1:?proje klasörü ver}
alt=${2:?hedef yol ver (ör. web/js/ice-aktarma.js ya da paket/ice_aktarma.py)}
[ -d "$proje" ] || { echo "proje klasörü yok: $proje" >&2; exit 1; }
case "$alt" in
  *.py) dosya=ice_aktarma.py ;;
  *.js|*.mjs) dosya=ice-aktarma.mjs; [ "${3:-}" != --klasik ] || dosya=ice-aktarma.klasik.cjs ;;
  *) echo "hedef .py, .js ya da .mjs olmalı: $alt" >&2; exit 1 ;;
esac
hedef="$proje/$alt"
mkdir -p "$(dirname "$hedef")"
cp "$kaynak/$dosya" "$hedef"
# TypeScript projesinde tür dosyası da gelir (hedef .mjs ise .d.mts)
if [ -f "$proje/tsconfig.json" ] && [ "${alt##*.}" = mjs ]; then cp "$kaynak/ice-aktarma.d.mts" "${hedef%.mjs}.d.mts"; fi
surum=$(sed -nE "s/^((export )?const )?SURUM = '([^']+)'.*/\3/p" "$kaynak/$dosya")
echo "$hedef ← içe aktarma $surum ($dosya)"
