#!/usr/bin/env bash
# Nöbetçi: sunucudaki her kabın geçmişini kaydeder ve sorun olunca telefona haber verir.
# Sunucuda /usr/local/bin/ysf-nobetci olarak durur; cron 10 dakikada bir çalıştırır (kurulum-nobetci.sh).
#
# Neden: Docker çöken kabı sessizce yeniden başlatır; dışarıdan site açık görünür. Kararlılık kontrolünde yalnız
# "kaç kez çöktü" sayısı vardı; ne zaman, neden ve belleğin 14 günde nasıl değiştiği kayboluyordu (Aralık 2026).
#
#   ysf-nobetci            → bir ölçüm al, gerekirse haber ver (cron bunu çağırır)
#   ysf-nobetci ozet [gün] → son N günün özeti (varsayılan 14): bellek eğrisi, çöküşler, sağlık kesintileri
#   ysf-nobetci olaylar    → kaydedilen çöküş olaylarını listele (her biri son günlük satırlarıyla)
#   ysf-nobetci yedek      → yalnız gece yedeği ve geri yükleme provası tazeliğini denetle
#   ysf-nobetci dene       → telefona deneme bildirimi gönder
set -uo pipefail
[[ -f /etc/ysf-nobetci.env ]] && source /etc/ysf-nobetci.env
KOK=${NOBETCI_KOK:-/var/lib/ysf-nobetci}
KAYIT=$KOK/kayit.csv
DURUM=$KOK/durum
OLAY=$KOK/olay
URL=${NOBETCI_URL:-}
DISK_ESIK=${NOBETCI_DISK_ESIK:-85}       # kök diskte doluluk yüzdesi
BELLEK_ESIK=${NOBETCI_BELLEK_ESIK:-90}   # kabın bellek sınırına göre yüzde (3 ölçüm üst üste)
SAKLA_GUN=${NOBETCI_SAKLA_GUN:-120}
# HTTP sunmayan ortak kaplar: postgres 5432'de, caddy 80/443'te kendi /healthz'i olmadan dinler. Bunlara /healthz
# sorulursa her ölçüm "000" döner ve kesinti sayılır (10 Aralık 2026: iki günde 278 sahte kesinti). Caddy'nin
# kendisi düşerse bütün siteler düşer; onu dışarıdaki kesinti izleme görür.
SAGLIK_ATLA=" ${NOBETCI_SAGLIK_ATLA:-postgres caddy} "
mkdir -p "$DURUM" "$OLAY"
[[ -f $KAYIT ]] || echo "zaman,kap,bellek_mb,sinir_mb,yeniden,oom,saglik,saglik_ms" > "$KAYIT"

haber() { # $1 başlık, $2 metin, $3 öncelik (3 normal, 4 yüksek)
  [[ -n $URL ]] || { echo "BİLDİRİM (adres yok): $1 — $2" >&2; return 0; }
  # JSON ile gönder: başlıktaki Türkçe harfler HTTP başlığında bozuluyordu (ntfy JSON'u sunucu köküne alır).
  local govde
  govde=$(python3 -c 'import json,sys; print(json.dumps({"topic": sys.argv[1], "title": sys.argv[2], "message": sys.argv[3], "priority": int(sys.argv[4]), "tags": ["rotating_light"]}))' "${URL##*/}" "$1" "$2" "${3:-4}")
  curl -fsS -m 10 -H "Content-Type: application/json" -d "$govde" "${URL%/*}" >/dev/null || echo "bildirim gönderilemedi: $1" >&2
}
oku() { cat "$DURUM/$1" 2>/dev/null || echo "${2:-}"; }
yaz() { echo "$2" > "$DURUM/$1"; }

# Kalp atışı (8 Aralık 2026): nöbetçi durursa kendisi bildiremez. Her ölçümde tek satırlık dosya yazılır; Caddy yalnız
# bu dosyayı https://app.ysfdurak.com/nobetci adresinde sunar, GitHub'daki kesinti izleme 30 dakikadan eskiyse issue açar.
KALP_YER=${NOBETCI_KALP_YER:-/var/lib/ysf-kalp}
kalp() {
  mkdir -p "$KALP_YER" && chmod 755 "$KALP_YER"
  echo "nobetci $(date +%s) $(date -Is)" > "$KALP_YER/.nobetci.tmp" && chmod 644 "$KALP_YER/.nobetci.tmp" && mv "$KALP_YER/.nobetci.tmp" "$KALP_YER/nobetci.txt"
}

