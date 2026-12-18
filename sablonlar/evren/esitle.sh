#!/usr/bin/env bash
# Evren paketini bir projeye kopyalar: bash sablonlar/evren/esitle.sh <proje klasörü> [hedef yol, varsayılan evren/evren.json]
# Kopya elle değiştirilmez; haftalık taramadaki "kopya-sapma" kuralı kaynaktan ayrılan kopyayı bildirir.
set -euo pipefail
kaynak="$(cd "$(dirname "$0")" && pwd)/evren.json"
proje="${1:?proje klasörü ver}"
hedef="$proje/${2:-evren/evren.json}"
mkdir -p "$(dirname "$hedef")"
cp "$kaynak" "$hedef"
echo "$hedef ← evren $(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['surum'])" "$kaynak")"
