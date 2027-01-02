#!/usr/bin/env bash
# Claude oturumlarında PR işleri: GraphQL kapalı ve klonlar sığ olduğu için bilinen iki tuzağı kapatır.
#
# Hata defteri:
#   "gh pr create 403 veriyor"            → PR açma ve birleştirme REST API ile, açıklama dosyadan.
#   "Sığ klonda unrelated histories"       → main'i dala almadan önce sığ klon derinleştirilir.
#   "PR açarken 422 head invalid"          → dal henüz gönderilmemiş; ac önce dalı gönderir.
#   "PR testler başlamadan birleşti"       → birlestir, beklenen iş akışları listede yoksa durur.
#   "Paralel ajanlar birbirinin dalını değiştirdi" → ac, yerel taban dalı origin'den ilerideyse durur.
#   "Yük sorunu birleştikten sonraki gece çıktı" → birlestir, gece yük testindeki projenin sunucu kodunu değiştiren PR'ı
#                                               o dalla koşmuş yeşil bir ortak yük testi görmeden birleştirmez (yuk_kapisi).
#   "Kural sıkılaştı, eski sorunlar bir gecede kırmızı" → birlestir, ortak gece kuralının dosyasını değiştiren PR'ı o dalla
#                                               bütün hedeflerde koşmuş yeşil taban koşusu görmeden birleştirmez (taban_kapisi).
#   "Zincirin altı önce birleşti, yarım sürüm paketlendi" → birlestir, dalına açık başka PR varken durur.
#
# Kullanım (depo klasörünün içinden):
#   bash araclar/claude/pr.sh ac <baslik> <aciklama-dosyasi> [taban=main]   # geçerli dal için PR açar, numarayı yazar (TASLAK=1: taslak)
#   bash araclar/claude/pr.sh guncelle [taban=main]                         # sığsa derinleştirir, tabanı dala alır
#   bash araclar/claude/pr.sh gonder <pr-no>                                # açık PR'a yeni commit: hızlı denetim, gönder, bekle
#   bash araclar/claude/pr.sh bekle <pr-no>                                 # kontrolleri bekler; İLK kırmızıda durur
#   bash araclar/claude/pr.sh hazir <pr-no>                                 # taslaktan çıkarır (kullanıcı onayından sonra)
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
  # 30 Aralık 2026: ysfdurak.com #840'ta eskiyen iddia testi ve üretilmemiş soru bankası iki ayrı turda CI'da görüldü;
  # her tur 10 dakikayı geçti. İkisi de yerelde saniyeler sürer.
  if [[ -f tools/ogrenme-kitapcik.py ]]; then
    python3 tools/ogrenme-kitapcik.py >/dev/null
    git diff --quiet -- docs/ogrenme || { echo "Gönderilmedi: soru bankası kitapçığın gerisindeydi, yeniden üretildi; docs/ogrenme değişikliğini commit'le." >&2; exit 1; }
  fi
  if [[ -f scripts/iddialar.test.mjs ]]; then node --test scripts/iddialar.test.mjs >/dev/null || { echo "Gönderilmedi: node --test scripts/iddialar.test.mjs kırmızı." >&2; exit 1; }; fi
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
# Yük kapısı (24 Aralık 2026). Gece yük testi yalnız ana dalda koşuyordu; yük sorunu ancak birleştikten sonraki gece
# görünüyordu. Emanet'te 21, 23 ve 24 Aralık düzeltmelerinin her biri birleşip ertesi gece başka bir yük sorunu
# çıkardı; hata defterinde yük ve eşzamanlılık en çok tekrar eden tema (son 15 günde 16 tekrar). Kapı: depo gece yük
# testinde hedefse ve PR sunucu kodunu (belge, test, iş akışı dışı; kayıtta klasor varsa yalnız o klasör) değiştiriyorsa,
# ysfdurak.com'da bu dalla (dallar=<depo>=<dal>) ve depodaki bütün kayıtları hedefleyerek koşmuş, PR'ın son commit'inden
# yeni ve yeşil bir ortak-yuk-testi aranır. Yeşil: hata %1'in altında, p95 800 ms'nin altında, sistematik hata yok, ajanda
# ağır bulgu yok (ozet.py). Bilerek atlamak: YUK_KAPISI_GEREKCE="..." (gerekçe çıktıya yazılır).
YUK_PROJELER=${YUK_PROJELER:-$(cd "$(dirname "$0")/../.." && pwd)/sablonlar/kurum-paketi/yuk/ortak/projeler.json}
# PR'ın dosyaları yük kapısına giriyorsa hedeflenecek kayıtlar (boşluklu); girmiyorsa boş. Kapı ve erken başlatma aynı kuralı kullanır.
yuk_kayitlari() { # <depo adı> <dosyalar>
  python3 - "$YUK_PROJELER" "$1" "$2" <<'PY'
import json, re, sys
d = json.load(open(sys.argv[1]))["projeler"]
ad, dosyalar = sys.argv[2], [f for f in sys.argv[3].splitlines() if f]
kayit = {k: v for k, v in d.items() if v["depo"].split("/")[-1] == ad and (v.get("senaryo") or v.get("k6"))}
belge = re.compile(r"(^|/)(docs?|tests?|\.github)/|\.(md|txt)$|(^|/)(README|CHANGELOG|DURUM|SECURITY|LICENSE)[^/]*$")
sunucu = [f for f in dosyalar if not belge.search(f)]
klasor = [v["klasor"].rstrip("/") + "/" for v in kayit.values() if v.get("klasor")]
if klasor:
    sunucu = [f for f in sunucu if any(f.startswith(k) for k in klasor)]
print(" ".join(sorted(kayit)) if kayit and sunucu else "")
PY
}
# 30 Aralık 2026 (#843): yük testi 26 dakika sürer; "birleştir" denince başlatıldığı için kullanıcı baştan sona bekledi.
# PR açılınca ve yeni commit gidince kendiliğinden başlar, öteki kontrollerle yan yana koşar. Taslakta başlamaz. Başlatılamazsa
# PR'ı bozmaz, yalnız yazar; kapı birleştirirken yine arar. YUK_ERKEN=0 kapatır.
yuk_baslat() { # <pr no>
  local ad dosyalar kayitlar dal bilgi
  [[ ${YUK_ERKEN:-1} == 1 && -f $YUK_PROJELER ]] || return 0
  bilgi=$(gh api "repos/$(depo)/pulls/$1" --jq '"\(.draft) \(.head.ref)"') || return 0
  [[ $bilgi != true\ * ]] || return 0
  dal=${bilgi#* }; ad=$(basename "$(depo)")
  dosyalar=$(gh api "repos/$(depo)/pulls/$1/files?per_page=100" --jq '.[].filename') || return 0
  kayitlar=$(yuk_kayitlari "$ad" "$dosyalar") || return 0
  [[ -n $kayitlar ]] || return 0
  if gh api -X POST repos/ysfdurak/ysfdurak.com/actions/workflows/ortak-yuk-testi.yml/dispatches -f ref=main \
    -f "inputs[hedefler]=${kayitlar// /,}" -f "inputs[dallar]=$ad=$dal" >/dev/null; then
    echo "Yük testi başladı ($kayitlar; ~26 dk): birleştirmeden önce yeşil olmalı." >&2
  else echo "Yük testi başlatılamadı; birlestir komutu elle başlatma satırını verir." >&2; fi
}
yuk_kapisi() {
  local no=$1 sha=$2 ad kayitlar dosyalar dal zaman kosular sonuc
  [[ -f $YUK_PROJELER ]] || return 0
  ad=$(basename "$(depo)")
  dosyalar=$(gh api "repos/$(depo)/pulls/$no/files?per_page=100" --jq '.[].filename')
  kayitlar=$(yuk_kayitlari "$ad" "$dosyalar")
  [[ -n $kayitlar ]] || return 0
  if [[ -n ${YUK_KAPISI_GEREKCE:-} ]]; then echo "Yük kapısı bilerek atlandı ($kayitlar): $YUK_KAPISI_GEREKCE" >&2; return 0; fi
  dal=$(gh api "repos/$(depo)/pulls/$no" --jq .head.ref)
  zaman=$(gh api "repos/$(depo)/commits/$sha" --jq .commit.committer.date)
  # Yalnız gereken alanlar: 50 koşunun tam JSON'u (~640 KB) argüman sınırını aşıyordu, python hiç çalışmadan kapı
  # "yük testi yok" diyordu (24 Aralık 2026, diyalog-atolyesi#87: yeşil koşu varken durdu).
  kosular=$(gh api "repos/ysfdurak/ysfdurak.com/actions/workflows/ortak-yuk-testi.yml/runs?event=workflow_dispatch&per_page=50" \
    --jq '[.workflow_runs[] | {display_title, conclusion, status, created_at, html_url}]')
  sonuc=$(python3 - "$kosular" "$ad=$dal" "$kayitlar" "$zaman" <<'PY'
import json, sys
kosular, aranan, kayitlar, zaman = json.loads(sys.argv[1] or "[]"), sys.argv[2], sys.argv[3].split(), sys.argv[4]
def uyar(k):
    parca = k.get("display_title", "").split(" · ")
    if len(parca) < 3 or aranan not in parca[1].split(","):
        return False
    return set(kayitlar) <= set(parca[2].split(",")) and k.get("created_at", "") >= zaman
for k in sorted(filter(uyar, kosular), key=lambda k: k["created_at"], reverse=True):
    print(("yesil " if k.get("conclusion") == "success" else "suruyor " if k.get("status") != "completed" else "kirmizi ") + k.get("html_url", ""))
    break
PY
) || { echo "Birleştirilmedi: yük kapısı denetlenemedi (koşu listesi okunamadı)." >&2; return 1; }
  case $sonuc in
    yesil*) return 0 ;;
    suruyor*) echo "Birleştirilmedi: bu dalın yük testi sürüyor: ${sonuc#* }" >&2 ;;
    kirmizi*) echo "Birleştirilmedi: bu dalın yük testi kırmızı (ayrıntı günlükte, ozet.md): ${sonuc#* }" >&2 ;;
    *) echo "Birleştirilmedi: $ad gece yük testinde ($kayitlar) ve bu PR sunucu kodunu değiştiriyor; son commit'ten sonra bu dalla koşmuş yük testi yok. Başlat:" >&2
       echo "  gh api -X POST repos/ysfdurak/ysfdurak.com/actions/workflows/ortak-yuk-testi.yml/dispatches -f ref=main -f 'inputs[hedefler]=${kayitlar// /,}' -f 'inputs[dallar]=$ad=$dal'" >&2 ;;
  esac
  echo "Bilerek atlamak için: YUK_KAPISI_GEREKCE=\"neden\" bash $0 birlestir $no" >&2
  return 1
}

