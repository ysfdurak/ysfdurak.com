#!/usr/bin/env python3
"""Canlı sürüm denetimi: ana daldaki son yeşil sürüm yayında mı, canlı çekirdek bilinen sorulara doğru cevap veriyor mu?

Neden (27 Aralık 2026): birleşen düzeltme "bitti" sayılıyordu; canlıya geçip geçmediğine bakan yoktu. saglik-kontrolu.mjs yalnız adresin
ayakta olduğunu, cf-derleme.yml yalnız derlemenin bittiğini söyler. Kesit SQL, Python ve Power BI'da düzeltme ayrıca `kaynak`tan `main`e geçmelidir.

Nasıl: canlı dosyanın git özeti, ana daldaki dosyanın özetiyle karşılaştırılır (canli.json). Hiç HTML sayfası istenmez, betik çalışmaz: ziyaret
sayılmaz. Yayından önce derlenen projede Cloudflare derlemesinin sonucuna bakılır. Altın sorusu olan projede canlı çekirdek 5 soruyla sınanır
(canli_soru.mjs). Paket farkı kit_geride.py'den gelir.
KIRMIZI yalnız: canlı sürüm geride ve sınır aşıldı; ya da canlı soru yanlış. Ötekiler bulgu olarak yazılır.

Çalıştırma (iş akışında): python3 araclar/portfoy/canli.py --rapor canli-rapor.json   → 0 kırmızı yok · 1 kırmızı
Yerelde canlı siteye istek atılmaz; CANLI_TABAN=http://127.0.0.1:PORT ile sahte sunucuya bakar (test_canli.py).
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_geride  # noqa: E402
from sure import KOK, an, gh  # noqa: E402

SAHIP = "ysfdurak"
BURASI = os.path.dirname(os.path.abspath(__file__))
KIMLIK = "ysfdurak-canli-surum-denetimi/1.0 (+https://github.com/ysfdurak/ysfdurak.com)"
BETIK = re.compile(r"\.(m?js|css)$")
SITE_DISI = re.compile(r"(^|/)(tests?|tools|docs/PROJE|mcp|node_modules|\.github)/")
EN_COK = 10      # günlük rapordaki satır
SORU = 5
TR = datetime.timezone(datetime.timedelta(hours=3))
IYI, KOTU = {"success", "skipped", "neutral"}, {"failure", "timed_out", "startup_failure", "action_required"}


def git_ozeti(veri):
    return hashlib.sha1(b"blob %d\0" % len(veri) + veri).hexdigest()


def getir(adres, deneme=3, bekle=5):
    """(durum, içerik). Ulaşılamadı: (None, neden). Canlı adrese yalnız GitHub iş akışından gidilir."""
    taban = os.environ.get("CANLI_TABAN")
    if taban:
        adres = taban.rstrip("/") + "/" + adres.split("://", 1)[1]
    elif os.environ.get("GITHUB_ACTIONS") != "true":
        raise SystemExit("Canlı siteye yalnız GitHub iş akışından istek atılır (yerelde CANLI_TABAN).")
    neden = ""
    for i in range(deneme):
        try:
            istek = urllib.request.Request(adres, headers={"User-Agent": KIMLIK, "Cache-Control": "no-cache", "Accept-Encoding": "identity"})
            with urllib.request.urlopen(istek, timeout=20) as y:
                return y.status, y.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b""
            neden = f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            neden = f"bağlanılamadı ({getattr(e, 'reason', e)})"
        if i + 1 < deneme:
            time.sleep(bekle)
    return None, neden


def gun(t):
    return t.astimezone(TR).strftime("%d.%m %H:%M")


def yesil_mi(oku, depo, sha):
    """True yeşil · False kırmızı · None sürüyor ya da okunamadı; ikinci değer Cloudflare derlemesinin sonucu (yoksa None)."""
    d = oku(f"repos/{SAHIP}/{depo}/commits/{sha}/check-runs?per_page=100")
    if d is None:
        return None, None
    son = {}
    for k in d["check_runs"]:
        if k["name"] not in son or (k.get("started_at") or "") > (son[k["name"]].get("started_at") or ""):
            son[k["name"]] = k
    derleme = [k.get("conclusion") or "sürüyor" for ad, k in son.items() if ad.startswith("Workers Builds")]
    derleme = next((x for x in derleme if x in KOTU), next((x for x in derleme if x == "sürüyor"), derleme[0] if derleme else None))
    sonuc = [k.get("conclusion") for ad, k in son.items() if not ad.startswith("Workers Builds")]
    if any(x in KOTU for x in sonuc):
        return False, derleme
    return (None if any(x is None for x in sonuc) else True), derleme


def eski_surum(oku, depo, yol, ozet, commitler):
    """Canlıdaki dosyanın ana daldaki hangi commit'ten olduğu: (tarih) ya da None."""
    for c in commitler[1:]:
        d = oku(f"repos/{SAHIP}/{depo}/contents/{yol}?ref={c['sha']}")
        if d and d.get("sha") == ozet:
            return an(c["commit"]["committer"]["date"])
    return None


