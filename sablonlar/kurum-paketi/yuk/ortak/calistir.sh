#!/usr/bin/env bash
# Ortak sunucu yük testi: bir projeyi 1000 gerçekçi kullanıcıyla, tek başına ya da komşularıyla birlikte yükler.
#
#   HEDEF=kalkan KULLANICI=1000 KOMSU=0   bash calistir.sh    # tek başına (yalnız hedef + bağımlıları)
#   HEDEF=kalkan KULLANICI=1000 KOMSU=150 bash calistir.sh    # VPS'teki tüm projeler açık, senaryosu olan komşulara 150'şer kullanıcı
#
# Ne yapar:
#   1. projeler.json'daki depoları klonlar, Docker imajlarını kurar, her kabı VPS'teki bellek sınırıyla (mem_limit) açar.
#   2. Katman 1 (tarayici.py): yüklenecek her projede 12 gerçek tarayıcı, rol senaryosuyla 2 dk; her rolün ekran trafiği HAR'a.
#   3. Katman 2 (oynat.mjs): HAR'lar rol ağırlığıyla KULLANICI sanal kullanıcıya dağıtılır. Kullanıcılar YAYILMA saniyeye
#      yayılarak gelir (vardiya başı yığılması), her biri diziyi TUR kez kayıttaki düşünme süreleriyle oynatır.
#      Komşu kipinde hedef ve komşular aynı anda yüklenir.
#   4. Kapların işlemci/bellek kullanımı 5 sn'de bir kaydedilir; SONUC/ozet.md yazılır.
#
# Not: GitHub'ın makinesi 4 çekirdek, VPS 6 çekirdek; yük üreticisi de aynı makinede koştuğu için sonuçlar
# VPS'e göre kötümserdir. Bellek sınırları VPS ile aynıdır.
set -euo pipefail

BURASI="$(cd "$(dirname "$0")" && pwd)"
YUK="$(cd "$BURASI/.." && pwd)"
HEDEF="${HEDEF:?HEDEF gerekli (ör. kalkan)}"
KULLANICI="${KULLANICI:-1000}"
KOMSU="${KOMSU:-0}"
YAYILMA="${YAYILMA:-300}"
TUR="${TUR:-3}"
KAYIT_KULLANICI="${KAYIT_KULLANICI:-12}"
KAYIT_SURE="${KAYIT_SURE:-120}"
PARCA="${PARCA:-4}"
# AJAN=1: kullanıcılar gelip yük tepeye çıkınca (YAYILMA sn sonra) hedefte kullanıcı gibi deneyen ajan da koşar (../ajan.py).
# Senaryosu (ajan_senaryo ya da senaryo) olan hedeflerde (k6'lı Pusula'nın ajanı kendi deposunda: tests/ajan, yuk-testi.yml).
AJAN="${AJAN:-0}"
# Denenecek dallar: ortam değişkeni ya da (test dalında) dallar.txt; ana dalda dosya yoktur
DALLAR="${DALLAR:-$(tr -d ' \n' < "$BURASI/dallar.txt" 2>/dev/null || true)}"
SONUC="$(mkdir -p "${SONUC:-sonuc}" && cd "${SONUC:-sonuc}" && pwd)"
ISYERI="${ISYERI:-$(mktemp -d)}"
ANAHTAR="$(openssl rand -hex 32)"
MCP_YUK="$(openssl rand -hex 32)"   # MCP katmanı (senaryolar/mcp.js): projeler.json mcp.env içindeki "$MCP" yerine
# ONEK: kap adı öneki. Canlı projelerle aynı sunucuda (VPS gece testi) "yuk-" verilir: test kapları canlı kaplarla
# çakışmaz, aynı adla (ağ takma adı) birbirini bulur. TEMIZLE=1: bitince test kapları, birimleri ve ağı silinir.
ONEK="${ONEK:-}"
# Araçlar: makinede yoksa Docker imajından (VPS'e Playwright ya da Node kurmak gerekmez)
PY() { if python3 -c "import playwright" 2>/dev/null; then python3 "$@"; else
  docker run --rm --network host --ipc host $(env | grep -o '^YUK_[A-Z_]*' | sed 's/^/-e /') -v "$YUK:$YUK:ro" -v "$SONUC:$SONUC" -v "$ISYERI:$ISYERI:ro" mcr.microsoft.com/playwright/python:v1.49.0-noble python3 "$@"; fi; }
NODE() { if command -v node >/dev/null; then node "$@"; else
  docker run --rm --network host -v "$YUK:$YUK:ro" -v "$SONUC:$SONUC" node:24-slim node "$@"; fi; }

