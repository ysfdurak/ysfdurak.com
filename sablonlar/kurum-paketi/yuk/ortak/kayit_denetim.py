"""Tarayıcı kaydı uygulamaya ulaştı mı? Yalnız statik dosya içeren kayıt geçersiz ölçümdür.

Neden (19 Aralık 2026): Emanet kurum kipine şifreli giriş geldi (#53); yük senaryosu giriş ekranını geçemedi ve kayıt
yalnız sayfa, stil ve betik dosyalarından oluştu. Oynatma 21.000 statik isteği tekrarladı, gece raporu "p95 5 ms,
hata 0" yazdı (önceki gece 57.120 istek, p95 78 ms). Aynı tuzak 17 Aralık'ta Nabız'da da görülmüştü ("Yük testinde
süre birden düşerse istek sayısına bak"); kural insana bırakılmıştı. Bu denetim ölçümü geçersiz sayar ve işi kırmızı yapar.

Statik sayılan: kök (/), dosya uzantılı yollar (.js .css .png .svg .woff2 .webmanifest .html …). Geri kalan her istek
(/api/..., /v1/..., uzantısız yollar) uygulama isteğidir.
"""
from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlsplit

STATIK_UZANTI = {".js", ".mjs", ".css", ".map", ".html", ".htm", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif",
                 ".svg", ".ico", ".woff", ".woff2", ".ttf", ".otf", ".webmanifest", ".txt"}


def statik_mi(url: str) -> bool:
    yol = urlsplit(url).path or "/"
    if yol == "/":
        return True
    son = yol.rsplit("/", 1)[-1]
    return "." in son and "." + son.rsplit(".", 1)[-1].lower() in STATIK_UZANTI


def uygulama_istekleri(har_yollari: list[Path]) -> tuple[int, int]:
    """(uygulama isteği, toplam istek) — yalnız kaydın açıldığı adresle aynı kökene giden istekler sayılır."""
    uygulama = toplam = 0
    for yol in har_yollari:
        try:
            kayitlar = json.loads(Path(yol).read_text(encoding="utf-8"))["log"]["entries"]
        except (OSError, ValueError, KeyError):
            continue
        if not kayitlar:
            continue
        koken = urlsplit(kayitlar[0]["request"]["url"]).netloc
        for k in kayitlar:
            url = k["request"]["url"]
            if urlsplit(url).netloc != koken:
                continue
            toplam += 1
            uygulama += not statik_mi(url)
    return uygulama, toplam


def olasi_ret(uclar: dict, ret_alani: str) -> list[tuple[str, int]]:
    """Hataların hepsi 409 olan ve ret_alani'nda yazmayan uçlar: büyük olasılıkla sunucunun çakışma/mükerrer kuralı.

    Neden (19 Aralık 2026): Nabız'a "aynı kişi aynı anda iki kontrol yapamaz" kuralı (#56) geldi; oynatıcı kayıttaki
    aynı zaman aralığını her turda yinelediği için POST /v1/kontrol %4 "hata" gösterdi. 17 Aralık'ta çakışan duruşta
    aynısı olmuştu. Kural "çakışma kuralı eklenince senaryo da güncellenir" diye insana bırakılmıştı; bu işaret sabah
    kontrolüne neyin hata, neyin ayar eksiği olduğunu ilk satırda söyler. uclar: oynat.json["uclar"] ({uç: {"hata": {durum: n}}}).
    """
    yazili = {x.split(">", 1)[0] for x in (ret_alani or "").split(",") if ">" in x}
    sonuc = []
    for uc, v in uclar.items():
        h = {str(k): n for k, n in (v.get("hata") or {}).items()}
        toplam = sum(h.values())
        if toplam and h.get("409", 0) == toplam and uc.split(" ", 1)[-1].split("?")[0] not in yazili:
            sonuc.append((uc, toplam))
    return sorted(sonuc, key=lambda x: -x[1])