def surum(depo, p, sinir, oku=gh, al=getir, simdi=None):
    """[(tür, ileti)]: tür kirmizi | bulgu | bekliyor | bakilamadi. Boş liste: canlı güncel."""
    simdi = simdi or datetime.datetime.now(datetime.timezone.utc)
    if p.get("kanit") == "yok":
        return [("bakilamadi", p["neden"])]
    dk = sinir["vps" if p.get("tur") == "vps" else "statik"]
    commitler = oku(f"repos/{SAHIP}/{depo}/commits?sha=main&per_page=10")
    if not commitler:
        return [("bakilamadi", "GitHub'dan okunamadı")]
    hedef = derleme = None
    for c in commitler:   # Cloudflare testleri beklemez: yeşil commit'ten yeni bir commit yayına geçtiyse hedef de geçmiştir
        y, d = yesil_mi(oku, depo, c["sha"])
        derleme = derleme if derleme in IYI else d
        if y:
            hedef = c
            break
    if hedef is None:
        return [("bulgu", "ana dalın son 10 commit'inde bütün testleri biten yeşil commit yok; yayın karşılaştırılamadı")]
    zaman, gecti = an(hedef["commit"]["committer"]["date"]), lambda t: (simdi - t).total_seconds() / 60 > dk
    if derleme in KOTU and gecti(zaman):   # Cloudflare başarısız derlemeyi yayınlamaz
        return [("kirmizi", f"yayın derlemesi başarısız: {gun(zaman)} sürümü canlıya geçmedi")]
    if p.get("kanit") == "derleme":
        if derleme in IYI:
            return []
        if not gecti(zaman):
            return [("bekliyor", "yayın sürüyor")]
        return [("kirmizi", f"yayın derlemesi {gun(zaman)} sürümünde bitmedi")] if derleme else [("bulgu", f"{gun(zaman)} sürümü için Cloudflare derleme kaydı yok")]

    agac = {}
    for sha in dict.fromkeys((hedef["sha"], commitler[0]["sha"])):
        d = oku(f"repos/{SAHIP}/{depo}/git/trees/{sha}?recursive=1")
        if not d:
            return [("bakilamadi", "GitHub'dan okunamadı")]
        agac[sha] = {x["path"]: x["sha"] for x in d["tree"] if x["type"] == "blob"}
    klasor, ana = p["klasor"], [p["klasor"] + f for f in p["dosyalar"]]
    degisen = [f["filename"] for f in (oku(f"repos/{SAHIP}/{depo}/commits/{hedef['sha']}") or {}).get("files", [])
               if f["filename"].startswith(klasor) and BETIK.search(f["filename"]) and not SITE_DISI.search(f["filename"][len(klasor):]) and f["status"] != "removed"]
    sonuc = []
    for yol in list(dict.fromkeys(ana + degisen[:2])):
        istenen = {a[yol] for a in agac.values() if yol in a}
        if not istenen:
            if yol in ana:
                sonuc.append(("bulgu", f"{yol} depoda yok (canli.json güncellenmeli)"))
            continue
        durum, veri = al(p["adres"] + yol[len(klasor):])
        if durum is None:
            return [("bakilamadi", veri)]
        if durum == 404:
            if yol in ana:
                sonuc.append(("bulgu", f"{yol} canlıda yok (404)"))
            continue
        ozet = git_ozeti(veri)
        if ozet in istenen:
            continue
        gecmis = [c for c in oku(f"repos/{SAHIP}/{depo}/commits?sha={hedef['sha']}&path={yol}&per_page=20") or []]
        t = an(gecmis[0]["commit"]["committer"]["date"]) if gecmis else zaman
        if not gecti(t):
            return [("bekliyor", "yayın sürüyor")]
        eski = eski_surum(oku, depo, yol, ozet, gecmis)
        if eski:
            return [("kirmizi", f"canlı geride: {gun(t)} sürümü yayında değil, canlıdaki {yol} {gun(eski)} tarihli")]
        sonuc.append(("bulgu", f"canlıdaki {yol} ana dalın son 20 sürümünden hiçbirine benzemiyor"))
    return sonuc


