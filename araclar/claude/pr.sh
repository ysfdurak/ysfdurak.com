#!/usr/bin/env bash
# Claude oturumlarında PR işleri: GraphQL kapalı ve klonlar sığ olduğu için bilinen iki tuzağı kapatır.
#
# Hata defteri:
#   "gh pr create 403 veriyor"            → PR açma ve birleştirme REST API ile, açıklama dosyadan.
#   "Sığ klonda unrelated histories"       → main'i dala almadan önce sığ klon derinleştirilir.
#   "PR açarken 422 head invalid"          → dal henüz gönderilmemiş; ac önce dalı gönderir.
#
# Kullanım (depo klasörünün içinden):
#   bash araclar/claude/pr.sh ac <baslik> <aciklama-dosyasi> [taban=main]   # geçerli dal için PR açar, numarayı yazar
#   bash araclar/claude/pr.sh guncelle [taban=main]                         # sığsa derinleştirir, tabanı dala alır
#   bash araclar/claude/pr.sh birlestir <pr-no> [squash]                    # CI yeşilse birleştirir
# Depo adı `git remote get-url origin`'den okunur.
set -euo pipefail
KOMUT=${1:-}
depo() { git remote get-url origin | sed -E 's#(\.git)?$##; s#.*github\.com[:/]##'; }

case $KOMUT in
  ac)
    BASLIK=${2:?başlık}; DOSYA=${3:?açıklama dosyası}; TABAN=${4:-main}
    [[ -s $DOSYA ]] || { echo "Açıklama dosyası boş ya da yok: $DOSYA" >&2; exit 1; }
    DAL=$(git rev-parse --abbrev-ref HEAD)
    [[ $DAL != "$TABAN" ]] || { echo "Taban dalındasın ($TABAN); önce bir dal aç." >&2; exit 1; }
    git push -q -u origin "$DAL"   # gönderilmemiş dalla API "422 head invalid" verir; güncel dalda işlem yapmaz
    gh api "repos/$(depo)/pulls" -f title="$BASLIK" -f head="$DAL" -f base="$TABAN" -F body=@"$DOSYA" --jq '.number, .html_url'
    ;;
  guncelle)
    TABAN=${2:-main}
    if [[ $(git rev-parse --is-shallow-repository) == true ]]; then
      echo "Sığ klon: ortak geçmiş için derinleştiriliyor"
      git fetch -q --unshallow origin || git fetch -q --depth=1000 origin
    fi
    git fetch -q origin "$TABAN"
    git merge --no-edit "origin/$TABAN"
    ;;
  birlestir)
    NO=${2:?pr numarası}; YOL=${3:-squash}
    SHA=$(gh api "repos/$(depo)/pulls/$NO" --jq .head.sha)
    KIRMIZI=$(gh api "repos/$(depo)/commits/$SHA/check-runs?per_page=100" \
      --jq '[.check_runs[] | select(.status != "completed" or (.conclusion | IN("success","skipped","neutral") | not)) | .name] | join(", ")')
    [[ -z $KIRMIZI ]] || { echo "Bekleyen ya da başarısız kontroller: $KIRMIZI" >&2; exit 1; }
    gh api -X PUT "repos/$(depo)/pulls/$NO/merge" -f merge_method="$YOL" --jq .message
    ;;
  *) sed -n '2,13p' "$0"; exit 2 ;;
esac
