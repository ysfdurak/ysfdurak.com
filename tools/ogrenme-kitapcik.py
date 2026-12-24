"""Kitapçıkları (docs/ogrenme/kitapcik/**/*.md) Hâkimiyet soru bankasına çevirir.

Kitapçık biçimi: "# Başlık", giriş paragrafı, her bölüm "## Bölüm", her konu "### Konu" ve altında alanlar:
  **Nerede:**  menü yolu, dosya ya da komutun yazıldığı yer
  **Ne işe yarar:**  (zorunlu) genel açıklama
  **Ne zaman:**  hangi durumda kullanılır
  **Nasıl:**  adımlar ya da ``` ile çok satırlı komut bloğu
  **Alternatifler:**  başka yollar ve neden seçilmedikleri
  **Senin projelerinde:**  (isteğe bağlı) projelerde nerede kullanıldı
  **Dikkat:**  tuzak, sık hata
  **Senaryo:** soru → cevap
  **Anahtar:** (zorunlu) a, b|c
Bir alan birden çok satır sürebilir; sonraki "**Alan:**" satırına ya da başlığa kadar devam eder.
Her konudan bir "ne işe yarar" sorusu; "Nasıl" varsa "nasıl yaparsın", "Alternatifler" varsa "neden bu",
senaryo varsa senaryo sorusu çıkar.

Kullanım: python3 tools/ogrenme-kitapcik.py   (depo kökünde)
"""
import json, re, sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
KLASOR = KOK / "docs/ogrenme/kitapcik"
sys.path.insert(0, str(KOK / "tools"))
from hata_defteri_etiket import defter_metni, kayit_dosyalari  # noqa: E402
# çıktı dosyası: (grup adı, kimlik öneki, [kitapçıklar])
GRUPLAR = {
    "kitapcik-sunucu.json": ("Sunucu ve altyapı", "ks", ["vps", "docker", "veritabani", "cloudflare"]),
    "kitapcik-gelistirme.json": ("Geliştirme araçları", "kg", ["github", "git-komut-satiri", "powershell-windows", "powerbi"]),
    "kitapcik-mimari.json": ("Uygulama mimarisi", "km", ["mimari", "pwa-mobil", "bildirim", "kimlik", "api-http", "mcp", "yapay-zeka", "ceviri"]),
    "kitapcik-kalite.json": ("Kalite, güvenlik ve tasarım", "kq", ["guvenlik", "testler", "tasarim-urun", "hata-defteri"]),
    "kitapcik-proje-emanet.json": ("Emanet proje dosyası", "pe", ["projeler/emanet"]),
    "kitapcik-proje-ivme.json": ("İvme proje dosyası", "pi", ["projeler/ivme"]),
    "kitapcik-proje-measure-sieve.json": ("Measure Sieve proje dosyası", "pm", ["projeler/measure-sieve"]),
    "kitapcik-proje-durus.json": ("Duruş proje dosyası", "pd", ["projeler/durus"]),
    "kitapcik-proje-nabiz.json": ("Nabız proje dosyası", "pn", ["projeler/nabiz"]),
    "kitapcik-proje-zimmet.json": ("Zimmet proje dosyası", "pz", ["projeler/zimmet"]),
    "kitapcik-proje-kalkan.json": ("Kalkan proje dosyası", "pk", ["projeler/kalkan"]),
    "kitapcik-proje-ariza-defteri.json": ("Arıza Defteri proje dosyası", "pa", ["projeler/ariza-defteri"]),
    "kitapcik-proje-wdl.json": ("WDL proje dosyası", "pw", ["projeler/wdl"]),
    "kitapcik-proje-pusula.json": ("Pusula proje dosyası", "pu", ["projeler/pusula"]),
    "kitapcik-proje-destek.json": ("Destek Merkezi proje dosyası", "pde", ["projeler/destek"]),
    "kitapcik-proje-termin.json": ("Termin Olasılığı proje dosyası", "pt", ["projeler/termin"]),
    "kitapcik-proje-nabiz-analiz.json": ("Nabız Analiz proje dosyası", "pna", ["projeler/nabiz-analiz"]),
    "kitapcik-proje-zaman-etudu.json": ("Video İş Etüdü proje dosyası", "pv", ["projeler/zaman-etudu"]),
    "kitapcik-proje-shiftflow.json": ("ShiftFlow proje dosyası", "ps", ["projeler/shiftflow"]),
    "kitapcik-proje-otopano.json": ("Otopano proje dosyası", "po", ["projeler/otopano"]),
    "kitapcik-proje-butce.json": ("Bütçe Sapması proje dosyası", "pb", ["projeler/butce"]),
    "kitapcik-proje-kiyas.json": ("Kıyas proje dosyası", "pky", ["projeler/kiyas"]),
    "kitapcik-proje-sorgu-haritasi.json": ("Sorgu Haritası proje dosyası", "psh", ["projeler/sorgu-haritasi"]),
    "kitapcik-proje-sirdas.json": ("Sırdaş proje dosyası", "psd", ["projeler/sirdas"]),
    "kitapcik-proje-sentetik-veri.json": ("Sentetik Veri Atölyesi proje dosyası", "psv", ["projeler/sentetik-veri"]),
    "kitapcik-proje-tesvik.json": ("Teşvik Laboratuvarı proje dosyası", "ptl", ["projeler/tesvik"]),
    "kitapcik-proje-aday.json": ("Aday Atölyesi proje dosyası", "pad", ["projeler/aday"]),
    "kitapcik-proje-diyalog.json": ("Diyalog Atölyesi proje dosyası", "pdi", ["projeler/diyalog"]),
    "kitapcik-proje-ingilizce.json": ("İngilizce Atölyesi proje dosyası", "pin", ["projeler/ingilizce"]),
    "kitapcik-proje-kivilcim.json": ("Kıvılcım proje dosyası", "pkv", ["projeler/kivilcim"]),
    "kitapcik-proje-kesit-sql.json": ("Kesit SQL proje dosyası", "pks", ["projeler/kesit-sql"]),
    "kitapcik-proje-kesit-python.json": ("Kesit Python proje dosyası", "pkp", ["projeler/kesit-python"]),
    "kitapcik-proje-kesit-excel.json": ("Kesit Excel proje dosyası", "pke", ["projeler/kesit-excel"]),
    "kitapcik-proje-kesit-istatistik.json": ("Kesit İstatistik proje dosyası", "pki", ["projeler/kesit-istatistik"]),
    "kitapcik-proje-kesit-powerbi.json": ("Kesit Power BI proje dosyası", "pkb", ["projeler/kesit-powerbi"]),
}
ORTAK_EN_AZ = 14
# Konuşmalarda üzerinde işlem yaptığımız araçlar: işlem kaydı bölümü zorunlu.
ISLEM_KAYDI = {"vps", "cloudflare", "github", "powershell-windows", "yapay-zeka", "kimlik", "mcp"}
ALAN = {"Nerede": "nerede", "Ne işe yarar": "ne", "Ne zaman": "zaman", "Nasıl": "nasil", "Alternatifler": "alternatif",
        "Senin projelerinde": "proje", "Dikkat": "dikkat", "Senaryo": "senaryo", "Anahtar": "anahtar",
        # hata defteri alanları
        "Ekran": "ekran", "Akış": "akis", "Sayılar": "sayilar", "Ağaç": "agac", "Karşılaştırma": "kars",
        "Etiket": "etiket", "Ne oldu": "olay", "Kök neden": "kok", "Nasıl yakalandı": "yakalama", "Düzeltme": "duzeltme", "Kural": "kural", "Koruma": "koruma"}
