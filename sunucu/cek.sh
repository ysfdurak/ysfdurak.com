#!/usr/bin/env bash
# Projenin kodunu çeker. Güncelleyici YSF_HEDEF ile testleri yeşil olan commit'i verir: yalnız o kurulur (24 Aralık 2026, YSF-05).
# Önceden "git pull" o anda dalda ne varsa onu alıyordu; arka arkaya iki birleşmede testi bitmemiş olan canlıya çıkabilirdi.
#   bash cek.sh KLASOR           → dalın son hâli (elle kurulum)
#   YSF_HEDEF=<sha> bash cek.sh KLASOR
set -euo pipefail
if [[ -n ${YSF_HEDEF:-} ]]; then git -C "$1" fetch -q origin && git -C "$1" merge -q --ff-only "$YSF_HEDEF"
else git -C "$1" pull -q; fi
