#!/usr/bin/env bash
# Gece yedeği: tüm PostgreSQL veritabanlarını sıkıştırıp önce sunucuya, sonra Cloudflare R2'ye kopyalar.
# Sunucuda /usr/local/bin/ysf-yedek olarak durur; cron her gece 03:30'da çalıştırır.
set -euo pipefail
umask 077   # yedek dosyaları yalnız root okuyabilsin (döküm parola özetleri ve e-postalar içerir)
source "${YEDEK_ENV:-/etc/ysf-yedek.env}"   # test: sunucu/test/yedek-sqlite.test.sh
# Şifreleme: yedek-sifrele.sh çalıştırıldıysa /etc/ysf-yedek.env "r2s" adlı rclone crypt alanını tanımlar;
# dosyalar sunucudan çıkmadan şifrelenir, R2'de yalnız şifreli hali durur. Tanımlı değilse eskisi gibi şifresiz gider.
if [[ "${RCLONE_CONFIG_R2S_TYPE:-}" == crypt ]]; then
  KOK="r2s:"
else
  KOK="r2:$R2_BUCKET/"
  echo "UYARI: yedekler R2'ye şifresiz gidiyor. Şifrelemek için: sudo bash ~/ysfdurak.com/sunucu/yedek-sifrele.sh" >&2
fi

YER=${YEDEK_YER:-/var/backups/postgres}
ZAMAN=$(date +%Y-%m-%d_%H%M)
DOSYA="$YER/tum-veritabanlari_$ZAMAN.sql.gz"
mkdir -p "$YER"

# Her uygulamanın sonucu tek dosyaya yazılır; nöbetçi (nobetci.sh → yedek_denetle) oradan okuyup telefona haber verir.
# Neden (23 Aralık 2026): nöbetçi yalnız PostgreSQL dosyasının yaşına bakıyordu; Pusula, Emanet ya da Zimmet yedeği
# alınamayınca hata yalnız günlükte kalıyordu. Satır: uygulama <sekme> tamam|yok|imaj-eski|hata <sekme> kısa neden
SONUC="$YER/son-durum.tsv"; SONUC_YENI="$SONUC.yeni"; : > "$SONUC_YENI"
HATA=0
sonuc() { printf '%s\t%s\t%s\n' "$1" "$2" "$(tr '\t\n' '  ' <<<"${3:-}" | cut -c1-160)" >> "$SONUC_YENI"; }
hata() { echo "$1: $2" >&2; sonuc "$1" hata "$2"; HATA=1; }
# Betik yarıda kesilirse de o ana kadarki sonuç yerine konur; kesildiği ayrıca yazılır.
bitir() { local k=$?; [[ -n ${BITTI:-} ]] || sonuc yedek-betigi hata "betik yarıda kesildi (çıkış $k)"; mv -f "$SONUC_YENI" "$SONUC"; }
trap bitir EXIT

# PostgreSQL. Hata verirse uygulamaların yedeği yine alınır (önceden betik burada bitiyordu).
# Önce ayrı ada yazılır: yarım dosya "en son yedek" sanılmasın, var olan sağlam yedeğin üstüne yazılmasın.
YARIM="$DOSYA.yarim"
postgres_yedekle() {
  docker exec postgres pg_dumpall -U admin | gzip -9 > "$YARIM" || { echo "döküm alınamadı"; return 1; }
  # Boş ya da bozuk yedek olmasın: gzip bütünlüğü ve en az bir CREATE ifadesi
  gzip -t "$YARIM" || { echo "sıkıştırılmış dosya bozuk"; return 1; }
  zgrep -q "CREATE ROLE" "$YARIM" || { echo "yedek beklenen içeriği taşımıyor"; return 1; }
  mv -f "$YARIM" "$DOSYA"
  # --s3-no-head: R2, yüklemeden sonra rclone'un yaptığı "versionId" kontrolünü desteklemiyor (501).
  # Bu kontrol yerine dosyanın R2'deki boyutunu aşağıda kendimiz doğruluyoruz.
  rclone copy "$DOSYA" "${KOK}postgres/" --s3-no-check-bucket --s3-no-head || { echo "R2'ye gönderilemedi"; return 1; }
  local yerel uzak
  yerel=$(stat -c %s "$DOSYA")
  uzak=$(rclone size "${KOK}postgres/$(basename "$DOSYA")" --json --s3-no-check-bucket | grep -o '"bytes":[0-9]*' | cut -d: -f2) || true
  [[ "$yerel" == "$uzak" ]] || { echo "R2'deki dosya boyutu tutmuyor ($yerel / $uzak)"; return 1; }
}
PG_TAMAM=0
if NEDEN=$(postgres_yedekle); then PG_TAMAM=1; sonuc postgres tamam
else
  rm -f "$YARIM"; hata postgres "${NEDEN:-yedek alınamadı}"