ETIKET = {"nerede": "Nerede", "ne": "Ne işe yarar", "zaman": "Ne zaman", "nasil": "Nasıl", "alternatif": "Alternatifler",
          "proje": "Senin projelerinde", "dikkat": "Dikkat", "olay": "Ne oldu", "kok": "Kök neden", "yakalama": "Nasıl yakalandı",
          "duzeltme": "Düzeltme", "kural": "Kural", "koruma": "Koruma"}
SIRA = ["nerede", "ne", "olay", "kok", "yakalama", "duzeltme", "kural", "koruma", "zaman", "nasil", "alternatif", "proje", "dikkat"]


def oku(ad):
    yol = KLASOR / f"{ad}.md"
    if not yol.exists():
        return None
    metin = defter_metni() if ad == "hata-defteri" else yol.read_text(encoding="utf-8")
    baslik = metin.splitlines()[0].lstrip("# ").strip()
    giris = metin.split("\n## ", 1)[0].split("\n", 1)[1].strip()
    bolumler, bolum, konu, alan, kod = [], None, None, None, False
    for satir in metin.splitlines():
        cit = satir.startswith("```")
        if not kod and satir.startswith("## "):
            bolum = {"ad": satir[3:].strip(), "konular": []}; bolumler.append(bolum); konu = None; alan = None
            continue
        if not kod and satir.startswith("### ") and bolum is not None:
            konu = {"ad": satir[4:].strip(), "satir": satir}; bolum["konular"].append(konu); alan = None
            continue
        if cit:
            kod = not kod
        if konu is None:
            continue
        m = None if (kod or cit) else re.match(r"^\*\*(.+?):\*\*\s*(.*)$", satir)
        if m and m.group(1) in ALAN:
            alan = ALAN[m.group(1)]; konu[alan] = m.group(2).strip()
        elif alan:
            konu[alan] = konu[alan] + "\n" + satir if konu[alan] else satir
    for b in bolumler:
        for k in b["konular"]:
            for a in list(k):
                if isinstance(k[a], str):
                    k[a] = k[a].strip()
    return baslik, giris, bolumler


