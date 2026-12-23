#!/usr/bin/env bash
# Claude oturumlarında PR işleri: GraphQL kapalı ve klonlar sığ olduğu için bilinen iki tuzağı kapatır.
#
# Hata defteri:
#   "gh pr create 403 veriyor"            → PR açma ve birleştirme REST API ile, açıklama dosyadan.
#   "Sığ klonda unrelated histories"       → main'i dala almadan önce sığ klon derinleştirilir.
#   "PR açarken 422 head invalid"          → dal henüz gönderilmemiş; ac önce dalı gönderir.
#   "PR testler başlamadan birleşti"       → birlestir, beklenen iş akışları listede yoksa durur.
#   "Paralel ajanlar birbirinin dalını değiştirdi" → ac, yerel taban dalı origin'den ilerideyse durur.
#
# Kullanım (depo klasörünün içinden):
#   bash araclar/claude/pr.sh ac <baslik> <aciklama-dosyasi> [taban=main]   # geçerli dal için PR açar, numarayı yazar
#   bash araclar/claude/pr.sh guncelle [taban=main]                         # sığsa derinleştirir, tabanı dala alır
#   bash araclar/claude/pr.sh birlestir <pr-no> [squash]                    # beklenen testler bitmiş ve yeşilse birleştirir
# Depo adı `git remote get-url origin`'den okunur; DEPO ortam değişkeni başka depo seçmez (farklıysa durur).
set -euo pipefail
KOMUT=${1:-}
depo() { git remote get-url origin | sed -E 's#(\.git)?$##; s#.*github\.com[:/]##'; }
# Depo yalnız klasörden okunur. DEPO=… vermek başka depoyu seçmez: 21 Aralık 2026'da `DEPO=ysfdurak/video-zaman-etudu
# pr.sh birlestir 59` ysfdurak.com klasöründen çalıştı ve ysfdurak.com'un 59 numaralı PR'ına gitti (o PR çoktan
# birleşmişti, zarar olmadı). DEPO verilip klasörün deposundan farklıysa iş başlamadan durulur.
if [[ -n ${DEPO:-} && $KOMUT != "" && $DEPO != "$(depo)" ]]; then
  echo "Durdu: DEPO=$DEPO verilmiş ama bu klasörün deposu $(depo). pr.sh depoyu klasörden okur: o deponun klasörüne geç (cd) ve DEPO'suz çalıştır." >&2
  exit 2
fi

# PR açmadan önce depoda kendi kapısı olan, sık unutulan denetimler (Aralık 2026: PWA önbellek adı üç depoda unutuldu,
# Python önbellek dosyası iki PR'a girdi). Depoda betik yoksa atlanır.
# Silinen artık (--diff-filter=d) engellenmez: depoya girmiş .pyc temizlenebilsin.
on_kontrol() {
  local TABAN=$1
  git fetch -q origin "$TABAN" 2>/dev/null || true
  if [[ -f tools/sw-kontrol.mjs ]]; then node tools/sw-kontrol.mjs "origin/$TABAN" || { echo "PR açılmadı: sw.js CACHE adını yükselt." >&2; exit 1; }; fi
  if [[ -f tools/sw-surum.mjs ]]; then node tools/sw-surum.mjs --check || { echo "PR açılmadı: node tools/sw-surum.mjs çalıştır." >&2; exit 1; }; fi
  # Aralık 2026: Kesit kaynak dalında release-manifest özetleri güncellenmeden PR açıldı, CI'da kırmızı çıktı.
  for k in tests/artifact.cjs tests/manifest.cjs; do
    if [[ -f $k ]]; then node "$k" >/dev/null || { echo "PR açılmadı: $k kırmızı (release-manifest özetlerini güncelle)." >&2; exit 1; }; fi
  done
  local artik
  artik=$(git diff --name-only --diff-filter=d "origin/$TABAN...HEAD" 2>/dev/null | grep -E '(^|/)__pycache__/|\.pyc$|(^|/)\.DS_Store$' || true)
  [[ -z $artik ]] || { echo "PR açılmadı, derleme artığı: $artik" >&2; exit 1; }
  # 21 Aralık 2026: paralel alt ajanlar aynı klasörde çalışınca birinin commit'i yerel main'e (ya da başkasının dalına)
  # düştü. Yerel taban dalı origin'den ilerideyse o commit'ler hiçbir PR'a girmemiş demektir: önce sahibini bul.
  if git rev-parse -q --verify "refs/heads/$TABAN" >/dev/null && git rev-parse -q --verify "refs/remotes/origin/$TABAN" >/dev/null; then
    local ileri
    ileri=$(git rev-list --count "origin/$TABAN..refs/heads/$TABAN")
    if [[ $ileri -gt 0 ]]; then
      echo "PR açılmadı: yerel $TABAN, origin/$TABAN'dan $ileri commit ileride (başka bir oturumun commit'i $TABAN'a düşmüş olabilir):" >&2
      git log --oneline "origin/$TABAN..refs/heads/$TABAN" >&2
      echo "Commit'leri ait oldukları dala taşı, sonra: git branch -f $TABAN origin/$TABAN. Paralel işte her ajan kendi 'git worktree add' klasöründe çalışır." >&2
      exit 1
    fi
  fi
}

