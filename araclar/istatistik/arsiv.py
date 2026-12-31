#!/usr/bin/env python3
"""GitHub istatistik arşivi ve organik kullanım tahmini (Aralık 2026).

Neden: GitHub ziyaret ve klon sayılarını yalnız 14 gün, paket indirmelerinin günlük dökümünü 30 gün gösterir;
sonrası kaybolur. Ayrıca sayaçların bir kısmını kendimiz şişiririz: CI her çalışmada depoyu klonlar, Cloudflare
Workers Builds her push'ta klonlar, haftalık ghcr denetimi imaj manifestini çekerek paket indirmesi sayılır
(14 Aralık 2026'ya kadar Termin ve Pusula'nın 2'şer indirmesinin ikisi de bizdendi). Bu araç her gün:

  1. Hesabın açık depolarının ziyaret/klon (günlük), yönlendiren siteler, popüler sayfalar, yıldız, çatal,
     Release dosyası indirmeleri ve ghcr paket indirmelerini (günlük, sayfadan) toplar,
  2. aynı gün bizim ürettiğimiz trafiği sayar: Actions işleri, Workers Builds, ghcr denetim çalışmaları,
     kendi-indirmeler.json'daki elle yazılmış kayıtlar,
  3. arşive ekler (eski günler korunur, açık pencere günleri güncellenir) ve RAPOR.md'yi yazar:
     toplam / bizden / organik.

Çalıştırma (istatistik deposunun iş akışı, sablonlar/istatistik/arsiv.yml):
  GH_TRAFIK=<ince ayarlı jeton> python3 arsiv.py --veri veri --kendi kendi-indirmeler.json --rapor RAPOR.md
Jeton izinleri (salt okunur): Administration (trafik uçları bunu ister), Actions, Metadata; bütün açık depolar.
Ağ yok, test: python3 -m unittest araclar/istatistik/test_arsiv.py
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

KULLANICI = "ysfdurak"
API = "https://api.github.com"
WEB = "https://github.com"
SURUM = 1


# ---------------------------------------------------------------- sayfa çözümleme (ağsız, testli)

def paket_sayfasi_coz(metin):
    """ghcr paket sayfası → {"toplam": int|None, "gunluk": {"YYYY-MM-DD": n}}.
    Toplam `<h3 title="N">` içinde tam sayı olarak durur (ekranda 1.2k yazsa da başlıkta tam değer var).
    Son 30 günün dökümü küçük çubuk grafikte `data-date` + `data-merge-count` olarak gelir."""
    toplam = None
    m = re.search(r"Total downloads\s*</span>\s*<h3[^>]*\btitle=\"([\d,\.]+)\"", metin)
    if m:
        toplam = int(re.sub(r"[^\d]", "", m.group(1)))
    gunluk = {}
    for etiket in re.findall(r"<rect\b[^>]*>", metin):
        t = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', etiket)
        s = re.search(r'data-merge-count="(\d+)"', etiket)
        if t and s:
            gunluk[t.group(1)] = int(s.group(1))
    return {"toplam": toplam, "gunluk": gunluk}


def paket_listesi_coz(metin, kullanici=KULLANICI):
    """Profilin Packages sekmesi → kap paketi adları (sırası korunur, tekrar yok)."""
    adlar = []
    for ad in re.findall(rf"/users/{re.escape(kullanici)}/packages/container/package/([A-Za-z0-9_.-]+)", metin):
        ad = html.unescape(ad)
        if ad not in adlar:
            adlar.append(ad)
    return adlar


# ---------------------------------------------------------------- ağ

def sinir_beklemesi(kod, basliklar, simdi):
    """403/429 bir API sınırıysa sıfırlanmaya kalan saniye, değilse None (izin hatası beklemekle geçmez)."""
    if kod not in (403, 429) or basliklar is None:
        return None
    if basliklar.get("Retry-After"):
        return max(1.0, float(basliklar["Retry-After"]))
    if basliklar.get("X-RateLimit-Remaining") == "0" and basliklar.get("X-RateLimit-Reset"):
        return max(1.0, float(basliklar["X-RateLimit-Reset"]) - simdi + 2)
    return None


class Ag:
    """GitHub REST ve web sayfaları. Hata ayıklamak kolay olsun diye yalnız urllib."""

    def __init__(self, jeton, bekle=0.05, en_cok_bekle=1500):
        # 1500 sn: saatlik sınır en geç bu kadar sonra sıfırlanır; 45 dakikalık iş süresine sığar (15 dk'lık eski
        # sınır, kota 20+ dk sonra açılacakken işi boşuna düşürüyordu; 22 Aralık 2026).
        self.jeton = jeton
        self.bekle = bekle
        self.en_cok_bekle = en_cok_bekle
        self.istek = 0

    def _iste(self, url, json_mu=True):
        basliklar = {"User-Agent": "ysfdurak-istatistik"}
        if json_mu:
            basliklar.update({"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"})
            if self.jeton:
                basliklar["Authorization"] = f"Bearer {self.jeton}"
        for deneme in range(3):
            self.istek += 1
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=basliklar), timeout=30) as y:
                    govde = y.read().decode("utf-8")
                    time.sleep(self.bekle)
                    return (json.loads(govde) if json_mu else govde), y.headers.get("Link", "")
            except urllib.error.HTTPError as e:
                if e.code in (502, 503, 504) and deneme < 2:
                    time.sleep(3 * (deneme + 1))
                    continue
                e.mesaj = hata_mesaji(e)
                bekle = sinir_beklemesi(e.code, e.headers, time.time())
                if bekle is not None and bekle <= self.en_cok_bekle and deneme < 2:  # saatlik sınır: sıfırlanana dek
                    print(f"API sınırı doldu, {int(bekle)} sn bekleniyor", file=sys.stderr)
                    time.sleep(bekle)
                    continue
                raise

    def api(self, yol):
        return self._iste(API + yol)[0]

    def api_hepsi(self, yol, anahtar=None):
        """Sayfalı uçları sonuna kadar okur (Link: rel="next")."""
        url, sonuc = API + yol, []
        while url:
            veri, link = self._iste(url)
            sonuc.extend(veri[anahtar] if anahtar else veri)
            m = re.search(r'<([^>]+)>;\s*rel="next"', link or "")
            url = m.group(1) if m else None
        return sonuc

    def sayfa(self, yol):
        return self._iste(WEB + yol, json_mu=False)[0]


# ---------------------------------------------------------------- toplama

def hata_mesaji(e):
    """GitHub'ın 403/404 gövdesindeki iletiyi kısaca ekler: izin eksiği ile sınır aşımını ayırt etmek için."""
    try:
        govde = e.read().decode("utf-8", "replace")
        mesaj = json.loads(govde).get("message", "") if govde.strip().startswith("{") else govde
    except Exception:  # gövde okunamazsa yalnız kod kalır
        return ""
    mesaj = " ".join(str(mesaj).split())[:80]
    return f" ({mesaj})" if mesaj else ""