q() { python3 -c "import json,sys; d=json.load(open('$BURASI/projeler.json'))['projeler']; $1" "${@:2}"; }
# Bir kaydın senaryo ortamı (kayıt ve ajan): önce BÜTÜN kayıtların kayit_env anahtarları kaldırılır, sonra yalnız bu kaydınki
# verilir. 23-24 Aralık 2026: döngüdeki "export" bir sonraki projeye taşınıyordu; kalkan-kurum'un YUK_KURUM_PAROLA'sı komşu
# kalkan ve zimmet demo senaryolarını kurum yoluna (?kod=, #sifre) soktu, nabiz-kurum'un YUK_SITE_SIFRESI'si nabiz demoyu:
# üçü de 0 adım (GEÇERSİZ ÖLÇÜM). Test: test_ayar_kontrol.py › KayitOrtami.
kayit_ortami() {
  q 'import shlex; hepsi = sorted({k for v in d.values() for k in v.get("kayit_env", {})})
kendi = d[sys.argv[1]].get("kayit_env", {})
print("; ".join((["unset " + " ".join(hepsi)] if hepsi else []) + ["export %s=%s" % (k, shlex.quote(v)) for k, v in kendi.items()]))' "$1"
}

# Açılacak projeler: tek kipte hedef + bağımlıları, komşu kipinde hepsi
if [ "$KOMSU" = "0" ]; then
  ACIK=$(q 'p=sys.argv[1]; print(" ".join([p]+d[p].get("bagimli",[])))' "$HEDEF")
  KIP="tek"
else
  ACIK=$(q 'h=sys.argv[1]; print(" ".join([h]+[p for p in d if p!=h and not d[p].get("yalniz_hedef")]))' "$HEDEF")
  KIP="komsu"
fi
echo "Kip: $KIP · hedef: $HEDEF ($KULLANICI kullanıcı) · açık: $ACIK · komşu yükü: $KOMSU"
# Hedefin yük senaryosu yoksa (ne tarayıcı senaryosu ne k6) ölçülecek bir şey yok: anlaşılır biçimde dur
if [ -z "$(q 'p=d[sys.argv[1]]; print(p.get("senaryo","") or p.get("k6",{}).get("senaryo",""))' "$HEDEF")" ]; then
  echo "::error::$HEDEF için yük senaryosu yok (projeler.json'da 'senaryo' ya da 'k6.senaryo'). Proje yalnız komşu olarak açılabilir."
  exit 3
fi
{ echo "kip=$KIP hedef=$HEDEF kullanici=$KULLANICI komsu=$KOMSU yayilma=$YAYILMA tur=$TUR"; nproc; free -m | head -2; } > "$SONUC/makine.txt"

docker network create yuk >/dev/null 2>&1 || true
HP=19000
declare -A HOSTPORT
# Denenecek dal: önce kaydın adıyla (emanet-kurum=...), yoksa deponun adıyla (emanet=...). Test: test_ayar_kontrol.py → Dallar
dal_bul() {
  local d
  d=$(echo ",${DALLAR:-}," | grep -oE ",$1=[^,]+" | cut -d= -f2 || true)
  [ -n "$d" ] || d=$(echo ",${DALLAR:-}," | grep -oE ",${2#*/}=[^,]+" | cut -d= -f2 || true)
  echo "$d"
}
for p in $ACIK; do
  depo=$(q 'print(d[sys.argv[1]]["depo"])' "$p")
  # DALLAR="emanet=dal-adi,zimmet=baska-dal": düzeltmeyi birleştirmeden önce dalında ölçmek için. Ad, kaydın adı
  # (emanet-kurum) ya da deponun adı (emanet) olabilir: aynı depodan açılan bütün kayıtlar (emanet, emanet-kurum) o dalı
  # kullanır. 21 Aralık 2026: "emanet=dal" verilince emanet-kurum sessizce ana dalla ölçüldü, sonuç düzeltmeye yazılacaktı.
  dal=$(dal_bul "$p" "$depo")
  [ -d "$ISYERI/$p" ] || git clone -q --depth 1 ${dal:+--branch "$dal"} "https://github.com/$depo.git" "$ISYERI/$p"
  [ -n "$dal" ] && echo "$p: dal $dal" >> "$SONUC/makine.txt"
  # Ölçülen kod günlükte görünsün: hangi dal ve commit (sonuç yanlış koda yazılmasın)
  echo "$p: $(git -C "$ISYERI/$p" rev-parse --abbrev-ref HEAD) $(git -C "$ISYERI/$p" rev-parse --short HEAD)" | tee -a "$SONUC/makine.txt"
  echo "::group::imaj $p"
  # Ağ (npm/pip) bir kez takılabilir: bir kez daha dene; yine olmazsa yalnız boştaki bir komşuysa onsuz devam et
  # klasor: Dockerfile alt klasördeyse (ör. ysfdurak.com/sunucu/olcum)
  # dockerfile: Dockerfile kökte değilse (ör. İvme kurulum/Dockerfile), yol bağlama göre; build_args: --build-arg A=B
  ctx="$ISYERI/$p/$(q 'print(d[sys.argv[1]].get("klasor",""))' "$p")"
  bargs=()
  df=$(q 'print(d[sys.argv[1]].get("dockerfile",""))' "$p"); [ -n "$df" ] && bargs+=(-f "$ctx/$df")
  while IFS= read -r a; do [ -n "$a" ] && bargs+=(--build-arg "$a"); done < <(q 'print("\n".join(f"{k}={v}" for k,v in d[sys.argv[1]].get("build_args",{}).items()))' "$p")
  if ! docker build -q "${bargs[@]}" -t "yuk-$p" "$ctx" && ! { sleep 10; docker build -q "${bargs[@]}" -t "yuk-$p" "$ctx"; }; then
    echo "::endgroup::"
    if [ "$p" = "$HEDEF" ] || q 'sys.exit(0 if sys.argv[2] in d[sys.argv[1]].get("bagimli",[]) else 1)' "$HEDEF" "$p"; then echo "::error::$p imajı kurulamadı"; exit 1; fi
    echo "::warning::komşu $p imajı kurulamadı, onsuz devam"; ACIK=$(echo " $ACIK " | sed "s/ $p / /; s/^ //; s/ $//"); continue
  fi
  echo "::endgroup::"
