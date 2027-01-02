#!/usr/bin/env bash
# pr.sh testi (guncelle, ac, birlestir). Ağ gerekmez; GitHub yanıtları sahte gh'den gelir.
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
# ac: dal gönderilmeden PR açılmaya çalışılınca API 422 veriyordu (Aralık 2026). ac önce dalı göndermeli.
gh() { echo 1; }; export -f gh
git init -q --bare "$T/uzak.git"; git clone -q "file://$T/uzak.git" "$T/ac" 2>/dev/null
echo a > "$T/ac/a"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm a; git -C "$T/ac" push -q origin main
git -C "$T/ac" checkout -qb yeni; echo b > "$T/ac/b"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm b
echo aciklama > "$T/aciklama.md"
(cd "$T/ac" && bash "$BETIK" ac "deneme" "$T/aciklama.md" >/dev/null)
git -C "$T/uzak.git" rev-parse -q --verify refs/heads/yeni >/dev/null && echo "ok   ac dalı önce gönderdi" || { echo "HATA: ac dalı göndermedi"; exit 1; }
# ac: TASLAK=1 taslak PR açar ("Sıradaki sürüm"). Verilmezse draft gönderilmez.
export GH_KAYIT="$T/gh.log"; gh() { echo "$*" >> "$GH_KAYIT"; echo 1; }; export -f gh
(cd "$T/ac" && TASLAK=1 bash "$BETIK" ac "taslak" "$T/aciklama.md" >/dev/null)
grep -q "title=taslak.*draft=true" "$T/gh.log" && echo "ok   TASLAK=1 taslak PR" || { echo "HATA: TASLAK=1 draft göndermedi"; exit 1; }
(cd "$T/ac" && bash "$BETIK" ac "duz" "$T/aciklama.md" >/dev/null)
grep "title=duz" "$T/gh.log" | grep -q "draft" && { echo "HATA: TASLAK yokken draft gönderildi"; exit 1; } || echo "ok   TASLAK yokken olağan PR"
(cd "$T/ac" && bash "$BETIK" hazir 7 >/dev/null)
grep -q "POST.*pulls/7/ccr/ready_for_review" "$T/gh.log" && echo "ok   hazir taslaktan çıkardı" || { echo "HATA: hazir taslaktan çıkarmadı"; exit 1; }
gh() { echo 1; }; export -f gh
# ac: PR öncesi denetim (Aralık 2026). Derleme artığı ya da kapısı kırmızı olan depo PR açmamalı, dal gönderilmemeli.
git -C "$T/ac" checkout -q main; git -C "$T/ac" checkout -qb artik
mkdir -p "$T/ac/tests/__pycache__"; echo x > "$T/ac/tests/__pycache__/s.pyc"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm artik
if (cd "$T/ac" && bash "$BETIK" ac "artik" "$T/aciklama.md" >/dev/null 2>&1); then echo "HATA: derleme artığıyla PR açıldı"; exit 1; fi
git -C "$T/uzak.git" rev-parse -q --verify refs/heads/artik >/dev/null && { echo "HATA: artıklı dal gönderildi"; exit 1; } || echo "ok   derleme artığında PR açılmadı"
git -C "$T/ac" checkout -q main; git -C "$T/ac" checkout -qb onbellek
mkdir -p "$T/ac/tools"; echo 'process.exit(1)' > "$T/ac/tools/sw-kontrol.mjs"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm sw
if (cd "$T/ac" && bash "$BETIK" ac "sw" "$T/aciklama.md" >/dev/null 2>&1); then echo "HATA: önbellek kapısı kırmızıyken PR açıldı"; exit 1; fi
echo "ok   önbellek kapısı kırmızıyken PR açılmadı"
# Depoya girmiş artığı silen PR engellenmemeli (durus-ergonomi, 14 Aralık 2026).
git -C "$T/ac" checkout -q main; git -C "$T/ac" checkout -qb eski-artik
mkdir -p "$T/ac/eski/__pycache__"; echo x > "$T/ac/eski/__pycache__/e.pyc"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm eski
git -C "$T/ac" push -q origin HEAD:main; git -C "$T/ac" checkout -qb artik-sil
git -C "$T/ac" rm -rq eski; git -C "$T/ac" commit -qm sil
(cd "$T/ac" && bash "$BETIK" ac "sil" "$T/aciklama.md" >/dev/null) || { echo "HATA: artığı silen PR engellendi"; exit 1; }
echo "ok   artığı silen PR açıldı"
# ac: yerel main origin'den ilerideyse (paralel ajanın commit'i main'e düşmüş, 21 Aralık 2026) PR açılmamalı, dal gönderilmemeli.
git -C "$T/ac" checkout -q main; git -C "$T/ac" reset -q --hard origin/main
echo baskasi > "$T/ac/baskasi"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm "başka oturumun commit'i"
git -C "$T/ac" checkout -qb kayik; echo k > "$T/ac/k"; git -C "$T/ac" add -A; git -C "$T/ac" commit -qm kayik
if (cd "$T/ac" && bash "$BETIK" ac "kayik" "$T/aciklama.md" >/dev/null 2>&1); then echo "HATA: yerel main öndeyken PR açıldı"; exit 1; fi
git -C "$T/uzak.git" rev-parse -q --verify refs/heads/kayik >/dev/null && { echo "HATA: main öndeyken dal gönderildi"; exit 1; } || echo "ok   yerel main origin'den öndeyken PR açılmadı"
git -C "$T/ac" branch -qf main origin/main
(cd "$T/ac" && bash "$BETIK" ac "kayik" "$T/aciklama.md" >/dev/null) || { echo "HATA: main düzelince PR açılmadı"; exit 1; }
echo "ok   main origin'e eşitlenince PR açıldı"
# birlestir: testler listede görünmeden birleştirmemeli (sorgu-haritasi #38, 17 Aralık 2026: listede yalnız Cloudflare
# vardı, o da yeşildi). Sahte gh, --jq süzgecini gerçek jq ile uygular; birleştirme isteği gelirse dosya bırakır.
command -v jq >/dev/null || { echo "HATA: jq gerekli"; exit 1; }
gh() {
  local yol="" suz=. a
  [[ " $* " == *" PUT "* ]] && { touch "$T/birlesti"; return; }
  while (($#)); do a=$1; shift; case $a in --jq) suz=$1; shift ;; repos/*) yol=$a ;; esac; done
  case $yol in
    */pulls\?*) echo "${USTTEKI:-[]}" ;;
    */pulls/*) jq -nc --arg s "$SHA" --arg k "${KAPALI_PR:-}" '{head:{sha:$s,ref:"dal"}} + (if $k == "" then {} else {merged:true,state:"closed",title:$k} end)' ;;
    */check-runs*) echo "$KONTROL" ;;
    */actions/runs*) echo "$KOSU" ;;
  esac | jq -r "$suz"
}
export -f gh; export T SHA KONTROL KOSU
kos() { # <yol> <durum> <sonuç> <sıra>
  jq -nc --arg p "$1" --arg s "$2" --arg c "$3" --argjson n "${4:-1}" '{path:$p,status:$s,conclusion:(if $c=="" then null else $c end),run_number:$n}'; }
