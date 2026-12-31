#!/usr/bin/env python3
"""Portföy kapsam denetimi (Aralık 2026): her tarama, türüne uyan HER depoya uygulanıyor mu?

Kullanıcının kuralı: bir tarama yalnız belirli bir kısma değil tüm portföye yapılır; tür farklıysa test farklıdır
(VPS'e ortak yük testi, Cloudflare'dekilere istemci ve k6, masaüstüne büyük veri), ama sonunda her depo kapsanır.

Kaynak: araclar/portfoy/envanter.json (tek envanter). Denetlenen listeler:
  tümü     → araclar/guvenlik/depolar.txt (haftalık güvenlik), sunucu/olcum/kapsam.json (ölçüm kararı)
  statik   → araclar/istemci/siteler.json (istemci performansı), araclar/ajan/statik.json (ajan)
  worker   → istemci + depoda k6/yük iş akışı + ajan (depoda)
  vps      → istemci (arayüzü varsa) + ortak yük testi kaydı (projeler.json) + depoda tests/yuk/senaryo.py,
             veri tutuyorsa sunucu/yedek.sh'te (pusula ve postgres ayrı yollarla)
Depoların içine de bakılır (--depolar <klasör>, klonlanmış depolar): SECURITY.md, DURUM.md, dependabot.yml, PR'da ortak kurallar,
'depo' diye yazılan ajan ve yük dosyaları. --hesap <dosya>: hesaptaki depo adları (satır başına bir); envantere
girmemiş depo bulgu olur (yeni depo açıldı, hiçbir taramaya girmedi).

Muafiyet: envanterde "muaf": {tarama: {gerekce, bitis}}. Gerekçesiz muafiyet ve tarihi geçmiş muafiyet bulgudur.
Çıkış: 0 tam kapsam · 1 eksik var. Atlanan denetim de bulgu sayılır (sessiz geçme yok).
"""
import datetime
import json
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
YOL = lambda *p: os.path.join(KOK, *p)


def oku_json(*p):
    with open(YOL(*p), encoding="utf-8") as f:
        return json.load(f)


def secenek(ad):
    for i, a in enumerate(sys.argv):
        if a == f"--{ad}" and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if a.startswith(f"--{ad}="):
            return a.split("=", 1)[1]
    return None


def listeler():
    depolar_txt = {x.strip() for x in open(YOL("araclar/guvenlik/depolar.txt"), encoding="utf-8") if x.strip() and not x.startswith("#")}
    k = oku_json("sunucu/olcum/kapsam.json")
    olcum = set(k.get("olculen", [])) | set(k.get("soz", [])) | set(k.get("diger", {}) if isinstance(k.get("diger"), dict) else k.get("diger", []))
    istemci = {s[0] if isinstance(s, list) else s.get("ad") for s in oku_json("araclar/istemci/siteler.json")["siteler"]}
    ajan = {s["ad"] for s in oku_json("araclar/ajan/statik.json")["siteler"]}
    yuk = set(oku_json("sablonlar/kurum-paketi/yuk/ortak/projeler.json")["projeler"])
    yedek = set(re.findall(r"^\s+\[([a-z-]+)\]=", open(YOL("sunucu/yedek.sh"), encoding="utf-8").read(), re.M)) | {"pusula", "postgres"}
    return depolar_txt, olcum, istemci, ajan, yuk, yedek


