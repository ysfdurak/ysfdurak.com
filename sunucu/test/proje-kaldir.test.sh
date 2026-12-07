#!/usr/bin/env bash
# proje-kaldir.sh testi: gerçek Docker yerine durum dosyası tutan sahte bir `docker` komutu kullanır.
# Çalıştırma: bash sunucu/test/proje-kaldir.test.sh
set -uo pipefail
BURASI=$(cd "$(dirname "$0")" && pwd)
BETIK=$BURASI/../proje-kaldir.sh
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export DURUM=$T/durum
mkdir -p "$T/bin"
cat > "$T/bin/docker" <<'SAHTE'
#!/usr/bin/env bash
# Sahte docker: $DURUM dosyasında "tür proje" satırları (container ivme-deneme, volume ivme-deneme ...).
# SAHTE_INAT=1 ise down hiçbir şey kaldırmaz (gerçekteki sessiz başarısızlığın taklidi).
proje() { sed -n 's/.*com.docker.compose.project=\(.*\)/\1/p' <<<"$*" | awk '{print $1}'; }
case "$1 $2" in
  "compose ls") awk '{print $2}' "$DURUM" | sort -u | python3 -c 'import json,sys; print(json.dumps([{"Name": l.strip()} for l in sys.stdin if l.strip()]))' ;;
  "ps -aq") p=$(proje "$@"); grep -c "^container $p$" "$DURUM" | xargs -I{} sh -c 'i=0; while [ $i -lt {} ]; do echo id$i; i=$((i+1)); done' ;;
  "network ls"|"volume ls") tur=${1}; p=$(proje "$@"); grep "^$tur $p$" "$DURUM" | sed 's/.*/id/' ;;
  "compose -p")
    p=$3; [[ ${SAHTE_INAT:-0} == 1 ]] && exit 0
    v=0; for a in "$@"; do [[ $a == -v ]] && v=1; done
    if (( v )); then grep -v " $p$" "$DURUM" > "$DURUM.y"; else grep -v -E "^(container|network) $p$" "$DURUM" > "$DURUM.y"; fi
    mv "$DURUM.y" "$DURUM" ;;
  *) echo "sahte docker: bilinmeyen $*" >&2; exit 9 ;;
esac
SAHTE
chmod +x "$T/bin/docker"
export PATH=$T/bin:$PATH
HATA=0
kur() { printf 'container ivme-deneme\nnetwork ivme-deneme\nvolume ivme-deneme\ncontainer pusula\n' > "$DURUM"; }
bekle() { # $1 ad, $2 beklenen çıkış kodu, sonra betik argümanları
  local ad=$1 kod=$2; shift 2
  bash "$BETIK" "$@" >"$T/cikti" 2>&1 </dev/null; local k=$?
  if [[ $k == "$kod" ]]; then echo "ok   $ad"; else echo "HATA $ad: çıkış $k, beklenen $kod"; sed 's/^/     /' "$T/cikti"; HATA=1; fi
}

kur; bekle "klasör adı verilince durur (sessizce bitmez)" 1 ivme-1.0.2-kurulum-kiti
kur; bekle "doğru adla kap ve ağ gider" 0 ivme-deneme
grep -q '^volume ivme-deneme$' "$DURUM" && echo "ok   birim (veri) kalır" || { echo "HATA birim silinmiş"; HATA=1; }
grep -q '^container pusula$' "$DURUM" && echo "ok   başka projeye dokunmaz" || { echo "HATA pusula gitmiş"; HATA=1; }
kur; bekle "--birimler onaysız durur" 1 ivme-deneme --birimler
kur; bekle "--birimler --evet hepsini kaldırır" 0 ivme-deneme --birimler --evet
grep -q 'ivme-deneme' "$DURUM" && { echo "HATA iz kaldı"; HATA=1; } || echo "ok   iz kalmadı"
kur; SAHTE_INAT=1 bekle "down bir şey kaldırmazsa hata verir" 1 ivme-deneme
exit $HATA
