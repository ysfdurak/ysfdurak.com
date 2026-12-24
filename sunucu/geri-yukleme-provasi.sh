#!/usr/bin/env bash
# Geri yükleme provası: en son gece yedeğini geçici, ağsız bir PostgreSQL kabına açar ve canlı veritabanıyla karşılaştırır.
# Sunucuda /usr/local/bin/ysf-prova olarak durur; cron her ayın 1'inde 04:17'de (Europe/Istanbul) çalıştırır.
#
# Neden (Aralık 2026): 11 proje tek VPS'te; yedekten geri dönüş yalnız ilk yayında bir kez denenmişti. "Açılamayan yedek
# yedek sayılmaz" kuralı vardı ama düzenli bir kanıt yoktu. Bu betik her ay kanıtı üretir: yedek açılıyor mu, bütün
# veritabanları ve tablolar geliyor mu, satırlar canlıyla tutarlı mı, açmak kaç dakika sürüyor (felaket süresinin
# veritabanı kısmı). Sonuç telefona gelir; nöbetçi 35 günden eski ya da başarısız provayı ayrıca haber verir.
#
#   ysf-prova            → R2'deki en son yedekle prova (felakette elimizde olacak olan kopya budur)
#   ysf-prova --yerel    → sunucudaki /var/backups/postgres içindeki en son yedekle (R2 erişimi yoksa)
#   ysf-prova durum      → son provanın sonucu
set -euo pipefail
umask 077
DOCKER=${DOCKER:-docker}
CANLI=${PROVA_CANLI_KAP:-postgres}
PROVA=${PROVA_KAP:-ysf-prova}
YEREL_YER=${PROVA_YEREL_YER:-/var/backups/postgres}
KOK_DURUM=${PROVA_DURUM_YER:-/var/lib/ysf-prova}
EN_ESKI_SAAT=${PROVA_EN_ESKI_SAAT:-48}
mkdir -p "$KOK_DURUM"

if [[ ${1:-} == durum ]]; then cat "$KOK_DURUM/son.json" 2>/dev/null || echo "Henüz prova yapılmadı."; exit 0; fi

[[ -f /etc/ysf-nobetci.env ]] && source /etc/ysf-nobetci.env
haber() { # $1 başlık, $2 metin, $3 öncelik
  [[ -n ${NOBETCI_URL:-} ]] || { echo "BİLDİRİM (adres yok): $1 — $2" >&2; return 0; }
  local govde
  govde=$(python3 -c 'import json,sys; print(json.dumps({"topic": sys.argv[1], "title": sys.argv[2], "message": sys.argv[3], "priority": int(sys.argv[4]), "tags": ["floppy_disk"]}))' "${NOBETCI_URL##*/}" "$1" "$2" "${3:-4}")
  curl -fsS -m 10 -H "Content-Type: application/json" -d "$govde" "${NOBETCI_URL%/*}" >/dev/null || echo "bildirim gönderilemedi: $1" >&2
}

GECICI=$(mktemp -d /var/tmp/ysf-prova.XXXXXX 2>/dev/null || mktemp -d)
BASLA=$(date +%s)
SONUC=basarisiz; NEDEN="beklenmeyen hata"; OZET=""
bitir() {
  $DOCKER rm -fv "$PROVA" >/dev/null 2>&1 || true
  rm -rf "$GECICI"
  local sure=$(( $(date +%s) - BASLA ))
  python3 - "$KOK_DURUM/son.json" "$SONUC" "$NEDEN" "$OZET" "$sure" <<'PY'
import json, sys, datetime
yol, sonuc, neden, ozet, sure = sys.argv[1:]
json.dump({'tarih': datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'sonuc': sonuc, 'neden': neden,
           'ozet': ozet, 'sure_sn': int(sure)}, open(yol, 'w'), ensure_ascii=False, indent=1)
PY
  local dk=$(( sure / 60 )) sn=$(( sure % 60 ))
  if [[ $SONUC == tamam ]]; then
    echo "$(date -Is) PROVA TAMAM ($dk dk $sn sn): $OZET"
    haber "Geri yükleme provası tamam" "$OZET. Açma süresi: $dk dk $sn sn." 2
  else
    echo "$(date -Is) PROVA BAŞARISIZ: $NEDEN" >&2
    haber "Geri yükleme provası BAŞARISIZ" "$NEDEN. Ayrıntı: sudo tail -50 /var/log/ysf-prova.log" 4
  fi
}
trap bitir EXIT
dur() { NEDEN=$1; exit 1; }

