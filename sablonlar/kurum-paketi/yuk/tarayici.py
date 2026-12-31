"""Katman 1: gerçek tarayıcılarla, rol senaryolarıyla ve düşünme süreleriyle yük.

Kaynak: ysfdurak.com/sablonlar/kurum-paketi/yuk/tarayici.py (sürüm 1).

Neden? İstek sayan yük araçları (k6, ab) ekranın gerçekte yaptığını (sayfa açılışı, art arda gelen API çağrıları,
fotoğraf yükleme, kullanıcının okuma/yazma beklemesi) taklit etmez. Burada her sanal kullanıcı ayrı bir tarayıcı
bağlamıdır (ayrı çerez = ayrı deneme alanı / oturum), proje kendi senaryo dosyasında "çalışan bildirim açar,
uzman DÖF kapatır" gibi adımları yazar. 10-20 tarayıcı bir dizüstünde çalışır; daha fazlası için katman 2 (oynat.mjs).

Senaryo dosyası (proje deposunda tests/yuk/senaryo.py) şunları tanımlar:
    ROLLER = {"calisan": 6, "uzman": 1}                 # ağırlık: 6 çalışana 1 uzman
    def basla(sayfa, adres, rol): ...                  # alanı aç, rolü seç (her kullanıcı için bir kez)
    ADIMLAR = {"calisan": [("bildirim_ac", fn), ...]}  # fn(sayfa) -> None; ekranda ne görülmesi gerekiyorsa bekler
    DUSUNME = {"calisan": (20, 60)}                    # isteğe bağlı: rol başına adımlar arası bekleme (sn)
    Adım listesinde bir adımı tekrar yazmak sıklığını artırır; listedeki oran sahadaki orana uymalı (alan uzmanı gözüyle).

Tuzak: tek sayfalık (#/adres) uygulamada, sayfa zaten o adresteyken goto hashchange doğurmaz; ekran bir önceki
adımın sonucunda kalır ve adım zaman aşımına düşer. Senaryoda "aynı adresse reload" yapın (Kalkan örneğindeki git()).

Kullanım:
    python yuk/tarayici.py --adres http://127.0.0.1:8095 --senaryo tests/yuk/senaryo.py \
        --kullanici 15 --sure 180 --har 'tmp/yuk-{rol}.har' --cikti tmp/yuk-tarayici.json [--anahtar $YUK_TESTI_ANAHTARI]
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import random
import statistics
import threading
import time
from collections import defaultdict
from pathlib import Path

from playwright.sync_api import sync_playwright


def yuzdelik(d: list[float], p: float) -> float:
    if not d:
        return 0.0
    s = sorted(d)
    return s[min(len(s) - 1, int(round(p / 100 * (len(s) - 1))))]


def senaryo_yukle(yol: str):
    spec = importlib.util.spec_from_file_location("senaryo", yol)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def kullanici(no: int, rol: str, a, sen, bitis: float, sonuc, kilit, har: str | None):
    rnd = random.Random(no)
    with sync_playwright() as p:
        tarayici = p.chromium.launch()
        ek = {"record_har_path": har, "record_har_content": "embed"} if har else {}  # "omit" istek gövdesini de boşaltıyor
        baslik = {"X-Yuk-Testi": a.anahtar} if a.anahtar else {}
        # Telefon rolleri dar ekranda: senaryo ROL_EKRAN ile belirleyebilir.
        genislik = getattr(sen, "ROL_EKRAN", {}).get(rol, 1280)
        bag = tarayici.new_context(viewport={"width": genislik, "height": 860}, extra_http_headers=baslik, **ek)
        sayfa = bag.new_page()
        hatalar = []
        sayfa.on("console", lambda m: m.type == "error" and hatalar.append(m.text[:200]))
        sayfa.on("response", lambda r: r.status >= 400 and hatalar.append(f"HTTP {r.status} {r.request.method} {r.url[:120]}"))
        try:
            t0 = time.perf_counter()
            sen.basla(sayfa, a.adres, rol)
            with kilit:
                sonuc["sure"]["basla"].append((time.perf_counter() - t0) * 1000)
            adimlar = sen.ADIMLAR[rol]
            while time.time() < bitis:
                ad, fn = adimlar[rnd.randrange(len(adimlar))]
                t0 = time.perf_counter()
                try:
                    fn(sayfa)
                    gecen = (time.perf_counter() - t0) * 1000
                    with kilit:
                        sonuc["sure"][ad].append(gecen)
                        sonuc["adim"] += 1
                except Exception as e:  # adım başarısız: kaydet, sayfayı yenileyip devam et
                    with kilit:
                        sonuc["basarisiz"][ad] += 1
                        sonuc["ornek_hata"].setdefault(ad, f"{type(e).__name__}: {str(e)[:200]}" + ekran_iletisi(sayfa))
                    sayfa.reload()
                # düşünme süresi: kullanıcı ekranı okur, yazar
                # Senaryo rol başına kendi süresini verebilir (DUSUNME = {"acan": (20, 60)}): sahada çağrı açan biri
                # ekrana dakikada bir bakar, masadaki uzman birkaç saniyede bir. Tek süre herkesi aynı sıklıkta yapar.
                dmin, dmax = getattr(sen, "DUSUNME", {}).get(rol, (a.dusunme_min, a.dusunme_max))
                time.sleep(rnd.uniform(dmin, dmax))
        except Exception as e:
            with kilit:
                sonuc["basarisiz"]["basla"] += 1
                sonuc["ornek_hata"].setdefault("basla", f"{type(e).__name__}: {str(e)[:200]}")
        finally:
            with kilit:
                sonuc["konsol"].extend(hatalar[:20])
            bag.close()
            tarayici.close()


def ekran_iletisi(sayfa) -> str:
    """Adım düştüğünde ekranın kullanıcıya ne dediği. Nabız, 30 Aralık 2026: ekran "arıza türü seçilmeli" diyordu, günlükte
    yalnız "Timeout 30000ms" vardı; uygulama hatası mı senaryo eksiği mi haftalarca anlaşılmadı."""
    try:
        m = sayfa.evaluate("""() => [...document.querySelectorAll('[role=alert], [role=status], [aria-live], .hata, .uyari-kutu')]
          .map((e) => (e.innerText || '').trim()).filter(Boolean).join(' | ').slice(0, 200)""")
    except Exception:  # noqa: BLE001 — sayfa kapanmış olabilir
        return ""
    return f" · ekranda: {m}" if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adres", required=True)
    ap.add_argument("--senaryo", required=True)
    ap.add_argument("--kullanici", type=int, default=12)
    ap.add_argument("--sure", type=int, default=120, help="saniye")
    ap.add_argument("--dusunme-min", type=float, default=3.0)
    ap.add_argument("--dusunme-max", type=float, default=12.0)
    ap.add_argument("--anahtar", default="", help="YUK_TESTI_ANAHTARI (sınırlara takılmamak için)")
    ap.add_argument("--har", help="her rolün ilk kullanıcısının HAR kaydı; yolda {rol} olmalı (tmp/yuk-{rol}.har). Katman 2 bunları oynatır")
    ap.add_argument("--cikti")
    a = ap.parse_args()

    sen = senaryo_yukle(a.senaryo)
    havuz = [r for r, w in sen.ROLLER.items() for _ in range(w)]
    # 0: rol başına bir tarayıcı (yalnız kayıt gerektiğinde; komşu projeler)
    roller = [havuz[i % len(havuz)] for i in range(a.kullanici)] if a.kullanici else list(dict.fromkeys(havuz))
    sonuc = {"sure": defaultdict(list), "basarisiz": defaultdict(int), "ornek_hata": {}, "konsol": [], "adim": 0}
    kilit = threading.Lock()
    bitis = time.time() + a.sure
    ipler = []
    if a.har and "{rol}" not in a.har:
        ap.error("--har yolunda {rol} olmalı (ör. tmp/yuk-{rol}.har)")
    kayitli = set()
    for i, rol in enumerate(roller):
        har = None
        if a.har and rol not in kayitli:
            kayitli.add(rol)
            har = a.har.replace("{rol}", rol)
        t = threading.Thread(target=kullanici, args=(i, rol, a, sen, bitis, sonuc, kilit, har))
        t.start()
        ipler.append(t)
        time.sleep(random.uniform(0.3, 1.5))  # herkes aynı saniyede gelmez
    for t in ipler:
        t.join()

    rapor = {
        "kullanici": len(roller), "agirlik": sen.ROLLER, "roller": {r: roller.count(r) for r in set(roller)}, "sure_sn": a.sure,
        "adim_sayisi": sonuc["adim"],
        "adimlar": {ad: {"n": len(d), "p50_ms": round(statistics.median(d)), "p95_ms": round(yuzdelik(d, 95)), "en_cok_ms": round(max(d))}
                    for ad, d in sorted(sonuc["sure"].items()) if d},
        "basarisiz": dict(sonuc["basarisiz"]), "ornek_hata": sonuc["ornek_hata"],
        "konsol_hata": sorted(set(sonuc["konsol"]))[:30],
    }
    print(f"{len(roller)} tarayıcı, {a.sure} sn, {sonuc['adim']} adım")
    print(f"{'adım':28} {'n':>5} {'p50':>7} {'p95':>7} {'en çok':>8}")
    for ad, v in rapor["adimlar"].items():
        print(f"{ad:28} {v['n']:>5} {v['p50_ms']:>6}ms {v['p95_ms']:>6}ms {v['en_cok_ms']:>7}ms")
    if rapor["basarisiz"]:
        print("başarısız:", rapor["basarisiz"], rapor["ornek_hata"])
    if rapor["konsol_hata"]:
        print("konsol ve 4xx/5xx:", rapor["konsol_hata"][:8])
    if a.cikti:
        Path(a.cikti).parent.mkdir(parents=True, exist_ok=True)
        Path(a.cikti).write_text(json.dumps(rapor, ensure_ascii=False, indent=2), encoding="utf-8")
    raise SystemExit(1 if rapor["basarisiz"] else 0)


if __name__ == "__main__":
    main()
