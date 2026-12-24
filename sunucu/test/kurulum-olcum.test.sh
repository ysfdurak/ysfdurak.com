#!/usr/bin/env bash
# kurulum-olcum.sh: geri bildirim haberi için .env adımları (sahte docker/sudo/git ile). İki kez çalışınca sonuç aynı kalmalı.
set -euo pipefail
KOK=$(cd "$(dirname "$0")/../.." && pwd)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p "$T/bin" "$T/ysfdurak.com/sunucu/olcum" "$T/ysfdurak.com/sunucu/altyapi" "$T/pusula-is-takip/deploy"
printf 'echo "altyapı değişmedi"\n' > "$T/ysfdurak.com/sunucu/caddy-kur.sh"   # kendi testi: caddy-kur.test.sh
export HOME=$T GUNLUK=$T/gunluk
for k in git sleep; do printf '#!/bin/sh\nexit 0\n' > "$T/bin/$k"; done
printf '#!/bin/sh\necho "$(pwd) $*" >> "$GUNLUK"\ncase "$*" in *haber-dene*) exit ${DENE:-0};; esac\nexit 0\n' > "$T/bin/docker"
# sudo: /etc/ysf-nobetci.env yerine test dosyası okunur
cat > "$T/bin/sudo" <<'S'
#!/usr/bin/env bash
a=("$@"); for i in "${!a[@]}"; do [[ ${a[$i]} == /etc/ysf-nobetci.env ]] && a[$i]=$HOME/nobetci.env; done
exec "${a[@]}"
S
chmod +x "$T"/bin/*; export PATH=$T/bin:$PATH
E=$T/ysfdurak.com/sunucu/olcum/.env; P=$T/pusula-is-takip/.env
hata() { echo "KALDI: $1" >&2; exit 1; }
calistir() { bash "$KOK/sunucu/kurulum-olcum.sh" > "$T/cikti" 2>&1 || { cat "$T/cikti"; hata "betik hata verdi"; }; }

A=$(printf 'a%.0s' {1..64})
printf 'PUSULA_ISTATISTIK_ANAHTARI=%s\nKURULUM_HABER_URL=\nSAKLAMA_GUN=180' "$A" > "$E"   # son satırda satır sonu yok
printf 'ISTATISTIK_OKUMA_ANAHTARI=%s\nMCP_ENABLED=true' "$A" > "$P"
echo 'NOBETCI_URL=https://ntfy.sh/ysf-nobetci-deneme' > "$T/nobetci.env"
calistir
grep -qx 'KURULUM_HABER_URL=https://ntfy.sh/ysf-nobetci-deneme' "$E" || hata "nöbetçi konusu yazılmadı"
grep -qx 'SAKLAMA_GUN=180' "$E" || hata "son satır bozuldu"
grep -qx 'GERI_BILDIRIM_HABER_URL=http://olcum:8080/ic/geri-bildirim-haberi' "$P" || hata "Pusula haber adresi yok"
grep -qx 'MCP_ENABLED=true' "$P" || hata "Pusula .env son satırı bozuldu"
grep -q 'pusula-is-takip/deploy.*up -d' "$GUNLUK" || hata "Pusula yeniden başlatılmadı"
grep -q 'haber-dene' "$GUNLUK" || hata "deneme haberi yok"
grep -qE '^OLCUM_SENTETIK_ANAHTARI=[0-9a-f]{64}$' "$E" || hata "ölçüm sağlığı anahtarı üretilmedi"

cp "$E" "$T/e1"; cp "$P" "$T/p1"; : > "$GUNLUK"; calistir
cmp -s "$E" "$T/e1" && cmp -s "$P" "$T/p1" || hata "ikinci çalıştırma .env'i değiştirdi"
! grep -q 'pusula-is-takip/deploy' "$GUNLUK" || hata "değişiklik yokken Pusula yeniden başlatıldı"

# Kullanıcının kendi konusu ezilmez; nöbetçi de kanal da yoksa betik durmaz ama uyarır
sed -i 's|^KURULUM_HABER_URL=.*|KURULUM_HABER_URL=https://ntfy.sh/kendi|' "$E"; calistir
grep -qx 'KURULUM_HABER_URL=https://ntfy.sh/kendi' "$E" || hata "kullanıcının konusu ezildi"
rm "$T/nobetci.env"; sed -i 's|^KURULUM_HABER_URL=.*|KURULUM_HABER_URL=|' "$E"; DENE=1 calistir
grep -q 'UYARI: geri bildirim gelince HABER GELMEZ' "$T/cikti" || hata "kanal yokken uyarı yok"
# Kod çekilince betik yeni sürümüyle baştan başlar: git pull eski dosyayı değiştirse bile yeni adımlar koşar.
K2=$T/kopya; mkdir -p "$K2/sunucu"; cp "$KOK/sunucu/kurulum-olcum.sh" "$K2/sunucu/"
printf '#!/bin/sh\ncase "$*" in *pull*) echo "echo YENI-SURUM-KOSTU; exit 0" > "%s/sunucu/kurulum-olcum.sh";; esac\nexit 0\n' "$K2" > "$T/bin/git"
bash "$K2/sunucu/kurulum-olcum.sh" > "$T/cikti2" 2>&1 || true
grep -q 'YENI-SURUM-KOSTU' "$T/cikti2" || { cat "$T/cikti2"; hata "kod çekildikten sonra eski sürüm çalışmaya devam etti"; }
echo "kurulum-olcum.test.sh: tamam"