def denetle(envanter, depo_klasoru=None, hesap=None, bugun=None, tum_envanter=True):
    bugun = bugun or datetime.date.today().isoformat()
    depolar_txt, olcum, istemci, ajan, yuk, yedek = listeler()
    bulgular = []

    def bul(depo, tarama, ne):
        bulgular.append((depo, tarama, ne))

    for depo, b in envanter.items():
        tur = set(b.get("tur", []))
        muaf = b.get("muaf", {})
        for t, m in muaf.items():
            if not (m or {}).get("gerekce"):
                bul(depo, t, "muafiyetin gerekçesi yok")
            if (m or {}).get("bitis") and m["bitis"] < bugun:
                bul(depo, t, f"muafiyetin süresi {m['bitis']} tarihinde doldu: yeniden değerlendir")

        def gerek(tarama, kosul, ne):
            if tarama in muaf and not (muaf[tarama].get("bitis") and muaf[tarama]["bitis"] < bugun):
                return
            if not kosul:
                bul(depo, tarama, ne)

        gerek("guvenlik", depo in depolar_txt or depo == "ysfdurak.com", "haftalık güvenlik taramasında yok (araclar/guvenlik/depolar.txt)")
        gerek("olcum", depo in olcum, "ölçüm kararı yok (sunucu/olcum/kapsam.json)")
        arayuzlu = tur & {"statik", "worker", "vps"}
        if arayuzlu:
            gerek("istemci", b.get("istemci") in istemci, "istemci performans testinde yok (araclar/istemci/siteler.json)")
            a = b.get("ajan")
            gerek("ajan", a == "depo" or (a or "").startswith("depo:") or a in ajan, "kullanıcı gibi gezen ajanda yok (araclar/ajan/statik.json ya da depoda senaryo)")
        if tur & {"vps", "worker"}:
            kayitlar = b.get("yuk", [])
            gerek("yuk", bool(kayitlar), "yük testi tanımı yok")
            for y in kayitlar:
                if not y.startswith("depo:"):
                    gerek("yuk", y in yuk, f"ortak yük testinde '{y}' kaydı yok (projeler.json)")
        if "vps" in tur:
            gerek("veri", "veri" in b, "sunucuda kalıcı veri tutup tutmadığı yazılmamış (envanter 'veri')")
            if b.get("veri"):
                gerek("yedek", b.get("yedek_adi") in yedek, "veri tutuyor ama gece yedeğinde yok (sunucu/yedek.sh)")

        if depo_klasoru:
            d = os.path.join(depo_klasoru, depo)
            if not os.path.isdir(d):
                if "gizli" not in tur:
                    gerek("klon", False, "depo klonlanamadı: içi denetlenemedi")
                continue
            var = lambda *p: os.path.exists(os.path.join(d, *p))
            gerek("security", var("SECURITY.md") or var(".github", "SECURITY.md"), "SECURITY.md yok")
            gerek("durum", var("DURUM.md"), "DURUM.md yok")
            gerek("dependabot", var(".github", "dependabot.yml"), "dependabot.yml yok")
            if depo != "ysfdurak.com":
                # 24 Aralık 2026: ortak kurallar yalnız haftalık, birleştikten sonra koşuyordu; PR'da koşturan çağıran iş akışı
                gerek("kurallar", portfoy_kurallari(d), "PR'da ortak kurallar koşmuyor: .github/workflows/portfoy-kurallari.yml "
                      "(çağıran örneği ysfdurak.com/.github/workflows/portfoy-kurallari.yml başında)")
            if (b.get("kurum") or {}).get("durum") == "hazir":
                # Rehber kökte, kurulum/ ya da docs/ altında olabilir (Sorgu Haritası docs/KURULUM.md kullanır).
                kurulum = [f for k in ("", "kurulum", "docs") if os.path.isdir(os.path.join(d, k))
                           for f in os.listdir(os.path.join(d, k)) if f.upper().startswith("KURULUM")]
                gerek("kurum", bool(kurulum), "kurum kiti 'hazır' yazıyor ama KURULUM.md yok")
            if b.get("ajan") == "depo":
                gerek("ajan", var("tests", "yuk", "senaryo.py"), "ajan 'depo' denmiş ama tests/yuk/senaryo.py yok")
            elif (b.get("ajan") or "").startswith("depo:"):
                gerek("ajan", var(*b["ajan"][5:].split("/")), f"ajan yolu yok: {b['ajan'][5:]}")
            for y in b.get("yuk", []):
                if y.startswith("depo:"):
                    gerek("yuk", var(*y[5:].split("/")), f"yük tanımı yok: {y[5:]}")
            if arayuzlu:
                # 21 Aralık 2026'ya kadar yalnız listeleniyordu; 14 projede "ekran testi ayarı yok" hatası korumasız kaldı.
                gerek("ekran", bool(ekran_yolu(d)), "ortak ekran testi yok (tests/ekran/ekran.json, sablonlar/ekran-testleri): "
                      "ekle ya da envanterde gerekçe ve bitiş tarihiyle muaf tut")

    if depo_klasoru:   # 22 Aralık 2026'ya kadar yalnız listeleniyordu; 19 depo haftalık hoyrat testi olmadan kalmıştı
        for depo in hoyratsiz(envanter, depo_klasoru):
            bul(depo, "hoyrat", "haftalık hoyrat kullanıcı testi yok (.github/workflows/hoyrat.yml, sablonlar/ekran-testleri/README.md): ekle ya da "
                "envanterde 'hoyrat' muafiyetini gerekçesiyle yaz")

    if hesap is not None:
        for depo in sorted(set(hesap) - set(envanter)):
            bul(depo, "envanter", "hesapta var ama envanterde yok: hiçbir taramaya girmiyor (araclar/portfoy/envanter.json)")
    for depo in sorted(depolar_txt - set(envanter)) if tum_envanter else []:
        bul(depo, "envanter", "güvenlik listesinde var ama envanterde yok")
    return bulgular