def gun(zaman):
    return zaman[:10]


def depo_topla(ag, depo, bugun, gunler):
    """Tek depo: GitHub'ın verdiği her şey + o günlerde bizim ürettiğimiz klonlar."""
    tam = f"{KULLANICI}/{depo['name']}"
    k = {"yildiz": depo.get("stargazers_count", 0), "catal": depo.get("forks_count", 0),
         "izleyen": depo.get("subscribers_count", depo.get("watchers_count", 0)),
         "acik_konu": depo.get("open_issues_count", 0)}
    hatalar = []

    def dene(ad, f, varsayilan):
        try:
            return f()
        except urllib.error.HTTPError as e:  # bir uç kapalıysa öbürleri yine toplanır, rapora yazılır
            hatalar.append(f"{ad}: HTTP {e.code}{getattr(e, 'mesaj', None) or hata_mesaji(e)}")
            return varsayilan

    g = dene("ziyaret", lambda: ag.api(f"/repos/{tam}/traffic/views"), {"views": []})
    c = dene("klon", lambda: ag.api(f"/repos/{tam}/traffic/clones"), {"clones": []})
    k["ziyaret"] = {gun(x["timestamp"]): {"sayi": x["count"], "tekil": x["uniques"]} for x in g.get("views", [])}
    k["klon"] = {gun(x["timestamp"]): {"sayi": x["count"], "tekil": x["uniques"]} for x in c.get("clones", [])}
    k["yonlendiren"] = dene("yönlendiren", lambda: ag.api(f"/repos/{tam}/traffic/popular/referrers"), [])
    k["sayfalar"] = [{"yol": x["path"], "sayi": x["count"], "tekil": x["uniques"]}
                     for x in dene("sayfa", lambda: ag.api(f"/repos/{tam}/traffic/popular/paths"), [])]
    k["release"] = {}
    for r in dene("release", lambda: ag.api_hepsi(f"/repos/{tam}/releases?per_page=100"), []):
        for a in r.get("assets", []):
            k["release"][f"{r['tag_name']}/{a['name']}"] = a.get("download_count", 0)

    # Bizim klonlarımız: Actions işleri (her iş en az bir checkout) + Workers Builds (her push'ta klonlar).
    # İkisi de commit'in check-runs listesinden sayılır: koşu başına "işler" çağrısı yoğun CI gününde saatlik
    # 5.000 isteği tüketip arşivi düşürüyordu (22 Aralık 2026). Commit başına bir istek, iki gün için bir kez.
    otomatik, kosu_onbellek = {}, {}
    for t in gunler:
        calismalar = dene("actions", lambda: ag.api_hepsi(f"/repos/{tam}/actions/runs?created={t}&per_page=100",
                                                         "workflow_runs"), [])
        isler = workers = 0
        for sha in sorted({r["head_sha"] for r in calismalar}):
            if sha not in kosu_onbellek:
                kosu_onbellek[sha] = dene("check-runs", lambda: ag.api_hepsi(
                    f"/repos/{tam}/commits/{sha}/check-runs?filter=all&per_page=100", "check_runs"), [])
            for x in kosu_onbellek[sha]:
                if gun(x.get("started_at") or t) != t:
                    continue
                if (x.get("app") or {}).get("slug") == "github-actions":
                    isler += x.get("conclusion") != "skipped"  # atlanan iş checkout yapmaz
                elif x.get("name", "").startswith("Workers Builds"):
                    workers += 1
        otomatik[t] = {"actions_is": isler, "workers": workers}
    k["otomatik"] = otomatik
    if hatalar:
        k["hatalar"] = hatalar
    return k


def paketleri_topla(ag):
    adlar, sayfa_no = [], 1
    while sayfa_no <= 10:
        yeni = [a for a in paket_listesi_coz(ag.sayfa(f"/{KULLANICI}?tab=packages&page={sayfa_no}")) if a not in adlar]
        if not yeni:
            break
        adlar += yeni
        sayfa_no += 1
    return {ad: paket_sayfasi_coz(ag.sayfa(f"/users/{KULLANICI}/packages/container/package/{ad}")) for ad in adlar}


def denetim_calismalari(ag, kurallar, gunler):
    """kendi-indirmeler.json'daki "is_akisi" kuralları: o iş akışının her çalışması her pakete N indirme yazar."""
    sonuc = {}
    for kural in kurallar:
        depo, akis = kural["is_akisi"].split(":")
        for t in gunler:
            if kural.get("bitis") and t > kural["bitis"]:
                continue
            n = len(ag.api_hepsi(f"/repos/{KULLANICI}/{depo}/actions/workflows/{akis}/runs?created={t}&per_page=100",
                                 "workflow_runs"))
            if n:
                sonuc.setdefault(t, 0)
                sonuc[t] += n * kural.get("calisma_basina", 1)
    return sonuc


