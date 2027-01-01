#!/usr/bin/env python3
"""Kural sıkılaşınca taban taraması (25 Aralık 2026).

Ne oldu: 24 Aralık 17:00 ve 18:16'da iki PR ortak yük testinin kuralını keskinleştirdi (#666 ajan okuma 4xx, #672
"0 adım = geçersiz", tekrarlı hata kırmızı). Aynı gece 22:10 koşusu aylardır süren eski sorunları (Nabız kurum 403,
komşu senaryolara sızan giriş değişkeni, Zimmet tekrarlı hata, Emanet kurum komşu yavaşlığı) bir gecede kırmızıya
çevirdi: yedi iş kırmızı, sabah "her şey bozuldu" gibi göründü. Kural doğruydu; eksik olan, kuralı sıkılaştırmadan önce
bütün projelerde bir kez koşup mevcut borcu ayırmaktı. tara.py'de (portfoy-kurallari.yml) PR'ın eklediği bulguda durma,
hata-defteri-kontrol --canli'de "tabanda bekleyen" aynı fikirdir; bu dosya onu gece işlerine uyarlar.

İki parça:
  1. Kapı (pr.sh birlestir → taban_kapisi): ortak bir gece kuralının dosyasını (KURALLAR) değiştiren ysfdurak.com PR'ı,
     o dalla bütün hedeflerde koşmuş, PR'ın son commit'inden yeni ve yeşil bir koşu görmeden birleşmez.
  2. Borç (araclar/portfoy/taban-borcu.json): taban koşusunda çıkan bilinen bulgu, sahibi (düzeltecek PR ya da issue) ve
     son tarihiyle yazılır. Gece özeti onu "BORÇ (bilinen)" diye ayrı gösterir, işi kırmızı yapmaz; kırmızıyı yalnız yeni
     bulgu yapar. Son tarih kayıt tarihinden en çok BORC_EN_UZUN gün sonradır; geçince bulgu yine kırmızıdır
     ("BORÇ SÜRESİ DOLDU"). Borç sonsuza kalmaz; uzatmak kaydı PR'la yeniden yazmaktır (git geçmişinde görünür).

Komutlar:
  taban.py kapi <dosya-listesi>                     PR'ın dosyalarına göre gereken taban koşuları: "is_akisi<TAB>ad"
  taban.py karar <is_akisi> <dal> <zaman> <kosular.json>   o dalın en son uygun koşusu: "yesil|suruyor|kirmizi <url>" ya da boş
  taban.py yuk <sonuc-klasörü> <kip> <hedef>        ortak yük testi işaretlerini (hatali-*, gecersiz-*) borçla karşılaştırır
  taban.py ajan <rapor.json> <proje> [isaret]       ajanın ağır bulgularının hepsi borçsa 0, değilse 1
  taban.py denetle [borç-dosyası]                   borç dosyasının biçimi (alanlar, desen, en çok 7 gün, sahip)
Ortam: TABAN_BORCU (borç dosyası), TABAN_BUGUN (YYYY-AA-GG, test için).
"""
import datetime
import json
import os
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
BORC_DOSYASI = KOK / "araclar" / "portfoy" / "taban-borcu.json"
BORC_EN_UZUN = 7  # gün
ISARETLER = {"yuk", "gecersiz", "mcp", "ajan", "statik-ajan", "gorsel", "istemci"}
ALANLAR = ("proje", "isaret", "desen", "kural", "bulgu", "tarih", "son_tarih", "sahip")
SAHIP = re.compile(r"^[\w.-]+/[\w.-]+#\d+$|^https://github\.com/")

