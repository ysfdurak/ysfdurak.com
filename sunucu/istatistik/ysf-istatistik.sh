#!/usr/bin/env bash
# İstatistik arşivi, sunucuda (24 Aralık 2026). Her gece bütün açık depoların ziyaret, klon, yıldız, Release ve paket
# indirme sayılarını toplar ve gizli ysfdurak/istatistik deposuna yazar. Kod: ysfdurak.com/araclar/istatistik/arsiv.py.
#
# Neden sunucuda: Arşiv önceden gizli depoda GitHub Actions ile koşuyordu. Gizli depoların dakikaları ücretli kotadan
# düşüyor; 23 Aralık'ta hesabın ödeme/harcama sınırı yüzünden iş hiç başlamadı ve iki gece kimse fark etmedi. Sunucuda
# dakika harcanmaz, düşen koşu telefona (nöbetçinin ntfy konusu) bildirilir.
# Başarılı koşunun organik indirme özeti de aynı yere, sessiz (öncelik 2) gider: gece 00:46'da telefon çalmasın (30 Aralık 2026).
#
#   ysf-istatistik            → topla, depoya yaz (systemd zamanlayıcısı --varsa-atla ile çağırır)
#   ysf-istatistik --varsa-atla → o günün kaydı varsa atla (yedek koşu)
#   ysf-istatistik dene       → anahtar, depoyu okuma ve yazma izni doğru mu; telefona deneme bildirimi
#   ysf-istatistik yazma      → yalnız dağıtım anahtarının yazma izni (kurulum betiği sorar; depoya bir şey yazmaz)
#
# Okunan anahtar: /etc/ysf-istatistik.env → GH_TRAFIK (ince ayarlı, salt okunur: Administration + Actions + Metadata,
# bütün depolar). Depoya yazma: yalnız istatistik deposuna yazabilen dağıtım anahtarı (SSH), /etc/ysf-istatistik/anahtar.
set -uo pipefail

KOK=${ISTATISTIK_KOK:-/var/lib/ysf-istatistik}
ORTAM=${ISTATISTIK_ENV:-/etc/ysf-istatistik.env}
NOBETCI=${NOBETCI_ENV:-/etc/ysf-nobetci.env}
SSH_ANAHTAR=${ISTATISTIK_SSH:-/etc/ysf-istatistik/anahtar}
UZAK=${ISTATISTIK_UZAK:-git@github.com:ysfdurak/istatistik.git}
KOD_URL=${ISTATISTIK_KOD_URL:-https://raw.githubusercontent.com/ysfdurak/ysfdurak.com/main/araclar/istatistik}
API=${ISTATISTIK_API:-https://api.github.com}
SURE=${ISTATISTIK_SURE:-45m}   # arsiv.py en çok 25 dk bekler; 45 dk'yı aşan koşu durdurulup bildirilir
DEPO=$KOK/depo
KOD=$KOK/kod

[[ -f $ORTAM ]] && source "$ORTAM"
[[ -f $NOBETCI ]] && source "$NOBETCI"
URL=${NOBETCI_URL:-}
export GIT_SSH_COMMAND="ssh -i $SSH_ANAHTAR -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o BatchMode=yes"

haber() { # $1 başlık, $2 metin, $3 öncelik (2 sessiz, 3 normal, 4 yüksek); nöbetçiyle aynı biçim
  echo "BİLDİRİM: $1 — $2" >&2
  [[ -n $URL ]] || return 0
  local govde
  govde=$(python3 -c 'import json,sys; print(json.dumps({"topic": sys.argv[1], "title": sys.argv[2], "message": sys.argv[3], "priority": int(sys.argv[4]), "tags": ["bar_chart"]}))' "${URL##*/}" "$1" "$2" "${3:-4}")
  curl -fsS -m 10 -H "Content-Type: application/json" -d "$govde" "${URL%/*}" >/dev/null || echo "bildirim gönderilemedi: $1" >&2
}

hata() { haber "İstatistik arşivi düştü" "$1" 4; exit 1; }

depo_hazirla() {
  mkdir -p "$KOK"
  if [[ -d $DEPO/.git ]]; then
    git -C "$DEPO" fetch -q origin && git -C "$DEPO" reset -q --hard origin/HEAD \
      || hata "Depo güncellenemedi (git fetch). Dağıtım anahtarı silinmiş olabilir."
  else
    git clone -q "$UZAK" "$DEPO" || hata "Depo klonlanamadı. Dağıtım anahtarı ekli mi: github.com/ysfdurak/istatistik/settings/keys"
  fi
}

gizli_mi() { # trafik ve yönlendirenler herkese açık bir depoya yazılmasın
  local cevap
  cevap=$(curl -fsS -m 20 -H "Authorization: Bearer $GH_TRAFIK" -H "Accept: application/vnd.github+json" \
    "$API/repos/ysfdurak/istatistik") || hata "GitHub'a sorulamadı (anahtar süresi dolmuş olabilir: sudo bash ~/ysfdurak.com/sunucu/kurulum-istatistik.sh --anahtar)."
  python3 -c 'import json,sys; sys.exit(0 if json.load(sys.stdin).get("private") else 1)' <<<"$cevap" \
    || hata "istatistik deposu herkese açık; arşiv yazılmadı. Settings → General → Danger Zone → Change visibility → Private."
}

kodu_al() { # ham dosya: ysfdurak.com'u klonlamak onun klon sayısını her gün bir artırırdı
  mkdir -p "$KOD"
  local f
  for f in arsiv.py kendi-indirmeler.json; do
    curl -fsSL -m 60 --retry 3 -o "$KOD/$f.yeni" "$KOD_URL/$f" || hata "Kod indirilemedi: $f"
    mv "$KOD/$f.yeni" "$KOD/$f"
  done
}

# Okuma denemesi (ls-remote) salt okunur anahtarla da geçer; kurulum "tamam" deyip ilk gerçek koşu push'ta düşmüştü
# (24 Aralık 2026). --dry-run sunucunun yazma kapısına kadar gider ama hiçbir dal oluşturmaz.
yazma_dene() {
  local g kod=0
  g=$(mktemp -d)
  git init -q "$g" \
    && git -C "$g" -c user.name=deneme -c user.email=deneme@ysfdurak.com commit -q --allow-empty -m deneme \
    && git -C "$g" push -q --dry-run "$UZAK" HEAD:refs/heads/yazma-denemesi || kod=1
  rm -rf "$g"
  return $kod
}

case ${1:-} in
  yazma) yazma_dene; exit $? ;;
  dene)
    [[ -n ${GH_TRAFIK:-} ]] || { echo "GH_TRAFIK yok: $ORTAM" >&2; exit 2; }
    gizli_mi && echo "Anahtar: istatistik deposu görünüyor, gizli."
    git ls-remote -q "$UZAK" HEAD >/dev/null && echo "Dağıtım anahtarı: depo okunuyor." \
      || { echo "Dağıtım anahtarı depoya erişemiyor." >&2; exit 1; }
    yazma_dene && echo "Dağıtım anahtarı: depoya yazabiliyor." || {
      echo "Dağıtım anahtarı depoya YAZAMIYOR. İzin sonradan değişmez: github.com/ysfdurak/istatistik/settings/keys sayfasında sil," >&2
      echo "aynı anahtarı (sudo cat $SSH_ANAHTAR.pub) 'Allow write access' işaretli yeniden ekle." >&2; exit 1; }
    haber "İstatistik arşivi kuruldu" "Deneme bildirimi: $(hostname), $(date '+%d.%m.%Y %H:%M')." 3
    exit 0 ;;
  ""|--varsa-atla) ;;
  *) echo "Kullanım: ysf-istatistik [--varsa-atla|dene|yazma]" >&2; exit 64 ;;
