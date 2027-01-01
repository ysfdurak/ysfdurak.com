"""Hâkimiyet soru bankalarını Ünite Atölyesi'nin "Projeler" kitabına çevirir.

Her proje kitapta bir ünite olur. Yeni proje eklemek: o deponun docs/ogrenme/sorular.json
dosyasını yaz (biçim: tools/ogrenme-kontrol.mjs), aşağıdaki BANKALAR listesine bir satır ekle,
çalıştır ve çıkan projeler.json'u Ünite Atölyesi'nin kitaplar/ klasörüne yayımla.

Kullanım: python3 tools/ogrenme-kitap.py <depoların bulunduğu klasör> <çıktı klasörü>
Depolar yan yana klonlanmış olmalı (emanet/, ivme-oneri-kaizen/, ...); satır numaraları oradan okunur.
"""
import json, random, re
from functools import lru_cache
from pathlib import Path

import sys
H = Path(sys.argv[1]).resolve()
CIKTI = Path(sys.argv[2]).resolve()
CIKTI.mkdir(parents=True, exist_ok=True)
# Kitaptaki sıra: önce ortak konular, sonra projeler. Yeni proje en alta bir satır olarak eklenir.
# (ünite adı, kaynak bağlantıları için depo, [soru bankaları])
D = H / "ysfdurak.com/docs/ogrenme"
BANKALAR = [
    # (ünite adı, kaynak deposu, [soru bankaları], ortak mı)
    ("Sunucu ve altyapı", "ysfdurak.com", [D / "kitapcik-sunucu.json", D / "altyapi.json"], True),
    ("Geliştirme araçları", "ysfdurak.com", [D / "kitapcik-gelistirme.json", D / "araclar.json"], True),
    ("Uygulama mimarisi", "ysfdurak.com", [D / "kitapcik-mimari.json"], True),
    ("Kalite, güvenlik ve tasarım", "ysfdurak.com", [D / "kitapcik-kalite.json"], True),
    ("Emanet + Usta", "emanet", [D / "kitapcik-proje-emanet.json", H / "emanet/docs/ogrenme/sorular.json"], False),
    ("İvme", "ivme-oneri-kaizen", [D / "kitapcik-proje-ivme.json", H / "ivme-oneri-kaizen/docs/ogrenme/sorular.json"], False),
    ("Measure Sieve", "measure-sieve", [D / "kitapcik-proje-measure-sieve.json", H / "measure-sieve/docs/ogrenme/sorular.json"], False),
    ("Duruş", "durus-ergonomi", [D / "kitapcik-proje-durus.json"], False),
    ("Nabız", "nabiz", [D / "kitapcik-proje-nabiz.json"], False),
    ("Zimmet", "zimmet", [D / "kitapcik-proje-zimmet.json"], False),
    ("Kalkan", "kalkan", [D / "kitapcik-proje-kalkan.json"], False),
    ("Arıza Defteri", "ariza-defteri", [D / "kitapcik-proje-ariza-defteri.json"], False),
    ("WDL", "warehouse-decision-lab", [D / "kitapcik-proje-wdl.json"], False),
    ("Pusula", "pusula-is-takip", [D / "kitapcik-proje-pusula.json"], False),
    ("Destek Merkezi", "destek-merkezi", [D / "kitapcik-proje-destek.json"], False),
    ("Termin Olasılığı", "termin-olasiligi", [D / "kitapcik-proje-termin.json"], False),
    ("Nabız Analiz", "nabiz-analiz", [D / "kitapcik-proje-nabiz-analiz.json"], False),
    ("Video İş Etüdü", "video-zaman-etudu", [D / "kitapcik-proje-zaman-etudu.json"], False),
    ("ShiftFlow", "ShiftFlow", [D / "kitapcik-proje-shiftflow.json"], False),
    ("Otopano", "otopano", [D / "kitapcik-proje-otopano.json"], False),
    ("Bütçe Sapması", "butce-sapmasi-rapor-otomasyonu", [D / "kitapcik-proje-butce.json"], False),
    ("Kıyas", "kiyas", [D / "kitapcik-proje-kiyas.json"], False),
    ("Sorgu Haritası", "sorgu-haritasi", [D / "kitapcik-proje-sorgu-haritasi.json"], False),
    ("Sırdaş", "sirdas", [D / "kitapcik-proje-sirdas.json"], False),
    ("Sentetik Veri Atölyesi", "sentetik-veri-atolyesi", [D / "kitapcik-proje-sentetik-veri.json"], False),
    ("Teşvik Laboratuvarı", "tesvik-laboratuvari", [D / "kitapcik-proje-tesvik.json"], False),
    ("Aday Atölyesi", "aday_atolyesi", [D / "kitapcik-proje-aday.json"], False),
    ("Diyalog Atölyesi", "diyalog-atolyesi", [D / "kitapcik-proje-diyalog.json"], False),
    ("İngilizce Atölyesi", "ingilizce-ogrenme-atolyesi", [D / "kitapcik-proje-ingilizce.json"], False),
    ("Kıvılcım", "kivilcim-zihin-oyunlari", [D / "kitapcik-proje-kivilcim.json"], False),
    ("Kesit SQL", "kesit-sql", [D / "kitapcik-proje-kesit-sql.json"], False),
    ("Kesit Python", "kesit-python", [D / "kitapcik-proje-kesit-python.json"], False),
    ("Kesit Excel", "kesit-excel", [D / "kitapcik-proje-kesit-excel.json"], False),
    ("Kesit İstatistik", "kesit-istatistik", [D / "kitapcik-proje-kesit-istatistik.json"], False),
    ("Kesit Power BI", "kesit-powerbi", [D / "kitapcik-proje-kesit-powerbi.json"], False),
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

def sayi_karti(etiket, deger):
    """Sayı kartı: büyük yazı kısa değer, ayrıntı (parantez) etikete."""
    ana, _, ek = deger.partition(" (")
    return [ana.strip(), etiket + (f" ({ek}" if ek else "")]

def tek(t):
    return " ".join(re.sub(r"```.*?```", " (komut bloğu) ", t, flags=re.S).split())

def kisa(t, n=220):
    t = re.sub(r"\s+", " ", tek(t).replace("**", "").replace("`", "")).strip()
    cumle = re.split(r"(?<=[.!?])\s", t)
    out = ""
    for c in cumle:
        if len(out) + len(c) > n and out:
            break
        out = (out + " " + c).strip()
    if len(out) > n:
        out = out[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return out

@lru_cache(maxsize=None)
def KOK(s):
    return frozenset(w[:5] for w in re.findall(r"\w{4,}", s.lower()))

def sik(t):
    """Şık metni: komut bloğunun yerine komutun kendisi yazılır, "Koruma:" notu çıkar (yalnız kurallarda durduğu için ele veriyordu)."""
    def komut(m):
        satirlar = [x.strip() for x in m.group(1).splitlines()[1:] if x.strip() and not x.strip().startswith("#")]
        return " " + "; ".join(satirlar[:3]) + " "
    t = re.sub(r"```(.*?)```", komut, t, flags=re.S)
    return kisa(re.split(r"\s\**Koruma:", t)[0])

def sinif(unite, t):
    """Aynı türden cevaplar birbirine çeldirici olur: hata kaydı, defter kuralı, tanım."""
    return "oldu" if t.startswith("Ne oldu") else "kural" if unite == "Hata defteri" else "genel"

kullanim = {}
def celdiriciler(soru, dogru, bolum, havuz, rnd):
    """Aynı türden, soruyla ortak sözcüğü doğru cevap kadar olan, boyu yakın üç cevap seçer.

    Rastgele seçilince doğru cevap, soruyla aynı şeyden söz eden tek şık oluyordu: konuyu bilmeyen
    çözücü 3.107 sorunun %77'sini biliyordu (22 Aralık 2026). Doğruya çok benzeyen cevap ikinci doğru
    olabileceği için alınmaz. 23 Aralık 2026: 3.231 sorunun 1.549'unda en az bir yanlış başka türdendi ("ne
    olmuştu?" sorusunda tanım) ve bir cevap 82 soruda yanlış olarak çıkıyordu; tür süzgeci ve kullanım sınırı eklendi."""
    ks, kd = KOK(soru), KOK(dogru)
    hedef = len(ks & kd)
    puan = []
    for t, b in havuz.items():
        n = kullanim.get(t, 0)
        if t == dogru or n >= 8:
            continue
        kt = KOK(t)
        if len(kt & kd) > 0.5 * max(1, min(len(kt), len(kd))):
            continue
        boy = min(len(t), len(dogru)) / max(len(t), len(dogru), 1)
        puan.append((2.5 * min(len(ks & kt), hedef + 1) + 1.5 * boy + (0.9 if b == bolum else 0) - 0.25 * n + rnd.random() * 0.4, t))
    puan.sort(reverse=True)
    # Doğru şık boyuna göre her sıraya eşit düşsün. Yalnız en yakın üçü alınınca doğru şık soruların
    # %34'ünde en kısa, %11'inde en uzun çıkıyordu: uzunluk yine ipucuydu (23 Aralık 2026).
    uzunlar = [t for _, t in puan if len(t) > len(dogru)]
    kisalar = [t for _, t in puan if len(t) <= len(dogru)]
    u = rnd.randrange(4)
    sec = uzunlar[:u] + kisalar[:3 - u]
    sec += [t for _, t in puan if t not in sec][:3 - len(sec)]
    for t in sec:
        kullanim[t] = kullanim.get(t, 0) + 1
    return sec


projeler_uniteler = []
toplam = 0
DOSYA_CIFTLERI = json.loads((H / "ysfdurak.com/docs/ogrenme/ciftler.json").read_text(encoding="utf-8"))["ciftler"]
for baslik, depo, yollar, ortak_mi in BANKALAR:
    sorular, bosluklar, ozet, kartlar, ciftler = [], [], [], [], []
    bankalar = [json.loads(y.read_text(encoding="utf-8")) for y in yollar if y.exists()]
    kitapcikli = any(any("ozet" in s for s in b["sorular"]) for b in bankalar)
    havuz = {}
    for b in bankalar:
        ad = {u["id"]: u["ad"] for u in b["uniteler"]}
        for s in b["sorular"]:
            if s["tur"] != "bosluk":
                t = sik(s["cevap"])
                havuz.setdefault(sinif(ad[s["unite"]], t), {}).setdefault(t, (s["unite"], s.get("bolum")))
    rnd = random.Random(baslik)
    for b in bankalar:
        kitapcik = any("ozet" in s for s in b["sorular"])
        for u in b["uniteler"]:
            qs = [s for s in b["sorular"] if s["unite"] == u["id"]]
            if not qs:
                continue
            if kitapcik:
                harita = {"ad": u["ad"], "alt": [{"ad": b_, "alt": [{"ad": x["ozet"]["konu"], "alt": []} for x in qs if x["bolum"] == b_ and "ozet" in x]} for b_ in dict.fromkeys(x["bolum"] for x in qs)]}
                ozet.append({"baslik": f"{u['ad']} · Genel bakış", "maddeler": [u.get("giris", "")], "gorsel": {"tip": "agac", "kok": harita}})
                for bolum in dict.fromkeys(s["bolum"] for s in qs):
                    md_ = []
                    for s in qs:
                        if s["bolum"] == bolum and "ozet" in s:
                            o = s["ozet"]
                            ek = "".join(f" *{e}:* {tek(o[a])}" for a, e in (("zaman", "Ne zaman"), ("alternatif", "Alternatifler"), ("proje", "Senin projelerinde"), ("dikkat", "Dikkat")) if o.get(a))
                            md_.append(f"**{o['konu']}**" + (f" ({tek(o['nerede'])})" if o.get("nerede") else "") + f": {tek(o['ne'])}" + ek)
                    bol = {"baslik": f"{u['ad']} · {bolum}", "maddeler": md_}
                    oz = [s["ozet"] for s in qs if s["bolum"] == bolum and "ozet" in s]
                    resim = [dict(r, src="kitaplar/gorsel/" + r["src"]) for o in oz for r in o.get("ekran", [])]
                    if resim:
                        bol["resimler"] = resim
                    gl = []
                    for o in oz:  # konu sırasıyla bölümün bütün şemaları
                        if o.get("akis"): gl.append({"tip": "akis", "adimlar": o["akis"]})
                        if o.get("kars"): gl.append({"tip": "karsilastir", "sutunlar": o["kars"]})
                        if o.get("agac"): gl.append({"tip": "agac", "kok": o["agac"]})
                        if o.get("sayilar"): gl.append({"tip": "sayilar", "kartlar": [sayi_karti(e, d) for e, d in o["sayilar"]]})
                    if gl:
                        bol["gorsel"] = gl[0]
                        if len(gl) > 1:
                            bol["gorseller"] = gl
                    ozet.append(bol)
            elif not (kitapcikli and ortak_mi):
                ozet.append({"baslik": u["ad"], "maddeler": [f"**{s['soru']}** {kisa(s['cevap'], 260)}" for s in qs]})
            for s in qs:
                if "ozet" in s:
                    o = s["ozet"]
                    kart = {"on": o["konu"], "alt": f"{u['ad']} › {s['bolum']}", "arka": o["arka"]}
                    if o.get("ekran"):
                        kart["resim"] = dict(o["ekran"][0], src="kitaplar/gorsel/" + o["ekran"][0]["src"])
                    kartlar.append(kart)
                    ciftler.append([o["konu"], kisa(o["ne"], 90)])
                elif s["tur"] in ("yaz", "mulakatci") and len(s["cevap"]) <= 600:
                    kartlar.append({"on": s["soru"], "alt": u["ad"], "arka": s["cevap"]})
                kay = " · ".join(kaynak_md(k, depo) for k in s["kaynak"])
                if s["tur"] == "bosluk":
                    sec = list(s["secenekler"]); dogru = sec.index(s["cevap"])
                    bosluklar.append({"cumle": s["soru"].replace("___", "____"), "cevap": s["cevap"], "celdiriciler": [x for x in sec if x != s["cevap"]][:2]})
                else:
                    dogru_m = sik(s["cevap"])
                    grup = havuz[sinif(u["ad"], dogru_m)]
                    if len(grup) < 12:  # küçük ünitede tür süzgeci üç şık bulamaz
                        grup = {t: b_ for g in havuz.values() for t, b_ in g.items()}
                    sec = [dogru_m] + celdiriciler(s["soru"], dogru_m, (s["unite"], s.get("bolum")), grup, rnd)
                    assert len(set(sec)) == 4, s["id"]
                    rnd.shuffle(sec); dogru = sec.index(dogru_m)
                konu = f"{u['ad']} › {s['bolum']}" if kitapcik else u["ad"]
                sorular.append({"id": s["id"], "konu": f"{konu} · {TUR[s['tur']]}", "soru": s["soru"], "secenekler": sec, "dogru": dogru,
                                "aciklama": f"{s['cevap']} **Kaynak:** {kay}", "hatirla": s["anahtar"], "ipuclari": s["ipuclari"], "tip": s["tur"]})
    un = {"no": len(projeler_uniteler) + 1, "baslik": baslik, "ozet": ozet, "sorular": sorular, "proje": True, "kartlar": kartlar}
    oy = {}
    if bosluklar:
        oy["bosluklar"] = bosluklar
    ciftler += [[c["sol"], c["sag"]] for c in DOSYA_CIFTLERI if c["proje"] == baslik]
    if len(ciftler) >= 5:
        oy["ciftler"] = ciftler
    if oy:
        un["oyun"] = oy
    projeler_uniteler.append(un)
    toplam += len(sorular)
    print(baslik, len(sorular), "soru,", len(ozet), "özet bölümü")
ortak = sum(1 for b in BANKALAR if b[3])
kitap = {"id": "projeler", "tur": "proje", "baslik": "Projeler", "altbaslik": f"{ortak} ortak konu · {len(projeler_uniteler) - ortak} proje · {toplam} soru",
         "kaynak": "Hâkimiyet Atölyesi: ilk dört ünite genel el kitapları (sunucu ve altyapı, geliştirme araçları, uygulama mimarisi, kalite ve tasarım), sonrakiler projeler: ne yapar, hangi sorunu nasıl çözer, alternatifler ve neden seçilmedikleri. Cevaplar depodaki belgelere ve koda dayanır; kaynak bağlantıları ilgili satıra gider. Yeni proje = en alta yeni ünite.",
         "surum": "2026-12-05", "uniteler": projeler_uniteler}
# İlerleme soru kimliğiyle saklanır: aynı soru hep aynı kimliği taşır (docs/ogrenme/kitap/kimlik.json)
import kitap_kimlik
defter = kitap_kimlik.defter_oku()
print(kitap_kimlik.sabitle(kitap, defter), "yeni soru kimliği")
kitap_kimlik.defter_yaz(defter)
# Kitapçıklarda kullanılan görseller kitabın yanına kopyalanır (kitaplar/gorsel/...)
import shutil
GORSEL = D / "gorsel"
if GORSEL.exists() and not str(CIKTI).startswith(str(D)):  # depodaki kopyaya görseller ikinci kez yazılmaz
    shutil.copytree(GORSEL, CIKTI / "gorsel", dirs_exist_ok=True)
(CIKTI / "projeler.json").write_text(json.dumps(kitap, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
