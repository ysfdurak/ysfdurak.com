#!/usr/bin/env bash
# Bir projeye ortak portföy kurallarını PR'da koşturan çağıran iş akışını ekler (24 Aralık 2026):
#   bash araclar/portfoy/kurallari-ekle.sh ../emanet
# Ortak iş akışı: .github/workflows/portfoy-kurallari.yml; kapsam.py çağıranı olmayan depoyu bulgu sayar.
set -euo pipefail
proje=${1:?proje klasörü ver}
[ -d "$proje/.git" ] || { echo "git deposu değil: $proje" >&2; exit 1; }
hedef="$proje/.github/workflows/portfoy-kurallari.yml"
mkdir -p "$(dirname "$hedef")"
cat > "$hedef" <<'YML'
# Ortak portföy kuralları (ysfdurak.com araclar/guvenlik/tara.py) bu deponun PR'ında: yalnız PR'ın eklediği yeni
# orta/YÜKSEK bulgu kırmızıdır; eski bulgular haftalık güvenlik taramasında kalır. Ortak iş akışı ve gerekçe:
# ysfdurak/ysfdurak.com/.github/workflows/portfoy-kurallari.yml
name: Portföy kuralları
on:
  pull_request:
permissions:
  contents: read
concurrency:
  group: portfoy-kurallari-${{ github.ref }}
  cancel-in-progress: true
jobs:
  kurallar:
    uses: ysfdurak/ysfdurak.com/.github/workflows/portfoy-kurallari.yml@main
YML
echo "$hedef"
