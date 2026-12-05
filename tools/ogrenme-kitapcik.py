"""Kitapçıkları (docs/ogrenme/kitapcik/*.md) Hâkimiyet soru bankasına çevirir.

Kitapçık biçimi: "# Başlık", her bölüm "## Bölüm", her konu "### Konu" ve altında
**Nerede:**, **Ne işe yarar:**, **Senin projelerinde:**, **Dikkat:**, **Senaryo:** soru → cevap,
**Anahtar:** a, b|c satırları. Her konudan bir "ne işe yarar" sorusu, senaryo varsa ikinci bir soru çıkar.

Kullanım: python3 tools/ogrenme-kitapcik.py   (depo kökünde)
Çıktı: docs/ogrenme/kitapcik-altyapi.json, docs/ogrenme/kitapcik-araclar.json
"""
import json, re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
KLASOR = KOK / "docs/ogrenme/kitapcik"
GRUPLAR = {
    "kitapcik-altyapi.json": ("Ortak altyapı kitapçıkları", "kb", ["cloudflare", "github", "vps", "guvenlik", "testler"]),
    "kitapcik-araclar.json": ("Araç ve komut kitapçıkları", "kk", ["powershell-windows", "powerbi", "git-komut-satiri", "api-http", "mcp"]),
}
ALAN = {"Nerede": "nerede", "Ne işe yarar": "ne", "Senin projelerinde": "proje", "Dikkat": "dikkat", "Senaryo": "senaryo", "Anahtar": "anahtar"}


def oku(ad):
    metin = (KLASOR / f"{ad}.md").read_text(encoding="utf-8")
    baslik = metin.splitlines()[0].lstrip("# ").strip()
    giris = metin.split("\n## ", 1)[0].split("\n", 1)[1].strip()
    bolumler, bolum, konu = [], None, None
    for satir in metin.splitlines():
        if satir.startswith("## "):
            bolum = {"ad": satir[3:].strip(), "konular": []}
            bolumler.append(bolum)
        elif satir.startswith("### ") and bolum is not None:
            konu = {"ad": satir[4:].strip(), "satir": satir}
            bolum["konular"].append(konu)
        elif konu is not None:
            m = re.match(r"^\*\*(.+?):\*\*\s*(.+)$", satir)
            if m and m.group(1) in ALAN:
                konu[ALAN[m.group(1)]] = m.group(2).strip()
    return baslik, giris, bolumler


def banka(dosya, ad, onek, kitapciklar):
    uniteler, sorular = [], []
    for kad in kitapciklar:
        baslik, giris, bolumler = oku(kad)
        kisa = baslik.replace(" kitapçığı", "")
        uid = kad
        uniteler.append({"id": uid, "ad": kisa, "giris": giris})
        n = 0
        for b in bolumler:
            for k in b["konular"]:
                eksik = [a for a in ("ne", "proje", "anahtar") if a not in k]
                if eksik:
                    raise SystemExit(f"{kad} › {k['ad']}: eksik alan {eksik}")
                n += 1
                anahtar = [x.strip() for x in k["anahtar"].split(",") if x.strip()]
                cevap = k["ne"] + " Senin projelerinde: " + k["proje"] + (" Dikkat: " + k["dikkat"] if "dikkat" in k else "")
                kay = [{"dosya": f"docs/ogrenme/kitapcik/{kad}.md", "alinti": k["satir"]}]
                ip = [k.get("nerede", f"{kisa} kitapçığı"), f"{kisa} › {b['ad']}", " ".join(k["ne"].split()[:3]) + "…"]
                sorular.append({"id": f"{onek}-{kad}-{n:02d}", "unite": uid, "bolum": b["ad"], "tur": "yaz",
                                "soru": f"{k['ad']}: ne işe yarar, senin projelerinde nerede kullanıldı?",
                                "cevap": cevap, "anahtar": anahtar, "ipuclari": ip, "kaynak": kay,
                                "ozet": {"konu": k["ad"], "nerede": k.get("nerede", ""), "ne": k["ne"], "proje": k["proje"], "dikkat": k.get("dikkat", "")}})
                if "senaryo" in k:
                    soru, _, scevap = k["senaryo"].partition("→")
                    if not scevap.strip():
                        raise SystemExit(f"{kad} › {k['ad']}: senaryoda → yok")
                    sorular.append({"id": f"{onek}-{kad}-{n:02d}s", "unite": uid, "bolum": b["ad"], "tur": "senaryo",
                                    "soru": soru.strip(), "cevap": scevap.strip(), "anahtar": anahtar, "ipuclari": ip, "kaynak": kay})
    b = {"surum": 1, "proje": "ysfdurak.com", "ad": ad, "depo": "https://github.com/ysfdurak/ysfdurak.com",
         "aciklama": "docs/ogrenme/kitapcik/*.md dosyalarından tools/ogrenme-kitapcik.py ile üretilir; elle düzenleme, kitapçığı düzenle.",
         "uniteler": uniteler, "sorular": sorular}
    (KOK / "docs/ogrenme" / dosya).write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(dosya, len(uniteler), "kitapçık,", len(sorular), "soru")


for dosya, (ad, onek, kitapciklar) in GRUPLAR.items():
    banka(dosya, ad, onek, kitapciklar)
