#!/usr/bin/env bash
# Gece yedeği: tüm PostgreSQL veritabanlarını sıkıştırıp önce sunucuya, sonra Cloudflare R2'ye kopyalar.
# Sunucuda /usr/local/bin/ysf-yedek olarak durur; cron her gece 03:30'da çalıştırır.
set -euo pipefail
declare -A SQLITE_KOMUT=(
  [ariza-defteri]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [nabiz]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [kalkan]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [zimmet]="node tools/yedek.mjs al /tmp/ysf-yedek"
  [destek]="node server/yedek.mjs al /tmp/ysf-yedek"
  [emanet]="python -c \"import os,sqlite3,time; os.makedirs('/tmp/ysf-yedek',exist_ok=True); h='/tmp/ysf-yedek/emanet-yedek-'+time.strftime('%Y%m%d-%H%M')+'.db'; s=sqlite3.connect('file:'+os.environ.get('EMANET_DB','/veri/emanet.db')+'?mode=ro',uri=True); d=sqlite3.connect(h); s.backup(d); d.close(); print('Yedek alındı: '+h)\""
)
# Bir uygulamanın tutarlı kopyasını $2'ye (.db.gz) yazar. Çıkış: 0 tamam · 2 kalıcı veri yok (demo) · 3 kaptaki imajda yedek aracı yok ·
# 1 alınamadı. Nedeni ekrana yazar. Gece yedeği de kurulum öncesi yedek de buradan geçer.
uygulama_al() {
  local uyg=$1 hedef=$2 cikti yol
  if ! cikti=$(docker exec "$uyg" sh -c "${SQLITE_KOMUT[$uyg]}" 2>&1); then
    if grep -q "bulunamadı" <<<"$cikti"; then echo "veritabanı yok (demo)"; return 2; fi
    # Destek canlıda demo kipinde: ziyaretçi alanları geçici, ana dosyada kurulu çalışma alanı yok → yedeklenecek veri yok
    if grep -q "kurulu bir çalışma alanı yok" <<<"$cikti"; then echo "demo kipi"; return 2; fi
    if grep -q "Cannot find module.*yedek.mjs" <<<"$cikti"; then echo "kapta yedek aracı yok"; return 3; fi
    echo "yedek alınamadı: $cikti"; return 1
  fi
  yol=$(sed -n 's/^Yedek alındı: \([^ ]*\).*/\1/p' <<<"$cikti" | tail -1)
  [[ -n "$yol" ]] || { echo "yedek yolu okunamadı: $cikti"; return 1; }
  docker exec "$uyg" cat "$yol" | gzip -9 > "$hedef" || { echo "yedek kaptan okunamadı"; return 1; }
  docker exec "$uyg" rm -f "$yol" || true
  if ! gzip -t "$hedef" || [[ $(stat -c %s "$hedef") -lt 100 ]]; then echo "yedek dosyası bozuk ya da boş"; return 1; fi
}