def depolari_topla(ag, depolar, bugun, gunler, es_zamanli=6):
    """Depolar birbirinden bağımsız: altı iş parçacığıyla toplanır. Sırayla toplamak 33 depoda ~30 dakika
    sürüp iş akışının süre sınırına dayanıyordu (19 Aralık 2026). Saatlik API sınırı (5000) bunun çok üstünde."""
    from concurrent.futures import ThreadPoolExecutor
    sirali = sorted(depolar, key=lambda d: d["name"])
    with ThreadPoolExecutor(max_workers=es_zamanli) as havuz:
        sonuclar = list(havuz.map(lambda d: depo_topla(ag, d, bugun, gunler), sirali))
    return {d["name"]: k for d, k in zip(sirali, sonuclar)}


PAKET_PENCERE = 30  # ghcr paket sayfası son 30 günün dökümünü verir


def topla(ag, bugun, kendi):
    gunler = [(dt.date.fromisoformat(bugun) - dt.timedelta(days=i)).isoformat() for i in range(2)]  # dün + bugün
    # Denetim kuralı paketin bütün 30 günlük dökümüne uygulanır, yalnız dün + bugüne değil: arşiv 18 Aralık'ta
    # başladığı için 9 Aralık'taki iki ghcr denetim çalışmasının yazdığı indirmeler organik sayılıyordu (19 Aralık 2026).
    paket_gunleri = [(dt.date.fromisoformat(bugun) - dt.timedelta(days=i)).isoformat() for i in range(PAKET_PENCERE)]
    depolar = [d for d in ag.api_hepsi(f"/users/{KULLANICI}/repos?type=owner&per_page=100")
               if not d.get("private") and not d.get("fork") and not d.get("archived")]
    return {
        "surum": SURUM, "tarih": bugun,
        "toplandi": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "depolar": depolari_topla(ag, depolar, bugun, gunler),
        "paketler": paketleri_topla(ag),
        "paket_denetimi": denetim_calismalari(ag, kendi.get("kurallar", []), paket_gunleri),
    }


# ---------------------------------------------------------------- arşiv (saf)

def birlestir(arsiv, anlik):
    """Günlük değerler güne göre üzerine yazılır (GitHub bugünü gün içinde günceller); eski günler korunur.
    Birikimli değerler (yıldız, Release, paket toplamı) o günün anlık görüntüsü olarak saklanır."""
    a = arsiv or {"surum": SURUM, "depolar": {}, "paketler": {}, "paket_denetimi": {}, "anlik": {}}
    t = anlik["tarih"]
    for ad, k in anlik["depolar"].items():
        d = a["depolar"].setdefault(ad, {"ziyaret": {}, "klon": {}, "otomatik": {}})
        for alan in ("ziyaret", "klon", "otomatik"):
            d.setdefault(alan, {}).update(k.get(alan, {}))
        a["anlik"].setdefault(t, {})[ad] = {x: k.get(x) for x in
                                           ("yildiz", "catal", "izleyen", "acik_konu", "release", "yonlendiren",
                                            "sayfalar")}
    for ad, p in anlik["paketler"].items():
        d = a["paketler"].setdefault(ad, {"gunluk": {}, "toplam": {}})
        d["gunluk"].update(p["gunluk"])
        if p["toplam"] is not None:
            d["toplam"][t] = p["toplam"]
    a.setdefault("paket_denetimi", {}).update(anlik.get("paket_denetimi", {}))
    if anlik.get("toplandi"):
        a.setdefault("toplama", {})[t] = anlik["toplandi"]
    return a


def github_mi(alan):
    """Yönlendiren GitHub'ın kendisi mi? Alan adı tam eşleşir; "github.com.ornek.net" GitHub sayılmaz."""
    alan = (alan or "").strip().lower().rstrip(".")
    return alan == "github.com" or alan.endswith(".github.com")


def kendi_sayilari(kendi):
    """Elle yazılmış kayıtlar → {("paket"|"release"|"klon", hedef, gün): adet}."""
    s = {}
    for k in kendi.get("kayitlar", []):
        anahtar = (k["tur"], k["hedef"], k["tarih"])
        s[anahtar] = s.get(anahtar, 0) + k["adet"]
    return s


TOPLU_PAKET_ORANI = 0.5  # bir günde paketlerin en az yarısı (ve en az 3'ü) indirildiyse portföy geneli bir iş
TOPLU_PAKET_EN_AZ = 3


def toplu_paket_gunleri(kalan):
    """{paket: {gün: bizden düşülmüş indirme}} → toplu günlerin kümesi.
    Bir kullanıcı bir ürünü çeker; aynı gün paketlerin yarısından çoğu birden indiriliyorsa bu bizim (ya da bir
    tarayıcının) bütün imajları toplu çekmesidir ve o günün bütün indirmeleri toplu sayılır. İlk sürüm (19 Aralık)
    yalnız en küçük sayıyı düşüyordu: 8 Aralık'ta 11 paket 1–2 kez indirilmişti, 2 olan her pakette 1 "organik" kaldı
    (paket organiğinin 25'ten 9'u). Aynı gün o pakette ayrıca gerçek bir kullanıcının da çekmesi olasılığı düşük;
    organik sayı bilerek alt sınıra yakın tutulur (20 Aralık 2026). Kaynağı bilinmediği için "bizden" değil ayrı sütundur."""
    toplam_paket = len(kalan)
    gunler = {}
    for g in kalan.values():
        for t, n in g.items():
            if n > 0:
                gunler.setdefault(t, []).append(n)
    esik = max(TOPLU_PAKET_EN_AZ, TOPLU_PAKET_ORANI * toplam_paket)
    return {t for t, ns in gunler.items() if len(ns) >= esik}


TEK_DOSYA_SURUM_EN_AZ = 3  # iki kayıt arasında en az üç ayrı tek dosyalı sürüm indiyse tarama


