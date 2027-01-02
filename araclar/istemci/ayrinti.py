"""Tek tek Lighthouse ölçümlerinin ayrıntısı: LCP hangi öğe, neyi bekledi? (istemci-performans.yml)

Kullanım: python3 ayrinti.py siteler.json sonuc/ [--hepsi]
Bayraksız: yalnız bir ölçümü LCP bütçesinin %90'ına ulaşan sitelerin satırları. --hepsi: bütün siteler (tek site incelemesi).
--yakin <ad>: bir ölçüm LCP bütçesinin %90'ına ulaştıysa 0, yoksa 1 ile çıkar (satır yazmaz).
--ucuncu <ad>: 3. ölçüm gerekli mi? Okunan ölçüm ikiden azsa ya da LCP'ler %10'dan fazla ayrışıyorsa 0, yoksa 1 (gece ölçümü,
1 Ocak 2027: gerçek kısıtlamalı ölçüm aynı yayında ±%1 tutar; iki ölçüm yeter, ayrışırsa hakem ölçüm alınır).
--olculdu <ad>...: verilen sitelerden en az birinin okunabilen bir ölçümü varsa 0, yoksa 1 (boş ölçüm yeşil görünmesin, 1 Ocak 2027).
Neden (30 Aralık 2026): İvme'nin LCP'si aynı yayınla 1,8 ile 4 sn arasında oynuyordu; yalnız ortanca saklandığı için
nedeni kayıttan okunamıyordu.
"""
import json, pathlib, sys


def oku(yol):
    a = json.load(open(yol))["audits"]
    m = (a.get("metrics", {}).get("details", {}).get("items") or [{}])[0]
    lcp = json.dumps([a.get(k, {}).get("details") for k in ("lcp-breakdown-insight", "largest-contentful-paint-element")])
    kesim = lcp.find('"snippet": "')
    oge = json.JSONDecoder().raw_decode(lcp[kesim + 11:])[0] if kesim >= 0 else "?"
    yanit = a.get("server-response-time", {}).get("numericValue")   # araç alanı kaldırırsa "0 ms" değil "?" yazılır
    return {"lcp": round(a["largest-contentful-paint"]["numericValue"]), "fcp": round(a["first-contentful-paint"]["numericValue"]),
            "gozlenen_lcp": m.get("observedLargestContentfulPaint"), "gozlenen_fcp": m.get("observedFirstContentfulPaint"),
            "yanit": round(yanit) if yanit is not None else "?", "oge": oge,
            "istekler": (a.get("network-requests", {}).get("details", {}) or {}).get("items", [])}


def satirlar(ad, dizin, esik, hepsi=False):
    olcum = []
    for f in sorted(pathlib.Path(dizin).glob(f"{ad}-[0-9]*.json")):
        try:
            olcum.append((f.stem, oku(f)))
        except Exception as e:  # yarım kalan ölçüm dosyası özeti durdurmasın
            olcum.append((f.stem, {"hata": f"{type(e).__name__}: {e}"}))
    if not hepsi and not any(o.get("lcp", 0) >= esik for _, o in olcum):
        return []
    s = []
    for no, o in olcum:
        if "hata" in o:
            s.append(f"{no}: okunamadı ({o['hata']})")
            continue
        s.append(f"{no}: LCP {o['lcp']} · FCP {o['fcp']} · gözlenen LCP {o['gozlenen_lcp']} / FCP {o['gozlenen_fcp']} · yanıt {o['yanit']} ms · {o['oge'][:160]}")
        if hepsi:
            for i in o["istekler"]:
                s.append(f"    {round(i.get('networkRequestTime') or 0):>6} → {round(i.get('networkEndTime') or 0):>6} ms {round((i.get('transferSize') or 0) / 1024):>5} KB "
                         f"{i.get('priority', '?'):<9} {i.get('protocol', '?'):<4} {i.get('url', '')[:110]}")
    return s


def olculdu(ad, dizin):
    for f in pathlib.Path(dizin).glob(f"{ad}-[0-9]*.json"):
        try:
            oku(f)
            return True
        except Exception:
            pass
    return False


def ucuncu_gerekli(ad, dizin, pay=0.10):
    lcp = []
    for f in sorted(pathlib.Path(dizin).glob(f"{ad}-[0-9]*.json")):
        try:
            lcp.append(oku(f)["lcp"])
        except Exception:
            pass
    return len(lcp) < 2 or max(lcp) > (1 + pay) * min(lcp)


if __name__ == "__main__":
    ayar, hepsi = json.load(open(sys.argv[1])), "--hepsi" in sys.argv
    if "--olculdu" in sys.argv:
        sys.exit(0 if any(olculdu(ad, sys.argv[2]) for ad in sys.argv[sys.argv.index("--olculdu") + 1:]) else 1)
    if "--ucuncu" in sys.argv:
        sys.exit(0 if ucuncu_gerekli(sys.argv[sys.argv.index("--ucuncu") + 1], sys.argv[2]) else 1)
    if "--yakin" in sys.argv:
        ad = sys.argv[sys.argv.index("--yakin") + 1]
        sys.exit(0 if satirlar(ad, sys.argv[2], 0.9 * ayar["butce"]["ms"]["lcp"]) else 1)
    cikti = [x for ad, *_ in ayar["siteler"] for x in satirlar(ad, sys.argv[2], 0.9 * ayar["butce"]["ms"]["lcp"], hepsi)]
    if cikti:
        print("Ölçüm ayrıntısı (bütçenin %90'ına ulaşan siteler):" if not hepsi else "Ölçüm ayrıntısı:")
        print("\n".join(cikti))