esac

[[ -n ${GH_TRAFIK:-} ]] || hata "Anahtar yok ($ORTAM). Kurulum: bash ~/ysfdurak.com/sunucu/kurulum-istatistik.sh"
depo_hazirla
gizli_mi
kodu_al

cd "$DEPO" || hata "Depo klasörü yok: $DEPO"
OZET=$KOK/ozet.txt
rm -f "$OZET"   # önceki gecenin özeti yanlışlıkla yeniden gitmesin
GH_TRAFIK=$GH_TRAFIK timeout "$SURE" python3 "$KOD/arsiv.py" --veri veri --kendi "$KOD/kendi-indirmeler.json" --rapor RAPOR.md --ozet "$OZET" ${1:-}
kod=$?
echo "arsiv.py çıkış kodu: $kod"
[[ $kod == 4 ]] && exit 0                                   # o günün kaydı zaten var (yedek koşu)
[[ $kod == 124 ]] && hata "Koşu $SURE içinde bitmedi ve durduruldu. Günlük: journalctl -u ysf-istatistik"
[[ $kod == 2 ]] && hata "Anahtar okunamadı (kod 2)."
[[ $kod == 3 ]] && hata "GitHub saatlik API sınırı doldu (kod 3); bir saat sonra: sudo systemctl start ysf-istatistik"

if [[ -d veri ]]; then
  git add veri RAPOR.md
  if ! git diff --cached --quiet; then
    git -c user.name=istatistik-arsivi -c user.email=istatistik-arsivi@ysfdurak.com commit -qm "Arşiv $(date -u +%F) (sunucu)"
    git pull -q --rebase && git push -q || hata "Arşiv toplandı ama depoya gönderilemedi (git push). Sunucuda $DEPO içinde duruyor. Dağıtım anahtarı salt okunur olabilir: sudo ysf-istatistik dene"
    echo "Depoya yazıldı."
  fi
fi
[[ $kod == 0 ]] || hata "Toplama eksik kaldı (kod $kod); toplanan kısım kaydedildi. 'Toplanamayan uçlar' için: journalctl -u ysf-istatistik"
if [[ -s $OZET ]]; then
  haber "$(head -1 "$OZET")" "$(tail -n +2 "$OZET")" 2
else
  haber "İstatistik arşivi: özet yok" "Arşiv kaydedildi ama organik indirme özeti yazılmadı." 3
fi
exit 0
