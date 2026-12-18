"""Evren kitabını (README.md) evren.json'dan üretir: python3 sablonlar/evren/kitap.py
Giriş ve kurallar kitap_giris.md'de elle yazılır; şirket, organizasyon, olaylar ve satış bölümleri veriden gelir."""
import collections, json, os

D = os.path.dirname(os.path.abspath(__file__))
e = json.load(open(os.path.join(D, "evren.json"), encoding="utf-8"))
K = {k["kod"]: k for k in e["kisiler"]}
nokta = lambda n: f"{n:,}".replace(",", ".")
out = [open(os.path.join(D, "kitap_giris.md"), encoding="utf-8").read().replace("{surum}", e["surum"]).rstrip() + "\n"]
out.append(f"## Şirket\n\n{e['sirket']['ad']} bir ev ve yaşam perakendecisidir: mobilya, ev tekstili, mutfak, banyo, aydınlatma, "
           f"dekorasyon. Merkez {e['sirket']['merkez']}. {len(e['magazalar'])} mağaza, {len(e['depolar'])} depo, {len(e['kisiler'])} kişi.\n")
out.append("| Kod | Depo | Şehir | Tür | Alan (m²) | Rampa kabul / sevk | Vardiya | Günlük koli kabul |\n|---|---|---|---|---|---|---|---|")
for d in e["depolar"]:
    out.append(f"| {d['kod']} | {d['ad']} | {d['sehir']} | {d['tur']} | {nokta(d['alan_m2'])} | {d['rampa_kabul']} / {d['rampa_sevk']} | {d['vardiya']} | {nokta(d['gunluk_koli_kabul'])} |")
for t in e.get("tesisler", []):
    out.append(f"\nÜretim tesisi: **{t['ad']}** ({t['kod']}, {t['sehir']}), {nokta(t['alan_m2'])} m², {t['vardiya']} vardiya; şirketin kendi markalı mobilyasını üretir ve {t['besledigi_depo']}'yi besler. İvme'deki Üretim Müdürlüğü burasıdır.")
out.append("\nMal kabul **koli bazlıdır** (randevu kapasitesi koli ile planlanır). Gebze üç vardiya çalışır: 08–16, 16–24, 00–08.\n\n## Organizasyon\n")
TOPLU = ("operator", "magaza_muduru", "personel")
def agac(kod, g=0):
    x = K[kod]
    out.append("  " * g + f"- **{x['ad']}**, {x['unvan']} · {x['depo']}" + (f" · {x['vardiya']}. vardiya" if x["vardiya"] else ""))
    for a in [k for k in e["kisiler"] if k["yonetici"] == kod and k["rol"] not in TOPLU]:
        agac(a["kod"], g + 1)
    alt = [k for k in e["kisiler"] if k["yonetici"] == kod and k["rol"] in TOPLU]
    if alt:
        out.append("  " * (g + 1) + "- " + ", ".join(o["ad"] for o in alt) + f" ({alt[0]['unvan'].lower()})")
agac("K-LAKSU")
out.append("\nSüreç geliştirme uzmanları bağlı oldukları depo ya da fabrika müdürüne raporlar; İvme'de bölüm sorumlusu onlardır, kazancı onlar girer, depo/fabrika müdürü onaylar. Merkezdeki Süreç Geliştirme birimi (Arda Özen) öneri sistemini yürütür ve puanlar.\n\n## Olay takvimi\n")
for o in e["olaylar"]:
    out.append(f"- **{o['tarih']}** · {o['ad']} ({o['depo']}): {o['ozet']}")
yil, kat, mag = collections.Counter(), collections.Counter(), collections.Counter()
for s in e["satis_aylik"]:
    if s["ay"].startswith("2026"):
        yil[s["ay"]] += s["ciro"]; kat[s["kategori"]] += s["ciro"]; mag[s["magaza"]] += s["ciro"]
ad = {k["kod"]: k["ad"] for k in e["kategoriler"]}
madi = {m["kod"]: f"{m['ad']} ({m['sehir']})" for m in e["magazalar"]}
out.append(f"\n## Satış (2026)\n\n2026 toplam ciro yaklaşık **{round(sum(yil.values()) / 1e6)} milyon ₺**. Mevsimsellik: Kasım indirimi en yüksek, "
           "Ocak en düşük, bahçe ürünleri nisan–temmuz.\n\n| Kategori | Ciro (milyon ₺) |\n|---|---|")
out += [f"| {ad[k]} | {round(v / 1e6)} |" for k, v in kat.most_common()]
out.append("\n| Mağaza | Ciro (milyon ₺) |\n|---|---|")
out += [f"| {madi[k]} | {round(v / 1e6)} |" for k, v in mag.most_common()]
out.append("\n## Ekipman\n\n" + ", ".join(f"{x['kod']} ({x['depo']}, {x['bolge']})" for x in e["ekipmanlar"]) + ".\n\n"
           "Arıza türleri, bakım periyotları ve uzmanlıklar Arıza Defteri'nin kataloğundadır (TPM ailesi aynı kodları kullanır).\n")
open(os.path.join(D, "README.md"), "w", encoding="utf-8").write("\n".join(out))
