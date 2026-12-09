#!/usr/bin/env bash
# Ortak anahtar tabanlı çeviriyi bir projeye kopyalar/günceller:
#   bash araclar/i18n/esitle.sh ../zimmet [web]
# <web>/i18n.js (çalışma zamanı: __, __a, __c, ICU çoğul) ve tools/i18n/i18n_kontrol.py (CI denetimi).
# Projedeki kopyalar elle değiştirilmez; değişiklik burada yapılır, sonra bu betikle bütün projelere dağıtılır.
set -euo pipefail
hedef=${1:?proje klasörü}; web=${2:-web}
kaynak=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$hedef/$web" "$hedef/tools/i18n"
cp "$kaynak/i18n.js" "$hedef/$web/i18n.js"
cp "$kaynak/i18n_kontrol.py" "$hedef/tools/i18n/i18n_kontrol.py"
[ -f "$hedef/i18n.json" ] || printf '{"kaynaklar": ["%s/app.js"], "html": ["%s/index.html"], "katalog": "%s/i18n-en.js",\n "dokunma": [], "dokunma_desen": []}\n' "$web" "$web" "$web" > "$hedef/i18n.json"
echo "kopyalandı: $hedef/$web/i18n.js, $hedef/tools/i18n/i18n_kontrol.py"
