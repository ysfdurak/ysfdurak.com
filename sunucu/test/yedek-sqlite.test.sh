#!/usr/bin/env bash
# yedek.sh SQLite bölümü testi (Aralık 2026). Sahte docker, kap içindeki komutu yerelde gerçek tools/yedek.mjs ile
# çalıştırır (gerçek SQLite VACUUM INTO); sahte rclone R2 yerine bir klasöre kopyalar. Denenenler: çalışan kabın yedeği
# R2'ye gider ve açılır; kabı olmayan uygulama atlanır; veritabanı olmayan (demo kipi) not düşülür ama hata değildir;
# komutu başarısız olan uygulama betiği hata koduyla bitirir, diğerleri yine yedeklenir.
# Çalıştırma: bash sunucu/test/yedek-sqlite.test.sh   (Node 22.5+ ister: node:sqlite)
set -uo pipefail
BURASI=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export T
mkdir -p "$T/kap/ariza-defteri" "$T/kap/destek/server" "$T/bin" "$T/r2" "$T/yer" "$T/kap/nabiz/tools" "$T/kap/kalkan/tools" "$T/kap/zimmet/tools" "$T/veri/nabiz" "$T/veri/kalkan"
YM="$BURASI/../../sablonlar/kurum-paketi/node/yedek.mjs"
[[ -f $YM ]] || { echo "yedek.mjs şablonu yok: $YM"; exit 1; }
# destek: demo kipinde ana dosyada çalışma alanı yok; ariza-defteri: imaj eski, kapta yedek aracı yok
printf '%s\n' "console.error('Hata: Dosyada kurulu bir çalışma alanı yok.'); process.exit(1)" > "$T/kap/destek/server/yedek.mjs"
for k in nabiz kalkan zimmet; do sed "s/uygulama\.db/$k.db/g" "$YM" > "$T/kap/$k/tools/yedek.mjs"; done
node -e "const {DatabaseSync}=require('node:sqlite');const d=new DatabaseSync(process.argv[1]);d.exec('CREATE TABLE etiket(id INTEGER PRIMARY KEY, ad TEXT)');for(let i=0;i<250;i++)d.prepare('INSERT INTO etiket(ad) VALUES (?)').run('kırmızı '+i);d.close()" "$T/veri/nabiz/nabiz.db"
cat > "$T/bin/docker" <<'SAHTE'
#!/usr/bin/env bash
case $1 in
  ps) printf '%s\n' postgres nabiz kalkan zimmet destek ariza-defteri ;;
  exec)
    kap=$2; shift 2
    if [[ $kap == postgres ]]; then echo "CREATE ROLE admin;"; exit 0; fi
    [[ $kap == zimmet && $1 == sh ]] && { echo "Hata: beklenmeyen" >&2; exit 1; }
    cd "$T/kap/$kap" && DATA_DIR="$T/veri/$kap" "$@" ;;
  *) echo "sahte docker: $*" >&2; exit 9 ;;
esac
SAHTE
cat > "$T/bin/rclone" <<'SAHTE'
#!/usr/bin/env bash
case $1 in
  copy) hedef="$T/r2/${3#r2:kova/}"; mkdir -p "$hedef"; cp "$2" "$hedef" ;;
  size) printf '{"count":1,"bytes":%s}\n' "$(stat -c %s "$T/r2/${2#r2:kova/}")" ;;
  delete) ;;
  *) echo "sahte rclone: $*" >&2; exit 9 ;;