BASLIK_EKI = re.compile(r"\s*\((?:kaynak(?: dalı)?|yayın|#\d+(?:,\s*#\d+)*)\)", re.I)


def sade(baslik):
    return BASLIK_EKI.sub("", baslik.split("\n")[0]).strip().lower()


def kaynak_farki(depo, kip, dk, oku=gh, simdi=None):
    """`kaynak`ta birleşip `main`e gelmemiş site değişikliği: [(tür, ileti)]."""
    simdi = simdi or datetime.datetime.now(datetime.timezone.utc)
    k, m = (oku(f"repos/{SAHIP}/{depo}/commits?sha={d}&per_page=30") for d in ("kaynak", "main"))
    if not k or not m:
        return [("bakilamadi", "kaynak dalı okunamadı")]
    baslik, metin = {sade(c["commit"]["message"]) for c in m}, "\n".join(c["commit"]["message"] for c in m)
    ayni = None
    if kip == "ayni":
        a = [oku(f"repos/{SAHIP}/{depo}/git/trees/{d}?recursive=1") for d in ("kaynak", "main")]
        if not all(a):
            return [("bakilamadi", "dal dosyaları okunamadı")]
        kd, md = ({x["path"]: x["sha"] for x in t["tree"] if x["type"] == "blob"} for t in a)
        ayni = {y for y, s in kd.items() if md.get(y) == s}
    eksik = []
    for c in k:
        t, ilk = an(c["commit"]["committer"]["date"]), c["commit"]["message"].split("\n")[0]
        no = re.search(r"\(#(\d+)\)\s*$", ilk)
        if (simdi - t).total_seconds() / 60 <= dk or sade(ilk) in baslik or no and re.search(rf"#{no[1]}\b", metin):
            continue
        if ayni is None and any(an(x["commit"]["committer"]["date"]) > t for x in m):   # main bütün kaynaktan kurulur: sonraki yayın bunu da taşır
            continue
        d = oku(f"repos/{SAHIP}/{depo}/commits/{c['sha']}")
        urun = [f["filename"] for f in (d or {}).get("files", []) if not kit_geride.URUN_DISI.search(f["filename"]) and not f["filename"].endswith("release-manifest.json")]
        if ayni is not None:
            urun = [f for f in urun if f not in ayni and f in kd]
        if urun:
            eksik.append(f"#{no[1]}" if no else c["sha"][:7])
    return [("bulgu", f"kaynakta birleşip main'e (siteye) gelmeyen değişiklik: {', '.join(reversed(eksik))}")] if eksik else []


def sorular(depo, p, oku_tar=None, al=getir, simdi=None):
    """Canlı çekirdekle SORU altın soru: [(tür, ileti)] ve koşan soru sayısı. Klasör ana dalda yoksa sessizce 0."""
    a, simdi = p["altin"], simdi or datetime.datetime.now(datetime.timezone.utc)
    ham = (oku_tar or (lambda d: subprocess.run(["gh", "api", f"repos/{SAHIP}/{d}/tarball/main"], capture_output=True).stdout))(depo)
    if not ham:
        return [("bakilamadi", "depo okunamadı, altın sorular koşmadı")], 0
    with tempfile.TemporaryDirectory() as t:
        with tarfile.open(fileobj=io.BytesIO(ham)) as tar:
            tar.extractall(t, filter="data")
        kok = os.path.join(t, os.listdir(t)[0])
        if not os.path.exists(os.path.join(kok, a["klasor"], "altin.json")):
            return [], 0
        for f in a["cekirdek"]:
            durum, veri = al(p["adres"] + f)
            if durum != 200:
                return [("bulgu", f"altın sorular koşmadı: canlıdaki {f} alınamadı ({veri if durum is None else durum})")], 0
            with open(os.path.join(kok, p["klasor"] + f), "wb") as y:
                y.write(veri)
        ortam = {k: v for k, v in os.environ.items() if not re.search(r"TOKEN|SECRET|KEY", k)}
        try:
            r = subprocess.run(["node", os.path.join(BURASI, "canli_soru.mjs"), kok, a["klasor"], str(SORU), str(simdi.toordinal())],
                               capture_output=True, text=True, timeout=120, env=ortam)
            c = json.loads(r.stdout.strip().split("\n")[-1])
        except (subprocess.TimeoutExpired, ValueError, IndexError):
            return [("bulgu", "altın sorular canlı çekirdekle koşamadı")], 0
    return [("kirmizi", f"canlı soru yanlış: {y['id']} {y['alan']} beklenen {y['beklenen']}, canlı {y['gelen']}") for y in c["yanlis"][:2]], c["kosan"]


