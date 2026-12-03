"""Lighthouse JSON sonuçlarını tek tabloya döker ve bütçeyle karşılaştırır (istemci-performans.yml).
Kullanım: python3 ozet.py siteler.json sonuc/  → sonuc/ozet.md, sonuc/ozet.json; bütçe aşımı varsa çıkış kodu 0 (uyarı), ölçülemeyen site varsa 0.
"""
import json, sys, pathlib

ayar = json.load(open(sys.argv[1]))
dizin = pathlib.Path(sys.argv[2])
b = ayar["butce"]
satir = ["## İstemci performansı (telefon, yavaş 4G)", "",
         f"Bütçe: LCP ≤ {b['ms']['lcp']} ms, TBT ≤ {b['ms']['tbt']} ms, aktarım ≤ {b['kb']} KB, CLS ≤ {b['cls']}, puan ≥ {b['puan']}", "",
         "| Site | Tür | Puan | LCP | TBT | CLS | Aktarım | İstek | Durum |", "|---|---|---|---|---|---|---|---|---|"]
kayit = []
for ad, adres, tur in ayar["siteler"]:
    f = dizin / f"{ad}.json"
    try:
        lh = json.load(open(f))
        a = lh["audits"]
        puan = round((lh["categories"]["performance"]["score"] or 0) * 100)
        lcp = round(a["largest-contentful-paint"]["numericValue"])
        tbt = round(a["total-blocking-time"]["numericValue"])
        cls = round(a["cumulative-layout-shift"]["numericValue"], 3)
        kb = round(a["total-byte-weight"]["numericValue"] / 1024)
        istek = len(a.get("network-requests", {}).get("details", {}).get("items", []))
    except Exception as e:  # sayfa açılmadı ya da Lighthouse çöktü
        satir.append(f"| {ad} | {tur} | – | – | – | – | – | – | ölçülemedi |")
        kayit.append({"ad": ad, "tur": tur, "durum": "olculemedi"})
        continue
    asim = [k for k, v in (("LCP", lcp > b["ms"]["lcp"]), ("TBT", tbt > b["ms"]["tbt"]), ("aktarım", kb > b["kb"]), ("CLS", cls > b["cls"]), ("puan", puan < b["puan"])) if v]
    satir.append(f"| [{ad}]({adres}) | {tur} | {puan} | {lcp} ms | {tbt} ms | {cls} | {kb} KB | {istek} | {'aşım: ' + ', '.join(asim) if asim else 'tamam'} |")
    kayit.append({"ad": ad, "tur": tur, "puan": puan, "lcp_ms": lcp, "tbt_ms": tbt, "cls": cls, "kb": kb, "istek": istek, "asim": asim})
satir += ["", "Not: Lighthouse simülasyonu tek ölçümdür; sınırdaki değerler haftadan haftaya oynayabilir. Eğilime bakılır."]
(dizin / "ozet.md").write_text("\n".join(satir) + "\n", encoding="utf-8")
json.dump(kayit, open(dizin / "ozet.json", "w"), ensure_ascii=False, indent=1)
print("\n".join(satir))
