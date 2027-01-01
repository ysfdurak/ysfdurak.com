"""Lighthouse JSON sonuçlarını tek tabloya döker, bütçeyle karşılaştırır ve durumu günceller (istemci-performans.yml).

Kullanım: python3 ozet.py siteler.json sonuc/ durum.json
  sonuc/secilen.txt : bugün ölçülen siteler ("ad adres" satırları; sec.py yazar)
  sonuc/<ad>-<n>.json : aynı sitenin tekrar ölçümleri (gece: gerçek kısıtlama, 2 ya da 3); puanı ortanca olan ölçüm alınır
  sonuc/gercek/<ad>-<n>.json : (isteğe bağlı) tahmini ölçümlerin yanında gerçek kısıtlamalı ölçüm; varsa LCP ve puan kararını o verir
  sonuc/izler.json : sitelerin bugünkü yayın izi (sec.py yazar)
  durum.json : site başına son iz, son değerler ve üst üste aşım sayısı (önbellekte saklanır; burada güncellenir)
Çıktı: sonuc/ozet.md, sonuc/ozet.json. Çıkış kodu hep 0 (bulgu sabah kontrolünde okunur).

Bulgu kuralı (tek ölçümün oynaklığı yüzünden):
  - yeni yayından sonraki ortanca ölçüm bütçeyi aşıyorsa bulgu ("yeni yayın");
  - yayın değişmediği hâlde aşım üst üste iki ölçümde sürüyorsa bulgu ("üst üste N");
  - değişmemiş sitede tek seferlik aşım yalnız izlenir ("izleniyor");
  - gece ölçümü 1 Ocak 2027'den beri yalnız gerçek kısıtlamalıdır (istemci-performans.yml başı: tahmin, CSP meta satırı yüzünden
    sırayla inen betikleri paralel saydı, Zimmet 5,1 sn iken 2,9 sn dedi). sonuc/gercek/ yalnız eski ve elle koşulardadır;
  - gercek/ varsa LCP ve puan kararını gerçek kısıtlamalı ölçüm verir. Lighthouse'un varsayılan LCP'si tahmindir:
    ilk çizimden önce inmeyi bitirmiş, çizimi hiç bekletmeyen betikleri de sayar. İvme aynı yayınla 1890–3914 ms arasında
    oynadı (30 Aralık 2026), gerçek kısıtlamada üç ölçüm de 1885–1888 ms çıktı;
  - bulgunun her ölçüsü süresi dolmamış taban borcuysa (araclar/portfoy/taban-borcu.json, isaret istemci) "BORÇ (bilinen)" yazılır,
    bulgu sayılmaz; son tarih geçince yine bulgudur;
  - önceki kaydı olmayan sitedeki aşım bildirilmez ("ilk ölçüm"); bir sonraki ölçümde sürerse "üst üste 2" olur.
"""
import datetime, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "portfoy"))
import taban  # noqa: E402

ayar = json.load(open(sys.argv[1]))
dizin = pathlib.Path(sys.argv[2])
durum_yolu = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None
try:
    durum = json.load(open(durum_yolu)) if durum_yolu else {}
except Exception:
    durum = {}
try:
    izler = json.load(open(dizin / "izler.json"))
except Exception:
    izler = {}
secilen_dosya = dizin / "secilen.txt"
secilen = {s.split()[0] for s in secilen_dosya.read_text().splitlines() if s.strip()} if secilen_dosya.exists() else None
bugun = datetime.date.today().isoformat()
b = ayar["butce"]
YAKIN = 0.9  # bütçenin bu payına ulaşan ölçü "sınıra yakın" yazılır (bulgu değil, izlenir)


def oku(f):
    lh = json.load(open(f))
    a = lh["audits"]
    return {
        "puan": round((lh["categories"]["performance"]["score"] or 0) * 100),
        "lcp_ms": round(a["largest-contentful-paint"]["numericValue"]),
        "tbt_ms": round(a["total-blocking-time"]["numericValue"]),
        "cls": round(a["cumulative-layout-shift"]["numericValue"], 3),
        "kb": round(a["total-byte-weight"]["numericValue"] / 1024),
        "istek": len(a.get("network-requests", {}).get("details", {}).get("items", [])),
    }


