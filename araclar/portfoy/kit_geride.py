#!/usr/bin/env python3
"""Yayımlanan paket ana dalın gerisinde mi? Ana dala giren ürün değişikliği SINIR günden uzun süre pakete girmezse bulgudur.

Neden (26 Aralık 2026): dört Kesit'in canlı sitesi güncelken GitHub'daki kurum paketi 21-22 Aralık'ta kalmıştı. Paket iş akışı DURUM.md
değişince başlıyor, ama üçünün yayın dalında DURUM.md yok, dördünde sürüm numarası yok; tetik hiç çalışmadı ve bunu söyleyen olmadı.
Yalnız belge, test ve iş akışı değişikliği paketi eskitmez, sayılmaz.
Çalıştırma: python3 araclar/portfoy/kit_geride.py   (gh ile; depo başına en çok iki istek)

fark_satirlari (27 Aralık 2026, canli.py her gün çağırır): sitede olup pakette olmayan birleşmeleri ayırır. "Sonuç düzeltmesi": PR'ı hata
defterinin "Ürün ve iş mantığı" bölümünde Düzeltme olarak yazılı ya da başlığı bunu söylüyor. Ürün kodunu değiştirip bu iki kanıtı olmayan
birleşme "belirsiz"dir, ayrı yazılır. Yayın dosyası indirilmez, yalnız GitHub API'sine bakılır.
"""
import concurrent.futures
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sure import KOK, an, gh  # noqa: E402

SINIR = 7
URUN_DISI = re.compile(r"^(\.github|tests?|e2e|on-test|docs|tools|araclar)/|(^|/)(tests?|__tests__)/|\.md$|(^|/)(test_|\.git)|\.test\.")


def denetle(depo, oku=gh, simdi=None):
    """Bulgu satırı ya da None. Hiç yayını olmayan depo kapsam dışıdır."""
    simdi = simdi or datetime.datetime.now(datetime.timezone.utc)
    s = oku(f"repos/ysfdurak/{depo}/releases?per_page=1")
    if s is None:
        return f"- **{depo}** okunamadı: paket denetlenemedi"
    if not s:
        return None
    etiket = s[0]["tag_name"]
    k = oku(f"repos/ysfdurak/{depo}/compare/{etiket}...HEAD")
    if k is None:
        return f"- **{depo}** {etiket} ile ana dal karşılaştırılamadı"
    urun = [f["filename"] for f in k.get("files", []) if not URUN_DISI.search(f["filename"])]
    if not k["commits"] or not urun:
        return None
    gun = (simdi - an(k["commits"][0]["commit"]["committer"]["date"])).days
    if gun < SINIR:
        return None
    return f"- **{depo}** paketi {gun} gündür geride: son yayın {etiket}, ana dalda {k['total_commits']} yeni commit, {len(urun)} ürün dosyası (ör. {urun[0]})"


SONUC = re.compile(r"\bacil\b|yanlış|eksik say|hatalı (?:hesap|sonuç|değer)|sessizce|sonuc|sonucu|kesilir|kaybol", re.I)
DEGIL = re.compile(r"^(sürüm|readme|proje dokümanı|ortak portföy|defter)|testinde|ekran görüntü|\bCI\b", re.I)
COMMIT = 15   # depo başına dosyasına bakılan en yeni birleşme


def defter_prlari():
    """Hata defterinde ürün hatasının düzeltmesi olarak yazılı PR'lar: {(depo, no)}."""
    sonuc, klasor = set(), os.path.join(KOK, "docs/ogrenme/kitapcik/hata-defteri")
    for ad in os.listdir(klasor):
        with open(os.path.join(klasor, ad), encoding="utf-8") as f:
            m = f.read()
        if "bolum: Ürün ve iş mantığı" in m:
            d = re.search(r"^\*\*Düzeltme:\*\*(.*)$", m, re.M)
            sonuc |= {(x.lower(), int(n)) for x, n in re.findall(r"([A-Za-z][\w.-]+)\s?#(\d+)", d[1] if d else "")}
    return sonuc


def fark(depo, defter, oku=gh):
    """(etiket, sonuç düzeltmeleri, belirsizler); yayın yoksa ya da fark yoksa None, okunamazsa False."""
    s = oku(f"repos/ysfdurak/{depo}/releases?per_page=1")
    if s is None:
        return False
    if not s:
        return None
    etiket = s[0]["tag_name"]
    k = oku(f"repos/ysfdurak/{depo}/compare/{etiket}...HEAD")
    if k is None:
        return False
    if not any(not URUN_DISI.search(f["filename"]) for f in k.get("files", [])):
        return None
    kesin, belirsiz = [], []
    for c in reversed(k["commits"][-COMMIT:]):
        baslik = c["commit"]["message"].split("\n")[0]
        nolar = [int(n) for n in re.findall(r"#(\d+)", baslik)]
        kayitli, ad = any((depo.lower(), n) in defter for n in nolar), f"#{nolar[-1]}" if nolar else c["sha"][:7]
        if not kayitli and DEGIL.search(baslik):
            continue
        d = oku(f"repos/ysfdurak/{depo}/commits/{c['sha']}")
        if d is None or not any(not URUN_DISI.search(f["filename"]) for f in d.get("files", [])):
            continue
        (kesin if kayitli or SONUC.search(baslik) else belirsiz).append(ad)
    return etiket, kesin, belirsiz


def depolar():
    with open(os.path.join(KOK, "araclar/portfoy/envanter.json"), encoding="utf-8") as f:
        return sorted(d for d, v in json.load(f)["depolar"].items() if not {"gizli", "belge"} & set(v["tur"]))


def fark_satirlari(oku=gh, defter=None, liste=None):
    """[{depo, not}], en çok üç satır: pakette olmayan sonuç düzeltmeleri, belirsizler, okunamayanlar."""
    defter, liste = defter_prlari() if defter is None else defter, liste or depolar()
    with concurrent.futures.ThreadPoolExecutor(4) as h:
        s = dict(zip(liste, h.map(lambda d: fark(d, defter, oku), liste)))
    kesin = [f"{d} {x[0]} ({', '.join(x[1])})" for d, x in s.items() if x and x[1]]
    satir = [{"depo": "paket", "not": "sitede olup son pakette olmayan sonuç düzeltmesi: " + "; ".join(kesin)}] if kesin else []
    belirsiz = [f"{d} {len(x[2])}" for d, x in s.items() if x and x[2]]
    if belirsiz:
        satir.append({"depo": "paket", "not": "sonucu değiştirdiği belirsiz, pakette olmayan birleşme: " + ", ".join(belirsiz)})
    okunamayan = [d for d, x in s.items() if x is False]
    if okunamayan:
        satir.append({"depo": "paket", "not": "yayın bilgisi okunamadı: " + ", ".join(okunamayan)})
    return satir


def main():
    liste = sorted(json.load(open(os.path.join(KOK, "araclar/portfoy/envanter.json"), encoding="utf-8"))["depolar"])
    with concurrent.futures.ThreadPoolExecutor(4) as h:
        bulgu = [b for b in h.map(denetle, liste) if b]
    print("\n## Yayımlanan paket ↔ ana dal\n")
    print("\n".join(bulgu) if bulgu else "Geride kalan paket yok.")
    return 1 if bulgu else 0


if __name__ == "__main__":
    sys.exit(main())