# Gece bütün projelerde koşan ortak kuralların dosyaları → kuralı uygulayan iş akışı. Belge ve test dosyası kuralı
# değiştirmez (BELGE). Ekran testleri (sablonlar/ekran-testleri) burada yok: projelere kopyalanır, kopya güncellenince
# o projenin kendi PR'ında koşar; geceyi tek seferde kırmızıya çeviremez. Ysfdurak.com'daki kullanımı PR'da koşuyor
# (site-kontrolu.yml, hoyrat.yml).
KURALLAR = [
    {"ad": "ortak yük testi (yük, ajan, senaryo duman, özet)", "is_akisi": "ortak-yuk-testi.yml",
     "yollar": ["sablonlar/kurum-paketi/yuk/", ".github/workflows/ortak-yuk-testi.yml", "araclar/portfoy/taban.py"]},
    {"ad": "statik ajan", "is_akisi": "statik-ajan.yml",
     "yollar": ["sablonlar/kurum-paketi/yuk/ajan.py", "araclar/ajan/", ".github/workflows/statik-ajan.yml"]},
    {"ad": "görsel fark", "is_akisi": "gorsel-fark.yml",
     "yollar": ["araclar/gorsel/", ".github/workflows/gorsel-fark.yml"]},
    {"ad": "istemci performansı", "is_akisi": "istemci-performans.yml",
     "yollar": ["araclar/istemci/", ".github/workflows/istemci-performans.yml"]},
]
BELGE = re.compile(r"\.md$|(^|/)test_[^/]*\.py$|\.test\.m?js$|(^|/)(README|LICENSE)[^/]*$")