def portfoy_kurallari(d):
    """Depoda ortak portföy kurallarını (ysfdurak.com portfoy-kurallari.yml) PR'da çağıran bir iş akışı var mı?"""
    k = os.path.join(d, ".github", "workflows")
    return os.path.isdir(k) and any("portfoy-kurallari.yml" in open(os.path.join(k, f), encoding="utf-8", errors="ignore").read()
                                    for f in os.listdir(k) if f.endswith((".yml", ".yaml")))


def ekran_yolu(d):
    """Deponun ekran testi ayarı (…/ekran/ekran.json). Yol depoya göre değişir: tests/ekran (çoğu), test/ekran (Sırdaş),
    testler/ekran (Ünite), Web/tests/ekran (Zaman Etüdü), python/tests/ekran (Bütçe). Üç düzeye kadar aranır."""
    for kok, klasorler, dosyalar in os.walk(d):
        derinlik = os.path.relpath(kok, d).count(os.sep) + (0 if kok == d else 1)
        klasorler[:] = [k for k in klasorler if k not in ("node_modules", ".git", "dist", ".venv") and derinlik < 3]
        if os.path.basename(kok) == "ekran" and "ekran.json" in dosyalar:
            return os.path.relpath(os.path.join(kok, "ekran.json"), d)
    return None


def ekran_testsiz(envanter, depo_klasoru):
    """Ortak ekran testleri (sablonlar/ekran-testleri) olmayan, muaf da tutulmamış arayüzlü depolar. 21 Aralık 2026'dan beri
    denetle() bunu bulgu sayar (çıkış 1); bu liste rapordaki özet içindir."""
    return [d for d, b in envanter.items() if set(b.get("tur", [])) & {"statik", "worker", "vps"} and "ekran" not in b.get("muaf", {})
            and os.path.isdir(os.path.join(depo_klasoru, d)) and not ekran_yolu(os.path.join(depo_klasoru, d))]


def hoyratsiz(envanter, depo_klasoru):
    """Haftalık hoyrat kullanıcı testi (sablonlar/ekran-testleri/hoyrat.py) girmemiş arayüzlü depolar. 22 Aralık 2026'dan beri denetle() bunu bulgu sayar."""
    return [d for d, b in envanter.items() if set(b.get("tur", [])) & {"statik", "worker", "vps"} and not {"ekran", "hoyrat"} & set(b.get("muaf", {}))
            and os.path.isdir(os.path.join(depo_klasoru, d)) and not os.path.exists(os.path.join(depo_klasoru, d, ".github", "workflows", "hoyrat.yml"))]


