"""Hâkimiyet soru bankalarını Ünite Atölyesi'nin "Projeler" kitabına çevirir.

Her proje kitapta bir ünite olur. Yeni proje eklemek: o deponun docs/ogrenme/sorular.json
dosyasını yaz (biçim: tools/ogrenme-kontrol.mjs), aşağıdaki BANKALAR listesine bir satır ekle,
çalıştır ve çıkan projeler.json'u Ünite Atölyesi'nin kitaplar/ klasörüne yayımla.

Kullanım: python3 tools/ogrenme-kitap.py <depoların bulunduğu klasör> <çıktı klasörü>
Depolar yan yana klonlanmış olmalı (emanet/, ivme-oneri-kaizen/, ...); satır numaraları oradan okunur.
"""
import json, random, re
from pathlib import Path

import sys
H = Path(sys.argv[1]).resolve()
CIKTI = Path(sys.argv[2]).resolve()
CIKTI.mkdir(parents=True, exist_ok=True)
BANKALAR = [
    ("proje-emanet", "Proje · Emanet + Usta", "emanet", H / "emanet/docs/ogrenme/sorular.json"),
    ("proje-ivme", "Proje · İvme", "ivme-oneri-kaizen", H / "ivme-oneri-kaizen/docs/ogrenme/sorular.json"),
    ("proje-measure-sieve", "Proje · Measure Sieve", "measure-sieve", H / "measure-sieve/docs/ogrenme/sorular.json"),
    ("proje-altyapi", "Proje · Ortak altyapı", "ysfdurak.com", H / "ysfdurak.com/docs/ogrenme/altyapi.json"),
    ("proje-araclar", "Proje · Araç ve komut defteri", "ysfdurak.com", H / "ysfdurak.com/docs/ogrenme/araclar.json"),
]
TUR = {"yaz": "Kendi cümlenle", "bosluk": "Boşluk", "bozarak": "Bozarak öğren", "senaryo": "Senaryo", "mulakatci": "Mülakatçı"}

def satir(depo, dosya, alinti):
    p = H / depo / dosya
    if not p.exists():
        return None
    for i, l in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        if alinti.splitlines()[0] in l:
            return i
    return None

def kaynak_md(k, depo_varsayilan):
    depo = k.get("depo", depo_varsayilan)
    n = satir(depo, k["dosya"], k["alinti"])
    url = f"https://github.com/ysfdurak/{depo}/blob/main/{k['dosya']}" + (f"#L{n}" if n else "")
    ad = (f"{depo}/" if "depo" in k else "") + k["dosya"] + (f" satır {n}" if n else "")
    return f"[{ad}]({url})"

def kisa(t, n=220):
    t = re.sub(r"\s+", " ", t.replace("**", "").replace("`", "")).strip()
    cumle = re.split(r"(?<=[.!?])\s", t)
    out = ""
    for c in cumle:
        if len(out) + len(c) > n and out:
            break
        out = (out + " " + c).strip()
    if len(out) > n:
        out = out[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return out


projeler_uniteler = []
toplam = 0
for kid, baslik, depo, yol in BANKALAR:
    b = json.loads(yol.read_text(encoding="utf-8"))
    rnd = random.Random(kid)
    ad_unite = {u["id"]: u["ad"] for u in b["uniteler"]}
    tum_kisa = [(s["unite"], kisa(s["cevap"])) for s in b["sorular"] if s["tur"] != "bosluk"]
    sorular, bosluklar, ozet = [], [], []
    for u in b["uniteler"]:
        qs = [s for s in b["sorular"] if s["unite"] == u["id"]]
        if not qs:
            continue
        maddeler = []
        for s in qs:
            kay = " · ".join(kaynak_md(k, depo) for k in s["kaynak"])
            if s["tur"] == "bosluk":
                sec = list(s["secenekler"]); dogru = sec.index(s["cevap"])
                bosluklar.append({"cumle": s["soru"].replace("___", "____"), "cevap": s["cevap"], "celdiriciler": [x for x in sec if x != s["cevap"]][:2]})
            else:
                dogru_m = kisa(s["cevap"])
                ayni = [t for (uid, t) in tum_kisa if uid == u["id"] and t != dogru_m]
                diger = [t for (uid, t) in tum_kisa if uid != u["id"] and t != dogru_m]
                rnd.shuffle(ayni); rnd.shuffle(diger)
                sec = [dogru_m] + (ayni + diger)[:3]
                rnd.shuffle(sec); dogru = sec.index(dogru_m)
            sorular.append({"id": s["id"], "konu": f"{u['ad']} · {TUR[s['tur']]}", "soru": s["soru"], "secenekler": sec, "dogru": dogru,
                            "aciklama": f"{s['cevap']} **Kaynak:** {kay}", "hatirla": s["anahtar"], "ipuclari": s["ipuclari"]})
            maddeler.append(f"**{s['soru']}** {kisa(s['cevap'], 260)} ({kay})")
        ozet.append({"baslik": u["ad"], "maddeler": maddeler})
    un = {"no": len(projeler_uniteler) + 1, "baslik": baslik.replace("Proje · ", ""), "ozet": ozet, "sorular": sorular}
    if bosluklar:
        un["oyun"] = {"bosluklar": bosluklar}
    projeler_uniteler.append(un)
    toplam += len(sorular)
    print(un["baslik"], len(sorular))
kitap = {"id": "projeler", "baslik": "Projeler", "altbaslik": f"{len(projeler_uniteler)} proje · {toplam} soru · hâkimiyet",
         "kaynak": "Hâkimiyet Atölyesi soru bankaları (her deponun docs/ogrenme klasörü). Cevaplar depodaki belgelere ve koda dayanır; kaynak bağlantıları ilgili satıra gider. Yeni proje = yeni ünite.",
         "surum": "2026-12-05", "uniteler": projeler_uniteler}
(CIKTI / "projeler.json").write_text(json.dumps(kitap, ensure_ascii=False) + "\n", encoding="utf-8")