# 1) En son yedek: R2'den (varsayılan) ya da sunucudan
if [[ ${1:-} == --yerel ]]; then
  YEDEK=$(ls -1t "$YEREL_YER"/tum-veritabanlari_*.sql.gz 2>/dev/null | head -1)
  [[ -n $YEDEK ]] || dur "$YEREL_YER içinde yedek yok"
  KAYNAK="sunucu"
else
  source /etc/ysf-yedek.env
  if [[ "${RCLONE_CONFIG_R2S_TYPE:-}" == crypt ]]; then KOK="r2s:"; else KOK="r2:$R2_BUCKET/"; fi
  AD=$(rclone lsf -q "${KOK}postgres/" --files-only --s3-no-check-bucket | grep '^tum-veritabanlari_.*\.sql\.gz$' | sort | tail -1) || true
  [[ -n $AD ]] || dur "R2'de yedek bulunamadı (${KOK}postgres/)"
  rclone copy -q "${KOK}postgres/$AD" "$GECICI/" --s3-no-check-bucket || dur "R2'den indirilemedi: $AD"
  YEDEK="$GECICI/$AD"
  KAYNAK="R2"
fi
gzip -t "$YEDEK" || dur "yedek bozuk (gzip): $(basename "$YEDEK")"
# Dosya adındaki zaman: tum-veritabanlari_2026-12-07_0330.sql.gz
ZAMAN=$(basename "$YEDEK" | sed -E 's/^tum-veritabanlari_([0-9-]+)_([0-9]{2})([0-9]{2}).*/\1 \2:\3/')
YAS=$(( ( $(date +%s) - $(date -d "$ZAMAN" +%s) ) / 3600 ))
(( YAS <= EN_ESKI_SAAT )) || dur "en son yedek $YAS saat önce alınmış ($(basename "$YEDEK")); gece yedeği çalışmıyor olabilir"

# 2) Geçici kap: canlıyla aynı imaj, ağsız, bellek sınırlı; anonim birim kapla birlikte silinir.
#    POSTGRES_DB=postgres: imaj yoksa kullanıcı adında ("admin") boş bir veritabanı kurar; yedekteki "admin" onunla
#    çakışıyordu (8 Aralık ilk prova, hata defteri). Böylece admin de yedekten gelir ve karşılaştırılır.
IMAJ=$($DOCKER inspect -f '{{.Config.Image}}' "$CANLI") || dur "canlı veritabanı kabı ($CANLI) bulunamadı"
$DOCKER rm -fv "$PROVA" >/dev/null 2>&1 || true
$DOCKER run -d --name "$PROVA" --network none --memory 1g -e POSTGRES_USER=admin -e POSTGRES_DB=postgres -e POSTGRES_PASSWORD="$(openssl rand -hex 16)" "$IMAJ" >/dev/null \
  || dur "geçici kap başlatılamadı ($IMAJ)"
for _ in $(seq "${PROVA_BEKLE:-90}"); do
  $DOCKER logs "$PROVA" 2>&1 | grep -q 'PostgreSQL init process complete' && $DOCKER exec "$PROVA" pg_isready -U admin -q && break
  sleep 2
done
$DOCKER exec "$PROVA" pg_isready -U admin -q || dur "geçici veritabanı 3 dakikada açılmadı"

