#!/usr/bin/env bash
# Ortak anahtar tabanlı çeviriyi bir projeye kopyalar/günceller:
#   bash araclar/i18n/esitle.sh ../zimmet [web] [python-paketi]
# <web>/i18n.js (çalışma zamanı: __, __a, __c, __v, __d, __n, ICU çoğul), tools/i18n/ (CI denetimi: i18n_kontrol.py ve
# Python kaynaklarını okuyan donustur_py.py) ve Python sunucusu varsa <paket>/i18n.py.
# Projedeki kopyalar elle değiştirilmez; değişiklik burada yapılır, sonra bu betikle bütün projelere dağıtılır.
set -euo pipefail
hedef=${1:?proje klasörü}; web=${2:-web}
kaynak=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$hedef/$web" "$hedef/tools/i18n"
cp "$kaynak/i18n.js" "$hedef/$web/i18n.js"
cp "$kaynak/i18n_kontrol.py" "$kaynak/donustur_py.py" "$kaynak/gorunen_turkce.js" "$hedef/tools/i18n/"
[ -n "${3:-}" ] && cp "$kaynak/i18n.py" "$hedef/$3/i18n.py"
# Node sunucusu varsa (server/): istek dili ara katmanı; server/i18n.js projeye özeldir (katalog yolu), kopyalanmaz
[ -d "$hedef/server" ] && cp "$kaynak/i18n-sunucu.mjs" "$hedef/server/i18n-sunucu.mjs"
[ -f "$hedef/i18n.json" ] || printf '{"kaynaklar": ["%s/app.js"], "html": ["%s/index.html"], "katalog": "%s/i18n-en.js",\n "dokunma": [], "dokunma_desen": []}\n' "$web" "$web" "$web" > "$hedef/i18n.json"
echo "kopyalandı (sunucu varsa server/i18n-sunucu.mjs da): $hedef/$web/i18n.js, $hedef/tools/i18n/i18n_kontrol.py"