fi

# Pusula yedeğini kendi alır; en yeni dosyası R2'ye gönderilir. Dosya yoksa ya da eskiyse Pusula'nın kendi yedeği durmuştur.
PUSULA_AZAMI_SAAT=${PUSULA_AZAMI_SAAT:-50}
pusula_yedekle() {
  local son yas hedef
  son=$(docker exec pusula sh -c "ls -1 /data/backups/pusula-*.db 2>/dev/null | tail -1") || true
  [[ -n "$son" ]] || { echo "yedek bulunamadı"; return 1; }
  hedef="$YER/pusula_$ZAMAN.db.gz"
  docker exec pusula cat "$son" | gzip -9 > "$hedef" || { echo "yedek dosyası okunamadı"; return 1; }
  gzip -t "$hedef" && [[ $(stat -c %s "$hedef") -ge 100 ]] || { echo "yedek dosyası bozuk ya da boş"; return 1; }
  rclone copy "$hedef" "${KOK}pusula/" --s3-no-check-bucket --s3-no-head || { echo "R2'ye gönderilemedi"; return 1; }
  rclone delete "${KOK}pusula/" --min-age 30d --s3-no-check-bucket || true
  yas=$(docker exec pusula sh -c "echo \$(( ( \$(date +%s) - \$(stat -c %Y '$son') ) / 3600 ))") || yas=""
  if [[ $yas =~ ^[0-9]+$ ]] && (( yas > PUSULA_AZAMI_SAAT )); then echo "en yeni yedek $yas saatlik; Pusula'nın kendi yedeği durmuş olabilir"; return 1; fi
  echo "pusula yedeği: $(basename "$hedef") ($(du -h "$hedef" | cut -f1))"
}
if docker ps --format '{{.Names}}' | grep -qx pusula; then
  if NEDEN=$(pusula_yedekle); then echo "$NEDEN"; sonuc pusula tamam; else hata pusula "${NEDEN:-yedek alınamadı}"; fi
fi

