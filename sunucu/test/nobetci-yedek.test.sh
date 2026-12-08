#!/usr/bin/env bash
# nobetci.sh "yedek" denetimi: gece yedeği ya da aylık prova durursa haber verir, günde bir kez.
# Çalıştırma: bash sunucu/test/nobetci-yedek.test.sh
set -uo pipefail
BETIK=$(cd "$(dirname "$0")" && pwd)/../nobetci.sh
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export NOBETCI_URL= NOBETCI_KOK=$T/kok NOBETCI_YEDEK_YER=$T/yedek NOBETCI_PROVA_DOSYA=$T/son.json
mkdir -p "$T/yedek"
HATA=0
bak() { # $1 ad, $2 çıktıda beklenen (boşsa hiç haber yok)
  local c; c=$(bash "$BETIK" yedek 2>&1)
  if [[ -z $2 && -z $c ]] || [[ -n $2 && $c == *"$2"* ]]; then echo "ok   $1"; else echo "HATA $1: '$c'"; HATA=1; fi
}
touch "$T/yedek/tum-veritabanlari_x.sql.gz" "$T/son.json"
bak "yedek ve prova taze: haber yok" ""
touch -d "30 hours ago" "$T/yedek/tum-veritabanlari_x.sql.gz"
bak "yedek 26 saatten eski: haber" "Gece yedeği alınmadı"
bak "aynı gün ikinci kez haber yok" ""
rm -f "$T/yedek/"*; rm -rf "$T/kok"
bak "hiç yedek yok: haber" "Gece yedeği alınmadı"
touch "$T/yedek/tum-veritabanlari_y.sql.gz"; touch -d "40 days ago" "$T/son.json"
bak "prova 35 günden eski: haber" "Geri yükleme provası çalışmıyor"
# Kalp atışı (8 Aralık): her ölçümde yazılır, Docker cevap vermese bile (nöbetçi yaşıyor demektir)
export NOBETCI_KALP_YER=$T/kalp
mkdir -p "$T/bin"; printf '#!/bin/sh\nexit 1\n' > "$T/bin/docker"; chmod +x "$T/bin/docker"
PATH=$T/bin:$PATH bash "$BETIK" >/dev/null 2>&1
if grep -qE '^nobetci [0-9]{9,} ' "$T/kalp/nobetci.txt" 2>/dev/null && [[ $(stat -c %a "$T/kalp/nobetci.txt") == 644 ]]; then
  echo "ok   kalp atışı yazıldı (herkes okuyabilir, Caddy kabı için)"
else echo "HATA kalp atışı yok: $(cat "$T/kalp/nobetci.txt" 2>&1)"; HATA=1; fi
exit $HATA
