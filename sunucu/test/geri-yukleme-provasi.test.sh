#!/usr/bin/env bash
# geri-yukleme-provasi.sh testi: gerçek PostgreSQL ile. Docker yerine sahte bir `docker` komutu iki yerel PostgreSQL
# kümesini (canlı ve prova) yönetir; betiğin geri yükleme ve karşılaştırma mantığı gerçek veritabanında çalışır.
# Gereken: PostgreSQL sunucu programları (Ubuntu: /usr/lib/postgresql/<sürüm>/bin). Çalıştırma: bash sunucu/test/geri-yukleme-provasi.test.sh
set -uo pipefail
umask 077   # test dökümleri de yalnız sahibine açık (tara.py yedek kuralı)
BURASI=$(cd "$(dirname "$0")" && pwd)
BETIK=$BURASI/../geri-yukleme-provasi.sh
PGBIN=$(ls -d /usr/lib/postgresql/*/bin 2>/dev/null | sort -V | tail -1)
[[ -x $PGBIN/initdb ]] || { echo "PostgreSQL sunucu programları yok (/usr/lib/postgresql/*/bin)"; exit 1; }
T=$(mktemp -d); chmod 777 "$T"
export T PGBIN
pgu() { if [[ $(id -u) == 0 ]]; then runuser -u postgres -- "$@"; else "$@"; fi; }
sahip() { mkdir -p "$1"; if [[ $(id -u) == 0 ]]; then chown postgres "$1"; fi; }
export -f pgu sahip
temizle() { for k in canli prova; do [[ -d $T/$k ]] && pgu "$PGBIN/pg_ctl" -D "$T/$k" -m immediate stop >/dev/null 2>&1; done; rm -rf "$T"; }
trap temizle EXIT

mkdir -p "$T/bin" "$T/yedek" "$T/durum"
cat > "$T/bin/docker" <<'SAHTE'
#!/usr/bin/env bash
# Sahte docker: "postgres" kabı → $T/canli (port 55431), "ysf-prova" → $T/prova (port 55432)
kume() { case $1 in postgres) echo "canli 55431" ;; ysf-prova) echo "prova 55432" ;; *) return 1 ;; esac; }
case $1 in
  inspect) echo "postgres:18-alpine" ;;
  rm) [[ -d $T/prova ]] && { pgu "$PGBIN/pg_ctl" -D "$T/prova" -m immediate stop >/dev/null 2>&1; rm -rf "$T/prova"; } ; true ;;
  run)
    # Resmî imaj gibi: POSTGRES_DB verilmezse POSTGRES_USER adında boş bir veritabanı da kurar (8 Aralık hatası).
    kul=postgres; vt=
    for a in "$@"; do case $a in POSTGRES_USER=*) kul=${a#*=} ;; POSTGRES_DB=*) vt=${a#*=} ;; esac; done
    vt=${vt:-$kul}
    sahip "$T/prova"
    pgu "$PGBIN/initdb" -D "$T/prova" -U admin -A trust >/dev/null &&
    pgu "$PGBIN/pg_ctl" -D "$T/prova" -o "-p 55432 -k $T -c listen_addresses=''" -l "$T/prova.log" -w start >/dev/null || exit 1
    [[ $vt == postgres ]] || pgu "$PGBIN/psql" -h "$T" -p 55432 -U admin -d postgres -qc "CREATE DATABASE \"$vt\"" || exit 1
    echo kimlik ;;
  logs) echo "PostgreSQL init process complete; ready for start up." ;;
  ps) printf '%s\n' postgres ${SAHTE_KAPLAR:-} ;;
  exec)
    shift; [[ $1 == -i ]] && shift
    read -r _ port < <(kume "$1") || { echo "kap yok: $1" >&2; exit 1; }
    shift; prog=$1; shift
    pgu "$PGBIN/$prog" -h "$T" -p "$port" "$@" ;;
  *) echo "sahte docker: $*" >&2; exit 9 ;;
esac
SAHTE
chmod +x "$T/bin/docker"

# Canlı küme: iki proje veritabanı, gerçekçi tablolar
sahip "$T/canli"
pgu "$PGBIN/initdb" -D "$T/canli" -U admin -A trust >/dev/null
pgu "$PGBIN/pg_ctl" -D "$T/canli" -o "-p 55431 -k $T -c listen_addresses=''" -l "$T/canli.log" -w start >/dev/null
q() { pgu "$PGBIN/psql" -h "$T" -p 55431 -U admin -q -v ON_ERROR_STOP=1 "$@"; }
# Canlıdaki gibi: imaj kurulumunda oluşan "admin" veritabanı da var
q -d postgres -c "CREATE DATABASE admin" -c "CREATE DATABASE ivme" -c "CREATE DATABASE olcum"
q -d ivme -c "CREATE TABLE oneri (id serial PRIMARY KEY, baslik text); INSERT INTO oneri (baslik) SELECT 'öneri ' || g FROM generate_series(1, 120) g"
q -d olcum -c "CREATE TABLE olay (id serial, ad text); INSERT INTO olay (ad) SELECT 'ekran' FROM generate_series(1, 500)"
yedek_al() { # $1 dosya adındaki zaman (date -d biçimi)
  local ad; ad="tum-veritabanlari_$(date -d "$1" +%Y-%m-%d_%H%M).sql.gz"
  rm -f "$T/yedek/"*; pgu "$PGBIN/pg_dumpall" -h "$T" -p 55431 -U admin | gzip > "$T/yedek/$ad"; echo "$T/yedek/$ad"
}