def tek_dosya_taramasi(gecmis):
    """Tek dosyalı sürümlerde tarayıcı izi: {"<etiket>/<dosya>": toplu adet}.
    gecmis: aynı deponun Release sayaçları, eskiden yeniye [{"<etiket>/<dosya>": sayı}, ...].
    Kullanıcı son sürümü (en çok bir önceki ile birlikte) indirir. İki arşiv kaydı arasında en az üç ayrı sürümün
    dosyası birden inmişse bu bütün sürümleri dolaşan bir tarayıcıdır: her sürümde ortak olan en küçük artış toplu
    sayılır, fazlası organik kalır. Sürümün içindeki örüntü (SHA256SUMS ile birlikte inme) tek dosyada görülemediği
    için 22–24 Aralık 2026'da Video Zaman Etüdü'nün dört eski sürümünün zip'i organik yazıldı. İlk kayıttan önceki
    indirmeler karşılaştırılamaz, dokunulmaz. Sürümün ilk indirmesi burada sayılmaz: onu toplu_release her tek dosyalı
    sürümden zaten düşer, aynı indirme iki kez düşülmesin (31 Aralık 2026)."""
    toplu = {}
    for once, sonra in zip(gecmis, gecmis[1:]):
        etiketler = {}
        for anahtar in sonra:
            etiketler.setdefault(anahtar.partition("/")[0], []).append(anahtar)
        artis = {ds[0]: sonra[ds[0]] - once.get(ds[0], 0) for ds in etiketler.values() if len(ds) == 1}
        artan = {a: n for a, n in artis.items() if n > 0}
        if len(artan) >= TEK_DOSYA_SURUM_EN_AZ:
            ortak = min(artan.values())
            for a in artan:
                fazla = ortak if once.get(a, 0) else ortak - 1
                if fazla:
                    toplu[a] = toplu.get(a, 0) + fazla
    return toplu


PORTFOY_TARAMA_EN_AZ = 5  # iki kayıt arasında aynı tür dosya en az beş ayrı depoda fazladan indiyse tarama


def dosya_turu(dosya):
    """"kesit-sql-2026.12.22-web.zip" → "web.zip": sürüm paketlerinin son parçası; tanınmayan dosyada None."""
    for tur in ("web.zip", "kaynak.zip", "kurulum-kiti.zip"):
        if dosya.endswith("-" + tur):
            return tur
    return None


def etiket_toplu(dosyalar):
    """Bir sürümün {dosya: adet} sayılarında her dosyada ortak olan (toplu) adet."""
    ns = list(dosyalar.values())
    if len(ns) < 2:
        return 0
    inen = [n for n in ns if n > 0]
    # Hiç inmemiş bir dosya (büyük imaj, örnek Caddyfile) örüntüyü bozmasın: SHA256SUMS dahil en az üç dosya
    # indiyse inenlerin en küçüğü toplu sayılır (Aday Atölyesi v0.25.0: altı dosyanın beşi 1, biri 0; 22 Aralık 2026).
    if min(ns) == 0 and len(inen) >= 3 and any(d.upper().startswith("SHA256SUMS") and n for d, n in dosyalar.items()):
        return min(inen)
    return min(ns)


def portfoy_taramasi(arsiv, elle):
    """Depolar arası iz: {depo: {"<etiket>/<dosya>": toplu adet}}.
    Bir kullanıcı bir iki ürünü indirir. İki arşiv kaydı arasında aynı tür dosya (web.zip gibi) en az beş ayrı depoda
    birden fazladan inmişse bu bütün depoları dolaşan bir iştir (22 Aralık 2026: on depoda aynı gün birer web.zip).
    Paketlerdeki toplu_paket_gunleri'nin Release karşılığı. İlk kayıttan öncesi karşılaştırılamaz, dokunulmaz."""
    gunler = sorted(arsiv.get("anlik", {}))
    sonuc = {}
    for g0, g1 in zip(gunler, gunler[1:]):
        biz = {}  # yalnız bu iki kayıt arasındaki kendi indirmelerimiz; başka günün kaydı bu günün artışını silmesin
        for (tur, hedef, gun_), n in elle.items():
            if tur == "release" and g0 < gun_ <= g1:
                biz[hedef] = biz.get(hedef, 0) + n
        turler = {}
        for depo, a in arsiv["anlik"][g1].items():
            eski = arsiv["anlik"][g0].get(depo)
            if eski is None:  # depo o gün ilk kez görüldü: artış değil, birikmiş sayı
                continue
            once, etiketler = eski.get("release") or {}, {}
            for anahtar, n in (a.get("release") or {}).items():
                etiket, _, dosya = anahtar.partition("/")
                artis = max(0, n - once.get(anahtar, 0) - biz.get(f"{depo}/{anahtar}", 0))
                etiketler.setdefault(etiket, {})[dosya] = artis
            for etiket, ds in etiketler.items():
                ortak = etiket_toplu(ds)
                for dosya, n in ds.items():
                    if n > ortak and dosya_turu(dosya):
                        turler.setdefault(dosya_turu(dosya), []).append((depo, f"{etiket}/{dosya}", n - ortak))
        for izler in turler.values():
            if len({depo for depo, _, _ in izler}) >= PORTFOY_TARAMA_EN_AZ:
                adet = min(n for _, _, n in izler)
                for depo, anahtar, _ in izler:
                    x = sonuc.setdefault(depo, {})
                    x[anahtar] = x.get(anahtar, 0) + adet
    return sonuc


