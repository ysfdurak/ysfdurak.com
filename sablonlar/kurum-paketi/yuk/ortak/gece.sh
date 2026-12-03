#!/usr/bin/env bash
# VPS'te gece yük testi: canlı projelere dokunmadan, gerçek donanımda ve canlı komşuların yanında ölçer.
#
# Gündüz tek komutla zamanla (gece kimsenin başında olması gerekmez; Docker sudo istediği için root olarak çalışır,
# sonuç yine senin ev klasörüne yazılır; "at" yoksa bir kez: sudo apt-get install -y at):
#   cd ~/ysfdurak.com && git pull && echo "KOK=$HOME/yuk-sonuc bash $HOME/ysfdurak.com/sablonlar/kurum-paketi/yuk/ortak/gece.sh" | sudo at 03:00
# Zamanlandığını gör: sudo atq   · İptal: sudo atrm <numara>
# Ertesi gün sonucu oku ve Claude'a yapıştır:
#   sudo cat ~/yuk-sonuc/OZET.md
#
# Ne yapar:
#   - Her hedef için kademeli test (KADEMELER, varsayılan 250 ve 1000 kişi), sonra hepsi birlikte (komşu kipi).
#   - Test kapları "yuk-" önekli ve ayrı ağda açılır: canlı kaplar (kalkan, pusula, ...) ve verileri değişmez.
#     Canlı demolar gece boyunca açık kalır; ölçüm canlı komşuların gerçek yükünü de içerir.
#   - Her kademeden sonra test kapları ve geçici veriler silinir. Playwright ve k6 Docker imajından çalışır (kurulum yok).
#   - Kaba süre: hedef başına kademe başına ~15-20 dk; varsayılanla ~3 saat. Disk: ~3 GB geçici (imajlar).
# Ayarlar: HEDEFLER="kalkan zimmet nabiz emanet" KADEMELER="250 1000" KOMSU=150
set -uo pipefail

BURASI="$(cd "$(dirname "$0")" && pwd)"
TARIH=$(date +%Y-%m-%d-%H%M)
KOK="${KOK:-$HOME/yuk-sonuc-$TARIH}"
HEDEFLER="${HEDEFLER:-kalkan zimmet nabiz emanet}"
KADEMELER="${KADEMELER:-250 1000}"
KOMSU="${KOMSU:-150}"
mkdir -p "$KOK"
OZET="$KOK/OZET.md"
{
  echo "# Gece yük testi · $(hostname) · $TARIH"
  echo
  echo "Çekirdek: $(nproc) · Bellek: $(free -m | awk '/Mem:/{print $2" MB, boş "$7" MB"}') · Yük ortalaması başta: $(cut -d' ' -f1-3 /proc/loadavg)"
  echo
  echo "Canlı kaplar (test öncesi):"
  echo '```'
  docker stats --no-stream --format '{{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}' | grep -v '^yuk-' || true
  echo '```'
} > "$OZET"

calistir() {  # $1 hedef, $2 kişi, $3 komşu
  local d="$KOK/$1-$2-$([ "$3" = 0 ] && echo tek || echo komsu)"
  echo "$(date +%T) başladı: $1 · $2 kişi · komşu $3" | tee -a "$KOK/ilerleme.txt"
  if HEDEF="$1" KULLANICI="$2" KOMSU="$3" SONUC="$d" ONEK=yuk- TEMIZLE=1 PROFIL=0 \
      timeout 75m bash "$BURASI/calistir.sh" > "$d.log" 2>&1; then
    echo "$(date +%T) bitti: $1 · $2" | tee -a "$KOK/ilerleme.txt"
  else
    echo "$(date +%T) HATA ya da zaman aşımı: $1 · $2 (ayrıntı $d.log)" | tee -a "$KOK/ilerleme.txt"
    docker ps -a --format '{{.Names}}' | grep '^yuk-' | xargs -r docker rm -f >/dev/null 2>&1 || true
  fi
  { echo; cat "$d/ozet.md" 2>/dev/null || { echo "## $1 · $2 · başarısız"; tail -20 "$d.log"; }; } >> "$OZET"
}

for h in $HEDEFLER; do
  for n in $KADEMELER; do calistir "$h" "$n" 0; done
done
for h in $HEDEFLER; do calistir "$h" "${KADEMELER##* }" "$KOMSU"; done

{
  echo
  echo "Yük ortalaması sonda: $(cut -d' ' -f1-3 /proc/loadavg) · Bitti: $(date +%T)"
  echo "Canlı kaplar (test sonrası, yeniden başlayan var mı):"
  echo '```'
  docker ps --format '{{.Names}}\t{{.Status}}' | grep -v '^yuk-' || true
  echo '```'
} >> "$OZET"
docker image prune -f >/dev/null 2>&1 || true
echo "Sonuç: $OZET"