# 3) Geri yükle. pg_dumpall'un "admin rolü zaten var" hatası beklenir; başka her ERROR başarısızlıktır.
gunzip -c "$YEDEK" | $DOCKER exec -i "$PROVA" psql -U admin -d postgres -q -v ON_ERROR_STOP=0 >/dev/null 2>"$GECICI/hata.log" || true
HATALAR=$(grep 'ERROR:' "$GECICI/hata.log" | grep -v 'role "admin" already exists' || true)
[[ -z $HATALAR ]] || dur "geri yüklemede $(grep -c . <<<"$HATALAR") hata: $(head -2 <<<"$HATALAR" | tr '\n' ' ' | cut -c1-200)"

# 4) Karşılaştır: her veritabanında her tablonun satır sayısı (canlı ↔ prova).
sayim() { # $1 kap → "vt|şema.tablo|satır" satırları
  local vt
  for vt in $($DOCKER exec "$1" psql -U admin -d postgres -At -c "SELECT datname FROM pg_database WHERE NOT datistemplate AND datname <> 'postgres' ORDER BY 1"); do
    echo "$vt|*|0"   # tablosuz veritabanı da sayılsın
    echo "SELECT format('SELECT %L, %L, count(*) FROM %I.%I', current_database(), schemaname || '.' || tablename, schemaname, tablename)
          FROM pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema') ORDER BY 1 \gexec" \
      | $DOCKER exec -i "$1" psql -U admin -d "$vt" -At -F '|'
  done
}
sayim "$CANLI" | sort > "$GECICI/canli.txt" || dur "canlı veritabanı sayılamadı"
sayim "$PROVA" | sort > "$GECICI/prova.txt" || dur "prova veritabanı sayılamadı"
RAPOR=$(python3 - "$GECICI/canli.txt" "$GECICI/prova.txt" <<'PY'
import sys
def oku(y):
    d = {}
    for s in open(y, encoding='utf-8'):
        p = s.rstrip('\n').split('|')
        if len(p) == 3: d[(p[0], p[1])] = int(p[2])
    return d
c, p = oku(sys.argv[1]), oku(sys.argv[2])
eksik_vt = sorted({v for v, _ in c} - {v for v, _ in p})
vt = len({v for v, _ in c})
c = {k: n for k, n in c.items() if k[1] != '*'}
# Yedekten sonra eklenen tablo ya da veritabanı (ör. 8 Aralık: hata tablosu sabah kuruldu, yedek gece alınmıştı)
# kayıp değildir. Canlıda az satırı (<20) olan eksik "yeni olabilir" uyarısı olur; dolu olan eksik yine başarısızlık.
vt_satir = {v: sum(n for (x, _), n in c.items() if x == v) for v in eksik_vt}
yeni_vt = [v for v in eksik_vt if vt_satir[v] < 20]
eksik_vt = [v for v in eksik_vt if vt_satir[v] >= 20]
eksik_hepsi = sorted(k for k in c if k not in p and k[0] not in eksik_vt + yeni_vt)
yeni = [k for k in eksik_hepsi if c[k] < 20]
eksik = [k for k in eksik_hepsi if c[k] >= 20]
bos = sorted(k for k in c if k in p and c[k] >= 20 and p[k] == 0)
tc, tp = sum(c.values()), sum(p.get(k, 0) for k in c)
oran = tp / tc if tc else 1
sorun = []
if eksik_vt: sorun.append('yedekte olmayan veritabanı: ' + ', '.join(eksik_vt))
if eksik: sorun.append('yedekte olmayan tablo: ' + ', '.join(f'{v}.{t}' for v, t in eksik[:5]) + (f' (+{len(eksik) - 5})' if len(eksik) > 5 else ''))
if bos: sorun.append('canlıda dolu, yedekte boş: ' + ', '.join(f'{v}.{t}' for v, t in bos[:5]))
if oran < 0.5: sorun.append(f'yedekteki satırların canlıya oranı yalnız %{oran * 100:.0f}')
satir = f'{tp:,}'.replace(',', '.')
uyari = ''
if yeni_vt or yeni:
    adlar = yeni_vt + [f'{v}.{t}' for v, t in yeni]
    uyari = f'; yedekten sonra eklenmiş olabilir (canlıda <20 satır, sonraki provada yedekte olmalı): {", ".join(adlar[:5])}' + (f' (+{len(adlar) - 5})' if len(adlar) > 5 else '')
print(('SORUN|' + '; '.join(sorun)) if sorun else f'TAMAM|{vt} veritabanı, {len(c)} tablo, {satir} satır (canlıya oranı %{oran * 100:.0f}){uyari}')
PY
)
[[ $RAPOR == TAMAM\|* ]] || dur "${RAPOR#SORUN|}"
OZET="$KAYNAK yedeği $(basename "$YEDEK") ($YAS saat önce): ${RAPOR#TAMAM|}"

