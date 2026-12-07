#!/usr/bin/env bash
# pr.sh guncelle testi: sığ klonda main'i dala almak "unrelated histories" vermeden çalışmalı. Ağ gerekmez.
# Çalıştırma: bash araclar/claude/test_pr.sh
set -euo pipefail
BETIK=$(cd "$(dirname "$0")" && pwd)/pr.sh
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
git() { command git -c user.name=t -c user.email=t@t -c init.defaultBranch=main "$@"; }
export -f git
git init -q "$T/kaynak"
for i in 1 2 3; do echo $i > "$T/kaynak/d$i"; git -C "$T/kaynak" add -A; git -C "$T/kaynak" commit -qm "c$i"; done
git clone -q --depth 1 "file://$T/kaynak" "$T/klon"
git -C "$T/klon" checkout -qb ozellik
echo dal > "$T/klon/dal"; git -C "$T/klon" add -A; git -C "$T/klon" commit -qm dal
echo 4 > "$T/kaynak/d4"; git -C "$T/kaynak" add -A; git -C "$T/kaynak" commit -qm c4
[[ $(git -C "$T/klon" rev-parse --is-shallow-repository) == true ]] || { echo "HATA: test klonu sığ değil"; exit 1; }
(cd "$T/klon" && bash "$BETIK" guncelle main >/dev/null)
[[ -f $T/klon/d4 && -f $T/klon/dal ]] && echo "ok   sığ klonda main dala alındı" || { echo "HATA: birleştirme olmadı"; exit 1; }
[[ $(git -C "$T/klon" rev-parse --is-shallow-repository) == false ]] && echo "ok   klon derinleştirildi" || { echo "HATA: hâlâ sığ"; exit 1; }