olc() {
  local simdi; simdi=$(date -u +%FT%TZ)
  kalp || true
  local satirlar
  satirlar=$(docker stats --no-stream --format '{{.Name}} {{.MemUsage}}' 2>/dev/null) || { haber "Nöbetçi: Docker cevap vermiyor" "docker stats çalışmadı ($simdi)."; return; }
  while read -r kap kullanim _ sinir; do
    [[ -n $kap ]] || continue
    local mb sinirmb
    mb=$(numfmt --from=iec-i --to-unit=1048576 "${kullanim%B}" 2>/dev/null || echo 0)
    sinirmb=$(numfmt --from=iec-i --to-unit=1048576 "${sinir%B}" 2>/dev/null || echo 0)
    local bilgi id yeniden oom kod bitis
    bilgi=$(docker inspect -f '{{.Id}} {{.RestartCount}} {{.State.OOMKilled}} {{.State.ExitCode}} {{.State.FinishedAt}}' "$kap" 2>/dev/null) || continue
    read -r id yeniden oom kod bitis <<<"$bilgi"

    # Sağlık: kabın kendi /healthz adresi, Docker ağı üzerinden (Caddy'nin gittiği yol). /healthz'i olmayan kap atlanır.
    local ip port saglik="-" ms="-"
    ip=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}} {{end}}' "$kap" | awk '{print $1}')
    port=$(docker inspect -f '{{range $p, $_ := .Config.ExposedPorts}}{{$p}} {{end}}' "$kap" | grep -o '^[0-9]*')
    if [[ -n $ip && -n $port && $SAGLIK_ATLA != *" $kap "* ]]; then
      local sonuc
      sonuc=$(curl -s -o /dev/null -m 5 -w '%{http_code} %{time_total}' "http://$ip:$port/healthz" 2>/dev/null || echo "000 0")
      saglik=${sonuc% *}; ms=$(awk -v s="${sonuc#* }" 'BEGIN{printf "%d", s*1000}')
      [[ $saglik == 404 ]] && { saglik="-"; ms="-"; }
    fi
    echo "$simdi,$kap,$mb,$sinirmb,$yeniden,$oom,$saglik,$ms" >> "$KAYIT"

    # 1) Yeniden kuruldu mu (güncelleme)? Kimlik değişti: sayaç sıfırlanır, haber verilmez.
    if [[ $(oku "$kap.id") != "$id" ]]; then
      [[ -n $(oku "$kap.id") ]] && echo "$simdi $kap yeniden kuruldu" >> "$OLAY/kurulumlar.log"
      yaz "$kap.id" "$id"; yaz "$kap.yeniden" "$yeniden"; continue
    fi
    # 2) Çöktü ve Docker yeniden başlattı mı?
    local once; once=$(oku "$kap.yeniden" 0)
    if (( yeniden > once )); then
      local dosya="$OLAY/${simdi//:/}-$kap.log" neden="çıkış kodu $kod"
      [[ $oom == true ]] && neden="bellek bitti (sınır ${sinirmb} MB)"
      { echo "kap=$kap zaman=$simdi bitis=$bitis neden=$neden yeniden=$yeniden"; echo "--- son günlük satırları ---"; docker logs --tail 40 "$kap" 2>&1; } > "$dosya"
      haber "$kap çöktü ve yeniden başladı" "Neden: $neden. Toplam yeniden başlama: $yeniden. Ayrıntı sunucuda: sudo ysf-nobetci olaylar"
      yaz "$kap.yeniden" "$yeniden"
    fi
    # 3) Sağlık adresi iki ölçüm üst üste cevap vermedi mi?
    if [[ $saglik != "-" ]]; then
      local hata; hata=$(oku "$kap.saglik" 0)
      if [[ $saglik == 2* ]]; then
        (( hata >= 2 )) && haber "$kap yeniden cevap veriyor" "Sağlık adresi düzeldi ($simdi)." 3
        yaz "$kap.saglik" 0
      else
        hata=$((hata + 1)); yaz "$kap.saglik" "$hata"
        (( hata == 2 )) && haber "$kap cevap vermiyor" "/healthz iki ölçüm üst üste $saglik döndü (yaklaşık 20 dakikadır)."
      fi
    fi
    # 4) Bellek sınırına yaklaştı mı (3 ölçüm üst üste)? Sızıntı çöküşten önce burada görünür.
    if (( sinirmb > 0 )); then
      local yuzde=$(( mb * 100 / sinirmb )) say; say=$(oku "$kap.bellek" 0)
      if (( yuzde >= BELLEK_ESIK )); then
        say=$((say + 1)); yaz "$kap.bellek" "$say"
        (( say == 3 )) && haber "$kap belleği dolmak üzere" "Bellek ${mb}/${sinirmb} MB (%$yuzde), 30 dakikadır yüksek. Sızıntı olabilir: sudo ysf-nobetci ozet 3"
      else
        yaz "$kap.bellek" 0
      fi
    fi
  done <<<"$(awk '{print $1, $2, $3, $4}' <<<"$satirlar")"

  # Çalışması gerekip duran kap (ör. elle durdurulmamış ama "exited"): Docker yeniden başlatamadıysa burada görünür.
  while read -r kap durum; do
    [[ -n $kap ]] || continue
    if [[ $(oku "$kap.durdu" 0) == 0 ]]; then haber "$kap durdu" "Kap $durum durumunda ve kendiliğinden kalkmadı."; yaz "$kap.durdu" 1; fi
  done <<<"$(docker ps -a --filter status=exited --filter status=dead --format '{{.Names}} {{.Status}}' | grep -v 'Exited (0)')"
  for f in "$DURUM"/*.durdu; do [[ -e $f ]] || continue; k=$(basename "$f" .durdu); [[ -n $(docker ps --filter "name=^$k$" --filter status=running -q) ]] && rm -f "$f"; done

  # Disk: dolu disk veritabanını bozar ve yedeği durdurur; dolmadan haber ver (günde bir kez).
  local doluluk; doluluk=$(df --output=pcent / | tail -1 | tr -dc 0-9)
  if (( doluluk >= DISK_ESIK )) && [[ $(oku disk.gun) != $(date +%F) ]]; then
    haber "Sunucu diski %$doluluk dolu" "Temizlik için: docker system df ve sudo du -sh /var/lib/docker/volumes/* | sort -h | tail"
    yaz disk.gun "$(date +%F)"
  fi

  yedek_denetle

  # Eski kayıtları ayıkla (günde bir kez): kayıt dosyası büyümesin.
  if [[ $(oku ayikla.gun) != $(date +%F) ]]; then
    local sinir; sinir=$(date -u -d "-$SAKLA_GUN days" +%FT%TZ)
    awk -F, -v s="$sinir" 'NR==1 || $1 >= s' "$KAYIT" > "$KAYIT.yeni" && mv "$KAYIT.yeni" "$KAYIT"
    find "$OLAY" -name '*.log' -mtime +"$SAKLA_GUN" -delete
    yaz ayikla.gun "$(date +%F)"
  fi
}

# Yedek ve prova tazeliği (Aralık 2026, hata defteri: "Zamanlanmış iş akışları sessizce duruyordu"): gece yedeği ya da
# aylık geri yükleme provası hiç çalışmazsa kimse haber vermiyordu; hata veren iş kendi bildirir, duran iş bildiremez.
YEDEK_YER=${NOBETCI_YEDEK_YER:-/var/backups/postgres}
PROVA_DOSYA=${NOBETCI_PROVA_DOSYA:-/var/lib/ysf-prova/son.json}
GUNCELLE_DOSYA=${NOBETCI_GUNCELLE_DOSYA:-/var/lib/ysf-guncelle/durum.json}
yedek_denetle() {
  local gun; gun=$(date +%F)
  local son; son=$(ls -1t "$YEDEK_YER"/tum-veritabanlari_*.sql.gz 2>/dev/null | head -1)
  local yas=999
  [[ -n $son ]] && yas=$(( ( $(date +%s) - $(stat -c %Y "$son") ) / 3600 ))
  if (( yas > 26 )) && [[ $(oku yedek.gun) != "$gun" ]]; then
    haber "Gece yedeği alınmadı" "Son yedek: ${son:+$(basename "$son"), }$yas saat önce. Kayıt: sudo tail -30 /var/log/ysf-yedek.log"
    yaz yedek.gun "$gun"
  fi
  # Uygulama uygulama sonuç (yedek.sh → son-durum.tsv, 23 Aralık 2026). Dosya yoksa yedek betiği eski sürümdür: sessiz.
  local sonuc="$YEDEK_YER/son-durum.tsv"
  # Haber her yedek turunda bir kez gider (günde bir değil): aynı hata gece yarısı ikinci kez çalmasın.
  local tur; tur=$(stat -c %Y "$sonuc" 2>/dev/null)
  if [[ -f $sonuc && $(oku yedek-uyg.tur) != "$tur" ]]; then
    local kotu; kotu=$(awk -F'\t' '$2 == "hata" {printf "%s%s (%s)", (n++ ? "; " : ""), $1, $3}' "$sonuc")
    if [[ -n $kotu ]]; then
      haber "Yedek alınamadı: $(awk -F'\t' '$2 == "hata" {printf "%s%s", (n++ ? ", " : ""), $1}' "$sonuc")" "$kotu. Yeniden dene: sudo ysf-yedek. Kayıt: sudo tail -30 /var/log/ysf-yedek.log"
    fi
    yaz yedek-uyg.tur "$tur"
  fi
  # Güncelleyici (24 Aralık 2026, YSF-06): sessizce durursa birleşen düzeltme canlıya çıktı sanılır. Uzun kurulum en çok 30 dk sürer.
  if [[ -f $GUNCELLE_DOSYA ]]; then
    local gyas=$(( ( $(date +%s) - $(stat -c %Y "$GUNCELLE_DOSYA") ) / 60 ))
    if (( gyas > 90 )) && [[ $(oku guncelle.gun) != "$gun" ]]; then
      haber "Güncelleyici durmuş" "Son tur $gyas dakika önce; birleşen değişiklikler canlıya çıkmıyor. Bak: sudo ysf-guncelle durum ; zamanlama: cat /etc/cron.d/ysf-guncelle"
      yaz guncelle.gun "$gun"
    fi
  fi
  if [[ -f $PROVA_DOSYA ]]; then
    local pyas=$(( ( $(date +%s) - $(stat -c %Y "$PROVA_DOSYA") ) / 86400 ))
    if (( pyas > 35 )) && [[ $(oku prova.gun) != "$gun" ]]; then
      haber "Geri yükleme provası çalışmıyor" "Son prova $pyas gün önce. Elle: sudo ysf-prova ; zamanlama: cat /etc/cron.d/ysf-prova" 3
      yaz prova.gun "$gun"
    fi
  fi
}

ozet() {
  local gun=${1:-14} bas; bas=$(date -u -d "-$gun days" +%FT%TZ)
  echo "Son $gun günün özeti ($(date '+%d.%m.%Y %H:%M'))"
  echo
  # Çöküş sayısı olay dosyalarından: kap güncellenince Docker'ın sayacı sıfırlanır, olay dosyaları kalır.
  local cokus; cokus=$(find "$OLAY" -name '*-*.log' ! -name kurulumlar.log -newermt "-$gun days" -printf '%f\n' | sed -E 's/^[0-9TZ-]+-//; s/\.log$//' | sort | uniq -c | awk '{printf "%s=%s,", $2, $1}')
  # Sınırı sunucunun belleğine eşit kap: compose'daki mem_limit uygulanmamış (17 Aralık 2026: postgres 1g yazıyordu,
  # kap eski ayarla çalıştığı için sınırı 11961 MB, yani bütün sunucu görünüyordu).
  local hostmb=${NOBETCI_HOST_MB:-}; [[ -n $hostmb ]] || hostmb=$(awk '/^MemTotal:/ {printf "%d", $2/1024}' /proc/meminfo 2>/dev/null || echo 0)
  awk -F, -v bas="$bas" -v cokus="$cokus" -v atla="$SAGLIK_ATLA" -v hostmb="$hostmb" '
    NR == 1 || $1 < bas { next }
    {
      k = $2; n[k]++; mb = $3 + 0
      if (!(k in ilk)) { ilk[k] = $1; yen0[k] = $5 }
      if (mb > enc[k]) enc[k] = mb
      sinir[k] = $4; yen[k] = $5; oom[k] = $6
      # eğilim: ilk ve son günün ortalaması
      g = substr($1, 1, 10)
      if (!(k in gun1)) gun1[k] = g
      if (g == gun1[k]) { t1[k] += mb; s1[k]++ }
      if (g != songun[k]) { songun[k] = g; t2[k] = 0; s2[k] = 0 }
      t2[k] += mb; s2[k]++
      if ($7 != "-" && $7 !~ /^2/ && index(atla, " " k " ") == 0) kesinti[k]++   # eski kayıttaki sahte kesintiler de sayılmaz
      if ($7 ~ /^2/ && $8 + 0 > ensaglik[k]) ensaglik[k] = $8 + 0
    }
    END {
      printf "%-16s %9s %9s %9s %8s %10s %9s %s\n", "KAP", "İLK GÜN", "SON GÜN", "EN ÇOK", "SINIR", "EĞİLİM", "KESİNTİ", "YENİDEN BAŞLAMA"
      for (k in n) {
        a = t1[k] / s1[k]; b = t2[k] / s2[k]; d = b - a
        e = (d > 0.15 * a && d > 20) ? "ARTIYOR" : (d < -0.15 * a ? "azalıyor" : "düz")
        y = 0; if (match("," cokus, "," k "=[0-9]+")) y = substr("," cokus, RSTART + length(k) + 2, RLENGTH - length(k) - 2)
        sinirsiz = (hostmb > 0 && sinir[k] + 0 >= 0.9 * hostmb)
        printf "%-16s %6.0f MB %6.0f MB %6.0f MB %5.0f MB %10s %9d %d%s%s\n", k, a, b, enc[k], sinir[k], e, kesinti[k], y, (oom[k] == "true" ? " (son çöküş: bellek)" : ""), (sinirsiz ? " SINIRSIZ: compose sınırı uygulanmamış" : "")
      }
    }' "$KAYIT" | { read -r baslik; echo "$baslik"; sort; }
  echo
  echo "Ölçüm sayısı: $(awk -F, -v bas="$bas" 'NR>1 && $1>=bas' "$KAYIT" | wc -l) · ilk kayıt: $(sed -n 2p "$KAYIT" | cut -d, -f1)"
  local olaylar; olaylar=$(find "$OLAY" -name '*-*.log' ! -name kurulumlar.log -newermt "-$gun days" | wc -l)
  echo "Çöküş olayı: $olaylar (ayrıntı: sudo ysf-nobetci olaylar) · kurulumlar: $(awk -v bas="$bas" '$1 >= bas' "$OLAY/kurulumlar.log" 2>/dev/null | wc -l)"
  echo
  echo "Okuma: EĞİLİM 'ARTIYOR' ise bellek ilk günden son güne %15'ten fazla arttı (sızıntı şüphesi); KESİNTİ /healthz'in"
  echo "cevap vermediği ölçüm sayısıdır (her biri ~10 dk). Kararlılık ölçütü: yeniden başlama 0, eğilim düz, en çok < 300 MB."
  echo "SINIRSIZ: kabın sınırı sunucunun bütün belleği; compose'daki mem_limit için kabı yeniden kur (ör. altyapı: cd ~/ysfdurak.com/sunucu/altyapi && sudo docker compose up -d)."
}

case "${1:-}" in
  ozet) ozet "${2:-14}" ;;
  olaylar) for f in "$OLAY"/*-*.log; do [[ -e $f && $f != */kurulumlar.log ]] || continue; echo "=== $(basename "$f")"; head -45 "$f"; echo; done; [[ -f $OLAY/kurulumlar.log ]] && { echo "=== kurulumlar"; tail -20 "$OLAY/kurulumlar.log"; } ;;
  yedek) yedek_denetle ;;
  dene) haber "Nöbetçi çalışıyor" "Deneme bildirimi: $(hostname), $(date '+%d.%m.%Y %H:%M')." 3; echo "Gönderildi." ;;
  "") olc ;;
  *) echo "Kullanım: ysf-nobetci [ozet [gün] | olaylar | yedek | dene]" >&2; exit 2 ;;
esac