export PROVA_BEKLE=10 PATH=$T/bin:$PATH PROVA_YEREL_YER=$T/yedek PROVA_DURUM_YER=$T/durum
HATA=0
bekle() { # $1 ad, $2 beklenen çıkış, $3 son.json'da aranacak metin
  bash "$BETIK" --yerel >"$T/cikti" 2>&1; local k=$?
  if [[ $k == "$2" ]] && grep -q -- "$3" "$T/durum/son.json"; then echo "ok   $1"
  else echo "HATA $1 (çıkış $k, beklenen $2)"; sed 's/^/     /' "$T/cikti" "$T/durum/son.json" | tail -8; HATA=1; fi
}

yedek_al "1 hour ago" >/dev/null
bekle "sağlam yedek açılır ve canlıyla tutar" 0 '"sonuc": "tamam"'
grep -q '3 veritabanı, 2 tablo, 620 satır' "$T/durum/son.json" && echo "ok   özet sayıları doğru" || { echo "HATA özet: $(cat "$T/durum/son.json")"; HATA=1; }
[[ ! -d $T/prova ]] && echo "ok   geçici kap silindi" || { echo "HATA geçici kap kaldı"; HATA=1; }

# 8 Aralık: yedekten sonra kurulan az satırlı tablo/veritabanı kayıp değil, uyarıyla tamam
q -d postgres -c "CREATE DATABASE bos_yeni"
q -d olcum -c "CREATE TABLE hata (id int); INSERT INTO hata SELECT generate_series(1, 3)"
bekle "yedekten sonra eklenen az satırlı tablo ve boş veritabanı: uyarıyla tamam" 0 'yedekten sonra eklenmiş olabilir.*bos_yeni, olcum.public.hata'
q -d postgres -c "DROP DATABASE bos_yeni"
q -d olcum -c "DROP TABLE hata"
q -d postgres -c "CREATE DATABASE dolu_yeni"
q -d dolu_yeni -c "CREATE TABLE t (id int); INSERT INTO t SELECT generate_series(1, 25)"
bekle "canlıda dolu veritabanı yedekte yoksa başarısız" 1 'yedekte olmayan veritabanı: dolu_yeni'
q -d postgres -c "DROP DATABASE dolu_yeni"

q -d ivme -c "CREATE TABLE yeni_tablo (id int); INSERT INTO yeni_tablo SELECT generate_series(1, 30)"
bekle "canlıdaki tablo yedekte yoksa başarısız" 1 'yedekte olmayan tablo: ivme.public.yeni_tablo'
q -d ivme -c "DROP TABLE yeni_tablo"

Y=$(yedek_al "1 hour ago"); { gunzip -c "$Y"; echo "SELECT * FROM olmayan_tablo;"; } | gzip > "$Y.y" && mv "$Y.y" "$Y"
bekle "geri yüklemede SQL hatası varsa başarısız" 1 'geri yüklemede 1 hata'

Y=$(yedek_al "1 hour ago"); gunzip -c "$Y" | sed 's/^COPY public.olay .*/&/' | python3 -c "
import sys; s=sys.stdin.read(); i=s.index('COPY public.olay'); j=s.index('\\\\.', i); print(s[:s.index('\n', i)+1] + s[j:], end='')" | gzip > "$Y.y" && mv "$Y.y" "$Y"
bekle "canlıda dolu tablo yedekte boşsa başarısız" 1 'canlıda dolu, yedekte boş: olcum.public.olay'

yedek_al "3 days ago" >/dev/null
bekle "yedek 48 saatten eskiyse başarısız (gece yedeği durmuş)" 1 'saat önce alınmış'

Y=$(yedek_al "1 hour ago"); head -c 200 "$Y" > "$Y.y" && mv "$Y.y" "$Y"
bekle "bozuk gzip başarısız" 1 'yedek bozuk'
# SQLite uygulamaları (Aralık 2026): gece yedeğinin bıraktığı <uygulama>_<zaman>.db.gz dosyaları da açılıp denetlenir
sqlite_yedek() { # $1 uygulama, $2 zaman, $3 satır
  local f; f="$T/yedek/${1}_$(date -d "$2" +%Y-%m-%d_%H%M).db"
  python3 -c "import sqlite3,sys; c=sqlite3.connect(sys.argv[1]); c.execute('CREATE TABLE etiket(id INTEGER PRIMARY KEY, ad TEXT)'); c.executemany('INSERT INTO etiket(ad) VALUES (?)', [('e',)]*int(sys.argv[2])); c.commit()" "$f" "$3"
  gzip -f "$f"
}
yedek_al "1 hour ago" >/dev/null
sqlite_yedek nabiz "2 hours ago" 250
export SAHTE_KAPLAR="nabiz kalkan"
bekle "SQLite yedeği açılır ve özete girer; yedeği olmayan uygulama not düşülür" 0 'SQLite: nabiz (1 tablo, 250 satır).*yedeği olmayan.*kalkan'
rm -f "$T/yedek/"nabiz_*; sqlite_yedek nabiz "3 days ago" 250
bekle "SQLite yedeği 48 saatten eskiyse başarısız" 1 'nabiz yedeği .* saat önce alınmış'
rm -f "$T/yedek/"nabiz_*; echo bozuk > "$T/yedek/nabiz_$(date +%Y-%m-%d_%H%M).db.gz"
bekle "bozuk SQLite yedeği başarısız" 1 'nabiz yedeği bozuk'
unset SAHTE_KAPLAR
exit $HATA