done
# k6 projeleri (Pusula): kap açılmadan önce kendi tohum betiğiyle gerçekçi veri (yükleneceği kişi sayısı kadar kullanıcı)
for p in $ACIK; do
  tohum=$(q 'print(d[sys.argv[1]].get("k6",{}).get("tohum",""))' "$p")
  [ -z "$tohum" ] && continue
  n=$KOMSU; [ "$p" = "$HEDEF" ] && n=$KULLANICI
  [ "$n" = "0" ] && n=50
  gun=$(q 'print(d[sys.argv[1]]["k6"].get("gun","30"))' "$p")
  docker run --rm -u 0 -v "yuk-$p-veri:/data" "yuk-$p" chown node:node /data >/dev/null
  docker run --rm -u node -v "$ISYERI/$p/tools:/app/tools:ro" -v "yuk-$p-veri:/data" "yuk-$p" \
    sh -c "node --disable-warning=ExperimentalWarning $tohum /data/tohum $n $gun 4 && cp -a /data/tohum/. /data/" | tail -3
done
# pg: true olan proje varsa VPS'teki ortak PostgreSQL'in yerine bir kap (tüm pg projeleri aynı sunucuyu paylaşır, VPS'teki gibi)
PG_URL=""
if [ -n "$(for p in $ACIK; do q 'print("e" if d[sys.argv[1]].get("pg") else "")' "$p"; done | tr -d '\n')" ]; then
  docker run -d --name yuk-pg --network yuk --memory 256m -e POSTGRES_USER=yuk -e POSTGRES_PASSWORD=yuk -e POSTGRES_DB=yuk postgres:16-alpine >/dev/null
  for i in $(seq 1 30); do docker exec yuk-pg pg_isready -U yuk >/dev/null 2>&1 && break; sleep 2; done
  PG_URL="postgres://yuk:yuk@yuk-pg:5432/yuk"
  echo "ortak PostgreSQL: yuk-pg (256m)" >> "$SONUC/makine.txt"