def toplu_release(rel, elle_dosya, gecmis=None, portfoy=None):
    """Release dosyaları {"<etiket>/<dosya>": sayı} → (bizden, toplu, organik).
    Bir sürümün bütün dosyalarının (SHA256SUMS dahil) birer kez indirilmesi bir doğrulama işinin ya da tarayıcı
    botun izidir: kullanıcı işine yarayan tek dosyayı indirir. Etiket başına en küçük sayı her dosyada toplu
    sayılır; fazlası organik kalır (Duruş: 78 indirmenin çoğu her sürümün her dosyasında tam 1'di, 19 Aralık 2026).
    Tek dosyalı sürümde örüntü görülemez ama aynı tarayıcı oraya da uğrar: 19–30 Aralık 2026'da çıkan 204 sürümün
    198'inde bütün dosyalar ilk kayıtta en az bir kez inmişti. Bu yüzden ilk indirme toplu sayılır (31 Aralık 2026);
    gerçek bir ilk kullanıcı da düşebilir, organik bilerek düşük tutulur."""
    etiketler = {}
    biz = 0
    for anahtar, n in rel.items():
        e = min(n, elle_dosya.get(anahtar, 0))
        biz += e
        etiket, _, dosya = anahtar.partition("/")
        etiketler.setdefault(etiket, {})[dosya] = n - e
    toplu = 0
    tarama = tek_dosya_taramasi(gecmis or [])
    for etiket, dosyalar in etiketler.items():
        if len(dosyalar) < 2:
            (dosya, n), = dosyalar.items()
            toplu += min(n, 1 + tarama.get(f"{etiket}/{dosya}", 0))  # bizden düşülenden fazlası sayılmaz
            continue
        ortak = etiket_toplu(dosyalar)
        for dosya, n in dosyalar.items():
            alt = min(n, ortak)
            toplu += alt + min(n - alt, (portfoy or {}).get(f"{etiket}/{dosya}", 0))
    toplam = sum(rel.values())
    return biz, toplu, max(0, toplam - biz - toplu)


def organik(arsiv, kendi):
    """Depo ve paket başına toplam / bizden / toplu / organik. Organik hiçbir zaman sıfırın altına inmez.
    "toplu": kaynağı belli olmayan ama örüntüsü kullanıcıya benzemeyen indirme (organik sayılmaz)."""
    elle = kendi_sayilari(kendi)
    denetim = arsiv.get("paket_denetimi", {})
    kalan, bizler = {}, {}
    for ad, p in arsiv.get("paketler", {}).items():
        for t, n in p["gunluk"].items():
            biz = min(n, denetim.get(t, 0) + elle.get(("paket", ad, t), 0))
            bizler[(ad, t)] = biz
            kalan.setdefault(ad, {})[t] = n - biz
    toplu = toplu_paket_gunleri(kalan)
    paketler = {}
    for ad, p in arsiv.get("paketler", {}).items():
        gunler = {}
        for t, n in sorted(p["gunluk"].items()):
            k = kalan[ad][t]
            tp = k if t in toplu else 0
            gunler[t] = {"toplam": n, "biz": bizler[(ad, t)], "toplu": tp, "organik": k - tp}
        paketler[ad] = gunler
    depolar = {}
    portfoy = portfoy_taramasi(arsiv, elle)
    son_anlik = arsiv["anlik"][max(arsiv["anlik"])] if arsiv.get("anlik") else {}
    for ad, d in arsiv.get("depolar", {}).items():
        klon = {}
        for t, x in sorted(d.get("klon", {}).items()):
            o = d.get("otomatik", {}).get(t)
            biz = (o["actions_is"] + o["workers"]) if o else None  # bilinmiyorsa organik de bilinmez
            if biz is not None:
                biz += elle.get(("klon", ad, t), 0)
            klon[t] = {"toplam": x["sayi"], "tekil": x["tekil"], "biz": biz,
                       "organik": None if biz is None else max(0, x["sayi"] - biz)}
        rel = (son_anlik.get(ad) or {}).get("release") or {}
        elle_dosya = {}
        for (tur, hedef, _), n in elle.items():
            if tur == "release" and hedef.split("/")[0] == ad:
                anahtar = hedef.split("/", 1)[1]
                elle_dosya[anahtar] = elle_dosya.get(anahtar, 0) + n
        gecmis = [(arsiv["anlik"][t].get(ad) or {}).get("release") or {} for t in sorted(arsiv.get("anlik", {}))]
        rel_biz, rel_toplu, rel_org = toplu_release(rel, elle_dosya, gecmis, portfoy.get(ad))
        dis = [y for y in (son_anlik.get(ad) or {}).get("yonlendiren") or [] if not github_mi(y["referrer"])]
        depolar[ad] = {"klon": klon, "ziyaret": d.get("ziyaret", {}),
                       "release": {"toplam": sum(rel.values()), "biz": rel_biz, "toplu": rel_toplu,
                                   "organik": rel_org},
                       "dis_yonlendiren": dis}
    return {"paketler": paketler, "depolar": depolar}


def onceki_gune_don(arsiv, kendi):
    """(arşiv, kendi) son kayıttan bir önceki güne göre; iki kayıt yoksa None. Kendi indirmelerimizden de yalnız o güne
    kadarkiler alınır; bugünkü kayıt dünden de düşülürse dünün organiği eksik çıkar ve bizim indirmemiz "yeni organik"
    görünür (29 Aralık 2026, Video İş Etüdü 2.9.0)."""
    gunler = sorted(arsiv.get("anlik", {}))
    if len(gunler) < 2:
        return None
    return (dict(arsiv, anlik={t: arsiv["anlik"][t] for t in gunler[:-1]}),
            dict(kendi, kayitlar=[k for k in kendi.get("kayitlar", []) if k["tarih"] <= gunler[-2]]))


def ozet(arsiv, kendi, bugun, eksik=0, pencere=30):
    """Telefona giden gece bildirimi: ilk satır başlık, kalanı metin (ysf-istatistik.sh gönderir)."""
    say = lambda a, k: sum(d["release"]["organik"] for d in organik(a, k)["depolar"].values())
    simdi, onceki = say(arsiv, kendi), onceki_gune_don(arsiv, kendi)
    bas = (dt.date.fromisoformat(bugun) - dt.timedelta(days=pencere - 1)).isoformat()
    paket = sum(v["organik"] for g in organik(arsiv, kendi)["paketler"].values() for t, v in g.items() if t >= bas)
    fark = f" ({simdi - say(*onceki):+d})" if onceki else ""
    yeni = yeni_organik(arsiv, kendi)
    satirlar = [f"Organik indirme: {simdi}{fark}",
                f"{int(bugun[8:])}.{bugun[5:7]}.{bugun[:4]} kaydı.",
                "Yeni: " + ", ".join(f"{ad} +{n}" for ad, n, _ in yeni) if yeni else "Yeni organik indirme yok.",
                f"Sunucu paketi (son {pencere} gün): {paket}"]
    if eksik:
        satirlar.append(f"{eksik} depo tam okunamadı, sayı eksik olabilir.")
    return "\n".join(satirlar) + "\n"


