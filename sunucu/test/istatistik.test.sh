#!/usr/bin/env bash
# ysf-istatistik testi (24 Aralık 2026). Sahte git/curl; arsiv.py yerine istenen çıkış kodunu veren küçük betik.
# Denenenler: başarılı koşu depoya yazar ve organik özeti sessiz bildirir; API sınırı (3) yazmaz, bildirir; kayıt zaten varsa (4)
# sessizce biter; eksik toplama (1) toplananı yazar ve bildirir; depo herkese açıksa arşiv hiç koşmaz; gönderilemeyen
# arşiv bildirilir; anahtar yoksa bildirilir; süreyi aşan koşu durdurulup bildirilir.
# Çalıştırma: bash sunucu/test/istatistik.test.sh
set -uo pipefail
BURASI=$(cd "$(dirname "$0")" && pwd)
BETIK="$BURASI/../istatistik/ysf-istatistik.sh"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export T
mkdir -p "$T/bin"

cat > "$T/bin/curl" <<'SAHTE'
#!/usr/bin/env bash
cikti=""; url=""; veri=""
while (($#)); do case $1 in -o) cikti=$2; shift 2;; -d) veri=$2; shift 2;; -H|-m|--retry) shift 2;; -*) shift;; *) url=$1; shift;; esac; done
case $url in
  */repos/ysfdurak/istatistik) printf '{"private": %s}\n' "${SAHTE_GIZLI:-true}" ;;
  */arsiv.py) printf '%s\n' 'import os,sys,time' 'time.sleep(float(os.environ.get("SAHTE_UYKU","0")))' \
      'os.makedirs("veri/anlik",exist_ok=True); open("veri/anlik/g.json","w").write("{}")' \
      'os.environ.get("SAHTE_OZETSIZ") or open(sys.argv[sys.argv.index("--ozet")+1],"w").write("Organik indirme: 52 (+3)\nYeni: durus +2\n")' \
      'sys.exit(int(os.environ.get("SAHTE_KOD","0")))' > "$cikti" ;;
  */kendi-indirmeler.json) echo '{}' > "$cikti" ;;
  *ntfy*) echo "$veri" >> "$T/bildirim" ;;
  *) echo "sahte curl: $url" >&2; exit 9 ;;
esac
SAHTE
cat > "$T/bin/git" <<'SAHTE'
#!/usr/bin/env bash
[[ $1 == -C ]] && shift 2
while [[ $1 == -c ]]; do shift 2; done
echo "git $*" >> "$T/git"
case $1 in
  clone) mkdir -p "${@: -1}/.git" ;;
  diff) exit 1 ;;   # değişiklik var
  push) [[ -z ${SAHTE_PUSH_HATA:-} ]] || { echo "ERROR: The key you are authenticating with has been marked as read only." >&2; exit 1; } ;;
esac
exit 0
SAHTE
chmod +x "$T/bin/curl" "$T/bin/git"

hata=0
kos() { # $1 ad, sonra ortam atamaları; betik çıkış kodunu $son'a yazar
  local ad=$1; shift
  rm -rf "$T/kok" "$T/bildirim" "$T/git"
  printf 'GH_TRAFIK=github_pat_deneme\n' > "$T/env"
  printf 'NOBETCI_URL=https://ntfy.sh/konu\n' > "$T/nobetci"
  env PATH="$T/bin:$PATH" ISTATISTIK_KOK="$T/kok" ISTATISTIK_ENV="$T/env" NOBETCI_ENV="$T/nobetci" \
      ISTATISTIK_SSH="$T/yok" ISTATISTIK_UZAK=sahte ISTATISTIK_KOD_URL=https://ham/araclar/istatistik \
      ISTATISTIK_API=https://api "$@" bash "$BETIK" ${ARG:-} > "$T/cikti" 2>&1
  son=$?
  AD=$ad
}
bekle() { # $1 açıklama, $2 koşul (bash ifadesi)
  if eval "$2"; then echo "  tamam: $AD — $1"; else echo "  HATA: $AD — $1"; sed 's/^/      /' "$T/cikti"; hata=1; fi
}
bildirim_var() { [[ -s $T/bildirim ]]; }
push_var() { grep -q '^git push' "$T/git" 2>/dev/null; }

kos "başarılı koşu" SAHTE_KOD=0
bekle "çıkış 0" '[[ $son == 0 ]]'; bekle "depoya gönderildi" 'push_var'
bekle "tek bildirim, özet başlıkta" '[[ $(wc -l < "$T/bildirim") == 1 ]] && python3 -c "import json,os; b=json.load(open(os.environ[\"T\"]+\"/bildirim\")); assert b[\"title\"]==\"Organik indirme: 52 (+3)\" and b[\"message\"]==\"Yeni: durus +2\" and b[\"priority\"]==2, b"'

kos "özet yazılmadı" SAHTE_KOD=0 SAHTE_OZETSIZ=1
bekle "çıkış 0" '[[ $son == 0 ]]'; bekle "eksik olduğu bildirildi" 'grep -q "yaz" "$T/bildirim" && [[ $(wc -l < "$T/bildirim") == 1 ]]'

kos "API sınırı" SAHTE_KOD=3
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "gönderilmedi" '! push_var'; bekle "bildirildi" 'grep -q "saatlik API" "$T/bildirim"'

kos "kayıt zaten var" SAHTE_KOD=4
bekle "çıkış 0" '[[ $son == 0 ]]'; bekle "gönderilmedi" '! push_var'; bekle "bildirim yok" '! bildirim_var'

kos "eksik toplama" SAHTE_KOD=1
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "toplanan gönderildi" 'push_var'; bekle "bildirildi" 'grep -q "eksik" "$T/bildirim"'

kos "depo herkese açık" SAHTE_GIZLI=false
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "arşiv koşmadı" '[[ ! -d $T/kok/depo/veri ]]'; bekle "bildirildi" 'grep -q "herkese" "$T/bildirim"'

kos "gönderilemedi" SAHTE_PUSH_HATA=1
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "bildirildi" 'grep -q "git push" "$T/bildirim"'; bekle "özet gitmedi" '! grep -q "Organik" "$T/bildirim"'

kos "süre aşımı" SAHTE_UYKU=5 ISTATISTIK_SURE=1s
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "gönderilmedi" '! push_var'; bekle "bildirildi" 'grep -q "durduruldu" "$T/bildirim"'

# Salt okunur dağıtım anahtarı kurulum denemesinde yakalanmalı (24 Aralık 2026: ilk gerçek koşuda çıktı).
ARG=dene; kos "deneme, salt okunur anahtar" SAHTE_PUSH_HATA=1
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "ne yapılacağı yazıyor" 'grep -q "Allow write access" "$T/cikti"'; bekle "kuruldu bildirimi yok" '! bildirim_var'
ARG=dene; kos "deneme, yazabilen anahtar"
bekle "çıkış 0" '[[ $son == 0 ]]'; bekle "yalnız deneme gönderimi" '[[ $(grep "^git push" "$T/git") == *--dry-run* ]]'; bekle "bildirildi" 'grep -q "kuruldu" "$T/bildirim"'
ARG=""

rm -f "$T/env"
kos "anahtar yok" ISTATISTIK_ENV="$T/yok-env"
bekle "çıkış 1" '[[ $son == 1 ]]'; bekle "bildirildi" 'grep -q "Anahtar yok" "$T/bildirim"'

[[ $hata == 0 ]] && echo "istatistik.test.sh: hepsi geçti" || { echo "istatistik.test.sh: HATA"; exit 1; }