# Taban kapısı (25 Aralık 2026). 24 Aralık'ta ortak yük testinin kuralını keskinleştiren iki PR (#666, #672) birleşti;
# aynı gece eski sorunlar (Nabız kurum 403, komşu senaryoya sızan giriş değişkeni, Zimmet tekrarlı hata) bir gecede
# kırmızıya döndü. Gece bütün projelerde koşan ortak kuralın dosyasını değiştiren ysfdurak.com PR'ı, o dalla bütün
# hedeflerde koşmuş, son commit'ten yeni ve yeşil bir koşu görmeden birleşmez (dosya ↔ iş akışı: araclar/portfoy/taban.py
# KURALLAR). Koşu kırmızıysa: yeni kuralın bulduğu eski sorun ya düzeltilir ya da sahibi ve en çok 7 günlük son tarihiyle
# araclar/portfoy/taban-borcu.json'a yazılır; gece özeti onu "BORÇ (bilinen)" diye ayrı gösterir. Bilerek atlamak:
# TABAN_KAPISI_GEREKCE="...". TABAN_DEPO yalnız test içindir.
TABAN_PY=${TABAN_PY:-$(cd "$(dirname "$0")/../.." && pwd)/araclar/portfoy/taban.py}
taban_kapisi() {
  local no=$1 sha=$2 gerekli dal zaman is ad kosular sonuc durdu=0 gecici
  [[ $(depo) == "${TABAN_DEPO:-ysfdurak/ysfdurak.com}" && -f $TABAN_PY ]] || return 0
  gerekli=$(gh api "repos/$(depo)/pulls/$no/files?per_page=100" --jq '.[].filename' | python3 "$TABAN_PY" kapi -)
  [[ -n $gerekli ]] || return 0
  if [[ -n ${TABAN_KAPISI_GEREKCE:-} ]]; then echo "Taban kapısı bilerek atlandı ($(cut -f1 <<<"$gerekli" | xargs)): $TABAN_KAPISI_GEREKCE" >&2; return 0; fi
  dal=$(gh api "repos/$(depo)/pulls/$no" --jq .head.ref)
  zaman=$(gh api "repos/$(depo)/commits/$sha" --jq .commit.committer.date)
  gecici=$(mktemp)
  while IFS=$'\t' read -r is ad; do
    gh api "repos/$(depo)/actions/workflows/$is/runs?branch=$dal&per_page=30" \
      --jq '[.workflow_runs[] | {display_title, head_branch, conclusion, status, created_at, html_url}]' > "$gecici" 2>/dev/null || echo "[]" > "$gecici"
    sonuc=$(python3 "$TABAN_PY" karar "$is" "$dal" "$zaman" "$gecici") || { echo "Birleştirilmedi: taban kapısı denetlenemedi ($is)." >&2; durdu=1; continue; }
    case $sonuc in
      yesil*) ;;
      suruyor*) echo "Birleştirilmedi: $ad taban koşusu sürüyor: ${sonuc#* }" >&2; durdu=1 ;;
      kirmizi*) echo "Birleştirilmedi: $ad taban koşusu kırmızı: ${sonuc#* }" >&2
                echo "  Bulgu yeni kuralın bulduğu eski sorunsa düzelt ya da araclar/portfoy/taban-borcu.json'a yaz (sahip PR/issue, son tarih ≤ 7 gün), dala gönder, yeniden koştur." >&2; durdu=1 ;;
      *) echo "Birleştirilmedi: bu PR $ad kuralını değiştiriyor; son commit'ten sonra bu dalla bütün hedeflerde koşmuş taban koşusu yok. Başlat:" >&2
         echo "  gh api -X POST repos/$(depo)/actions/workflows/$is/dispatches -f ref=$dal" >&2; durdu=1 ;;
    esac
  done <<<"$gerekli"
  rm -f "$gecici"
  [[ $durdu == 0 ]] && return 0
  echo "Bilerek atlamak için: TABAN_KAPISI_GEREKCE=\"neden\" bash $0 birlestir $no" >&2
  return 1
}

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