esac
SAHTE
chmod +x "$T/bin/docker" "$T/bin/rclone"
printf 'R2_BUCKET=kova\n' > "$T/env"
# Kaptaki /tmp/ysf-yedek yerine test klasörü: komut metni aynen çalışsın diye /tmp kullanılır, sonra temizlenir
PATH="$T/bin:$PATH" YEDEK_ENV="$T/env" YEDEK_YER="$T/yer" bash "$BURASI/../yedek.sh" > "$T/cikti" 2>&1; k=$?
HATA=0
ok() { if eval "$2"; then echo "ok   $1"; else echo "HATA $1"; sed 's/^/     /' "$T/cikti"; HATA=1; fi; }
ok "bir uygulama başarısızsa betik hata koduyla biter" "[[ $k == 1 ]]"
ok "zimmet hatası yazıldı" "grep -q 'zimmet: yedek alınamadı' '$T/cikti'"
ok "kalkan veritabanı yok: atlandı, hata değil" "grep -q 'kalkan: veritabanı yok, atlandı' '$T/cikti'"
ok "demo kipindeki destek atlandı, hata değil" "grep -q 'destek: demo kipi, kalıcı veri yok, atlandı' '$T/cikti' && ! grep -q 'destek: yedek alınamadı' '$T/cikti'"
ok "eski imajlı ariza-defteri uyarı verir, hata değil" "grep -q 'UYARI ariza-defteri: kaptaki imaj eski' '$T/cikti' && grep -q 'Yedeklenemeyen (imaj eski): ariza-defteri' '$T/cikti' && ! grep -q 'ariza-defteri: yedek alınamadı' '$T/cikti'"
ok "kabı olmayan uygulama (emanet) sessizce atlandı" "! grep -q emanet '$T/cikti'"
f=$(ls "$T/r2/nabiz/"nabiz_*.db.gz 2>/dev/null | head -1)
ok "nabız yedeği R2'ye gitti" "[[ -n '$f' ]]"
if [[ -n $f ]]; then
  gunzip -c "$f" > "$T/ac.db"
  n=$(node -e "const {DatabaseSync}=require('node:sqlite');const d=new DatabaseSync(process.argv[1],{readOnly:true});console.log(d.prepare('PRAGMA integrity_check').get().integrity_check+' '+d.prepare('SELECT count(*) n FROM etiket').get().n)" "$T/ac.db")
  ok "yedek açılıyor, 250 satır sağlam" "[[ '$n' == 'ok 250' ]]"
fi
D="$T/yer/son-durum.tsv"
ok "sonuç dosyası: postgres ve nabız tamam, zimmet hata, demo yok, eski imaj ayrı" "grep -qP '^postgres\\ttamam' '$D' && grep -qP '^nabiz\\ttamam' '$D' && grep -qP '^zimmet\\thata\\t.*beklenmeyen' '$D' && grep -qP '^kalkan\\tyok' '$D' && grep -qP '^destek\\tyok' '$D' && grep -qP '^ariza-defteri\\timaj-eski' '$D'"

# PostgreSQL dökümü hata verse de uygulamaların yedeği alınır (23 Aralık 2026); Pusula'nın kendi yedeği durmuşsa söylenir;
# bir haftadan eski olsa da son sağlam kopya silinmez.
sed -i 's/if \[\[ $kap == postgres \]\]; then echo "CREATE ROLE admin;"; exit 0; fi/if [[ $kap == postgres ]]; then exit 1; fi/; s/postgres nabiz/postgres pusula nabiz/' "$T/bin/docker"
sed -i 's#^    cd "$T/kap/$kap"#    if [[ $kap == pusula ]]; then shift 0; "$@" 2>/dev/null; exit; fi\n    cd "$T/kap/$kap"#' "$T/bin/docker"
rm -rf "$T/r2"; mkdir -p "$T/r2"
touch -d "20 days ago" "$T/yer/emanet_eski.db.gz"; touch -d "21 days ago" "$T/yer/emanet_dahaeski.db.gz"
PATH="$T/bin:$PATH" YEDEK_ENV="$T/env" YEDEK_YER="$T/yer" bash "$BURASI/../yedek.sh" > "$T/cikti" 2>&1; k=$?
ok "PostgreSQL alınamadı: hata kodu ve sonuç satırı" "[[ $k == 1 ]] && grep -qP '^postgres\\thata' '$D'"
ok "PostgreSQL alınamasa da nabız yedeği R2'ye gitti" "ls '$T'/r2/nabiz/nabiz_*.db.gz >/dev/null && grep -qP '^nabiz\\ttamam' '$D'"
ok "yarım PostgreSQL dosyası bırakılmadı, önceki sağlam yedek duruyor" "! ls '$T'/yer/*.yarim 2>/dev/null && [[ \$(ls '$T'/yer/tum-veritabanlari_*.sql.gz | wc -l) == 1 ]]"
ok "Pusula'nın kendi yedeği yok: hata sayıldı" "grep -qP '^pusula\\thata\\tyedek bulunamadı' '$D'"
ok "haftadan eski yedeklerden en yenisi kaldı, öteki silindi" "[[ -f '$T/yer/emanet_eski.db.gz' && ! -f '$T/yer/emanet_dahaeski.db.gz' ]]"
rm -rf /tmp/ysf-yedek
exit $HATA
