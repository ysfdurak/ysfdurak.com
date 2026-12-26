#!/usr/bin/env python3
"""Yayımlanan paket ana dalın gerisinde mi? Ana dala giren ürün değişikliği SINIR günden uzun süre pakete girmezse bulgudur.

Neden (26 Aralık 2026): dört Kesit'in canlı sitesi güncelken GitHub'daki kurum paketi 21-22 Aralık'ta kalmıştı. Paket iş akışı DURUM.md
değişince başlıyor, ama üçünün yayın dalında DURUM.md yok, dördünde sürüm numarası yok; tetik hiç çalışmadı ve bunu söyleyen olmadı.
Yalnız belge, test ve iş akışı değişikliği paketi eskitmez, sayılmaz.
Çalıştırma: python3 araclar/portfoy/kit_geride.py   (gh ile; depo başına en çok iki istek)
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


def main():
    depolar = sorted(json.load(open(os.path.join(KOK, "araclar/portfoy/envanter.json"), encoding="utf-8"))["depolar"])
    with concurrent.futures.ThreadPoolExecutor(4) as h:
        bulgu = [b for b in h.map(denetle, depolar) if b]
    print("\n## Yayımlanan paket ↔ ana dal\n")
    print("\n".join(bulgu) if bulgu else "Geride kalan paket yok.")
    return 1 if bulgu else 0


if __name__ == "__main__":
    sys.exit(main())