def bozmasiz(envanter, depo_klasoru):
    """Bozma testi (araclar/bozma: kuralı bilerek boz, test kırmızı oluyor mu) girmemiş uygulama depoları; yalnız listelenir.
    Neden (31 Aralık 2026): Emanet'in 506 testi yeşildi, 50 kuralın 19'u bozulunca hiçbiri kırmızı olmadı; Pusula'da oran daha yüksek
    çıktı. Projelere kural listesi yazılarak sırayla giriyor, bitince denetle() içine alınır. Kural listesi (tests/bozma.json) tek
    başına yetmez: haftalık çağıran iş akışı (.github/workflows/bozma.yml) da olmalı."""
    return [d for d, b in envanter.items() if set(b.get("tur", [])) & {"statik", "worker", "vps", "masaustu"} and "bozma" not in b.get("muaf", {})
            and os.path.isdir(os.path.join(depo_klasoru, d))
            and not all(os.path.exists(os.path.join(depo_klasoru, d, *y)) for y in (("tests", "bozma.json"), (".github", "workflows", "bozma.yml")))]


def senaryo_dumansiz(envanter, depo_klasoru):
    """Yük senaryosu (tests/yuk/senaryo.py) olup senaryo duman testi (tests/yuk/senaryo_duman.py, ortak şablon
    sablonlar/kurum-paketi/yuk/senaryo_duman.py) olmayan depolar; yalnız listelenir. Neden (19 Aralık 2026): uygulama
    değişip senaryo eski kalınca gece testi sessizce boşalıyor, ajan her gece 30 sn takılıyordu (Arıza Defteri, Nabız,
    Emanet). Duman testi bu kırılmayı PR'da yakalar; projelere sırayla giriyor, bitince denetle() içine alınmalı."""
    return [d for d in envanter if os.path.isdir(os.path.join(depo_klasoru, d))
            and os.path.exists(os.path.join(depo_klasoru, d, "tests", "yuk", "senaryo.py"))
            and not os.path.exists(os.path.join(depo_klasoru, d, "tests", "yuk", "senaryo_duman.py"))]


def rol_ekransiz(envanter, depo_klasoru):
    """Yük senaryosunda birden çok rol (ROLLER) olup rol × ekran okuma testi (tests/yuk/rol_ekran.py, ortak şablon
    sablonlar/kurum-paketi/yuk/rol_ekran.py) olmayan depolar; yalnız listelenir. Neden (25 Aralık 2026): Nabız kurumda PIN'siz
    şefin Özet ekranı her açılışta 403 alıyordu; senaryo duman testi yalnız senaryonun gezdiği ekranlara baktığı için PR'da
    görünmedi, gece ajanı buldu. Test her rolle bütün ekranları açar; projelere sırayla giriyor."""
    import re
    def cok_rollu(yol):
        m = re.search(r"^ROLLER\s*=\s*\{([^}]*)\}", open(yol, encoding="utf-8").read(), re.M)
        return bool(m) and m.group(1).count(":") >= 2
    return [d for d in envanter if os.path.isdir(os.path.join(depo_klasoru, d))
            and os.path.exists(os.path.join(depo_klasoru, d, "tests", "yuk", "senaryo.py"))
            and cok_rollu(os.path.join(depo_klasoru, d, "tests", "yuk", "senaryo.py"))
            and not os.path.exists(os.path.join(depo_klasoru, d, "tests", "yuk", "rol_ekran.py"))]


