#!/usr/bin/env bash
# Ortak çevirmeni bir projeye kopyalar/günceller: bash araclar/ceviri/esitle.sh ../zimmet [web]
# web/ceviri.js (çalışma zamanı) ve tools/ceviri/ceviri_kontrol.py (CI denetimi). Projedeki kopyalar elle değiştirilmez.
set -euo pipefail
hedef=${1:?proje klasörü}; web=${2:-web}
kaynak=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$hedef/$web" "$hedef/tools/ceviri"
cp "$kaynak/ceviri.js" "$hedef/$web/ceviri.js"
cp "$kaynak/ceviri_kontrol.py" "$hedef/tools/ceviri/ceviri_kontrol.py"
[ -f "$hedef/ceviri.json" ] || printf '{"sozluk": "%s/ceviri-en.js", "kaynaklar": ["%s/app.js", "%s/index.html"],\n "dokunma": [], "dokunma_desen": []}\n' "$web" "$web" "$web" > "$hedef/ceviri.json"
echo "kopyalandı: $hedef/$web/ceviri.js, $hedef/tools/ceviri/ceviri_kontrol.py"