# İlk kırmızıda durur: 30 Aralık 2026'da kırmızı 2. dakikada belliydi, bekleyen döngü en uzun iş bitene kadar 10 dakika bekledi.
bekle() {
  local no=$1 sha satirlar kirmizi bitis=$((SECONDS + ${BEKLE_SINIR:-1200}))
  # Gönderimden hemen sonra API bir süre eski commit'i döndürür; gonder yerel commit'i verir (2 Ocak 2027: eski kırmızı yeni sanıldı).
  sha=${2:-$(gh api "repos/$(depo)/pulls/$no" --jq .head.sha)}
  sleep "${BEKLE_ILK:-30}"
  while :; do
    satirlar=$(gh api "repos/$(depo)/commits/$sha/check-runs?per_page=100" --jq '.check_runs[] | "\(.status)\t\(.conclusion)\t\(.name)"')
    kirmizi=$(awk -F'\t' '$1=="completed" && $2!~/^(success|skipped|neutral)$/ {print $3}' <<<"$satirlar")
    [[ -z $kirmizi ]] || { echo "Kırmızı: $kirmizi" >&2; return 1; }
    if [[ -n $satirlar ]] && ! grep -qv '^completed' <<<"$satirlar"; then echo "Yeşil"; return 0; fi
    [[ $SECONDS -lt $bitis ]] || { echo "Süre doldu, hâlâ süren: $(awk -F'\t' '$1!="completed"{print $3}' <<<"$satirlar" | paste -sd, -)" >&2; return 1; }
    sleep "${BEKLE_ARA:-20}"
  done
}