kosular() { jq -sc '{workflow_runs:.}'; }
dene() { # <ad> <birlesti|durdu>
  rm -f "$T/birlesti"; (cd "$T/ac" && bash "$BETIK" birlestir 1 >/dev/null 2>&1) || true
  local s=durdu; [[ -e $T/birlesti ]] && s=birlesti
  [[ $s == "$2" ]] && echo "ok   birlestir: $1 → $s" || { echo "HATA: birlestir: $1 → $s, beklenen $2"; exit 1; }; }
YESIL='{"check_runs":[{"name":"Cloudflare","status":"completed","conclusion":"success"}]}'
KONTROL=$YESIL; KOSU='{"workflow_runs":[]}'
git -C "$T/ac" checkout -q main; SHA=$(git -C "$T/ac" rev-parse HEAD)
dene "iş akışı olmayan depo, kontroller yeşil" birlesti
export KAPALI_PR="eski iş"; dene "PR zaten birleşmiş (yanlış depo klasörü)" durdu; unset KAPALI_PR
export USTTEKI='[{"number":57}]'; dene "dala açık başka PR var (zincir)" durdu
export ZINCIR_GEREKCE=deneme; dene "zincir, gerekçe yazılı" birlesti; unset USTTEKI ZINCIR_GEREKCE
git -C "$T/ac" checkout -qb testli; mkdir -p "$T/ac/.github/workflows"; W=.github/workflows
printf 'name: T\non:\n  pull_request:\n  push:\n    branches: [main]\n    paths: ["a/**"]\njobs: {}\n' > "$T/ac/$W/test.yml"
printf 'name: D\non: [push, pull_request]\njobs: {}\n' > "$T/ac/$W/durum.yml"
printf 'name: S\non:\n  pull_request:\n    # yalnız src\n    paths: ["src/**"]\njobs: {}\n' > "$T/ac/$W/suzgecli.yml"
printf "name: G\non:\n  schedule:\n    - cron: '0 0 * * *'\njobs:\n  a:\n    if: github.event_name != 'pull_request'\n" > "$T/ac/$W/gece.yml"
git -C "$T/ac" add -A; git -C "$T/ac" commit -qm testli; git -C "$T/ac" push -q origin testli; SHA=$(git -C "$T/ac" rev-parse HEAD)
dene "testler listede yok, yalnız Cloudflare yeşil" durdu
KOSU=$(kos $W/durum.yml completed success | kosular); dene "kısa iş bitti, test listede yok" durdu
KOSU=$({ kos $W/durum.yml completed success; kos $W/test.yml queued ""; } | kosular); dene "test sırada" durdu
KOSU=$({ kos $W/durum.yml completed success; kos $W/test.yml completed failure; } | kosular); dene "test kırmızı" durdu
KOSU=$({ kos $W/durum.yml completed success; kos $W/test.yml completed cancelled 1; kos $W/test.yml completed success 2; } | kosular); dene "hepsi yeşil (eski koşu iptal, süzgeçli iş başlamadı)" birlesti
KONTROL='{"check_runs":[{"name":"Cloudflare","status":"in_progress","conclusion":null}]}'; dene "başka kontrol sürüyor" durdu
# DEPO ile başka depo seçilemez (21 Aralık 2026): yanlış klasörden çalışınca başka deponun aynı numaralı PR'ı birleşebilirdi.
CIKTI=$(cd "$T/ac" && DEPO=baska/depo bash "$BETIK" birlestir 59 2>&1 || true)
[[ $CIKTI == *"Durdu: DEPO=baska/depo"* ]] && echo "ok   DEPO klasörün deposundan farklıyken durdu" || { echo "HATA: DEPO farklıyken birlestir durmadı: $CIKTI"; exit 1; }
# birlestir yük kapısı (24 Aralık 2026): gece yük testindeki projenin sunucu kodunu değiştiren PR, o dalla koşmuş yeşil
# ortak yük testi olmadan birleşmemeli. Emanet'in üç yük düzeltmesi birleştikten sonraki gece başka bir yük sorunu çıkardı.
export YUK_PROJELER="$T/projeler.json"
echo '{"projeler":{"uzak":{"depo":"x/uzak","senaryo":"tests/yuk/senaryo.py"},"uzak-kurum":{"depo":"x/uzak","senaryo":"tests/yuk/senaryo.py"},"baska":{"depo":"x/baska","senaryo":"s"}}}' > "$YUK_PROJELER"
gh() {
  local yol="" suz=. a
  [[ " $* " == *" PUT "* ]] && { touch "$T/birlesti"; return; }
  while (($#)); do a=$1; shift; case $a in --jq) suz=$1; shift ;; repos/*) yol=$a ;; esac; done
  case $yol in
    */pulls/*/files*) echo "$DOSYALAR" ;;
    */pulls/*) jq -nc --arg s "$SHA" '{head:{sha:$s, ref:"duzeltme"}}' ;;
    */check-runs*) echo "$YESIL" ;;
    */commits/*) echo '{"commit":{"committer":{"date":"2026-12-24T10:00:00Z"}}}' ;;
    */runs\?branch=*) echo "$TABAN_KOSU" ;;
    */ortak-yuk-testi.yml/runs*) if [[ -n ${YUK_KOSU_DOSYA:-} ]]; then cat "$YUK_KOSU_DOSYA"; else echo "$YUK_KOSU"; fi ;;
    */actions/runs*) echo '{"workflow_runs":[]}' ;;
  esac | jq -r "$suz"
}
export -f gh; export DOSYALAR YUK_KOSU YESIL TABAN_KOSU='{"workflow_runs":[]}'
git -C "$T/ac" checkout -q main; SHA=$(git -C "$T/ac" rev-parse HEAD)
yk() { jq -nc --arg t "$1" --arg c "$2" --arg z "${3:-2026-12-24T11:00:00Z}" --arg s "${4:-completed}" '{display_title:$t,conclusion:(if $c=="" then null else $c end),status:$s,created_at:$z,html_url:"https://example.test/kosu"}'; }
yks() { jq -sc '{workflow_runs:.}'; }
DOSYALAR='[{"filename":"docs/NOT.md"},{"filename":"tests/test_x.py"}]'; YUK_KOSU='{"workflow_runs":[]}'
dene "yük kapısı: yalnız belge ve test değişti" birlesti
DOSYALAR='[{"filename":"emanet/api.py"},{"filename":"docs/NOT.md"}]'
dene "yük kapısı: sunucu kodu değişti, yük testi yok" durdu
YUK_KOSU=$(yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum,diyalog" success | yks); dene "yük kapısı: bu dalla yeşil yük testi" birlesti
# 24 Aralık 2026: gerçek liste ~640 KB; tam JSON argüman olarak geçince kapı sessizce "yük testi yok" diyordu
head -c 700000 /dev/zero | tr '\0' x > "$T/dolgu"
yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum" success | jq -c --rawfile d "$T/dolgu" '. + {head_commit:{message:$d}}' | yks > "$T/buyuk.json"
export YUK_KOSU_DOSYA="$T/buyuk.json"; dene "yük kapısı: büyük koşu listesinde yeşil koşu bulunur" birlesti; unset YUK_KOSU_DOSYA
YUK_KOSU=$(yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum" failure | yks); dene "yük kapısı: yük testi kırmızı" durdu
YUK_KOSU=$(yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum" "" "" in_progress | yks); dene "yük kapısı: yük testi sürüyor" durdu
YUK_KOSU=$(yk "ortak-yuk-testi · uzak=duzeltme · uzak" success | yks); dene "yük kapısı: kurum kaydı hedeflenmemiş" durdu
YUK_KOSU=$(yk "ortak-yuk-testi · uzak=baska-dal · uzak,uzak-kurum" success | yks); dene "yük kapısı: başka dalın yük testi" durdu
YUK_KOSU=$(yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum" success 2026-12-24T09:00:00Z | yks); dene "yük kapısı: son commit'ten eski yük testi" durdu
YUK_KOSU=$({ yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum" success 2026-12-24T11:00:00Z; yk "ortak-yuk-testi · uzak=duzeltme · uzak,uzak-kurum" failure 2026-12-24T12:00:00Z; } | yks); dene "yük kapısı: en son koşu kırmızı" durdu
YUK_KOSU='{"workflow_runs":[]}'; export YUK_KAPISI_GEREKCE="yalnız günlük iletisi değişti"; dene "yük kapısı: gerekçeyle bilerek atlandı" birlesti; unset YUK_KAPISI_GEREKCE
CIKTI=$(cd "$T/ac" && bash "$BETIK" birlestir 1 2>&1 || true)
[[ $CIKTI == *"inputs[dallar]=uzak=duzeltme"* && $CIKTI == *"inputs[hedefler]=uzak,uzak-kurum"* ]] && echo "ok   yük kapısı başlatma komutunu verdi" || { echo "HATA: yük kapısı komut vermedi: $CIKTI"; exit 1; }
# Yük testi PR açılınca kendiliğinden başlar (30 Aralık 2026, #843: birleştir denince başlayan 26 dakikalık test baştan sona beklendi).
eval "$(declare -f gh | sed '1s/^gh/gh_eski/')"; export -f gh_eski; export TASLAK_MI=false
gh() {
  case " $* " in
    *" POST "*dispatches*) echo "$*" >> "$T/baslat.log" ;;
    *" title="*) printf '7\nhttps://example.test/7\n' ;;
    *"--jq \"\\(.draft)"*) echo "$TASLAK_MI duzeltme" ;;
    *) gh_eski "$@" ;;
  esac
}
export -f gh; export T
erken() { # <ad> <beklenen başlatma sayısı> [ortam...]
  local ad=$1 n=$2; shift 2; : > "$T/baslat.log"
  (cd "$T/ac" && env "$@" bash "$BETIK" ac "x" "$T/aciklama.md" >/dev/null 2>&1) || { echo "HATA: $ad: ac düştü"; exit 1; }
  [[ $(wc -l < "$T/baslat.log") == "$n" ]] && echo "ok   erken yük testi: $ad" || { echo "HATA: erken yük testi: $ad: $(cat "$T/baslat.log")"; exit 1; }
}
git -C "$T/ac" checkout -q -B duzeltme
erken "sunucu kodu değişti → başladı" 1 A=1
grep -q "inputs\[hedefler\]=uzak,uzak-kurum -f inputs\[dallar\]=uzak=duzeltme" "$T/baslat.log" && echo "ok   erken yük testi: hedef ve dal doğru" || { echo "HATA: $(cat "$T/baslat.log")"; exit 1; }
erken "taslak PR → başlamadı" 0 TASLAK=1
erken "YUK_ERKEN=0 → başlamadı" 0 YUK_ERKEN=0
DOSYALAR='[{"filename":"docs/NOT.md"}]'; erken "yalnız belge → başlamadı" 0 A=1
DOSYALAR='[{"filename":"emanet/api.py"}]'
eval "$(declare -f gh_eski | sed '1s/^gh_eski/gh/')"; export -f gh
git -C "$T/ac" checkout -q main
# birlestir taban kapısı (25 Aralık 2026): ortak gece kuralını değiştiren ysfdurak.com PR'ı, o dalla bütün hedeflerde koşmuş
# yeşil taban koşusu olmadan birleşmemeli. 24 Aralık'ta #666 ve #672 birleşti, eski sorunlar aynı gece bir anda kırmızıya döndü.
export YUK_PROJELER="$T/yok.json" TABAN_DEPO; TABAN_DEPO=$(git -C "$T/ac" remote get-url origin | sed -E 's#(\.git)?$##; s#.*github\.com[:/]##')
tk() { jq -nc --arg t "$1" --arg c "$2" --arg b "${3:-duzeltme}" --arg z "${4:-2026-12-24T11:00:00Z}" --arg s "${5:-completed}" '{display_title:$t,head_branch:$b,conclusion:(if $c=="" then null else $c end),status:$s,created_at:$z,html_url:"https://example.test/taban"}'; }
DOSYALAR='[{"filename":"sablonlar/kurum-paketi/yuk/ortak/test_ayar_kontrol.py"},{"filename":"araclar/portfoy/taban-borcu.json"}]'; TABAN_KOSU='{"workflow_runs":[]}'
dene "taban kapısı: yalnız test ve borç dosyası değişti" birlesti
DOSYALAR='[{"filename":"sablonlar/kurum-paketi/yuk/ortak/ozet.py"}]'
dene "taban kapısı: yük kuralı değişti, taban koşusu yok" durdu
CIKTI=$(cd "$T/ac" && bash "$BETIK" birlestir 1 2>&1 || true)
[[ $CIKTI == *"ortak-yuk-testi.yml/dispatches -f ref=duzeltme"* ]] && echo "ok   taban kapısı başlatma komutunu verdi" || { echo "HATA: taban kapısı komut vermedi: $CIKTI"; exit 1; }
TABAN_KOSU=$(tk "ortak-yuk-testi" success | yks); dene "taban kapısı: bu dalla bütün hedeflerde yeşil" birlesti
TABAN_KOSU=$(tk "ortak-yuk-testi" failure | yks); dene "taban kapısı: taban koşusu kırmızı" durdu
CIKTI=$(cd "$T/ac" && bash "$BETIK" birlestir 1 2>&1 || true)
[[ $CIKTI == *"taban koşusu kırmızı"*"taban-borcu.json"* ]] && echo "ok   taban kapısı kırmızıda borç dosyasını gösterdi" || { echo "HATA: taban kapısı kırmızı iletisi: $CIKTI"; exit 1; }
TABAN_KOSU=$(tk "ortak-yuk-testi" "" duzeltme 2026-12-24T11:00:00Z in_progress | yks); dene "taban kapısı: taban koşusu sürüyor" durdu
TABAN_KOSU=$(tk "ortak-yuk-testi ·  · kalkan · duzeltme" success | yks); dene "taban kapısı: hedeflerin bir kısmı" durdu
TABAN_KOSU=$(tk "ortak-yuk-testi" success baska | yks); dene "taban kapısı: başka dalın koşusu" durdu
TABAN_KOSU=$(tk "ortak-yuk-testi" success duzeltme 2026-12-24T09:00:00Z | yks); dene "taban kapısı: son commit'ten eski koşu" durdu
DOSYALAR='[{"filename":"sablonlar/kurum-paketi/yuk/ajan.py"}]'; TABAN_KOSU=$(tk "ortak-yuk-testi" success | yks)
dene "taban kapısı: ajan değişti, yük ve statik ajan koşuları yeşil" birlesti
TABAN_KOSU='{"workflow_runs":[]}'; export TABAN_KAPISI_GEREKCE="yalnız yorum satırı"; dene "taban kapısı: gerekçeyle bilerek atlandı" birlesti; unset TABAN_KAPISI_GEREKCE
# bekle (30 Aralık 2026): ilk kırmızıda durmalı; ysfdurak.com #840'ta kırmızı 2. dakikada belliyken 10 dakika beklendi.
bekle_dene() {
  export BEKLE_SATIR=$1 BEKLE_ILK=0 BEKLE_ARA=0 BEKLE_SINIR=0
  gh() { case "$*" in *check-runs*) printf '%b' "$BEKLE_SATIR" ;; *) echo abc ;; esac; }; export -f gh
  CIKTI=$(cd "$T/ac" && bash "$BETIK" bekle 1 2>&1) && KOD=0 || KOD=1
  [[ $KOD == "$2" && $CIKTI == *"$3"* ]] && echo "ok   bekle: $3" || { echo "HATA: bekle ($3): $KOD $CIKTI"; exit 1; }
}
bekle_dene 'completed\tfailure\tkontrol\nin_progress\tnull\taltyapi\n' 1 "Kırmızı: kontrol"
bekle_dene 'completed\tsuccess\tkontrol\nin_progress\tnull\taltyapi\n' 1 "hâlâ süren: altyapi"
bekle_dene 'completed\tsuccess\tkontrol\ncompleted\tskipped\tx\n' 0 "Yeşil"
bekle_dene '' 1 "Süre doldu"
# gonder (2 Ocak 2027): API gönderimden sonra eski commit'i döndürür; sonucu yerel commit'ten okunmalı.
GONDER_SHA=$(git -C "$T/ac" rev-parse HEAD); export GONDER_SHA BEKLE_ILK=0 BEKLE_ARA=0 BEKLE_SINIR=0
gh() { case "$*" in *"$GONDER_SHA/check-runs"*) printf 'completed\tsuccess\tkontrol\n' ;; *check-runs*) printf 'completed\tfailure\teski\n' ;;
  *.base.ref*) echo main ;; *.head.ref*) echo gonder-deneme ;; *.head.sha*) echo eskicommit ;; *) echo '{}' ;; esac; }; export -f gh
CIKTI=$(cd "$T/ac" && bash "$BETIK" gonder 1 2>&1) && [[ $CIKTI == *"Yeşil"* ]] && echo "ok   gonder: eski commit'in kırmızısını okumadı" || { echo "HATA: gonder eski commit'i okudu: $CIKTI"; exit 1; }