def bugun():
    g = os.environ.get("TABAN_BUGUN")
    return datetime.date.fromisoformat(g) if g else (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date()


# ---------------------------------------------------------------- kapı
def gereken(dosyalar):
    """PR'ın değiştirdiği dosyalara göre taban koşusu gereken kurallar (KURALLAR sırasıyla, tekrarsız)."""
    kural = [f for f in dosyalar if f and not BELGE.search(f)]
    return [k for k in KURALLAR if any(f == y or (y.endswith("/") and f.startswith(y)) for f in kural for y in k["yollar"])]


def varsayilan_hedefler(is_akisi_yolu=None):
    """ortak-yuk-testi.yml'deki varsayılan hedef listesi (gece koşusunun hedefleri)."""
    metin = Path(is_akisi_yolu or KOK / ".github" / "workflows" / "ortak-yuk-testi.yml").read_text(encoding="utf-8")
    m = re.search(r"hedefler:\s*\n(?:\s+description:.*\n)?\s+default:\s*'([^']+)'", metin)
    return set(m.group(1).split(",")) if m else set()


def karar(is_akisi, dal, zaman, kosular, hedefler=None):
    """O dalda (head_branch) son commit'ten sonra başlamış en son uygun koşu. Ortak yük testinde koşu ana dallarla
    (dallar boş) ve gece koşusunun bütün hedefleriyle koşmuş olmalı: taban koşusu bütün projelerdeki borcu görür."""
    def uygun(k):
        if k.get("head_branch") != dal or k.get("created_at", "") < zaman:
            return False
        if is_akisi != "ortak-yuk-testi.yml":
            return True
        parca = k.get("display_title", "").split(" · ")
        if len(parca) == 1:   # dalsız ad: varsayılan hedefler (push ya da girdisiz başlatma)
            return True
        return len(parca) >= 3 and not parca[1].strip() and (hedefler or set()) <= set(parca[2].split(","))
    for k in sorted(filter(uygun, kosular), key=lambda k: k["created_at"], reverse=True):
        durum = "yesil" if k.get("conclusion") == "success" else "suruyor" if k.get("status") != "completed" else "kirmizi"
        return f"{durum} {k.get('html_url', '')}"
    return ""


# ---------------------------------------------------------------- borç
def borc_oku(yol=None):
    yol = Path(yol or os.environ.get("TABAN_BORCU") or BORC_DOSYASI)
    if not yol.exists():
        return []
    return json.loads(yol.read_text(encoding="utf-8")).get("borclar", [])


def denetle(borclar):
    """Biçim hataları. Süresi geçmiş kayıt hata değildir (yalnız gece kırmızıya döner); PR'ları tarih yüzünden bozmaz."""
    hatalar = []
    for i, b in enumerate(borclar):
        ad = f"borclar[{i}] ({b.get('proje', '?')})"
        eksik = [a for a in ALANLAR if not str(b.get(a, "")).strip()]
        if eksik:
            hatalar.append(f"{ad}: eksik alan: {', '.join(eksik)}")
            continue
        if b["isaret"] not in ISARETLER:
            hatalar.append(f"{ad}: isaret {b['isaret']!r} bilinmiyor ({', '.join(sorted(ISARETLER))})")
        if b.get("kip", "hepsi") not in ("hepsi", "tek", "komsu"):
            hatalar.append(f"{ad}: kip hepsi, tek ya da komsu olur")
        try:
            re.compile(b["desen"])
        except re.error as e:
            hatalar.append(f"{ad}: desen derlenmedi: {e}")
        try:
            t, s = datetime.date.fromisoformat(b["tarih"]), datetime.date.fromisoformat(b["son_tarih"])
            if not 0 <= (s - t).days <= BORC_EN_UZUN:
                hatalar.append(f"{ad}: son tarih kayıttan en çok {BORC_EN_UZUN} gün sonra olur ({b['tarih']} → {b['son_tarih']})")
        except ValueError as e:
            hatalar.append(f"{ad}: tarih YYYY-AA-GG olmalı: {e}")
        if not SAHIP.match(b["sahip"]):
            hatalar.append(f"{ad}: sahip 'sahip/depo#no' ya da GitHub bağlantısı olur (düzeltecek PR ya da issue)")
    return hatalar


def ayir(proje, isaret, kip, parcalar, borclar, gun=None):
    """Bulgu parçalarını üçe ayırır: (borç [(parça, kayıt)], süresi dolan [(parça, kayıt)], yeni [parça])."""
    gun = gun or bugun()
    adaylar = [b for b in borclar if b.get("proje") == proje and b.get("isaret") == isaret and b.get("kip", "hepsi") in ("hepsi", kip)]
    borc, dolan, yeni = [], [], []
    for p in parcalar:
        eslesen = [b for b in adaylar if re.search(b["desen"], p, re.I)]
        gecerli = [b for b in eslesen if datetime.date.fromisoformat(b["son_tarih"]) >= gun]
        if gecerli:
            borc.append((p, gecerli[0]))
        elif eslesen:
            dolan.append((p, eslesen[0]))
        else:
            yeni.append(p)
    return borc, dolan, yeni


def _agir(rapor):
    return [f"({b.get('persona', '')}) {b.get('baslik', '')}" + (f" · {b['ekran']}" if b.get("ekran") else "")
            for b in rapor.get("bulgular", []) if b.get("seviye") in ("kritik", "yüksek")]


def yuk(sonuc, kip, hedef, borclar, gun=None):
    """calistir.sh'nin işaretlerini (gecersiz-*.txt, hatali-*.txt) borçla karşılaştırır. Bütün parçaları geçerli borç
    olan işaret borc-*.txt'ye taşınır (iş kırmızı bitmez), ozet.md'nin sonuna satır eklenir. Var olan satırlara dokunulmaz:
    "YÜKTE HATA", "GEÇERSİZ ÖLÇÜM" ve öteki satırlar yerinde kalır; borç satırı onların hemen ardından okunur."""
    S = Path(sonuc)
    satir = []
    for f in sorted(S.glob("gecersiz-*.txt")) + sorted(S.glob("hatali-*.txt")):
        tur, ad = f.stem.split("-", 1)
        icerik = f.read_text(errors="replace").strip()
        if tur == "gecersiz":
            isaret, proje = ("mcp", ad[:-4]) if ad.endswith("-mcp") else ("gecersiz", ad)
            parcalar = [icerik]
        elif ad.endswith("-ajan"):
            isaret, proje = "ajan", ad[:-5]
            try:
                parcalar = _agir(json.loads((S / "ajan" / "rapor.json").read_text())) or [icerik]
            except (OSError, ValueError):
                parcalar = [icerik]
        else:
            isaret, proje = "yuk", ad
            parcalar = [x for x in re.split(r";\s*|,\s+", icerik) if x.strip()]
        borc, dolan, yeni = ayir(proje, isaret, kip, parcalar, borclar, gun)
        for p, b in dolan:
            satir += [f"**BORÇ SÜRESİ DOLDU · {proje}:** {p} — son tarih {b['son_tarih']} geçti (sahip {b['sahip']}, kural: {b['kural']}). "
                      "Bulgu yine kırmızı: düzelt ya da taban-borcu.json kaydını gerekçesiyle yenile.", ""]
        if borc and not dolan and not yeni:
            for p, b in borc:
                satir += [f"**BORÇ (bilinen) · {proje}:** {p} — {b['bulgu']} (kural: {b['kural']}; sahip {b['sahip']}; son tarih {b['son_tarih']}). "
                          "Kırmızı sayılmadı (araclar/portfoy/taban-borcu.json).", ""]
            f.rename(S / f"borc-{ad}.txt")
        elif borc:
            satir += [f"**BORÇ (bilinen) · {proje}:** {p} ({b['sahip']}, son tarih {b['son_tarih']}); aynı işte yeni bulgu da var, iş kırmızı." for p, b in borc] + [""]
    if satir:
        with open(S / "ozet.md", "a", encoding="utf-8") as o:
            o.write("\n### Taban borcu (araclar/portfoy/taban-borcu.json)\n\n" + "\n".join(satir) + "\n")
    return satir


def gorsel_ayir(bulgular, borclar, gun=None):
    """gorsel.py bulguları ("<site> (<görünüm>): ...") → (yeni bulgular, borç satırları). Süresi dolan borç yeni sayılır."""
    yeni, borc_satir = [], []
    for b in bulgular:
        site = b.split(" (", 1)[0]
        borc, dolan, _ = ayir(site, "gorsel", "hepsi", [b], borclar, gun)
        if borc:
            k = borc[0][1]
            borc_satir.append(f"BORÇ (bilinen): {b} — sahip {k['sahip']}, son tarih {k['son_tarih']}")
        else:
            yeni.append(b + (f" (BORÇ SÜRESİ DOLDU: {dolan[0][1]['son_tarih']})" if dolan else ""))
    return yeni, borc_satir


def main(argv):
    if not argv:
        sys.exit(__doc__)
    komut, a = argv[0], argv[1:]
    if komut == "kapi":
        dosyalar = Path(a[0]).read_text().splitlines() if a and a[0] != "-" else sys.stdin.read().splitlines()
        for k in gereken(dosyalar):
            print(f"{k['is_akisi']}\t{k['ad']}")
    elif komut == "karar":
        is_akisi, dal, zaman, yol = a[:4]
        kosular = json.loads(Path(yol).read_text() or "[]")
        hedefler = varsayilan_hedefler() if is_akisi == "ortak-yuk-testi.yml" else None
        print(karar(is_akisi, dal, zaman, kosular, hedefler))
    elif komut == "yuk":
        for s in yuk(a[0], a[1], a[2], borc_oku()):
            if s:
                print(s)
    elif komut == "ajan":
        rapor = json.loads(Path(a[0]).read_text())
        borc, dolan, yeni = ayir(a[1], a[2] if len(a) > 2 else "statik-ajan", "hepsi", _agir(rapor), borc_oku())
        for p, b in borc:
            print(f"BORÇ (bilinen): {p} — sahip {b['sahip']}, son tarih {b['son_tarih']}")
        for p, b in dolan:
            print(f"BORÇ SÜRESİ DOLDU: {p} — son tarih {b['son_tarih']} ({b['sahip']})")
        sys.exit(1 if (dolan or yeni or not borc) else 0)
    elif komut == "denetle":
        borclar = borc_oku(a[0] if a else None)
        hatalar = denetle(borclar)
        dolan = [b for b in borclar if "son_tarih" in b and str(b["son_tarih"]) < bugun().isoformat()]
        for b in dolan:
            print(f"uyarı: süresi dolmuş borç ({b['proje']}, {b['son_tarih']}, {b['sahip']}): gece kırmızı sayılıyor; düzeltilince kaydı sil")
        print("\n".join(hatalar) or f"taban borcu: {len(borclar)} kayıt, biçim doğru")
        sys.exit(1 if hatalar else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