def kurum_kipi_prsiz(envanter, depo_klasoru):
    """Kurum kiti 'hazır' sunuculu (vps/worker) depolarda kurum kipi PR'da denenmiyor mu; (depo, neden) listesi, yalnız
    listelenir. Kurum kipi senaryoda YUK_* ortam değişkeniyle açılır (giriş parolası, PIN, QR kodu); iş akışlarından biri
    o değişkeni vermiyorsa senaryo duman ve rol × ekran testleri yalnız demo kipini dener. Neden (25 Aralık 2026): Kalkan ve
    Zimmet gece ortak yük testinde kurum kipinde de koşuyordu ama PR yalnız demoyu deniyordu; Pusula, Diyalog, Termin, Nabız
    Analiz, Arıza Defteri ve Destek'te kurum kipi yalnız sürümde ağsız açılışla (/healthz ve / 200) denendi. Kurumda bozulan
    giriş, rol ekranı ya da QR akışı ilk kez gecede ya da kurumda görülürdü. Projelere sırayla giriyor; bitince denetle()."""
    import re
    sonuc = []
    for d, b in envanter.items():
        senaryo = os.path.join(depo_klasoru, d, "tests", "yuk", "senaryo.py")
        if not ({"vps", "worker"} & set(b.get("tur", [])) and (b.get("kurum") or {}).get("durum") == "hazir"
                and os.path.exists(senaryo)):
            continue
        adlar = set(re.findall(r"environ(?:\.get\(|\[)\s*[\"'](YUK_[A-Z0-9_]+)", open(senaryo, encoding="utf-8").read()))
        if not adlar:
            sonuc.append((d, "senaryo kurum kipini bilmiyor (YUK_* ortam değişkeni okumuyor): PR'da yalnız demo deneniyor"))
            continue
        klasor = os.path.join(depo_klasoru, d, ".github", "workflows")
        akis = "".join(open(os.path.join(klasor, f), encoding="utf-8").read() for f in sorted(os.listdir(klasor))
                       if f.endswith((".yml", ".yaml"))) if os.path.isdir(klasor) else ""
        if not any(a in akis for a in adlar):
            sonuc.append((d, f"senaryo kurum kipini biliyor ama hiçbir iş akışı {', '.join(sorted(adlar))} vermiyor: PR'da yalnız demo deneniyor"))
    return sonuc


SORGU_BUTCESI_TESTI = re.compile(r"(sorgu-butcesi\.(test|integration)\.[cm]?[jt]s|test_sorgu_butcesi\.py)")


def sorgu_butcesi_testi(d):
    """Depoda sorgu bütçesi testi (sablonlar/sorgu-butcesi) var mı? tests/, test/ ya da alt projede (ör. sunucu/olcum/test) dört düzeye kadar."""
    for kok, klasorler, dosyalar in os.walk(d):
        derinlik = 0 if kok == d else os.path.relpath(kok, d).count(os.sep) + 1
        klasorler[:] = [k for k in klasorler if k not in ("node_modules", ".git", "dist", ".venv", "vendor") and derinlik < 4]
        if any(SORGU_BUTCESI_TESTI.fullmatch(f) for f in dosyalar):
            return True
    return False


def sorgu_butcesiz(envanter, depo_klasoru):
    """Sorgu bütçesi testi olmayan sunucu (vps) projeleri; yalnız listelenir. Neden (25 Aralık 2026): Zimmet'te satır başına
    sorgu (N+1) PR testlerinden geçip gece yük testinde p95'i 11 → 433 ms yaptı; Kalkan'da pano 165 → 781, Destek'te okuma
    120 → 1643 sorgu çıktı. Gece testi gürültülüdür ve birleştikten sonra koşar; sorgu sayısını iki veri büyüklüğünde sayan test
    (sablonlar/sorgu-butcesi) aynı sınıfı PR'da yakalar. SQL'i olmayan sunucu envanterde "sorgu-butcesi" muafiyetiyle (gerekçe) çıkar."""
    return [d for d, b in envanter.items() if "vps" in b.get("tur", []) and "sorgu-butcesi" not in b.get("muaf", {})
            and os.path.isdir(os.path.join(depo_klasoru, d)) and not sorgu_butcesi_testi(os.path.join(depo_klasoru, d))]