# Diğer SQLite uygulamaları (Aralık 2026 taraması: verileri yalnız sunucu diskindeydi). Kap içinde tutarlı kopya alınır
# (Node: tools/yedek.mjs → VACUUM INTO; Emanet: sqlite3 backup API), kaptan çekilip sıkıştırılır ve R2'ye gider.
# Kap bu sunucuda yoksa atlanır. Veritabanı yoksa (Kalkan/Zimmet demo kipi yalnız ziyaretçi alanı tutar) not düşülür.
# Biri başarısız olursa diğerleri sürer, betik sonunda hata koduyla biter (cron günlüğü ve geri yükleme provası yakalar).
declare -A SQLITE_KOMUT=(
  [ariza-defteri]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [nabiz]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [kalkan]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [zimmet]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [destek]="node server/yedek.mjs al /tmp/ysf-yedek"
  [emanet]="python -c \"import os,sqlite3,time; os.makedirs('/tmp/ysf-yedek',exist_ok=True); h='/tmp/ysf-yedek/emanet-yedek-'+time.strftime('%Y%m%d-%H%M')+'.db'; s=sqlite3.connect('file:'+os.environ.get('EMANET_DB','/veri/emanet.db')+'?mode=ro',uri=True); d=sqlite3.connect(h); s.backup(d); d.close(); print('Yedek alındı: '+h)\""
)
ESKI_IMAJ=""
for UYG in "${!SQLITE_KOMUT[@]}"; do
  docker ps --format '{{.Names}}' | grep -qx "$UYG" || continue
  if ! CIKTI=$(docker exec "$UYG" sh -c "${SQLITE_KOMUT[$UYG]}" 2>&1); then
    if grep -q "bulunamadı" <<<"$CIKTI"; then echo "$UYG: veritabanı yok, atlandı"; sonuc "$UYG" yok "veritabanı yok (demo)"; continue; fi
    # Destek canlıda demo kipinde: ziyaretçi alanları geçici, ana dosyada kurulu çalışma alanı yok → yedeklenecek veri yok
    if grep -q "kurulu bir çalışma alanı yok" <<<"$CIKTI"; then echo "$UYG: demo kipi, kalıcı veri yok, atlandı"; sonuc "$UYG" yok "demo kipi"; continue; fi
    # Kaptaki imaj yedek aracından eski (Aralık 2026: pilot projeler 16 Aralık'a kadar bilerek güncellenmiyor).
    # Hata sayılmaz ama her gece görünür; uygulama güncellenince yedek kendiliğinden başlar.
    if grep -q "Cannot find module.*yedek.mjs" <<<"$CIKTI"; then
      echo "UYARI $UYG: kaptaki imaj eski, yedek aracı yok; 'bash sunucu/kurulum-$UYG.sh' sonrası yedeklenir"; ESKI_IMAJ="$ESKI_IMAJ $UYG"; sonuc "$UYG" imaj-eski "kapta yedek aracı yok"; continue
    fi
    hata "$UYG" "yedek alınamadı: $CIKTI"; continue
  fi
  YOL=$(sed -n 's/^Yedek alındı: \([^ ]*\).*/\1/p' <<<"$CIKTI" | tail -1)
  [[ -n "$YOL" ]] || { hata "$UYG" "yedek yolu okunamadı: $CIKTI"; continue; }
  HEDEF="$YER/${UYG}_$ZAMAN.db.gz"
  docker exec "$UYG" cat "$YOL" | gzip -9 > "$HEDEF" || { hata "$UYG" "yedek kaptan okunamadı"; continue; }
  docker exec "$UYG" rm -f "$YOL" || true
  if ! gzip -t "$HEDEF" || [[ $(stat -c %s "$HEDEF") -lt 100 ]]; then hata "$UYG" "yedek dosyası bozuk ya da boş"; continue; fi
  rclone copy "$HEDEF" "${KOK}$UYG/" --s3-no-check-bucket --s3-no-head || { hata "$UYG" "R2'ye gönderilemedi"; continue; }
  rclone delete "${KOK}$UYG/" --min-age 30d --s3-no-check-bucket || true
  sonuc "$UYG" tamam
  echo "$UYG yedeği: $(basename "$HEDEF") ($(du -h "$HEDEF" | cut -f1))"
done
# Sunucuda 7 gün, R2'de 30 gün sakla
# 7 günden eski yedekler silinir, ama her uygulamanın en yeni dosyası kalır: yedek bir haftadan uzun alınamazsa
# sunucudaki son sağlam kopya da kaybolmasın.
while IFS= read -r ESKI; do
  AD=$(basename "$ESKI"); ON=${AD%%_*}
  [[ $ESKI == "$(ls -1t "$YER/$ON"_*.gz | head -1)" ]] || rm -f "$ESKI"
done < <(find "$YER" \( -name '*.sql.gz' -o -name '*.db.gz' \) -mtime +7)
(( PG_TAMAM == 0 )) || rclone delete "${KOK}postgres/" --min-age 30d --s3-no-check-bucket || true
# Şifrelemeye geçmeden önceki şifresiz yedekler de 30 günü doldurunca silinir.
if [[ "$KOK" == r2s: ]]; then
  for ESKI in postgres pusula; do rclone delete "r2:$R2_BUCKET/$ESKI/" --min-age 30d --s3-no-check-bucket 2>/dev/null || true; done
fi

BITTI=1
(( PG_TAMAM == 0 )) || echo "$(date -Is) yedek tamam: $(basename "$DOSYA") ($(du -h "$DOSYA" | cut -f1))"
[[ -z $ESKI_IMAJ ]] || echo "Yedeklenemeyen (imaj eski):$ESKI_IMAJ"
(( HATA == 0 )) || { echo "En az bir yedek alınamadı (yukarıya bak)" >&2; exit 1; }