def topla(ayar, paket, oku=gh, al=getir, simdi=None):
    """{'kirmizi', 'ozet', 'satirlar': [{depo, not}], 'bekliyor', 'bakilamadi'}"""
    projeler, sinir = ayar["projeler"], ayar["sinir_dk"]

    def bak(is_):
        ad, p = is_
        try:
            s, n = surum(ad, p, sinir, oku, al, simdi), 0
            if p.get("altin") and not s:
                x, n = sorular(ad, p, al=al, simdi=simdi)
                s = s + x
            if p.get("kaynak"):
                s = s + kaynak_farki(ad, p["kaynak"], sinir["kaynak"], oku, simdi)
            return ad, s, n
        except (KeyError, TypeError, ValueError) as e:   # bir projenin okunamaması ötekileri durdurmaz
            return ad, [("bakilamadi", f"denetim hatası: {type(e).__name__} {e}")], 0
    with concurrent.futures.ThreadPoolExecutor(4) as h:
        hepsi = list(h.map(bak, projeler.items()))
    sec = lambda *t: [{"depo": ad, "not": i} for ad, s, _ in hepsi for tur, i in s if tur in t]   # noqa: E731
    kirmizi, bulgu, bakilamadi, bekliyor = sec("kirmizi"), sec("bulgu"), sec("bakilamadi"), sec("bekliyor")
    gecici = [x for x in bakilamadi if projeler[x["depo"]].get("kanit") != "yok"]
    if gecici:
        bulgu.append({"depo": "okunamayan", "not": "; ".join(f"{x['depo']} ({x['not']})" for x in gecici)[:300]})
    disarida = {x["depo"] for x in kirmizi + bulgu + bakilamadi + bekliyor}
    satirlar = [{**x, "not": "KIRMIZI: " + x["not"]} for x in kirmizi] + bulgu + paket
    if len(satirlar) > EN_COK:
        satirlar = satirlar[:EN_COK - 1] + [{"depo": "diğer", "not": f"{len(satirlar) - EN_COK + 1} satır daha iş özetinde"}]
    guncel, n = len([a for a in projeler if a not in disarida]), sum(x[2] for x in hepsi)
    ozet = f"canlı: {len(projeler)} projenin {guncel} tanesi ana dalla aynı" + (f", {len(bekliyor)} yayın sürüyor" if bekliyor else "") \
        + f", {len(bakilamadi) - len(gecici)} proje karşılaştırılamıyor" + (f"; {n} canlı soru koştu" if n else "") + (f"; {len(kirmizi)} KIRMIZI" if kirmizi else "")
    return {"kirmizi": bool(kirmizi), "ozet": ozet, "satirlar": satirlar, "tumu": kirmizi + bulgu + paket, "bekliyor": bekliyor, "bakilamadi": bakilamadi}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--rapor")
    a = a.parse_args()
    with open(os.path.join(KOK, "araclar/portfoy/canli.json"), encoding="utf-8") as f:
        ayar = json.load(f)
    r = topla(ayar, kit_geride.fark_satirlari())
    if a.rapor:
        with open(a.rapor, "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
    yaz = [f"### Yayın ve paket\n\n{r['ozet']}\n", *(f"- **{x['depo']}** {x['not']}" for x in r["tumu"])]
    yaz += [f"- {x['depo']}: {x['not']}" for x in r["bekliyor"] + r["bakilamadi"]]
    print("\n".join(yaz))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(yaz) + "\n")
    return 1 if r["kirmizi"] else 0


if __name__ == "__main__":
    sys.exit(main())