def tek_satir(t, n=None):
    t = re.sub(r"```.*?```", " (komut bloğu) ", t, flags=re.S)
    t = " ".join(t.split())
    return t if not n or len(t) <= n else t[: n - 1].rsplit(" ", 1)[0] + "…"


def banka(dosya, ad, onek, kitapciklar):
    uniteler, sorular = [], []
    ayri = {s: f"docs/ogrenme/kitapcik/hata-defteri/{d}" for d, m in kayit_dosyalari() for s in m.splitlines() if s.startswith("### ")}
    for kad in kitapciklar:
        okunan = oku(kad)
        if okunan is None:
            continue
        baslik, giris, bolumler = okunan
        # Derinlik koruması (hata defteri: "Ortak kitapçıklar yüzeysel kaldı"): ortak konu
        # kitapçıkları sıfırdan başlar ve en az ORTAK_EN_AZ madde taşır.
        if not kad.startswith("projeler/") and kad != "hata-defteri":
            madde = sum(len(b_["konular"]) for b_ in bolumler)
            if not bolumler or not bolumler[0]["ad"].startswith("Sıfırdan"):
                raise SystemExit(f"{kad}: ortak kitapçık '## Sıfırdan: …' bölümüyle başlamalı (A'dan Z'ye konu anlatımı)")
            if kad in ISLEM_KAYDI and not any(b_["ad"].startswith("Bizim yaptıklarımız") for b_ in bolumler):
                raise SystemExit(f"{kad}: '## Bizim yaptıklarımız: …' bölümü yok; konuşmalarda yapılan işlemleri yaz")
            if madde < ORTAK_EN_AZ:
                raise SystemExit(f"{kad}: ortak kitapçıkta {madde} madde var, en az {ORTAK_EN_AZ} olmalı; konuyu genişlet")
        kisa = re.sub(r" (kitapçığı|el kitabı)$", "", baslik)
        uid = kad.replace("/", "-")
        uniteler.append({"id": uid, "ad": kisa, "giris": giris})
        n = 0
        for b in bolumler:
            for k in b["konular"]:
                hata = bool(k.get("olay"))
                eksik = [a for a in (("olay", "kok", "kural", "anahtar") if hata else ("ne", "anahtar")) if not k.get(a)]
                if eksik:
                    raise SystemExit(f"{kad} › {k['ad']}: eksik alan {eksik}")
                n += 1
                anahtar = [x.strip() for x in k["anahtar"].split(",") if x.strip()]
                kay = [{"dosya": (ayri.get(k["satir"]) if kad == "hata-defteri" else None) or f"docs/ogrenme/kitapcik/{kad}.md", "alinti": k["satir"]}]
                ip = [tek_satir(k.get("nerede") or f"{kisa} › {b['ad']}", 120), f"{kisa} › {b['ad']}", tek_satir(k.get("ne") or k["olay"], 40)]
                arka = "\n\n".join(f"**{ETIKET[a]}:** {k[a]}" for a in SIRA if k.get(a))
                ozet = {"konu": k["ad"], "arka": arka, **{a: k.get(a, "") for a in SIRA}}
                # Görseller: **Ekran:** dosya.webp | açıklama (birden çok satır olabilir), **Akış:** a → b → c, **Sayılar:** etiket = değer; …
                ekran = []
                for satir in (k.get("ekran") or "").splitlines():
                    yol, _, aciklama = satir.strip().lstrip("- ").partition("|")
                    yol = yol.strip().strip("`")
                    if yol:
                        if not (KOK / "docs/ogrenme/gorsel" / yol).exists():
                            raise SystemExit(f"{kad} › {k['ad']}: görsel yok: docs/ogrenme/gorsel/{yol}")
                        ekran.append({"src": yol, "alt": aciklama.strip() or k["ad"]})
                if ekran:
                    ozet["ekran"] = ekran
                if k.get("akis"):
                    ozet["akis"] = [x.strip() for x in re.split(r"\s*→\s*", " ".join(k["akis"].split())) if x.strip()]
                if k.get("agac"):  # girintili "- " satırları, ilk satır kök
                    satirlar = [x for x in k["agac"].splitlines() if x.strip()]
                    kok = {"ad": satirlar[0].strip().lstrip("- "), "alt": []}
                    yigin = [(-1, kok)]
                    for x in satirlar[1:]:
                        d = (len(x) - len(x.lstrip(" "))) // 2
                        dug = {"ad": x.strip().lstrip("- ").strip(), "alt": []}
                        while yigin[-1][0] >= d:
                            yigin.pop()
                        yigin[-1][1]["alt"].append(dug); yigin.append((d, dug))
                    ozet["agac"] = kok
                if k.get("kars"):  # "Başlık: madde; madde" satırları, en çok 4 sütun
                    sut = []
                    for x in k["kars"].splitlines():
                        bas, _, mad = x.strip().lstrip("- ").partition(":")
                        if bas.strip() and mad.strip():
                            sut.append({"baslik": bas.strip(), "maddeler": [m.strip() for m in mad.split(";") if m.strip()]})
                    ozet["kars"] = sut[:4]
                if k.get("sayilar"):
                    ozet["sayilar"] = [[a.strip(), b.strip()] for a, _, b in (x.partition("=") for x in k["sayilar"].split(";")) if a.strip() and b.strip()]
                if hata:
                    ozet["ne"] = f"{k['olay']} Kök neden: {k['kok']} Kural: {k['kural']}"
                    ortak = {"unite": uid, "bolum": b["ad"], "anahtar": anahtar, "ipuclari": ip, "kaynak": kay}
                    # Ayrı dosyadaki kaydın kimliği dosya adından: araya kayıt girince öğrenme ilerlemesi başka soruya kaymaz.
                    no = Path(kay[0]["dosya"]).stem if kay[0]["dosya"].startswith("docs/ogrenme/kitapcik/hata-defteri/") else f"{n:02d}"
                    sorular.append({"id": f"{onek}-{uid}-{no}", "tur": "yaz", "soru": f"{k['ad']}: ne olmuştu, kök neden neydi, bir daha nasıl önlenir?",
                                    "cevap": " ".join(f"{ETIKET[a]}: {tek_satir(k[a])}" for a in ["olay", "kok", "duzeltme", "kural", "koruma"] if k.get(a)), "ozet": ozet, **ortak})
                    sorular.append({"id": f"{onek}-{uid}-{no}k", "tur": "senaryo", "soru": f"Yeni bir işte şu riske yaklaşıyorsun: {tek_satir(k['kok'], 200)} Ne yaparsın?",
                                    "cevap": tek_satir(k["kural"]) + (" Koruma: " + tek_satir(k["koruma"]) if k.get("koruma") else ""), **ortak})
                    continue
                cevap = " ".join((ETIKET[a] + ": " if a != "ne" else "") + tek_satir(k[a]) for a in ["ne", "zaman", "proje", "dikkat"] if k.get(a))
                ortak = {"unite": uid, "bolum": b["ad"], "anahtar": anahtar, "ipuclari": ip, "kaynak": kay}
                sorular.append({"id": f"{onek}-{uid}-{n:02d}", "tur": "yaz", "soru": f"{k['ad']}: ne işe yarar, ne zaman kullanılır?",
                                "cevap": cevap, "ozet": ozet, **ortak})
                if k.get("nasil"):
                    sorular.append({"id": f"{onek}-{uid}-{n:02d}n", "tur": "yaz", "soru": f"{k['ad']}: adım adım nasıl yaparsın?",
                                    "cevap": k["nasil"], **ortak})
                if k.get("alternatif"):
                    sorular.append({"id": f"{onek}-{uid}-{n:02d}a", "tur": "mulakatci", "soru": f"{k['ad']}: başka hangi yollar var, neden bu?",
                                    "cevap": tek_satir(k["alternatif"]), **ortak})
                if k.get("senaryo"):
                    soru, _, scevap = k["senaryo"].partition("→")
                    if not scevap.strip():
                        raise SystemExit(f"{kad} › {k['ad']}: senaryoda → yok")
                    sorular.append({"id": f"{onek}-{uid}-{n:02d}s", "tur": "senaryo", "soru": soru.strip(), "cevap": scevap.strip(), **ortak})
    if not uniteler:
        (KOK / "docs/ogrenme" / dosya).unlink(missing_ok=True)
        return
    b = {"surum": 2, "proje": "ysfdurak.com", "ad": ad, "depo": "https://github.com/ysfdurak/ysfdurak.com",
         "aciklama": "docs/ogrenme/kitapcik/ dosyalarından tools/ogrenme-kitapcik.py ile üretilir; elle düzenleme, kitapçığı düzenle.",
         "uniteler": uniteler, "sorular": sorular}
    (KOK / "docs/ogrenme" / dosya).write_text(json.dumps(b, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(dosya, len(uniteler), "kitapçık,", len(sorular), "soru")


for eski in ["kitapcik-altyapi.json", "kitapcik-araclar.json"]:
    (KOK / "docs/ogrenme" / eski).unlink(missing_ok=True)
for dosya, (ad, onek, kitapciklar) in GRUPLAR.items():
    banka(dosya, ad, onek, kitapciklar)
