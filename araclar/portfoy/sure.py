#!/usr/bin/env python3
"""İş süresi denetimi: GitHub'da 20 dakikayı aşan ya da süresi iki katına çıkan iş bulgudur.

Neden (22 Aralık 2026): hoyrat testi üç projede bir-iki saat sürdü, "yavaş" sanılıp beklendi. Nedeni yavaşlık değil, test aracındaki
süresiz beklemeydi. Aynı gün 20 dakikayı aşan öbür işlerde de tek tek düzeltilebilen nedenler çıktı (yavaş SQLite derlemesi, art arda
koşan bağımsız bölümler). Uzun iş artık beklenmez: bulgu olur, kök nedeni aranır.

Kural: son başarılı koşusu SINIR dakikayı aşan iş; son koşusu öncekilerin ortancasının iki katını ve 10 dakikayı aşan iş; süre sınırında
kesilen iş. İstisna araclar/portfoy/sure-istisna.json'da gerekçe ve bitiş tarihiyle yazılır.
Çalıştırma: python3 araclar/portfoy/sure.py   (gh ile; GH_TOKEN yalnız herkese açık depoları görür, okunamayan depo adıyla yazılır)
"""
import collections
import concurrent.futures
import datetime
import json
import os
import statistics
import subprocess
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SINIR = 20
KOSU = 4   # iş akışı başına bakılan son koşu


def an(x):
    return datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))