def zamansiz(envanter, depo_klasoru):
    """Ekran testi ayarı olup zaman matrisi (…/ekran/zaman_matrisi.py, ortak şablon sablonlar/ekran-testleri/zaman_matrisi.py)
    girmemiş ya da ayarında `"yok": {"zaman": …}` gerekçesi olmayan depolar; yalnız listelenir. Neden (25 Aralık 2026): PR testleri
    sabit saatte ve dolu veriyle koşuyor, kullanıcı ve gece testi gerçek saatte: Kıvılcım'ın günün karışımı 60 günün 30'unda,
    Arıza Defteri'nin "son 24 saat" panosu kayıpsız günde bozuldu, ikisi de PR'da görünmedi. Projelere sırayla giriyor."""
    out = []
    for d in envanter:
        kok = os.path.join(depo_klasoru, d)
        e = os.path.isdir(kok) and ekran_yolu(kok)
        if not e:
            continue
        try:
            yok = json.load(open(os.path.join(kok, e), encoding="utf-8")).get("yok", {})
        except (OSError, ValueError):
            yok = {}
        sablon = os.path.exists(os.path.join(kok, "sablonlar", "ekran-testleri", "zaman_matrisi.py"))   # site şablondan koşar
        if "zaman" not in yok and not sablon and not os.path.exists(os.path.join(kok, os.path.dirname(e), "zaman_matrisi.py")):
            out.append(d)
    return out


def gercek_verisiz(envanter, klasor=None):
    """Gerçek veriyle sınama kaydı olmayan depolar (docs/GERCEK_VERI.md). Henüz bulgu değil, bekleyen listesi."""
    klasor = klasor or os.path.join(KOK, "on-test", "gercek-veri")
    return [d for d, v in envanter.items()
            if not {"gizli", "belge"} & set(v["tur"]) and not d.startswith("ysfdurak.")
            and not os.path.isfile(os.path.join(klasor, d + ".md"))]


def main():
    env = oku_json("araclar/portfoy/envanter.json")["depolar"]
    hesap_yol = secenek("hesap")
    hesap = [x.strip() for x in open(hesap_yol, encoding="utf-8") if x.strip()] if hesap_yol else None
    bulgular = denetle(env, secenek("depolar"), hesap)
    print("# Portföy kapsam denetimi\n")
    print(f"Envanter: {len(env)} depo. Hesap listesi: {'verildi' if hesap is not None else 'verilmedi (yalnız envanter)'}. "
          f"Depo içi: {'denetlendi' if secenek('depolar') else 'denetlenmedi'}.\n")
    print(f"Gerçek veriyle sınama bekleyen: {', '.join(gercek_verisiz(env)) or 'yok'}.\n")
    if secenek("depolar"):
        print(f"Hoyrat testi (hoyrat.yml) bekleyen: {', '.join(hoyratsiz(env, secenek('depolar'))) or 'yok'}.\n")
        print(f"Bozma testi (bozma.yml, tests/bozma.json) bekleyen: {', '.join(bozmasiz(env, secenek('depolar'))) or 'yok'}.\n")
        print(f"Yük senaryosu duman testi (tests/yuk/senaryo_duman.py) bekleyen: {', '.join(senaryo_dumansiz(env, secenek('depolar'))) or 'yok'}.\n")
        print(f"Rol × ekran okuma testi (tests/yuk/rol_ekran.py) bekleyen: {', '.join(rol_ekransiz(env, secenek('depolar'))) or 'yok'}.\n")
        kurumsuz = kurum_kipi_prsiz(env, secenek('depolar'))
        print(f"Kurum kipi PR'da (senaryo duman ve rol × ekran, kurum girişiyle) bekleyen: {', '.join(d for d, _ in kurumsuz) or 'yok'}.")
        for d, neden in kurumsuz:
            print(f"  - {d}: {neden}")
        print()
        print(f"Sorgu bütçesi testi (sablonlar/sorgu-butcesi) olmayan sunucu projesi: {', '.join(sorgu_butcesiz(env, secenek('depolar'))) or 'yok'}.\n")
        print(f"Zaman matrisi testi (…/ekran/zaman_matrisi.py) olmayan depolar: {', '.join(zamansiz(env, secenek('depolar'))) or 'yok'}.\n")
    if not bulgular:
        print("Tam kapsam: her depo türüne uyan her taramada.")
        return 0
    for depo, tarama, ne in bulgular:
        print(f"- **{depo}** [{tarama}] {ne}")
    print(f"\nToplam {len(bulgular)} eksik.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
