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

docker exec postgres pg_dumpall -U admin | gzip -9 > "$DOSYA"
# Boş ya da bozuk yedek olmasın: gzip bütünlüğü ve en az bir CREATE ifadesi
gzip -t "$DOSYA"
zgrep -q "CREATE ROLE" "$DOSYA" || { echo "Yedek beklenen içeriği taşımıyor: $DOSYA" >&2; exit 1; }

# --s3-no-head: R2, yüklemeden sonra rclone'un yaptığı "versionId" kontrolünü desteklemiyor (501).
# Bu kontrol yerine dosyanın R2'deki boyutunu aşağıda kendimiz doğruluyoruz.
rclone copy "$DOSYA" "${KOK}postgres/" --s3-no-check-bucket --s3-no-head
YEREL=$(stat -c %s "$DOSYA")
UZAK=$(rclone size "${KOK}postgres/$(basename "$DOSYA")" --json --s3-no-check-bucket | grep -o '"bytes":[0-9]*' | cut -d: -f2)
[[ "$YEREL" == "$UZAK" ]] || { echo "R2'deki dosya boyutu tutmuyor ($YEREL / $UZAK)" >&2; exit 1; }

# SQLite kullanan uygulamalar: kendi aldıkları en yeni yedeği de R2'ye gönder
for UYG in pusula; do
  docker ps --format '{{.Names}}' | grep -qx "$UYG" || continue
  SON=$(docker exec "$UYG" sh -c "ls -1 /data/backups/$UYG-*.db 2>/dev/null | tail -1")
  [[ -n "$SON" ]] || { echo "$UYG: yedek bulunamadı" >&2; continue; }
  HEDEF="$YER/${UYG}_$ZAMAN.db.gz"
  docker exec "$UYG" cat "$SON" | gzip -9 > "$HEDEF"
  gzip -t "$HEDEF"
  rclone copy "$HEDEF" "${KOK}$UYG/" --s3-no-check-bucket --s3-no-head
  rclone delete "${KOK}$UYG/" --min-age 30d --s3-no-check-bucket
  echo "$UYG yedeği: $(basename "$HEDEF") ($(du -h "$HEDEF" | cut -f1))"
done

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
SQLITE_HATA=0
ESKI_IMAJ=""
for UYG in "${!SQLITE_KOMUT[@]}"; do
  docker ps --format '{{.Names}}' | grep -qx "$UYG" || continue
  if ! CIKTI=$(docker exec "$UYG" sh -c "${SQLITE_KOMUT[$UYG]}" 2>&1); then
    if grep -q "bulunamadı" <<<"$CIKTI"; then echo "$UYG: veritabanı yok, atlandı"; continue; fi
    # Destek canlıda demo kipinde: ziyaretçi alanları geçici, ana dosyada kurulu çalışma alanı yok → yedeklenecek veri yok
    if grep -q "kurulu bir çalışma alanı yok" <<<"$CIKTI"; then echo "$UYG: demo kipi, kalıcı veri yok, atlandı"; continue; fi
    # Kaptaki imaj yedek aracından eski (Aralık 2026: pilot projeler 16 Aralık'a kadar bilerek güncellenmiyor).
    # Hata sayılmaz ama her gece görünür; uygulama güncellenince yedek kendiliğinden başlar.
    if grep -q "Cannot find module.*yedek.mjs" <<<"$CIKTI"; then
      echo "UYARI $UYG: kaptaki imaj eski, yedek aracı yok; 'bash sunucu/kurulum-$UYG.sh' sonrası yedeklenir"; ESKI_IMAJ="$ESKI_IMAJ $UYG"; continue
    fi
    echo "$UYG: yedek alınamadı: $CIKTI" >&2; SQLITE_HATA=1; continue
  fi
  YOL=$(sed -n 's/^Yedek alındı: \([^ ]*\).*/\1/p' <<<"$CIKTI" | tail -1)
  [[ -n "$YOL" ]] || { echo "$UYG: yedek yolu okunamadı: $CIKTI" >&2; SQLITE_HATA=1; continue; }
  HEDEF="$YER/${UYG}_$ZAMAN.db.gz"
  docker exec "$UYG" cat "$YOL" | gzip -9 > "$HEDEF"
  docker exec "$UYG" rm -f "$YOL" || true
  if ! gzip -t "$HEDEF" || [[ $(stat -c %s "$HEDEF") -lt 100 ]]; then echo "$UYG: yedek dosyası bozuk ya da boş" >&2; SQLITE_HATA=1; continue; fi
  rclone copy "$HEDEF" "${KOK}$UYG/" --s3-no-check-bucket --s3-no-head || { echo "$UYG: R2'ye gönderilemedi" >&2; SQLITE_HATA=1; continue; }
  rclone delete "${KOK}$UYG/" --min-age 30d --s3-no-check-bucket
  echo "$UYG yedeği: $(basename "$HEDEF") ($(du -h "$HEDEF" | cut -f1))"
done
# Sunucuda 7 gün, R2'de 30 gün sakla
find "$YER" \( -name '*.sql.gz' -o -name '*.db.gz' \) -mtime +7 -delete
rclone delete "${KOK}postgres/" --min-age 30d --s3-no-check-bucket
# Şifrelemeye geçmeden önceki şifresiz yedekler de 30 günü doldurunca silinir.
if [[ "$KOK" == r2s: ]]; then
  for ESKI in postgres pusula; do rclone delete "r2:$R2_BUCKET/$ESKI/" --min-age 30d --s3-no-check-bucket 2>/dev/null || true; done
fi

echo "$(date -Is) yedek tamam: $(basename "$DOSYA") ($(du -h "$DOSYA" | cut -f1))"
[[ -z $ESKI_IMAJ ]] || echo "Yedeklenemeyen (imaj eski):$ESKI_IMAJ"
(( SQLITE_HATA == 0 )) || { echo "En az bir SQLite yedeği alınamadı (yukarıya bak)" >&2; exit 1; }