def gh(yol):
    for _ in range(3):
        r = subprocess.run(["gh", "api", yol], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if r.returncode == 0:
            return json.loads(r.stdout)
    return None


def isler(depo, oku=gh):
    """[(iş akışı dosyası, iş adı, dakika, sonuç)], yeniden eskiye. Okunamazsa None."""
    d = oku(f"repos/ysfdurak/{depo}/actions/runs?per_page=100&status=completed")
    if d is None:
        return None
    sonuc, say, kisa = [], collections.Counter(), set()
    for k in d["workflow_runs"]:
        if k["path"] in kisa:
            continue
        if k["conclusion"] in ("skipped", "startup_failure", "action_required") or say[k["path"]] >= KOSU:
            continue
        # Son koşusu baştan sona 10 dakikayı bulmayan iş akışında bulgu olamaz: işleri hiç sorulmaz. Her koşunun işlerini sormak
        # taramada yüzlerce istek ediyordu; deponun saatlik 1.000 istek hakkı bitince CodeQL düştü (23 Aralık 2026).
        if not say[k["path"]] and k.get("run_started_at") and (an(k["updated_at"]) - an(k["run_started_at"])).total_seconds() < 600:
            kisa.add(k["path"])
            continue
        say[k["path"]] += 1
        for i in (oku(f"repos/ysfdurak/{depo}/actions/runs/{k['id']}/jobs?per_page=100") or {}).get("jobs", []):
            if not i.get("steps"):   # hiç başlamadı: koşucu beklerken iptal oldu (Kıyas CodeQL, 31 dk sıra)
                continue
            if i.get("started_at") and i.get("completed_at") and i["conclusion"] in ("success", "failure", "cancelled", "timed_out"):
                sonuc.append((k["path"].split("/")[-1], i["name"], (an(i["completed_at"]) - an(i["started_at"])).total_seconds() / 60, i["conclusion"]))
    return sonuc


def ana_kosular(depo, oku=gh):
    """Ana dalın bitmiş koşuları, yeniden eskiye. Çok iş koşan depoda haftalık test son 100 koşunun dışında kalır (30 Aralık 2026:
    Sırdaş, İvme ve sitenin kırmızı hoyrat testi rapora girmedi); listede görünmeyen iş akışının koşuları ayrıca sorulur."""
    kok = f"repos/ysfdurak/{depo}/actions"
    v = (oku(f"{kok}/runs?branch=main&status=completed&per_page=100") or {}).get("workflow_runs", [])
    gorulen = {k["path"] for k in v if k["conclusion"] in ("success", "failure", "timed_out")}
    for w in (oku(f"{kok}/workflows?per_page=100") or {}).get("workflows", []):
        if w["state"] == "active" and w["path"].startswith(".github/") and w["path"] not in gorulen:
            v += (oku(f"{kok}/workflows/{w['id']}/runs?branch=main&status=completed&per_page=10") or {}).get("workflow_runs", [])
    return v


def kirmizi_kalan(kosular):
    """Ana dalda son bitmiş koşusu kırmızı olan iş akışları: [(dosya, kaç gündür, kaç koşudur)]. 29 Aralık 2026: Kıyas'ın ve
    İvme'nin haftalık hoyrat testi 3 gündür kırmızıydı, rapor yalnız süreye baktığı için kimse görmedi."""
    grup = collections.defaultdict(list)
    for k in kosular:   # yeniden eskiye
        if k["conclusion"] in ("success", "failure", "timed_out"):
            grup[k["path"].split("/")[-1]].append(k)
    sonuc = []
    for dosya, v in sorted(grup.items()):
        seri = []
        for k in v:
            if k["conclusion"] == "success":
                break
            seri.append(k)
        if seri:
            sonuc.append((dosya, an(seri[-1]["created_at"]).date().isoformat(), len(seri)))
    return sonuc


def denetle(depo, liste, istisna, bugun):
    grup = collections.defaultdict(list)
    for dosya, ad, dk, sonuc in liste:
        grup[(dosya, ad)].append((dk, sonuc))
    bulgu = []
    for (dosya, ad), v in sorted(grup.items()):
        i = istisna.get(f"{depo}/{dosya}/{ad}", {})
        gecerli = i.get("gerekce") and i.get("bitis", "") >= bugun
        sinir = i.get("sinir_dk", SINIR) if gecerli else SINIR
        son, sonuc = v[0]
        if sonuc == "timed_out" or sonuc == "cancelled" and son > sinir:
            bulgu.append((depo, dosya, ad, f"{son:.0f} dk sonra süre sınırında kesildi: takılıyor olabilir, son çıktısına bak"))
            continue
        tam = [dk for dk, s in v if s == "success"]
        if not tam:
            continue
        onceki = statistics.median(tam[1:]) if len(tam) > 2 else None
        if tam[0] > sinir:
            bulgu.append((depo, dosya, ad, f"{tam[0]:.0f} dk sürüyor (sınır {sinir} dk): kök nedenini bul ya da gerekçeli istisna yaz"))
        elif onceki and tam[0] > 10 and tam[0] > 2 * onceki:
            bulgu.append((depo, dosya, ad, f"{tam[0]:.0f} dk sürdü, önceki koşuların ortancası {onceki:.0f} dk: iki katına çıktı"))
    return bulgu


def main():
    depolar = list(json.load(open(os.path.join(KOK, "araclar/portfoy/envanter.json"), encoding="utf-8"))["depolar"])
    istisna = json.load(open(os.path.join(KOK, "araclar/portfoy/sure-istisna.json"), encoding="utf-8"))
    bugun = datetime.date.today().isoformat()
    with concurrent.futures.ThreadPoolExecutor(6) as h:
        sonuc = dict(zip(depolar, h.map(isler, depolar)))
    okunamayan = [d for d, x in sonuc.items() if x is None]
    bulgu = [b for d, x in sonuc.items() if x for b in denetle(d, x, istisna, bugun)]
    with concurrent.futures.ThreadPoolExecutor(6) as h:
        kirmizi = [(d, *x) for d, v in zip(depolar, h.map(ana_kosular, depolar)) for x in kirmizi_kalan(v)]
    print("\n## Ana dalda kırmızı kalan koşular\n")
    for depo, dosya, gun, kac in kirmizi:
        print(f"- **{depo}** [{dosya}] {gun} gününden beri kırmızı ({kac} koşu): günlüğünü oku, düzelt")
    if not kirmizi:
        print("Yok: her iş akışının ana daldaki son koşusu yeşil.")
    print("\n## İş süreleri\n")
    print(f"{len(depolar) - len(okunamayan)} deponun son koşularına bakıldı; sınır iş başına {SINIR} dk.")
    if okunamayan:
        print(f"Okunamayan (gizli ya da erişim yok): {', '.join(okunamayan)}.")
    print()
    for depo, dosya, ad, ne in bulgu:
        print(f"- **{depo}** [{dosya} › {ad}] {ne}")
    if not bulgu:
        print("Sınırı aşan iş yok.")
    return 2 if len(okunamayan) == len(depolar) else 1 if bulgu or kirmizi else 0


if __name__ == "__main__":
    sys.exit(main())