# Verilen commit'te her PR'da koşması gereken iş akışları: pull_request tetikli ve yol süzgeci (paths) olmayanlar.
# Yol süzgeçli olan PR'ın dosyalarına göre hiç başlamayabilir; başlamışsa sonucu check-runs'ta denetlenir.
beklenen_isler() {
  local f
  git ls-tree -r --name-only "$1" -- .github/workflows | { grep -E '\.ya?ml$' || true; } | while read -r f; do
    git show "$1:$f" | awk '
      /^on:.*[^a-z_]pull_request([^a-z_]|$)/ { var = 1 }
      /^on:/ { icinde = 1; next }
      /^[^ #]/ { icinde = 0 }
      !icinde { next }
      /^ +- *pull_request *(#.*)?$/ { var = 1 }
      match($0, /^ +pull_request *:/) { var = 1; match($0, /^ +/); girinti = RLENGTH; blok = 1; if ($0 ~ /paths/) yol = 1; next }
      blok && /[^ ]/ && $0 !~ /^ *#/ { match($0, /^ */); if (RLENGTH <= girinti) blok = 0; else if ($0 ~ /^ +paths(-ignore)? *:/) yol = 1 }
      END { exit !(var && !yol) }' && echo "$f" || true
  done
}

case $KOMUT in
  ac)
    BASLIK=${2:?başlık}; DOSYA=${3:?açıklama dosyası}; TABAN=${4:-main}
    [[ -s $DOSYA ]] || { echo "Açıklama dosyası boş ya da yok: $DOSYA" >&2; exit 1; }
    DAL=$(git rev-parse --abbrev-ref HEAD)
    [[ $DAL != "$TABAN" ]] || { echo "Taban dalındasın ($TABAN); önce bir dal aç." >&2; exit 1; }
    on_kontrol "$TABAN"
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
    # Artık depoda tutulmayan üretilmiş dosyalar (23 Aralık 2026) eski dallarda "silindi/değişti" çakışması verir: silinir.
    if ! git merge --no-edit "origin/$TABAN"; then
      for F in docs/ogrenme/kitapcik/hata-defteri.json docs/ogrenme/kitapcik-kalite.json docs/ALAN_HARITASI.md; do
        [[ -z $(git ls-files -u -- "$F") ]] || git rm -q --cached -- "$F"; rm -f "$F"
      done
      KALAN=$(git ls-files -u | cut -f2 | sort -u)
      [[ -z $KALAN ]] || { echo "Elle çözülecek çakışma:" $KALAN >&2; exit 1; }
      git commit -q --no-edit
    fi
    ;;
  birlestir)
    NO=${2:?pr numarası}; YOL=${3:-squash}
    # 23 Aralık 2026: otopano #17 için komut Bütçe klasöründe çalıştı; oradaki #17 bir ay önce birleşmişti, GitHub yine
    # "successfully merged" dedi ve asıl PR açık kaldı. Birleşmiş ya da kapalı PR'da durulur, başlığı ve depo yazılır.
    KAPALI=$(gh api "repos/$(depo)/pulls/$NO" --jq 'select(.merged == true or .state == "closed") | .title // "başlıksız"')
    [[ -z $KAPALI ]] || { echo "Durdu: $(depo) #$NO zaten kapalı ya da birleşmiş (\"$KAPALI\"). Doğru deponun klasöründe misin?" >&2; exit 1; }
    SHA=$(gh api "repos/$(depo)/pulls/$NO" --jq .head.sha)
    KIRMIZI=$(gh api "repos/$(depo)/commits/$SHA/check-runs?per_page=100" \
      --jq '[.check_runs[] | select(.status != "completed" or (.conclusion | IN("success","skipped","neutral") | not)) | .name] | join(", ")')
    [[ -z $KIRMIZI ]] || { echo "Bekleyen ya da başarısız kontroller: $KIRMIZI" >&2; exit 1; }
    # Listede kırmızı olmaması yetmez: testler henüz listeye girmemiş olabilir (sorgu-haritasi #38, 17 Aralık 2026).
    git fetch -q origin "$SHA"
    BEKLENEN=$(beklenen_isler "$SHA")
    if [[ -n $BEKLENEN ]]; then
      YESIL=$(gh api "repos/$(depo)/actions/runs?head_sha=$SHA&event=pull_request&per_page=100" \
        --jq '[.workflow_runs[]] | group_by(.path)[] | max_by(.run_number) | select(.status == "completed" and (.conclusion | IN("success","skipped","neutral"))) | .path')
      EKSIK=$(grep -vxF -f <(echo "$YESIL") <<<"$BEKLENEN" || true)
      [[ -z $EKSIK ]] || { echo "Birleştirilmedi, bu commit'te henüz yeşil bitmeyen iş akışı:" $EKSIK "(hiç başlamıyorsa PR'da çakışma olabilir)" >&2; exit 1; }
    fi
    # sha: denetimden sonra dala yeni commit geldiyse GitHub birleştirmeyi reddeder.
    gh api -X PUT "repos/$(depo)/pulls/$NO/merge" -f merge_method="$YOL" -f sha="$SHA" --jq .message
    # Açık işler listesi (docs/YAPILACAKLAR.md) birleşen PR'ı hemen düşürsün (19 Aralık 2026: liste paralel sohbetlerde
    # geride kaldı). Erişim yoksa sessiz geçer; zamanlanmış eşitleme zaten birkaç saatte bir koşar.
    gh api -X POST repos/ysfdurak/ysfdurak.com/actions/workflows/yapilacaklar-esitle.yml/dispatches -f ref=main >/dev/null 2>&1 || true
    ;;
  *) sed -n '2,14p' "$0"; exit 2 ;;
esac