def yeni_organik(arsiv, kendi):
    """Son arşiv kaydında organik sayılan yeni Release indirmeleri: [(depo, artış, {dosya: ham artış})].
    Toplam sütunu neyin yeni olduğunu göstermiyordu: 24–25 Aralık 2026'da Windows denemesi için indirilen yedi kurulum
    dosyası kendi-indirmeler.json'a yazılmadı, raporda "organik +8" olarak göründü ve kaynağı ancak sorulunca arandı.
    Rapor her gece hangi dosyanın organik sayıldığını adıyla yazar; deneme indirmesiyse kayda eklenir."""
    gunler = sorted(arsiv.get("anlik", {}))
    onceki = onceki_gune_don(arsiv, kendi)
    if not onceki:
        return []
    simdi, once = organik(arsiv, kendi)["depolar"], organik(*onceki)["depolar"]
    a0, a1 = arsiv["anlik"][gunler[-2]], arsiv["anlik"][gunler[-1]]
    sonuc = []
    for ad in sorted(simdi):
        artis = simdi[ad]["release"]["organik"] - (once.get(ad) or {"release": {"organik": 0}})["release"]["organik"]
        if artis <= 0:
            continue
        r0, r1 = (a0.get(ad) or {}).get("release") or {}, (a1.get(ad) or {}).get("release") or {}
        dosyalar = {f: n - r0.get(f, 0) for f, n in sorted(r1.items()) if n - r0.get(f, 0) > 0}
        sonuc.append((ad, artis, dosyalar))
    return sonuc


ZIYARET_GUN = 5  # raporun sonunda gün gün gösterilen ziyaret


def ziyaret_kesin_mi(arsiv, gun_):
    """GitHub ziyaret sayısını gecikmeli verir ve günü ertesi gün de günceller. Bir günün sayısı, o gün bittikten
    en az 18 saat sonra yapılmış bir toplamada (ertesi günün gece koşusu) okunduysa kesindir; ertesi gün öğleden
    sonra elle alınan kayıt yetmez (24 Aralık 2026, 14:16 UTC: 23 Aralık 34 deponun 8'inde vardı). Toplama saati kayıtlı değilse (25 Aralık 2026
    öncesi kayıtlar) kaydın günü en erken saatiyle (o gün 12:00 UTC) varsayılır."""
    esik = dt.datetime.fromisoformat(gun_).replace(tzinfo=dt.timezone.utc) + dt.timedelta(days=1, hours=18)
    for t in arsiv.get("anlik", {}):
        z = arsiv.get("toplama", {}).get(t)
        an = (dt.datetime.fromisoformat(z.replace("Z", "+00:00")) if z
              else dt.datetime.fromisoformat(t).replace(tzinfo=dt.timezone.utc) + dt.timedelta(hours=12))
        if an >= esik:
            return True
    return False


def ziyaret_gunleri(arsiv, bugun, adet=ZIYARET_GUN):
    """Son günlerin ziyareti: [(gün, tekil, sayı, durum)]. Kesinleşmemiş günde kayıt yoksa sayı uydurulmaz (None):
    24 Aralık 2026'da 23–24 Aralık her depoda "0 ziyaret" göründü; veri henüz gelmemişti."""
    satirlar = []
    for i in range(adet - 1, -1, -1):
        g = (dt.date.fromisoformat(bugun) - dt.timedelta(days=i)).isoformat()
        kayit = [d["ziyaret"][g] for d in arsiv.get("depolar", {}).values() if g in d.get("ziyaret", {})]
        tekil, sayi = sum(k["tekil"] for k in kayit), sum(k["sayi"] for k in kayit)
        if ziyaret_kesin_mi(arsiv, g):
            satirlar.append((g, tekil, sayi, "kesin"))
        elif tekil or sayi:
            satirlar.append((g, tekil, sayi, "artabilir"))
        else:
            satirlar.append((g, None, None, "veri bekleniyor"))
    return satirlar


SAHIP_DEPOLARI = {"ysfdurak.com", "ysfdurak", "ysfdurak.github.io"}  # site ve profil: ziyaretçisi biziz, dış ilgi sayılmaz
IS_SAYFASI = {"pull", "pulls", "issues", "actions", "branches", "settings", "commit", "commits", "compare", "tags",
              "security", "network", "graphs", "edit", "new", "projects", "pulse", "deployments"}


def sayfa_turu(yol):
    """Depo sayfasının türü: "is" (PR, issue, dal, iş akışı: depoda çalışan açar), "surum", "ana" ya da "diger"."""
    parca = [x for x in yol.split("/") if x][2:]
    if not parca:
        return "ana"
    if parca[0] in IS_SAYFASI or parca[:2] in (["releases", "new"], ["releases", "edit"]):
        return "is"
    return "surum" if parca[0] == "releases" else "diger"


def ziyaret_turleri(arsiv):
    """Son kayıttaki sayfa ziyareti türe göre: [(depo, {"ana": tekil, "surum":, "diger":, "is":}, google_tekil)].
    GitHub kimin baktığını vermez; tür, sahibin iş gezintisini kabaca ayırır (28 Aralık 2026). Depo başına yalnız en çok
    açılan 10 sayfa gelir; tekil sayılar sayfa başınadır, iki sayfa açan iki kez sayılır."""
    if not arsiv.get("anlik"):
        return []
    satirlar = []
    for ad, a in sorted(arsiv["anlik"][max(arsiv["anlik"])].items()):
        t = dict.fromkeys(("ana", "surum", "diger", "is"), 0)
        for x in a.get("sayfalar") or []:
            t[sayfa_turu(x["yol"])] += x["tekil"]
        google = sum(y.get("uniques", 0) for y in a.get("yonlendiren") or [] if y["referrer"].lower() == "google")
        if any(t.values()) or google:
            satirlar.append((ad, t, google))
    return satirlar


