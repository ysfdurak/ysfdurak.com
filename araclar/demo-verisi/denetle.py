"""Demo verisi denetimi: evrene bağlı projelerin örnek verisi ortak Yıldız Ev & Yaşam evreniyle tutarlı mı?

    python3 araclar/demo-verisi/denetle.py --depolar /tmp/pf/*        # taze klonlar
    python3 araclar/demo-verisi/denetle.py --depolar ../emanet --json

Envanterde "evren": true olan her depoda üç şeye bakar:
  evren-kopyasi-yok    depoda evren paketi kopyası (evren.json, "_kaynak" anahtarlı) yok ("dolayli" depolarda aranmaz)
  evren-disi-kisi      örnek veri dosyasında evrende olmayan bir kişi adı geçiyor (ör. kendi uydurduğu "Ayşe Yılmaz")
  evren-disi-ekipman   örnek veri dosyasında evrende olmayan bir ekipman kodu geçiyor (ör. FL-09)
Kopyanın kaynaktan ayrılmasını haftalık güvenlik taraması ("kopya-sapma") bildirir; burada tekrar edilmez.

Kural (hata defteri, 18.12.2026): örnek veri sahada mantıklı ve projeler arasında tutarlı olur; aynı kişi bir
uygulamada şef, öbüründe amir olmaz. Kişi, ekipman, depo ve mağaza evrenden gelir; proje yalnız kendi kayıtlarını üretir.
Çıkış kodu: bulgu varsa 1.
"""
import argparse, json, os, re, sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EVREN = os.path.join(KOK, "sablonlar/evren/evren.json")
ENVANTER = os.path.join(KOK, "araclar/portfoy/envanter.json")

# Örnek veri dosyası sayılan yollar: üretici, katalog, tohum, vitrin, örnek veri.
ORNEK = re.compile(r"(katalog|seed|uretici|uret\.|ana-veri|sample|ornek|örnek|demo|vitrin|test-verisi|veri_uret|veri-uret|fixture)", re.I)
ATLA = re.compile(r"(^|/)(\.git|node_modules|dist|build|vendor|docs|\.wrangler|__pycache__)(/|$)|evren\.json$|i18n[^/]*\.(js|json|py)$|/en\.json$")
UZANTI = (".js", ".mjs", ".ts", ".tsx", ".json", ".py", ".csv", ".sql")
EKIPMAN = re.compile(r"\b(FL|RT|KV|SR|ST|TP|KP)-(\d{2})\b")

# Sık Türkçe adlar ve soyadlar: evren dışı kişiyi yakalamak için (evrendekiler de eklenir).
ADLAR_TR = set("""Ahmet Mehmet Mustafa Ali Hüseyin Hasan İbrahim İsmail Osman Yusuf Murat Ömer Ramazan Halil Süleyman Abdullah
Fatma Ayşe Emine Hatice Zeynep Elif Meryem Şerife Zehra Sultan Hanife Merve Esra Büşra Özlem Gülşen Derya Ebru Selin
Burak Emre Can Cem Serkan Hakan Oğuz Tolga Kemal Volkan Okan Rıza Kerem Sinan Barış Deniz Kaan Onur Gizem Seda Nazlı
Berk Koray Pınar Tuğba Sibel Fatih Uğur Yasin Engin Erkan Cengiz Sevgi Halil Mert Nihat Ozan Ercan Tuncay Gamze Duygu""".split())
SOYADLAR_TR = set("""Yılmaz Kaya Demir Şahin Çelik Yıldız Yıldırım Öztürk Aydın Özdemir Arslan Doğan Kılıç Aslan Çetin Kara Koç Kurt
Özkan Şimşek Polat Ateş Uçar Ekinci Erdem Aksoy Güneş Tekin Acar Bulut Avcı Güler Şen Öz Karaca Keskin Tan Yavuz Sezer
Aktaş Aksu Ergin Yalçın Balcı Turan Durmuş Karakaya Bozkurt Kılınç Tunç Duru Coşkun Kaplan Işık Er Ural Sarı Çakır""".split())