def ortanca(ad, dizin=dizin):
    olcumler = []
    for f in sorted(dizin.glob(f"{ad}-[0-9]*.json")) + [dizin / f"{ad}.json"]:
        try:
            olcumler.append(oku(f))
        except Exception:
            pass
    if not olcumler:
        return None, 0
    olcumler.sort(key=lambda o: o["puan"])
    return olcumler[len(olcumler) // 2], len(olcumler)


def asimlar(o):
    return [k for k, v in (("LCP", o.get("lcp_gercek_ms", o["lcp_ms"]) > b["ms"]["lcp"]), ("TBT", o["tbt_ms"] > b["ms"]["tbt"]),
                           ("aktarım", o["kb"] > b["kb"]), ("CLS", o["cls"] > b["cls"]), ("puan", o.get("puan_gercek", o["puan"]) < b["puan"])) if v]


satir = ["## İstemci performansı (telefon, yavaş 4G)", "",
         f"Bütçe: LCP ≤ {b['ms']['lcp']} ms, TBT ≤ {b['ms']['tbt']} ms, aktarım ≤ {b['kb']} KB, CLS ≤ {b['cls']}, puan ≥ {b['puan']}",
         f"Ölçülen: {len(secilen) if secilen is not None else len(ayar['siteler'])}/{len(ayar['siteler'])} site (her site 2–3 ölçüm, gerçek kısıtlama, ortanca)", "",
         "| Site | Tür | Puan | LCP | TBT | CLS | Aktarım | İstek | Durum |", "|---|---|---|---|---|---|---|---|---|"]
kayit = []
borclar = taban.borc_oku()
for ad, adres, tur, *_ in ayar["siteler"]:
    eski = durum.get(ad, {})
    if secilen is not None and ad not in secilen:
        if eski.get("puan") is not None:
            satir.append(f"| [{ad}]({adres}) | {tur} | {eski['puan']} | {eski['lcp_ms']} ms | {eski['tbt_ms']} ms | {eski['cls']} | {eski['kb']} KB | {eski.get('istek', '–')} | değişmedi (son ölçüm {eski.get('tarih', '?')}) |")
        else:
            satir.append(f"| [{ad}]({adres}) | {tur} | – | – | – | – | – | – | değişmedi |")
        kayit.append({"ad": ad, "tur": tur, "durum": "degismedi", **{k: eski.get(k) for k in ("puan", "lcp_ms", "tbt_ms", "cls", "kb", "tarih")}})
        continue
    o, n = ortanca(ad)
    gercek, gn = ortanca(ad, dizin / "gercek")
    if o is not None and gn >= 2:  # tek gerçek ölçüm kararı değiştirmesin
        o = {**o, "lcp_gercek_ms": gercek["lcp_ms"], "puan_gercek": gercek["puan"]}
    yeni_iz = izler.get(ad)
    yeni_yayin = yeni_iz is None or yeni_iz != eski.get("iz")
    if o is None:
        satir.append(f"| {ad} | {tur} | – | – | – | – | – | – | ölçülemedi |")
        kayit.append({"ad": ad, "tur": tur, "durum": "olculemedi"})
        continue  # durum değişmez: iz kaydedilmez, yarın yeniden denenir
    asim = asimlar(o)
    ilk = "iz" not in eski  # önceki kayıt yok (ilk koşu, önbellek silinmiş ya da yeni eklenen site)
    ardisik = (eski.get("ardisik", 0) + 1) if asim and not yeni_yayin else (1 if asim else 0)
    if not asim:
        # Yavaş yavaş büyüyen sayfa bütçeyi aşmadan görünsün: Duruş 29 Aralık 2026'da 3806 ms "tamam"dı, ertesi gün 4268 ms ile aştı.
        yakin = [k for k, v, s in (("LCP", o.get("lcp_gercek_ms", o["lcp_ms"]), b["ms"]["lcp"]), ("aktarım", o["kb"], b["kb"])) if v >= YAKIN * s]
        dz, bulgu = "tamam" + (f" · sınıra yakın: {', '.join(yakin)}" if yakin else ""), False
    elif ilk:
        dz, bulgu = f"aşım: {', '.join(asim)} (ilk ölçüm, karşılaştırma yok)", False
    elif yeni_yayin:
        dz, bulgu = f"BULGU aşım: {', '.join(asim)} (yeni yayın)", True
    elif ardisik >= 2:
        dz, bulgu = f"BULGU aşım: {', '.join(asim)} (üst üste {ardisik})", True
    else:
        dz, bulgu = f"aşım: {', '.join(asim)} (tek ölçüm, izleniyor)", False
    borc = []
    if bulgu:
        borc, dolan, yeni_asim = taban.ayir(ad, "istemci", "hepsi", asim, borclar)
        if borc and not dolan and not yeni_asim:
            k = borc[0][1]
            dz, bulgu = f"BORÇ (bilinen) aşım: {', '.join(asim)} (sahip {k['sahip']}, son tarih {k['son_tarih']})", False
        elif dolan:
            dz += f" · BORÇ SÜRESİ DOLDU ({dolan[0][1]['son_tarih']}, sahip {dolan[0][1]['sahip']})"
    if "lcp_gercek_ms" in o:
        dz += f" · gerçek kısıtlamada LCP {o['lcp_gercek_ms']} ms, puan {o['puan_gercek']}"
    if n < 3:
        dz += f" · {n} ölçüm"
    satir.append(f"| [{ad}]({adres}) | {tur} | {o['puan']} | {o['lcp_ms']} ms | {o['tbt_ms']} ms | {o['cls']} | {o['kb']} KB | {o['istek']} | {dz} |")
    kayit.append({"ad": ad, "tur": tur, **o, "asim": asim, "bulgu": bulgu, "borc": bool(borc), "yeni_yayin": yeni_yayin, "ardisik": ardisik, "olcum": n})
    durum[ad] = {"iz": yeni_iz, "tarih": bugun, **o, "asim": asim, "ardisik": ardisik}

satir += ["", "Not: Bağlantı gerçekten yavaşlatılarak her site 2 kez (ayrışırsa 3) ölçülür, puanı ortanca olan ölçüm yazılır. \"değişmedi\" satırları son ölçümün değerleridir;",
          "yayın izi (HTML + aynı kökenli JS/CSS) değişmeyen site Pazartesi tam taramasına kadar yeniden ölçülmez."]
(dizin / "ozet.md").write_text("\n".join(satir) + "\n", encoding="utf-8")
json.dump(kayit, open(dizin / "ozet.json", "w"), ensure_ascii=False, indent=1)
if durum_yolu:
    json.dump(durum, open(durum_yolu, "w"), ensure_ascii=False, indent=1)
print("\n".join(satir))