def rapor(arsiv, kendi, bugun, pencere=30):
    o = organik(arsiv, kendi)
    bas = (dt.date.fromisoformat(bugun) - dt.timedelta(days=pencere - 1)).isoformat()
    toplam = lambda gunler, alan: sum((v[alan] or 0) for t, v in gunler.items() if t >= bas)
    son = arsiv["anlik"].get(max(arsiv["anlik"])) if arsiv.get("anlik") else {}
    satirlar = [f"# GitHub kullanım raporu ({bugun}, son {pencere} gün)", "",
                "Organik = toplam − bizim ürettiğimiz (CI işleri, Workers Builds, ghcr denetimi, elle yazılan kayıtlar) − toplu.",
                "Toplu = kaynağı belli olmayan ama kullanıcıya benzemeyen indirme: aynı gün paketlerin yarısından "
                "çoğunun birden çekilmesi, bir sürümün bütün dosyalarının (SHA256SUMS dahil) birer kez indirilmesi, tek dosyalı "
                "sürümün ilk indirmesi (her yeni sürümü çeken bir tarayıcı var), tek dosyalı sürümlerde iki kayıt arasında en az üç ayrı sürümün birden indirilmesi, aynı tür paketin en az beş depoda "
                "birden fazladan indirilmesi.",
                "Ziyarette kimin baktığı bilinmez; iş sayfaları ayrı gösterilir (\"Ziyaretin türü\"). Organik ziyaretin en güvenilir "
                "işareti GitHub dışından gelen yönlendirmedir (son sütun).", "",
                "## Paketler (ghcr, günlük döküm sayfadan)", "", "| Paket | Toplam | Bizden | Toplu | Organik |",
                "|---|---:|---:|---:|---:|"]
    for ad, g in sorted(o["paketler"].items()):
        satirlar.append(f"| {ad} | {toplam(g, 'toplam')} | {toplam(g, 'biz')} | {toplam(g, 'toplu')} | "
                        f"**{toplam(g, 'organik')}** |")
    satirlar += ["", "## Depolar", "",
                 "| Depo | Yıldız | Tekil ziyaretçi (günlerin toplamı) | Klon | Klon bizden | Klon organik | Release organik / toplu / toplam | Dış yönlendiren (14 gün) |",
                 "|---|---:|---:|---:|---:|---:|---:|---|"]
    for ad, d in sorted(o["depolar"].items()):
        z = {t: v for t, v in d["ziyaret"].items() if t >= bas}
        k = {t: v for t, v in d["klon"].items() if t >= bas}
        bilinmeyen = any(v["organik"] is None for v in k.values())
        dis = ", ".join(f"{y['referrer']} {y['count']}" for y in d["dis_yonlendiren"][:4]) or "–"
        yildiz = (son.get(ad) or {}).get("yildiz", "–")
        satirlar.append(f"| {ad} | {yildiz} | {sum(v['tekil'] for v in z.values())} | {toplam(k, 'toplam')} | "
                        f"{toplam(k, 'biz')} | **{toplam(k, 'organik')}{'+?' if bilinmeyen else ''}** | "
                        f"**{d['release']['organik']}** / {d['release']['toplu']} / {d['release']['toplam']} | {dis} |")
    glama = [(ad, y) for ad, d in sorted(o["depolar"].items()) for y in d["dis_yonlendiren"] if y["referrer"] == "glama.ai"]
    satirlar += ["", "## Glama", "",
                 "Glama'daki sayfadan depoya gelen ziyaret (GitHub yönlendiren verisi, son 14 gün).", ""]
    if glama:
        satirlar += ["| Depo | Ziyaret | Tekil |", "|---|---:|---:|"]
        satirlar += [f"| {ad} | {y['count']} | {y.get('uniques', '–')} |" for ad, y in glama]
    else:
        satirlar.append("Son 14 günde Glama'dan gelen ziyaret yok.")
    satirlar += ["", "Canlı sitelere Glama'dan gelenler ölçüm panelinde `glama.ai` kaynağıyla görünür. Glama üzerinden "
                 "yapılan araç çağrıları sunucunun Admin › Analytics sayfasındadır (otomatik okumak Glama API anahtarı ister)."]
    yeni = yeni_organik(arsiv, kendi)
    satirlar += ["", "## Son kayıttan beri organik sayılan indirmeler", ""]
    if yeni:
        satirlar += ["Organik sayısı artan depolar ve o arada inen dosyalar (ham artış; bir kısmı toplu sayılmış olabilir). "
                     "Bu dosyalardan birini deneme için siz ya da bir Claude oturumu indirdiyse "
                     "`araclar/istatistik/kendi-indirmeler.json`'a ekleyin; eklenmezse kullanıcı sayılır.", "",
                     "| Depo | Organik artış | İnen dosyalar |", "|---|---:|---|"]
        satirlar += [f"| {ad} | {artis} | " + ", ".join(f"{f} +{n}" for f, n in dosyalar.items()) + " |"
                     for ad, artis, dosyalar in yeni]
    else:
        satirlar.append("Son kayıttan beri organik sayılan yeni Release indirmesi yok.")
    satirlar += ["", "## Son günlerin ziyareti", "",
                 "Bütün depoların toplamı. GitHub ziyaret sayısını gecikmeli verir: bir günün sayısı ertesi günün "
                 "toplamasında kesinleşir. `–` sıfır demek değildir, veri henüz gelmemiştir.", "",
                 "| Gün | Tekil ziyaretçi | Görüntüleme | Durum |", "|---|---:|---:|---|"]
    satirlar += [f"| {g} | {'–' if tekil is None else tekil} | {'–' if sayi is None else sayi} | {durum} |"
                 for g, tekil, sayi, durum in ziyaret_gunleri(arsiv, bugun)]
    turler = ziyaret_turleri(arsiv)
    dis_ilgi = [x for x in turler if x[0] not in SAHIP_DEPOLARI]
    satirlar += ["", "## Ziyaretin türü (son 14 gün)", "",
                 "Sayfa başına tekil ziyaretçi. İş sayfaları (PR, issue, dal, iş akışı, yeni sürüm) bizim gezintimizdir. Dış ilgi "
                 "varsa ana sayfada görünür, ama sahibin bakışı da içindedir: üst sınırdır. Google'dan gelen en güvenilir "
                 "işarettir. GitHub depo başına yalnız en çok açılan 10 sayfayı verir.", "",
                 "| Depo | Ana sayfa | Sürüm sayfası | Belge ve kod | İş sayfaları | Google'dan |", "|---|---:|---:|---:|---:|---:|"]
    satirlar += [f"| {ad} | {t['ana']} | {t['surum']} | {t['diger']} | {t['is']} | {google} |" for ad, t, google in dis_ilgi]
    satirlar.append("| **Toplam** | " + " | ".join(f"**{sum(t[k] for _, t, _ in dis_ilgi)}**" for k in ("ana", "surum", "diger", "is"))
                    + f" | **{sum(g for _, _, g in dis_ilgi)}** |")
    satirlar += ["", "Site ve profil depoları (" + ", ".join(sorted(SAHIP_DEPOLARI)) + ") tabloya ve toplama girmez."]
    satirlar += ["", "`+?`: bazı günlerin CI sayısı arşiv başlamadan önceye ait, o günler organiğe katılmadı.",
                 "Klon organiği bir üst sınırdır: Dependabot, Glama gibi dizinler ve Claude oturumlarının klonları "
                 "ayrılamaz.", ""]
    return "\n".join(satirlar)