def evren():
    e = json.load(open(EVREN, encoding="utf-8"))
    adlar = {k["ad"] for k in e["kisiler"]} | {k["ad_en"] for k in e["kisiler"]}
    kodlar = {x["kod"] for x in e["ekipmanlar"]}
    ilk = {a.split()[0] for a in adlar} | ADLAR_TR
    son = {a.split()[-1] for a in adlar} | SOYADLAR_TR
    return adlar, kodlar, ilk, son


def evren_depolari():
    """Kapsamdaki depolar: ad → "true" (kopya taşır) ya da "dolayli" (evrene bağlı başka servisten okur)."""
    d = json.load(open(ENVANTER, encoding="utf-8"))["depolar"]
    return {k: ("dolayli" if v["evren"] == "dolayli" else "true") for k, v in d.items() if v.get("evren")}


def dosyalar(depo):
    for kok, klasorler, adlar in os.walk(depo):
        klasorler[:] = [k for k in klasorler if not ATLA.search(os.path.relpath(os.path.join(kok, k), depo) + "/")]
        for a in adlar:
            yol = os.path.relpath(os.path.join(kok, a), depo)
            if a.endswith(UZANTI) and not ATLA.search(yol):
                yield yol


def denetle(depo, ev=None, dolayli=False):
    adlar, kodlar, ilk, son = ev or evren()
    bulgu = []
    kopya = False
    for kok, _, ds in os.walk(depo):
        if "/.git" in kok or "node_modules" in kok:
            continue
        for a in ds:
            if a == "evren.json":
                bas = open(os.path.join(kok, a), encoding="utf-8", errors="replace").read(300)
                if '"_kaynak": "ysfdurak.com/sablonlar/evren/evren.json"' in bas:
                    kopya = True
    if not kopya and not dolayli:
        bulgu.append(("evren-kopyasi-yok", "", "Depoda evren paketi kopyası yok: bash sablonlar/evren/esitle.sh <depo>"))
    kisi_re = re.compile(r"\b([A-ZÇĞİÖŞÜ][a-zçğıöşü]+) ([A-ZÇĞİÖŞÜ][a-zçğıöşü]+)\b")
    for yol in dosyalar(depo):
        if not ORNEK.search(yol):
            continue
        try:
            t = open(os.path.join(depo, yol), encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        gorulen = set()
        for m in kisi_re.finditer(t):
            ad = m.group(0)
            if m.group(1) in ilk and m.group(2) in son and ad not in adlar and ad not in gorulen:
                gorulen.add(ad)
                bulgu.append(("evren-disi-kisi", yol, ad))
        for m in EKIPMAN.finditer(t):
            if m.group(0) not in kodlar and m.group(0) not in gorulen:
                gorulen.add(m.group(0))
                bulgu.append(("evren-disi-ekipman", yol, m.group(0)))
    return bulgu


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--depolar", nargs="+", required=True)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ev, kapsam = evren(), evren_depolari()
    sonuc = {}
    for d in a.depolar:
        ad = os.path.basename(os.path.normpath(d))
        if ad in kapsam:
            sonuc[ad] = denetle(d, ev, kapsam[ad] == "dolayli")
    if a.json:
        print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    else:
        for ad, b in sorted(sonuc.items()):
            print(f"{ad}: {'temiz' if not b else f'{len(b)} bulgu'}")
            for kural, yol, ne in b[:25]:
                print(f"  {kural:20} {yol} {ne}")
            if len(b) > 25:
                print(f"  … {len(b) - 25} bulgu daha")
        eksik = set(kapsam) - set(sonuc)
        if eksik:
            print("Denetlenemeyen (klon verilmedi):", ", ".join(sorted(eksik)))
    sys.exit(1 if any(sonuc.values()) else 0)


if __name__ == "__main__":
    main()