fi
for p in $ACIK; do
  HP=$((HP + 1)); HOSTPORT[$p]=$HP
  kap=$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")
  port=$(q 'print(d[sys.argv[1]]["port"])' "$p")
  mem=$(q 'print(d[sys.argv[1]]["mem"])' "$p")
  envs=$(q 'p=d[sys.argv[1]]; e=dict(p.get("env",{})); a=p.get("anahtar_env");
if a: e[a]=sys.argv[2]
if p.get("pg") and sys.argv[3]: e["DATABASE_URL"]=sys.argv[3]
e.update({k: v.replace("$MCP", sys.argv[4]) for k, v in p.get("mcp", {}).get("env", {}).items()})
print(" ".join(f"-e {k}={v}" for k,v in e.items()))' "$p" "$ANAHTAR" "$PG_URL" "$MCP_YUK")
  # shellcheck disable=SC2086
  docker run -d --name "$kap" --network yuk --network-alias "${kap#"$ONEK"}" --memory "$mem" --memory-swap "$mem" --pids-limit 256 --init \
    -p "127.0.0.1:$HP:$port" -e HOST=0.0.0.0 -e PORT="$port" -e "APP_URL=http://127.0.0.1:$HP/" $envs \
    -v "yuk-$p-veri:/data" "yuk-$p" $( [ "${PROFIL:-0}" = "1" ] && [ "$p" = "$HEDEF" ] && docker image inspect -f '{{json .Config.Cmd}}' "yuk-$p" | python3 -c "import json,sys; c=json.load(sys.stdin); print(' '.join([c[0],'--cpu-prof','--cpu-prof-dir=/tmp/prof']+c[1:]) if c and c[0]=='node' else '')" ) >/dev/null
done
for p in $ACIK; do
  for i in $(seq 1 60); do curl -fsS -o /dev/null "http://127.0.0.1:${HOSTPORT[$p]}/healthz" 2>/dev/null && break
    curl -fsS -o /dev/null "http://127.0.0.1:${HOSTPORT[$p]}/saglik" 2>/dev/null && break
    curl -fsS -o /dev/null "http://127.0.0.1:${HOSTPORT[$p]}/" 2>/dev/null && break; sleep 2; done
  kap=$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")
  if ! grep -qx "$kap" <<<"$(docker ps --format '{{.Names}}')"; then
    docker logs --tail 40 "$kap" || true
    # Hedef ve bağımlıları açılmazsa test anlamsız; yalnız boşta duran bir komşu açılmazsa uyar ve onsuz devam et
    if [ "$p" = "$HEDEF" ] || q 'sys.exit(0 if sys.argv[2] in d[sys.argv[1]].get("bagimli",[]) else 1)' "$HEDEF" "$p"; then echo "::error::$p açılmadı"; exit 1; fi
    echo "::warning::komşu $p açılmadı, onsuz devam"; ACIK=$(echo " $ACIK " | sed "s/ $p / /; s/^ //; s/ $//"); continue
  fi
  echo "açık: $p → 127.0.0.1:${HOSTPORT[$p]}"
done

# Kurum kipi tohumu: kap açıldıktan sonra içinde (ör. sentetik geçmiş + giriş hesapları); yalnız test kabında çalışır
for p in $ACIK; do
  komut=$(q 'print(d[sys.argv[1]].get("kurum_tohum",""))' "$p")
  [ -z "$komut" ] && continue
  kap=$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")
  # kisi (ör. sicil=20001-21000) tohuma YUK_KISI olarak gider: oynatmanın dağıttığı her kişi kurum verisinde olsun (26 Aralık 2026)
  envs=$(q 'import shlex; p=d[sys.argv[1]]; e=dict(p.get("kayit_env",{})); e["YUK_KURUM_TOHUM"]="1"; e.update({"YUK_KISI": p["kisi"]} if p.get("kisi") else {}); print(" ".join("-e %s=%s" % (k, shlex.quote(v)) for k, v in e.items()))' "$p")
  # Üretim imajı tools/ klasörünü içermez: tohum aracı depodan test kabına kopyalanır (yalnız test kabı).
  # tohum_dizin: kabın çalışma klasörü (varsayılan /app; İvme /uygulama); komut o klasörde çalışır.
  dizin=$(q 'print(d[sys.argv[1]].get("tohum_dizin","/app"))' "$p")
  docker cp "$ISYERI/$p/tools" "$kap:$dizin/" >/dev/null
  # shellcheck disable=SC2086
  docker exec -w "$dizin" $envs "$kap" sh -c "$komut" || { echo "::error::$p kurum tohumu başarısız"; exit 1; }
done

# Yüklenecekler: hedef + (komşu kipinde) senaryosu olan diğerleri
YUKLU="$HEDEF"
if [ "$KIP" = "komsu" ]; then
  for p in $ACIK; do [ "$p" != "$HEDEF" ] && [ -n "$(q 'print(d[sys.argv[1]].get("senaryo","") or d[sys.argv[1]].get("k6",{}).get("senaryo",""))' "$p")" ] && YUKLU="$YUKLU $p" || true; done
fi

# Katman 1: gerçek tarayıcı kaydı (HAR). Her rolün yalnız ilk tarayıcısı kaydedilir (tarayici.py); hedefteki öbürleri gerçek
# tarayıcıyla da ölçüm verir. Komşuda bu ölçüm kullanılmaz: rol başına bir tarayıcı açılır ve komşular KAYIT_PARALEL'er
# birlikte kaydedilir. 29 Aralık 2026: yedi komşu 12'şer tarayıcıyla sırayla kaydediliyordu, 17,5 dakika sürüyordu.
kaydet() {
  local p=$1 n=$2 sen
  sen="$ISYERI/$p/$(q 'print(d[sys.argv[1]]["senaryo"])' "$p")"
  # Senaryonun kayıt sırasında istediği ortam değişkenleri (ör. kurum kipinde site şifresi): yalnız bu kaydınki, alt kabukta
  ( eval "$(kayit_ortami "$p")"
    PY "$YUK/tarayici.py" --adres "http://127.0.0.1:${HOSTPORT[$p]}/" --senaryo "$sen" --kullanici "$n" \
      --sure "$KAYIT_SURE" --anahtar "$ANAHTAR" --har "$SONUC/$p/yuk-{rol}.har" --cikti "$SONUC/$p/tarayici.json" ) || echo "::warning::$p tarayıcı katmanında hata (ayrıntı tarayici.json)"
}
KOMSU_KAYIT=()
for p in $YUKLU; do
  mkdir -p "$SONUC/$p"
  [ -z "$(q 'print(d[sys.argv[1]].get("senaryo",""))' "$p")" ] && continue
  # Senaryo dosyası projenin denenen dalında yoksa (ör. ana dala henüz girmedi) bu proje kayıtsız kalır, test sürer
  sen="$ISYERI/$p/$(q 'print(d[sys.argv[1]]["senaryo"])' "$p")"
  [ -f "$sen" ] || { echo "::warning::$p için senaryo dosyası yok ($sen); kaydedilmiyor, oynatılmıyor"; continue; }
  if [ "$p" != "$HEDEF" ]; then KOMSU_KAYIT+=("$p"); continue; fi
  echo "::group::tarayıcı kaydı $p"; kaydet "$p" "$KAYIT_KULLANICI"; echo "::endgroup::"
done
for ((i = 0; i < ${#KOMSU_KAYIT[@]}; i += ${KAYIT_PARALEL:-4})); do
  kp=()
  for p in "${KOMSU_KAYIT[@]:i:${KAYIT_PARALEL:-4}}"; do kaydet "$p" 0 > "$SONUC/$p/kayit.txt" 2>&1 & kp+=($!); done
  for pid in "${kp[@]}"; do wait "$pid" || true; done
  for p in "${KOMSU_KAYIT[@]:i:${KAYIT_PARALEL:-4}}"; do echo "::group::tarayıcı kaydı $p (komşu, rol başına bir tarayıcı)"; cat "$SONUC/$p/kayit.txt"; echo "::endgroup::"; done
done

# Kaynak kaydı
( while true; do docker stats --no-stream --format '{{.Name}},{{.CPUPerc}},{{.MemUsage}}' | sed "s/^/$(date +%s),/" >> "$SONUC/kaynak.csv"; sleep 5; done ) &
IZLE=$!
# Hedef kabın baskı kaydı (2 sn): cgroup PSI (işlemci/bellek/disk bekleme) ve kirli sayfa. Duraklamanın nedeni
# işlemci mi, bellek geri kazanımı mı, disk yazımı mı ayırt edilsin diye (Zimmet demo duraklaması, Aralık 2026).
HKAP=$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$HEDEF")
( echo "zaman,cpu_some10,mem_some10,mem_full10,io_some10,io_full10,dirty_mb,writeback_mb,file_mb,anon_mb" > "$SONUC/baski.csv"
  while true; do
    docker exec "$HKAP" sh -c 'cd /sys/fs/cgroup 2>/dev/null && for f in cpu memory io; do grep -h "" $f.pressure 2>/dev/null | sed "s/^/$f /"; done; grep -E "^(file_dirty|file_writeback|file|anon) " memory.stat' 2>/dev/null \
    | awk -v t="$(date +%s)" '{for(i=2;i<=NF;i++){split($i,a,"="); if(a[1]=="avg10") v[$1" "$2]=a[2]}} $1=="file_dirty"{d=$2} $1=="file_writeback"{w=$2} $1=="file"{f=$2} $1=="anon"{an=$2}
      END{printf "%s,%s,%s,%s,%s,%s,%.0f,%.0f,%.0f,%.0f\n", t, v["cpu some"], v["memory some"], v["memory full"], v["io some"], v["io full"], d/1048576, w/1048576, f/1048576, an/1048576}' >> "$SONUC/baski.csv"
    sleep 2; done ) &
BASKI=$!

# Katman 2: oynatma (hedef ve komşular aynı anda)
PIDLER=()
K6_SURE=$(( YAYILMA * (TUR + 1) / 2 ))   # oynatmayla aynı pencereyi kaplasın
for p in $YUKLU; do
  k6sen=$(q 'print(d[sys.argv[1]].get("k6",{}).get("senaryo",""))' "$p")
  if [ -n "$k6sen" ] && [ ! -f "$ISYERI/$p/$k6sen" ]; then echo "::warning::$p için k6 senaryosu yok ($k6sen); oynatılmıyor"; continue; fi
  if [ -n "$k6sen" ]; then
    n=$KOMSU; [ "$p" = "$HEDEF" ] && n=$KULLANICI
    # k6 da oynatma gibi kabın köprü IP'sine gider: 1000 kullanıcıda yayımlanan port (docker-proxy) bağlantıları düşürüyordu
    # (Pusula ve Destek, Aralık 2026: istek durum 0, kap ayakta). ORIGIN: uygulamanın APP_URL'si (POST kaynak denetimi için).
    k6hedef="http://127.0.0.1:${HOSTPORT[$p]}"
    if [ "${DOGRUDAN:-1}" = "1" ]; then
      ip=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' "$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")")
      k6hedef="http://$ip:$(q 'print(d[sys.argv[1]]["port"])' "$p")"; echo "$p k6 doğrudan: $k6hedef"
    fi
    docker run --rm --network host -u 0 -v "$ISYERI/$p/$(dirname "$k6sen"):/s:ro" -v "yuk-$p-veri:/veri:ro" -v "$SONUC/$p:/out" grafana/k6 run -q \
      --summary-trend-stats "med,p(95),p(99)" -e HEDEF="$k6hedef" -e ORIGIN="http://127.0.0.1:${HOSTPORT[$p]}" -e KISI="$n" -e ARTIS="${YAYILMA}s" -e SURE="${K6_SURE}s" \
      -e VERI=/veri/kullanicilar.json -e AYRINTI=1 --summary-export /out/k6.json "/s/$(basename "$k6sen")" > "$SONUC/$p/k6.txt" 2>&1 &
    PIDLER+=($!)
    continue
  fi
  sen="$ISYERI/$p/$(q 'print(d[sys.argv[1]]["senaryo"])' "$p")"
  [ -f "$sen" ] || continue   # uyarı kayıt adımında yazıldı
  hars=$(SEN="$sen" DIZIN="$SONUC/$p" python3 - <<'PY'
import importlib.util, os, sys
sys.modules.setdefault("playwright", None)
spec = importlib.util.spec_from_file_location("s", os.environ["SEN"]); m = importlib.util.module_from_spec(spec)
try: spec.loader.exec_module(m)
except Exception: pass
d = os.environ["DIZIN"]
print(",".join(f"{d}/yuk-{r}.har:{w}" for r, w in m.ROLLER.items() if os.path.exists(f"{d}/yuk-{r}.har")))
PY
)
  [ -z "$hars" ] && { echo "::warning::$p için HAR yok, oynatılmıyor"; continue; }
  n=$KULLANICI; tur=$TUR
  if [ "$p" != "$HEDEF" ]; then n=$KOMSU; tur=$((TUR + 1)); fi
  yk=$(q 'print(d[sys.argv[1]].get("yeni_kimlik",""))' "$p")
  ra=$(q 'print(d[sys.argv[1]].get("ret_alani",""))' "$p")
  gu=$(q 'print(d[sys.argv[1]].get("giris",""))' "$p")   # kurum girişi turda bir kez değil vardiyada bir kez (oynat.mjs --giris)
  ym=$(q 'print(d[sys.argv[1]].get("yeni_metin",""))' "$p")
  ki=$(q 'print(d[sys.argv[1]].get("kisi",""))' "$p")
  # Yük üreticisi tek süreçte doyabilir (ölçülen süre istemcinin olur): hedef PARCA sürece bölünür
  parca=1; [ "$p" = "$HEDEF" ] && parca=$PARCA
  # Oynatma kabın köprü IP'sine doğrudan gider (DOGRUDAN=0 ile yayımlanan port). VPS'te Caddy kaplara Docker ağı üzerinden
  # bağlanır; yayımlanan port docker-proxy'den geçer ve ara ara 8–30 sn takılıyordu (Zimmet, Aralık 2026: sunucuda 3 sn'yi
  # aşan istek 0 iken istemci 30 sn zaman aşımı görüyordu). Origin başlığı HAR'dan aynı kalır.
  adres="http://127.0.0.1:${HOSTPORT[$p]}/"
  if [ "${DOGRUDAN:-1}" = "1" ]; then
    ip=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' "$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")")
    adres="http://$ip:$(q 'print(d[sys.argv[1]]["port"])' "$p")/"; echo "$p doğrudan: $adres"
  fi
  for i in $(seq 1 "$parca"); do
    NODE "$YUK/oynat.mjs" --har "$hars" --adres "$adres" --kullanici $((n / parca)) --yayilma "$YAYILMA" \
      --tur "$tur" --en-cok-sure $(( YAYILMA * (TUR + 2) + 120 )) --anahtar "$ANAHTAR" ${yk:+--yeni-kimlik "$yk"} ${ra:+--ret-alani "$ra"} ${gu:+--giris "$gu"} ${ym:+--yeni-metin "$ym"} ${ki:+--kisi "$ki" --kisi-kaydir $(( (i - 1) * (n / parca) ))} --cikti "$SONUC/$p/oynat-$i.json" --ham "$SONUC/$p/ham-$i.json" > "$SONUC/$p/oynat-$i.txt" 2>&1 &
    PIDLER+=($!)
  done
done
# Katman 3: MCP asistanları (MCP turu, 19 Aralık 2026: gece testi MCP ucuna hiç istek atmıyordu). Web yüküyle aynı pencerede,
# projeler.json'da "mcp" olan yüklü projelerde; hedefte MCP_KISI, komşuda MCP_KOMSU asistan. Sonuç $SONUC/<proje>/mcp.json.
for p in $YUKLU; do
  araclar=$(q 'import json; print(json.dumps(d[sys.argv[1]].get("mcp", {}).get("araclar", [])) if d[sys.argv[1]].get("mcp") else "")' "$p")
  [ -z "$araclar" ] && continue
  n=${MCP_KOMSU:-5}; [ "$p" = "$HEDEF" ] && n=${MCP_KISI:-20}
  ip=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' "$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")")
  manahtar=$(q 'print("" if d[sys.argv[1]]["mcp"].get("anahtar", True) is False else sys.argv[2])' "$p" "$MCP_YUK")
  docker run --rm --network host -u 0 -v "$YUK/ortak/senaryolar:/s:ro" -v "$SONUC/$p:/out" grafana/k6 run -q \
    --no-usage-report --summary-trend-stats "med,p(95),p(99),max" -e HEDEF="http://$ip:$(q 'print(d[sys.argv[1]]["port"])' "$p")" -e ANAHTAR="$manahtar" -e YUK="$ANAHTAR" \
    -e ARACLAR="$araclar" -e KISI="$n" -e ARTIS="${YAYILMA}s" -e SURE="${K6_SURE}s" -e AYRINTI=1 --summary-export /out/mcp.json /s/mcp.js > "$SONUC/$p/mcp.txt" 2>&1 &
  PIDLER+=($!)
  echo "$p MCP: $n asistan"
done
# Kullanıcı gibi deneyen ajan: yük tepedeyken hedefte (senaryosuyla girer, uç durumları dener)
AJAN_PID=
# ajan_senaryo: yükü k6 ile ölçülen projelerde (Destek, İvme) ajanın tarayıcı girişi; yoksa yük senaryosu kullanılır
hsen=$(q 'print(d[sys.argv[1]].get("ajan_senaryo") or d[sys.argv[1]].get("senaryo",""))' "$HEDEF")
if [ "$AJAN" = "1" ] && [ -n "$hsen" ]; then
  # Ajan hemen açılır ama yalnız hazırlık yapar (senaryonun hazirla()'sı: demo alanını yük doldurmadan ayırır), sonra YAYILMA bekler
  ( eval "$(kayit_ortami "$HEDEF")"
    echo "Ajan hazırlığı: $(date +%T), deneme $YAYILMA sn sonra ($HEDEF, $KIP kipi, $KULLANICI kullanıcı yük altında)"
    PY "$YUK/ajan.py" --adres "http://127.0.0.1:${HOSTPORT[$HEDEF]}/" --senaryo "$ISYERI/$HEDEF/$hsen" --cikti "$SONUC/ajan" \
      --anahtar "$ANAHTAR" --etiket "$HEDEF · $KIP · $KULLANICI kullanıcı yük altında" --bekle "$YAYILMA" --sure $(( YAYILMA * 2 )) \
      --ret "$(q 'print(d[sys.argv[1]].get("ret_alani",""))' "$HEDEF")" > "$SONUC/ajan.txt" 2>&1 && kod=0 || kod=$?
    # Alt kabuk set -e'yi devralır: "|| kod=$?" olmadan ajan düşünce bu satır hiç koşmaz (Pusula, 24 Aralık 2026)
    echo "$kod" > "$SONUC/ajan-kod.txt" ) &
  AJAN_PID=$!
fi
for pid in "${PIDLER[@]}"; do wait "$pid" || true; done
[ -n "$AJAN_PID" ] && { wait "$AJAN_PID" || true; }
kill "$IZLE" "$BASKI" 2>/dev/null || true
# Baskı özeti: en kötü 2 sn ve kirli sayfa tepe değeri
python3 - "$SONUC/baski.csv" <<'PYB' | tee "$SONUC/baski.txt" || true
import csv,sys
r=[x for x in csv.DictReader(open(sys.argv[1])) if x["cpu_some10"]]
if r:
    for k in ["cpu_some10","mem_some10","mem_full10","io_some10","io_full10","dirty_mb","writeback_mb","file_mb","anon_mb"]:
        print(f"baskı {k}: en çok {max(float(x[k] or 0) for x in r):.1f}")
PYB
echo "::group::baskı zaman serisi"; cat "$SONUC/baski.csv" 2>/dev/null; echo "::endgroup::"
for p in $YUKLU; do
  if [ -f "$SONUC/$p/k6.json" ]; then
    N=$([ "$p" = "$HEDEF" ] && echo "$KULLANICI" || echo "$KOMSU") python3 - "$SONUC/$p/k6.json" "$SONUC/$p/oynat.json" <<'PY'
import json, os, sys
k = json.load(open(sys.argv[1]))["metrics"]
d = k.get("http_req_duration", {}); n = int(k.get("http_reqs", {}).get("count", 0)); f = k.get("http_req_failed", {})
# Senaryonun kendi "hata" sayacı (5xx, zaman aşımı, beklenmeyen ret) esas: http_req_failed beklenen 4xx'leri de (409 çakışma) sayar
if "hata" in k:
    h = int(k["hata"].get("count", 0)); oran = h / max(1, n)
else:
    oran = float(f.get("value", f.get("rate", 0)) or 0); h = round(oran * n)
json.dump({"kullanici": int(os.environ["N"]), "istek": n, "p50_ms": round(d.get("med", 0)), "p95_ms": round(d.get("p(95)", 0)), "p99_ms": round(d.get("p(99)", 0)),
           "hata": h, "hata_orani": round(oran, 4), "cakisma": int(k.get("cakisma", {}).get("count", 0)), "istemci_gecikme_ms": {"p99": "k6"},
           # senaryonun "dolu" sayacı (ör. Destek DEMO_MAX): iş kuralı reddi, hata değil
           "uclar": {"POST /api/demo": {"n": int(k["dolu"]["count"]), "p95_ms": 0, "hata": {}, "ret": int(k["dolu"]["count"])}} if k.get("dolu", {}).get("count") else {}}, open(sys.argv[2], "w"))
PY
    continue
  fi
  args=(); for f in "$SONUC/$p"/oynat-*.json; do [ -f "$f" ] && args+=("$f" "${f/oynat-/ham-}"); done
  [ ${#args[@]} -gt 0 ] && NODE "$BURASI/birlestir.mjs" "$SONUC/$p/oynat.json" "${args[@]}" | tee "$SONUC/$p/oynat.txt"
  rm -f "$SONUC/$p"/ham-*.json
done
# İşlemci profili (PROFIL=1, Node projeleri): hedef --cpu-prof ile açıldıysa düzgün kapatıp en çok zaman alan fonksiyonları yaz
if [ "${PROFIL:-0}" = "1" ]; then
  kap=$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$HEDEF")
  docker stop -t 30 "$kap" >/dev/null 2>&1 || true
  docker cp "$kap:/tmp/prof" "$SONUC/prof" >/dev/null 2>&1 && NODE "$BURASI/profil.mjs" "$SONUC/prof" | tee "$SONUC/profil.txt" || echo "profil alınamadı"
fi

for p in $ACIK; do kap=$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p"); docker logs --tail 200 "$kap" > "$SONUC/log-$p.txt" 2>&1 || true
  docker inspect -f '{{.State.OOMKilled}} {{.RestartCount}} {{.State.Status}}' "$kap" > "$SONUC/durum-$p.txt" 2>&1 || true; done

# k6 projeleri: hangi işlem hangi durum koduyla düştü (senaryo AYRINTI=1 ile "islem durum gövde" yazar) ve kabın son satırları
for p in $YUKLU; do [ -f "$SONUC/$p/k6.txt" ] || continue
  echo "::group::$p k6 hata dağılımı (işlem, durum)"
  grep -oE 'msg="[a-z]+ [0-9]{1,3} ' "$SONUC/$p/k6.txt" | sed 's/msg="//' | sort | uniq -c | sort -rn | head -20 || true
  grep -m3 -E 'msg="[a-z]+ [0-9]{1,3} ' "$SONUC/$p/k6.txt" | cut -c1-300 || true
  grep -v 'msg="' "$SONUC/$p/k6.txt" | grep -iE 'error|warn' | sort | uniq -c | sort -rn | head -10 || true
  echo "::endgroup::"
  echo "::group::$p kabının son 40 satırı"; tail -40 "$SONUC/log-$p.txt" 2>/dev/null; echo "::endgroup::"
done
echo "::group::hedef tanı satırları ve bağlantı hataları"
docker logs "$HKAP" 2>&1 | grep -E "TANI " | tail -200 || true
echo "yavaş istekler (sunucu tarafı, >3 sn): $(docker logs "$HKAP" 2>&1 | grep -c TANI_YAVAS)"
docker logs "$HKAP" 2>&1 | grep TANI_YAVAS | awk '{print $3,$4,$6,$7}' | sort | uniq -c | sort -rn | head -20 || true
grep -h "ilk bağlantı hatası" "$SONUC/$HEDEF"/oynat-*.txt 2>/dev/null || true
echo "::endgroup::"
ONEK="$ONEK" KIP="$KIP" HEDEF="$HEDEF" ACIK="$ACIK" YUKLU="$YUKLU" SONUC="$SONUC" BURASI="$BURASI" python3 "$BURASI/ozet.py"
# Taban borcu (25 Aralık 2026): kural sıkılaşınca bulunan, sahibi ve son tarihi belli bilinen bulgu işi kırmızı yapmaz;
# işareti borc-*.txt'ye taşınır, ozet.md'ye "BORÇ (bilinen)" satırı eklenir. Süresi dolan borç yine kırmızıdır.
TABAN_PY="${TABAN_PY:-$BURASI/../../../../araclar/portfoy/taban.py}"
[ -f "$TABAN_PY" ] && python3 "$TABAN_PY" yuk "$SONUC" "$KIP" "$HEDEF" >/dev/null || true
cat "$SONUC/ozet.md"
# Kaydı uygulamaya ulaşmayan proje (yalnız statik dosya) ölçülmüş sayılmaz: iş kırmızı biter (19 Aralık 2026, Emanet kurum)
GECERSIZ=""
for f in "$SONUC"/gecersiz-*.txt; do [ -e "$f" ] && GECERSIZ="$GECERSIZ $(basename "$f" .txt | sed 's/^gecersiz-//')"; done
[ -n "$GECERSIZ" ] && echo "::error::Geçersiz ölçüm: $GECERSIZ (kayıtta uygulama isteği yok ya da MCP çağrıları hata döndü; ayrıntı ozet.md)"
# Ölçüm geçerli ama sonuç kötü: 1000 kişide %1'den çok hata ya da ajanın kritik/yüksek bulgusu (22 Aralık 2026, Emanet kurum)
HATALI=""
for f in "$SONUC"/hatali-*.txt; do [ -e "$f" ] && HATALI="$HATALI $(basename "$f" .txt | sed 's/^hatali-//') ($(head -1 "$f"))"; done
[ -n "$HATALI" ] && echo "::error::Yükte sorun: $HATALI (ayrıntı ozet.md)"
BORC=""
for f in "$SONUC"/borc-*.txt; do [ -e "$f" ] && BORC="$BORC $(basename "$f" .txt | sed 's/^borc-//') ($(head -1 "$f"))"; done
[ -n "$BORC" ] && echo "::warning::Bilinen taban borcu (kırmızı sayılmadı, araclar/portfoy/taban-borcu.json):$BORC"
if [ "${TEMIZLE:-0}" = "1" ]; then
  for p in $ACIK; do docker rm -f "$ONEK$(q 'print(d[sys.argv[1]]["kap"])' "$p")" >/dev/null 2>&1 || true; docker volume rm -f "yuk-$p-veri" >/dev/null 2>&1 || true; done
  docker network rm yuk >/dev/null 2>&1 || true
fi
if [ -n "$GECERSIZ$HATALI" ]; then exit 1; fi