# ---------------------------------------------------------------- giriş

def kapanan_gun(simdi=None):
    """Arşivin kapattığı GitHub günü (UTC). Gece 00:43 TR (21:43 UTC) koşusu o UTC gününü kapatır. Koşu geç başlarsa
    (GitHub zamanlayıcısı 2–14 saat geciktiriyordu, 21 Aralık 2026) takvim günü ertesine geçer ve anlık kayıt bir gün
    kayardı; 12 saat geriye bakmak gece koşusunu, ertesi öğlene kadar gecikse de, doğru güne yazar."""
    simdi = simdi or dt.datetime.now(dt.timezone.utc)
    return (simdi.astimezone(dt.timezone.utc) - dt.timedelta(hours=12)).date().isoformat()


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--veri", required=True, help="arşiv klasörü (arsiv.json ve anlik/ burada)")
    p.add_argument("--kendi", required=True, help="kendi-indirmeler.json")
    p.add_argument("--rapor", required=True)
    p.add_argument("--ozet", help="gece bildiriminin metni (ilk satır başlık) bu dosyaya yazılır")
    p.add_argument("--bugun", default=kapanan_gun())
    p.add_argument("--varsa-atla", action="store_true",
                   help="o günün anlık kaydı zaten varsa hiçbir şey yapma (sunucu tetiklediyse GitHub'ın yedek koşusu)")
    a = p.parse_args(argv)
    if a.varsa_atla and os.path.exists(os.path.join(a.veri, "anlik", f"{a.bugun}.json")):
        print(f"{a.bugun} zaten arşivlenmiş (sunucunun tetiklediği koşu); yedek koşu atlandı.")
        return 4
    jeton = os.environ.get("GH_TRAFIK")
    if not jeton:
        print("GH_TRAFIK yok: trafik uçları yönetici okuma izni olan jeton ister.", file=sys.stderr)
        return 2
    with open(a.kendi, encoding="utf-8") as f:
        kendi = json.load(f)
    ag = Ag(jeton)
    try:
        anlik = topla(ag, a.bugun, kendi)
    except urllib.error.HTTPError as e:  # depo listesi bile alınamadı: kaydedecek bir şey yok
        print(f"GitHub {e.code}{getattr(e, 'mesaj', '') or ' (' + str(e.reason) + ')'}. 'Bad credentials' jeton geçersiz, "
              f"'rate limit' saatlik sınır doldu (bir saat sonra yeniden çalıştırın). {ag.istek} istek atıldı.", file=sys.stderr)
        return 3
    print(f"GitHub'a {ag.istek} istek atıldı (saatlik sınır 5.000).")
    os.makedirs(os.path.join(a.veri, "anlik"), exist_ok=True)
    with open(os.path.join(a.veri, "anlik", f"{a.bugun}.json"), "w", encoding="utf-8") as f:
        json.dump(anlik, f, ensure_ascii=False, indent=1, sort_keys=True)
    yol = os.path.join(a.veri, "arsiv.json")
    arsiv = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else None
    arsiv = birlestir(arsiv, anlik)
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(arsiv, f, ensure_ascii=False, indent=1, sort_keys=True)
    with open(a.rapor, "w", encoding="utf-8") as f:
        f.write(rapor(arsiv, kendi, a.bugun))
    hatali = {ad: k["hatalar"] for ad, k in anlik["depolar"].items() if k.get("hatalar")}
    if a.ozet:
        with open(a.ozet, "w", encoding="utf-8") as f:
            f.write(ozet(arsiv, kendi, a.bugun, len(hatali)))
    if hatali:
        print("Toplanamayan uçlar (jeton izni?):", json.dumps(hatali, ensure_ascii=False), file=sys.stderr)
        return 1 if len(hatali) == len(anlik["depolar"]) else 0
    print(f"{len(anlik['depolar'])} depo, {len(anlik['paketler'])} paket arşivlendi.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
