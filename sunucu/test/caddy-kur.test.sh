#!/usr/bin/env bash
# caddy-kur.sh ve gerçek güncelleyici + kurulum-zimmet.sh, sahte docker/sudo/GitHub ile (YSF-02, 24 Aralık 2026). Ağ gerekmez.
# Senaryo: Zimmet derlenirken siteye bozuk bir Caddyfile birleşir. Beklenen: Caddy yeniden başlamaz, haber verilir.
# Çalıştırma: bash sunucu/test/caddy-kur.test.sh
set -euo pipefail
DEPO=$(cd "$(dirname "$0")/../.." && pwd)
T=$(mktemp -d); API=; trap '[[ -n $API ]] && kill $API 2>/dev/null; rm -rf "$T"' EXIT
HATA=0; bak() { if eval "$2"; then echo "ok   $1"; else echo "HATA $1"; HATA=1; fi; }
mkdir -p "$T"/{git/ysfdurak,ev,bin,kok,w}
export HOME=$T/ev GIT_CONFIG_GLOBAL=$T/ev/.gitconfig
git config --global user.email a@b; git config --global user.name t; git config --global init.defaultBranch main
git config --global url."file://$T/git/".insteadOf https://github.com/; git config --global safe.directory '*'
for r in ysfdurak.com zimmet; do
  git init -q --bare "$T/git/ysfdurak/$r.git"; git init -q "$T/w/$r"; cd "$T/w/$r"; git remote add origin "$T/git/ysfdurak/$r.git"
  if [[ $r == ysfdurak.com ]]; then cp -r "$DEPO/sunucu" .; else mkdir deploy; echo x > deploy/docker-compose.ortak.yml; echo A=1 > .env.example; fi
  git add -A; git commit -qm ilk; git push -q origin main; git clone -q "$T/git/ysfdurak/$r.git" "$T/ev/$r"
done
touch "$T/ev/zimmet/.env"
gonder() { cd "$T/w/$1"; echo "$3" >> "$2"; git add -A; git commit -qm "$3"; git push -q origin main; }
cat > "$T/bin/docker" <<D
#!/usr/bin/env bash
echo "\$*" >> $T/iz
case "\$*" in
 *"up -d --build"*) [[ -f $T/araya ]] && { rm $T/araya; cd $T/w/ysfdurak.com; echo "BOZUK {{{" >> sunucu/altyapi/Caddyfile; git commit -qam "altyapı"; git push -q origin main; } ;;
 *"tools/yedek.mjs"*) echo "Veritabanı bulunamadı"; exit 1 ;;   # demo kipi: yedeklenecek kalıcı veri yok
 *"caddy validate"*) ! grep -q BOZUK $T/ev/ysfdurak.com/sunucu/altyapi/Caddyfile; exit ;;
 *".Image"*) echo "sha256:eski zimmet:latest";;
 *"State.Running"*Health*) echo "true healthy";;
 *"State.Running"*) echo true;;
esac
exit 0
D
printf '#!/usr/bin/env bash\n[ "$1" = -n ] && shift\nexec "$@"\n' > "$T/bin/sudo"
printf '#!/usr/bin/env bash\nshift 3\nexec "$@"\n' > "$T/bin/runuser"; chmod +x "$T"/bin/*
cat > "$T/api.py" <<'P'
import http.server, json, sys
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        b = json.dumps([] if '/pulls' in s.path else {'workflow_runs': [{'name': 'ci', 'status': 'completed', 'conclusion': 'success', 'event': 'push'}]}).encode()
        s.send_response(200); s.end_headers(); s.wfile.write(b)
    def log_message(s, *a): pass
sunucu = http.server.HTTPServer(('127.0.0.1', 0), H); open(sys.argv[1], 'w').write(str(sunucu.server_port)); sunucu.serve_forever()
P
python3 "$T/api.py" "$T/port" & API=$!; for _ in $(seq 50); do [[ -s $T/port ]] && break; sleep 0.1; done
grep '^zimmet ' "$DEPO/sunucu/guncelle/projeler.txt" > "$T/liste"; touch "$T/iz"
export YEDEK_YER=$T/yer PATH=$T/bin:$PATH GUNCELLE_KOK=$T/kok GUNCELLE_LISTE=$T/liste GUNCELLE_EV=$T/ev GUNCELLE_API=http://127.0.0.1:$(cat "$T/port") \
  GUNCELLE_PROGRAM=$T/ev/yok GUNCELLE_ENV=/yok GUNCELLE_TETIK=/yok NOBETCI_URL=
tur() { python3 "$DEPO/sunucu/guncelle/guncelle.py" >/dev/null 2>&1; }
caddy() { grep -c "restart caddy" "$T/iz" || true; }
cp "$DEPO/sunucu/guncelle/guncelle.py" "$T/ev/yok"; cp "$T/liste" "$T/w/ysfdurak.com/sunucu/guncelle/projeler.txt"

gonder zimmet yeni "2. sürüm"; touch "$T/araya"; tur
bak "Zimmet kuruldu" "grep -q 'TAMAM zimmet' $T/kok/gunluk.txt"
bak "derleme sırasında birleşen Caddyfile devreye girmedi" "[[ $(caddy) == 0 ]] && ! grep -q BOZUK $T/ev/ysfdurak.com/sunucu/altyapi/Caddyfile"
gonder zimmet yeni "3. sürüm"; tur
bak "sonraki turda kurulum durdu, haber yazıldı" "grep -q 'BEKLİYOR altyapı' $T/kok/gunluk.txt && grep -q 'altyapi/' $T/kok/durum.json && [[ $(grep -c 'TAMAM zimmet' "$T/kok/gunluk.txt") == 1 ]]"

git -C "$T/ev/ysfdurak.com" pull -q
bak "bozuk Caddyfile kurulmaz (çıkış 1), Caddy'ye dokunulmaz" "! bash $T/ev/ysfdurak.com/sunucu/caddy-kur.sh >/dev/null 2>&1 && [[ $(caddy) == 0 ]]"
tur; bak "çekilmiş ama kurulmamış altyapı da durdurur" "grep -q 'altyapi-kurulmadi/' $T/kok/durum.json"
cd "$T/w/ysfdurak.com"; sed -i '/BOZUK/d' sunucu/altyapi/Caddyfile; echo '# yeni' >> sunucu/altyapi/Caddyfile; git commit -qam duzelt; git push -q origin main
git -C "$T/ev/ysfdurak.com" pull -q; bash "$T/ev/ysfdurak.com/sunucu/caddy-kur.sh" >/dev/null
bak "düzelen ayar doğrulanıp kuruldu" "[[ \$(caddy) == 1 ]]"
bash "$T/ev/ysfdurak.com/sunucu/caddy-kur.sh" >/dev/null; bak "ikinci çalıştırma Caddy'yi yeniden başlatmaz" "[[ \$(caddy) == 1 ]]"
tur; bak "kurulunca Zimmet güncellemesi kendiliğinden sürdü" "[[ \$(grep -c 'TAMAM zimmet' $T/kok/gunluk.txt) == 2 && \$(caddy) == 1 ]]"
exit $HATA