case $KOMUT in
  bekle) bekle "${2:?pr numarası}" ;;
  gonder)
    NO=${2:?pr numarası}
    on_kontrol "$(gh api "repos/$(depo)/pulls/$NO" --jq .base.ref)"
    git push -q origin "HEAD:$(gh api "repos/$(depo)/pulls/$NO" --jq .head.ref)"
    yuk_baslat "$NO"
    bekle "$NO" "$(git rev-parse HEAD)" ;;
  ac)
    BASLIK=${2:?başlık}; DOSYA=${3:?açıklama dosyası}; TABAN=${4:-main}
    [[ -s $DOSYA ]] || { echo "Açıklama dosyası boş ya da yok: $DOSYA" >&2; exit 1; }
    DAL=$(git rev-parse --abbrev-ref HEAD)
    [[ $DAL != "$TABAN" ]] || { echo "Taban dalındasın ($TABAN); önce bir dal aç." >&2; exit 1; }
    on_kontrol "$TABAN"
    git push -q -u origin "$DAL"   # gönderilmemiş dalla API "422 head invalid" verir; güncel dalda işlem yapmaz
    # TASLAK=1: taslak (draft) PR; projenin "Sıradaki sürüm" PR'ı böyle açılır (docs/YOL_HARITASI.md "Sürüm düzeni").
    # Taslaktan çıkarmak için: hazir komutu (GraphQL kapalı, ama CCR'ın REST yolu var; 31 Aralık 2026).
    ACILAN=$(gh api "repos/$(depo)/pulls" -f title="$BASLIK" -f head="$DAL" -f base="$TABAN" -F body=@"$DOSYA" ${TASLAK:+-F draft=true} --jq '.number, .html_url')
    echo "$ACILAN"
    [[ -n ${TASLAK:-} ]] || yuk_baslat "$(head -1 <<<"$ACILAN")"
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
  hazir)
    # 31 Aralık 2026: taslak PR birleşmez (405). birlestir bunu kendiliğinden yapmaz: taslak, sırası gelmeyen sürümü korur.
    NO=${2:?pr numarası}
    gh api -X POST "repos/$(depo)/pulls/$NO/ccr/ready_for_review" --jq '"taslak: \(.draft)"' ;;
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
    # 28 Aralık 2026: kiyas #57, #56'nın dalına açıktı; #57 beklerken #56 birleşti ve yarım hâl 0.7.0 diye paketlenmeye başladı.
    DAL=$(gh api "repos/$(depo)/pulls/$NO" --jq '.head.ref // empty')
    USTTE=$([[ -z $DAL ]] || gh api "repos/$(depo)/pulls?state=open&base=$DAL" --jq '[.[] | "#\(.number)"] | join(", ")')
    [[ -z $USTTE || -n ${ZINCIR_GEREKCE:-} ]] || { echo "Durdu: bu dala açık PR var: $USTTE. Önce onu birleştir. Bilerek atlamak için: ZINCIR_GEREKCE=\"neden\"" >&2; exit 1; }
    yuk_kapisi "$NO" "$SHA" || exit 1
    taban_kapisi "$NO" "$SHA" || exit 1
    # sha: denetimden sonra dala yeni commit geldiyse GitHub birleştirmeyi reddeder.
    gh api -X PUT "repos/$(depo)/pulls/$NO/merge" -f merge_method="$YOL" -f sha="$SHA" --jq .message
    # Açık işler listesi (gizli ysfdurak/yapilacaklar deposu) birleşen PR'ı hemen düşürsün (19 Aralık 2026: liste paralel sohbetlerde
    # geride kaldı). Erişim yoksa sessiz geçer; zamanlanmış eşitleme zaten birkaç saatte bir koşar.
    gh api -X POST repos/ysfdurak/ysfdurak.com/actions/workflows/yapilacaklar-esitle.yml/dispatches -f ref=main >/dev/null 2>&1 || true
    ;;
  *) sed -n '2,21p' "$0"; exit 2 ;;
esac