# Kurulum öncesi yedek (24 Aralık 2026, YSF-03): güncelleyici yeni sürümü kurmadan hemen önce çağırır. Yalnız sunucuya yazar,
# R2'ye ve gece yedeğinin sonuç dosyasına dokunmaz; her uygulamanın son 5 dosyası kalır.
#   yedek.sh tek AD → son satır: "YEDEK <dosya>" | "YOK <neden>" ; alınamazsa çıkış 1
if [[ "${1:-}" == tek ]]; then
  umask 077
  UYG=${2:?uygulama adı gerekli}; YER=${YEDEK_YER:-/var/backups/postgres}/kurulum-oncesi; mkdir -p "$YER"
  ZAMAN=$(date +%Y-%m-%d_%H%M%S)
  if [[ $UYG == olcum ]]; then
    HEDEF="$YER/olcum_$ZAMAN.sql.gz"
    docker exec postgres pg_dump -U admin olcum | gzip -9 > "$HEDEF" && gzip -t "$HEDEF" && zgrep -q "CREATE TABLE" "$HEDEF" \
      || { rm -f "$HEDEF"; echo "ölçüm veritabanı dökülemedi"; exit 1; }
  elif [[ $UYG == pusula ]]; then   # gece kendi yedeğini alır; burada o anki hâli gerekir
    HEDEF="$YER/pusula_$ZAMAN.db.gz"
    # Kopya /data'ya yazılır: /tmp 64 MB ile sınırlı, veritabanı büyüyünce sığmaz.
    SQLITE_KOMUT[pusula]='node --disable-warning=ExperimentalWarning -e "const {DatabaseSync}=require(\"node:sqlite\"),fs=require(\"node:fs\"),k=process.env.DATA_DIR||\"/data\",h=k+\"/kurulum-oncesi.db\";fs.rmSync(h,{force:true});new DatabaseSync(k+\"/pusula.db\",{readOnly:true}).exec(\"VACUUM INTO \x27\"+h+\"\x27\");console.log(\"Yedek alındı: \"+h)"'
    NEDEN=$(uygulama_al pusula "$HEDEF") || { rm -f "$HEDEF"; echo "$NEDEN"; exit 1; }
  elif [[ -n ${SQLITE_KOMUT[$UYG]:-} ]]; then
    HEDEF="$YER/${UYG}_$ZAMAN.db.gz"; K=0; NEDEN=$(uygulama_al "$UYG" "$HEDEF") || K=$?
    if (( K == 2 || K == 3 )); then rm -f "$HEDEF"; echo "YOK $NEDEN"; exit 0; fi
    (( K == 0 )) || { rm -f "$HEDEF"; echo "$NEDEN"; exit 1; }
  else echo "YOK yedeklenecek veri tutmuyor"; exit 0
  fi
  ls -1t "$YER/${UYG}"_*.gz | tail -n +6 | xargs -r rm -f
  echo "YEDEK $HEDEF"; exit 0
fi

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
# Liste bir kez alınır. "docker ps | grep -q" pipefail altında tehlikelidir: grep ilk eşleşmede çıkar, docker yazamayıp hata
# verir, çalışan uygulama "yok" sayılıp sessizce atlanırdı (24 Aralık 2026, test art arda koşunca görüldü).
KAPLAR=$(docker ps --format '{{.Names}}') || { hata docker "çalışan kaplar okunamadı"; KAPLAR=""; }
calisiyor() { grep -qx "$1" <<<"$KAPLAR"; }
if calisiyor pusula; then
  if NEDEN=$(pusula_yedekle); then echo "$NEDEN"; sonuc pusula tamam; else hata pusula "${NEDEN:-yedek alınamadı}"; fi
fi

# Diğer SQLite uygulamaları (Aralık 2026 taraması: verileri yalnız sunucu diskindeydi). Kap içinde tutarlı kopya alınır
# (Node: tools/yedek.mjs → VACUUM INTO; Emanet: sqlite3 backup API), kaptan çekilip sıkıştırılır ve R2'ye gider.
# Kap bu sunucuda yoksa atlanır. Veritabanı yoksa (Kalkan/Zimmet demo kipi yalnız ziyaretçi alanı tutar) not düşülür.
# Biri başarısız olursa diğerleri sürer, betik sonunda hata koduyla biter (cron günlüğü ve geri yükleme provası yakalar).
ESKI_IMAJ=""
for UYG in "${!SQLITE_KOMUT[@]}"; do
  calisiyor "$UYG" || continue
  HEDEF="$YER/${UYG}_$ZAMAN.db.gz"; K=0; NEDEN=$(uygulama_al "$UYG" "$HEDEF") || K=$?
  case $K in
    0) ;;
    2) rm -f "$HEDEF"; echo "$UYG: ${NEDEN/ (demo)/}$([[ $NEDEN == demo* ]] && echo ", kalıcı veri yok"), atlandı"; sonuc "$UYG" yok "$NEDEN"; continue ;;
    # Kaptaki imaj yedek aracından eski. Hata sayılmaz ama her gece görünür; uygulama güncellenince yedek kendiliğinden başlar.
    3) rm -f "$HEDEF"; echo "UYARI $UYG: kaptaki imaj eski, yedek aracı yok; 'bash sunucu/kurulum-$UYG.sh' sonrası yedeklenir"; ESKI_IMAJ="$ESKI_IMAJ $UYG"; sonuc "$UYG" imaj-eski "$NEDEN"; continue ;;
    *) rm -f "$HEDEF"; hata "$UYG" "$NEDEN"; continue ;;
  esac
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
