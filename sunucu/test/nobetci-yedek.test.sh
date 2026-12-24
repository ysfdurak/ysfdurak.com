#!/usr/bin/env bash
# nobetci.sh "yedek" denetimi: gece yedeği ya da aylık prova durursa haber verir, günde bir kez.
# Çalıştırma: bash sunucu/test/nobetci-yedek.test.sh
set -uo pipefail
BETIK=$(cd "$(dirname "$0")" && pwd)/../nobetci.sh
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export NOBETCI_URL= NOBETCI_KOK=$T/kok NOBETCI_YEDEK_YER=$T/yedek NOBETCI_PROVA_DOSYA=$T/son.json NOBETCI_GUNCELLE_DOSYA=$T/guncelle.json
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
# Uygulama yedekleri (23 Aralık 2026): PostgreSQL yedeği taze olsa bile alınamayan uygulama yedeği haber olur
rm -rf "$T/kok"; touch "$T/son.json" "$T/yedek/tum-veritabanlari_y.sql.gz"
printf 'postgres\ttamam\t\nkalkan\tyok\tdemo kipi\narıza\timaj-eski\tx\nzimmet\ttamam\t\n' > "$T/yedek/son-durum.tsv"
bak "uygulama yedekleri tamam ya da demo: haber yok" ""
printf 'postgres\ttamam\t\npusula\thata\tyedek bulunamadı\nemanet\thata\tdisk I/O error\n' > "$T/yedek/son-durum.tsv"; touch -d "1 minute ago" "$T/yedek/son-durum.tsv"
bak "iki uygulamanın yedeği alınamadı: adları ve nedeni haberde" "Yedek alınamadı: pusula, emanet — pusula (yedek bulunamadı); emanet (disk I/O error)"
bak "aynı yedek turu ikinci kez haber vermez" ""
touch "$T/yedek/son-durum.tsv"
bak "sonraki gece yine alınamadı: yeniden haber" "Yedek alınamadı: pusula, emanet"
rm -f "$T/yedek/son-durum.tsv"
touch "$T/guncelle.json"; bak "güncelleyici çalışıyor: haber yok" ""
touch -d "2 hours ago" "$T/guncelle.json"; bak "güncelleyici 90 dakikadır durmuş: haber" "Güncelleyici durmuş"
bak "aynı gün ikinci kez haber yok (güncelleyici)" ""; rm -f "$T/guncelle.json"
# Kalp atışı (8 Aralık): her ölçümde yazılır, Docker cevap vermese bile (nöbetçi yaşıyor demektir)
export NOBETCI_KALP_YER=$T/kalp
mkdir -p "$T/bin"; printf '#!/bin/sh\nexit 1\n' > "$T/bin/docker"; chmod +x "$T/bin/docker"
PATH=$T/bin:$PATH bash "$BETIK" >/dev/null 2>&1
if grep -qE '^nobetci [0-9]{9,} ' "$T/kalp/nobetci.txt" 2>/dev/null && [[ $(stat -c %a "$T/kalp/nobetci.txt") == 644 ]]; then
  echo "ok   kalp atışı yazıldı (herkes okuyabilir, Caddy kabı için)"
else echo "HATA kalp atışı yok: $(cat "$T/kalp/nobetci.txt" 2>&1)"; HATA=1; fi
# Sağlık (10 Aralık): HTTP sunmayan postgres ve caddy'ye /healthz sorulmaz, kesinti sayılmaz; uygulama kabı sorulur
rm -rf "$T/kok"; mkdir -p "$T/bin2"
cat > "$T/bin2/docker" <<'SAHTE'
#!/usr/bin/env bash
case "$1 $*" in
  stats*) printf '%s\n' 'postgres 62MiB / 11961MiB' 'caddy 20MiB / 256MiB' 'emanet 170MiB / 768MiB' ;;
  *NetworkSettings*) echo 172.18.0.5 ;;
  *ExposedPorts*) case "${@: -1}" in postgres) echo 5432/tcp ;; caddy) echo 80/tcp ;; *) echo 8000/tcp ;; esac ;;
  *Id*) echo "id-${@: -1} 0 false 0 x" ;;
  ps*) ;;
  *) ;;
esac
SAHTE
printf '#!/bin/sh\ncase "$*" in *:8000/*) echo "200 0.01" ;; *) echo "000 0" ; exit 7 ;; esac\n' > "$T/bin2/curl"
chmod +x "$T/bin2/docker" "$T/bin2/curl"
PATH=$T/bin2:$PATH bash "$BETIK" >/dev/null 2>&1
if grep -q ',postgres,.*,-,-$' "$T/kok/kayit.csv" && grep -q ',caddy,.*,-,-$' "$T/kok/kayit.csv" && grep -q ',emanet,.*,200,' "$T/kok/kayit.csv"; then
  echo "ok   postgres ve caddy'ye sağlık sorulmadı, uygulama kabına soruldu"
else echo "HATA sağlık kaydı: $(cat "$T/kok/kayit.csv")"; HATA=1; fi
echo "2026-12-09T00:00:00Z,postgres,62,11961,0,false,000,0" >> "$T/kok/kayit.csv"
oz=$(NOBETCI_HOST_MB=11961 PATH=$T/bin2:$PATH bash "$BETIK" ozet 14 2>&1)
if grep -E '^postgres ' <<<"$oz" | grep -qE ' 0 0( SINIRSIZ.*)?$'; then echo "ok   eski kayıttaki sahte kesinti özette sayılmadı"
else echo "HATA özet: $(grep -E '^postgres ' <<<"$oz")"; HATA=1; fi
# Sınırı sunucu belleğine eşit kap SINIRSIZ işaretlenir, sınırlı kap işaretlenmez (17 Aralık 2026: postgres mem_limit uygulanmamıştı)
if grep -E '^postgres ' <<<"$oz" | grep -q SINIRSIZ && ! grep -E '^caddy ' <<<"$oz" | grep -q SINIRSIZ; then echo "ok   uygulanmamış bellek sınırı özette işaretlendi"
else echo "HATA SINIRSIZ işareti: $(grep -E '^(postgres|caddy) ' <<<"$oz")"; HATA=1; fi
exit $HATA