# 5) SQLite uygulamaları (Aralık 2026): gece yedeğinin R2'ye gönderdiği en yeni kopya indirilir, açılır, bütünlüğü
#    denetlenir. Sunucuda kabı çalışan bir uygulamanın yedeği bozuksa ya da 48 saatten eskiyse prova başarısız olur;
#    hiç yedeği yoksa (ör. demo kipinde veritabanı tutmayan Kalkan) özete not düşülür.
SQLITE_OK=(); SQLITE_YOK=()
for UYG in ${PROVA_SQLITE:-pusula ariza-defteri nabiz kalkan zimmet destek emanet}; do
  KAPLAR=$($DOCKER ps --format '{{.Names}}' 2>/dev/null) || true   # boruyla "grep -q" pipefail'de çalışan kabı yok sayabilir
  grep -qx "$UYG" <<<"$KAPLAR" || continue
  DOSYA=""
  if [[ $KAYNAK == sunucu ]]; then
    DOSYA=$(ls -1t "$YEREL_YER/${UYG}_"*.db.gz 2>/dev/null | head -1) || true
  else
    AD=$(rclone lsf -q "${KOK}$UYG/" --files-only --s3-no-check-bucket 2>/dev/null | grep "^${UYG}_.*\.db\.gz$" | sort | tail -1) || true
    if [[ -n $AD ]]; then rclone copy -q "${KOK}$UYG/$AD" "$GECICI/" --s3-no-check-bucket || dur "$UYG yedeği R2'den indirilemedi: $AD"; DOSYA="$GECICI/$AD"; fi
  fi
  [[ -n $DOSYA ]] || { SQLITE_YOK+=("$UYG"); continue; }
  gzip -t "$DOSYA" || dur "$UYG yedeği bozuk (gzip): $(basename "$DOSYA")"
  Z=$(basename "$DOSYA" | sed -E "s/^${UYG}_([0-9-]+)_([0-9]{2})([0-9]{2}).*/\1 \2:\3/")
  Y=$(( ( $(date +%s) - $(date -d "$Z" +%s) ) / 3600 ))
  (( Y <= EN_ESKI_SAAT )) || dur "$UYG yedeği $Y saat önce alınmış ($(basename "$DOSYA")); gece yedeği bu uygulamada çalışmıyor olabilir"
  gunzip -c "$DOSYA" > "$GECICI/$UYG.db"
  S=$(python3 - "$GECICI/$UYG.db" <<'PY'
import sqlite3, sys
c = sqlite3.connect(f'file:{sys.argv[1]}?mode=ro', uri=True)
b = c.execute('PRAGMA integrity_check').fetchone()[0]
t = [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
n = sum(c.execute(f'SELECT count(*) FROM "{x}"').fetchone()[0] for x in t)
print(f'{b}|{len(t)}|{n}')
PY
) || dur "$UYG yedeği açılamadı"
  [[ ${S%%|*} == ok ]] || dur "$UYG yedeğinde bütünlük hatası: ${S%%|*}"
  IFS='|' read -r _ TB SA <<<"$S"
  SQLITE_OK+=("$UYG ($TB tablo, $SA satır)")
done
if (( ${#SQLITE_OK[@]} )); then OZET="$OZET; SQLite: $(printf '%s, ' "${SQLITE_OK[@]}" | sed 's/, $//')"; fi
if (( ${#SQLITE_YOK[@]} )); then OZET="$OZET; yedeği olmayan (veritabanı tutmuyor olabilir): ${SQLITE_YOK[*]}"; fi
SONUC=tamam; NEDEN=""
