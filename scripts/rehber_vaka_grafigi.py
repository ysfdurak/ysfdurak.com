#!/usr/bin/env python3
"""Dikim hattı vakasının dört rehberdeki görsellerini (SVG) üretir.

Süreler: standart süre = 20 ölçümün ortalaması × 1,08 × 1,15 (saniye); beden tünel iki makinede ölçülen 206,7 sn.
GOZLEM: 70 anlık gözlem, zaman sırasıyla (C çalışıyor, A ayar, O operatör yok, M malzeme yok, T tamir).
OLCUM: adım, gerekli ölçüm sayısı, 20 ham ölçüm (saniye).
Çalıştırma: python3 scripts/rehber_vaka_grafigi.py
"""
from pathlib import Path

SURE = [("Tünel kırma (ütü)", 198.6), ("Ön tünel çizimi", 112.7), ("Etiket ve kart takma", 61.3), ("Birinci omuz çakma", 38.2),
        ("Yaka biyesi", 84.5), ("İkinci omuz çakma", 41.4), ("Kol biyeleri", 110.6), ("Yan kapama", 263.4), ("Etek reçme", 60.9),
        ("Tünel dikişi birleştirme", 97.4), ("Beden tünel takma", 388.9), ("Kol ileri geri dikişi", 92.7), ("Arma dikişi", 219.3)]
IKI_MAKINE = 206.7
SOL, EN, SATIR, UST = 214, 290, 34, 104
KIRMIZI, MAVI, GRI, YAZI = "#c2410c", "#1f5f8b", "#c9d3dd", "#1e293b"

GOZLEM = "AAACCCMCCOCCCOCCTCCCOCCCCAAACCCCCCCCOMCCCCCCCCCMMTAACCCCCCOCCCCCTOCCCO"
OLCUM = [
    ("Yaka biyesi", 9, [62, 77, 67, 72, 71, 69, 66, 73, 69, 65, 67, 70, 70, 65, 62, 72, 59, 65, 69, 70]),
    ("Omuz dikişi", 27, [33, 29, 32, 35, 28, 37, 31, 26, 26, 31, 29, 28, 32, 38, 35, 32, 29, 30, 22, 32]),
    ("Tünel birleştirme", 39, [78, 65, 69, 69, 61, 70, 74, 97, 98, 75, 81, 67, 65, 90, 71, 83, 92, 99, 76, 89]),
]

def ciz():
    x = lambda v: v / 400 * EN
    yuk = UST + SATIR * len(SURE) + 20
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 {yuk}" width="560" height="{yuk}" font-family="Arial, Helvetica, sans-serif" font-size="17" fill="{YAZI}">',
         f'<rect width="560" height="{yuk}" fill="#fff"/>']
    kutu = [(14, KIRMIZI, "İlk darboğaz"), (42, MAVI, "İkinci makineden sonraki darboğaz"), (70, GRI, "Diğer istasyonlar")]
    for ky, renk, ad in kutu:
        o.append(f'<rect x="14" y="{ky}" width="16" height="16" rx="3" fill="{renk}"/><text x="38" y="{ky + 14}">{ad}</text>')
    for i, (ad, v) in enumerate(SURE):
        y = UST + i * SATIR
        o.append(f'<text x="{SOL - 12}" y="{y + 18}" text-anchor="end">{ad}</text>')
        if ad == "Beden tünel takma":
            o.append(f'<rect x="{SOL}" y="{y}" width="{x(v):.1f}" height="24" rx="3" fill="#fde3d3" stroke="{KIRMIZI}" stroke-dasharray="5 4"/>')
            o.append(f'<rect x="{SOL}" y="{y}" width="{x(IKI_MAKINE):.1f}" height="24" rx="3" fill="{KIRMIZI}"/>')
            o.append(f'<text x="{SOL + x(IKI_MAKINE) + 8:.1f}" y="{y + 18}">2 makine: 207</text>')
            o.append(f'<text x="{SOL + x(v) + 8:.1f}" y="{y + 18}" font-weight="700">389</text>')
        else:
            k = ad == "Yan kapama"
            o.append(f'<rect x="{SOL}" y="{y}" width="{x(v):.1f}" height="24" rx="3" fill="{MAVI if k else GRI}"/>')
            o.append(f'<text x="{SOL + x(v) + 8:.1f}" y="{y + 18}"{" font-weight=%s" % chr(34) + "700" + chr(34) if k else ""}>{v:.0f}</text>')
    return "\n".join(o + ["</svg>", ""])


def svg(yuk, govde):
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 {yuk}" width="560" height="{yuk}" font-family="Arial, Helvetica, sans-serif" font-size="18" fill="{YAZI}">',
                      f'<rect width="560" height="{yuk}" fill="#fff"/>', *govde, "</svg>", ""])


def yaz(x, y, m, ek=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {ek}>{m}</text>'


KALIN, ORTA = 'font-weight="700"', 'text-anchor="middle"'


def ciz_kazanc():
    """Adımın hızlanması ile hattın hızlanması yan yana."""
    o = []
    for i, (ad, v, renk) in enumerate([("Beden tünel adımı", 88, KIRMIZI), ("Bütün hat", 48, MAVI)]):
        y = 24 + i * 96
        o += [yaz(20, y + 14, ad, KALIN), f'<rect x="20" y="{y + 26}" width="{v * 4.4:.0f}" height="42" rx="5" fill="{renk}"/>',
              yaz(32 + v * 4.4, y + 56, f"+%{v}", KALIN + ' font-size="26"')]
    return svg(206, o)


KILCIK_RENK = ["#1f5f8b", "#0f766e", "#7a5195", "#9a5b00", "#475569", "#3f6212"]


def kilcik(sorun, ust, alt):
    """Klasik yatay balık kılçığı: baş sağda, üç dal üstte, üç dal altta, nedenler dala yatay bağlanır. "*" ile başlayan neden öne çıkar."""
    orta, o = 262, []
    o += [f'<path d="M44 {orta}L10 {orta - 38}M44 {orta}L10 {orta + 38}" stroke="{YAZI}" stroke-width="6" stroke-linecap="round"/>',
          f'<line x1="44" y1="{orta}" x2="640" y2="{orta}" stroke="{YAZI}" stroke-width="6"/>',
          f'<path d="M634 {orta - 78}Q760 {orta - 62} 794 {orta}Q760 {orta + 62} 634 {orta + 78}Z" fill="{YAZI}"/>']
    o += [yaz(702, orta + 8 + (n - (len(sorun) - 1) / 2) * 28, m, KALIN + " " + ORTA + ' fill="#fff" font-size="22"') for n, m in enumerate(sorun)]
    for yon, dallar in ((-1, ust), (1, alt)):
        for k, (ad, ned) in enumerate(dallar):
            renk, cx = KILCIK_RENK[k + (3 if yon == 1 else 0)], 120 + k * 196
            uc = orta + yon * 206
            kx = lambda y: cx + 106 * (1 - abs(y - orta) / 206)
            o += [f'<line x1="{cx}" y1="{uc}" x2="{cx + 106}" y2="{orta}" stroke="{renk}" stroke-width="4"/>',
                  f'<rect x="{cx - 76}" y="{uc - 38 if yon == -1 else uc}" width="152" height="40" rx="7" fill="{renk}"/>',
                  yaz(cx, uc - 11 if yon == -1 else uc + 27, ad, KALIN + " " + ORTA + ' fill="#fff" font-size="22"')]
            for n, m in enumerate(ned):
                y, one = (112 if yon == -1 else 330) + n * 48, m.startswith("*")
                r = KIRMIZI if one else renk
                o += [f'<line x1="{max(4, kx(y) - 164):.1f}" y1="{y}" x2="{kx(y):.1f}" y2="{y}" stroke="{r}" stroke-width="{3 if one else 2}"/>',
                      yaz(kx(y - 24 if yon == -1 else y) - 8, y - 7, m.lstrip("*"), 'text-anchor="end" font-size="20"' + (f' fill="{KIRMIZI}" {KALIN}' if one else ""))]
    return svg(524, o).replace('viewBox="0 0 560', 'viewBox="0 0 800').replace('width="560" height', 'width="800" height')


def ciz_kilcik():
    """İş etüdü raporundaki balık kılçığı: dallar ve nedenler rapordan, yalnız kısaltıldı."""
    return kilcik(["Ara stok", "yığılması"], [("Yerleşim", ["kötü yerleşim", "gereksiz taşıma"]), ("Makine", ["malzeme eksik", "sık arıza", "eski teknoloji"]), ("Operatör", ["bilgisizlik", "yorgunluk"])],
                  [("Metot", ["iş tanımı eksik", "standart yok", "yanlış metot"]), ("Bakım", ["bilgisizlik", "bakım periyodu"]), ("Yönetim", ["kötü planlama", "yanlış karar"])])


def ciz_akis():
    """İşlem akış şeması (rapordaki tablo): 13 işlem, aralarında 12 taşıma, sonda 1 kontrol = 26 hareket. Bekleme ve depolama kayıtta yok."""
    X, SAT, UST0 = (338, 392, 446, 494, 536), 46, 64
    TASIMA, KONTROL, SOLUK = "#c2410c", "#0f766e", "#64748b"
    def sembol(k, x, y, dolgu, cizgi, r=12):
        g = f'fill="{dolgu}" stroke="{cizgi}" stroke-width="2.2" stroke-linejoin="round"'
        return (f'<circle cx="{x}" cy="{y}" r="{r}" {g}/>', f'<path d="M{x - r} {y - 5}h{r}v-6l{r + 1} 11l-{r + 1} 11v-6h-{r}z" {g}/>', f'<rect x="{x - r + 1}" y="{y - r + 1}" width="{2 * r - 2}" height="{2 * r - 2}" {g}/>',
                f'<path d="M{x - r + 2} {y - r + 1}h{r - 3}a{r - 1} {r - 1} 0 0 1 0 {2 * r - 2}h-{r - 3}z" {g}/>', f'<path d="M{x - r} {y - r + 2}h{2 * r}l-{r} {2 * r - 3}z" {g}/>')[k]
    son = UST0 + SAT * len(SURE)
    o = [f'<rect width="560" height="{UST0 - 8}" fill="{YAZI}"/>', yaz(38, 35, "İş", KALIN + ' fill="#fff"'), yaz(304, 35, "sn", KALIN + ' text-anchor="end" fill="#fff"')]
    o += [sembol(k, x, 28, "none", "#fff") for k, x in enumerate(X)]
    tur = [(0, 1, "#fdf1e7"), (1, 2, "#eef4fa"), (2, 13, "#fff")]
    o += [f'<rect x="0" y="{UST0 - 8 + a * SAT}" width="560" height="{(b - a) * SAT}" fill="{r}"/>' for a, b, r in tur]
    y = lambda i: UST0 + i * SAT + 10
    yol = []
    for i in range(len(SURE)):
        yol.append((X[0], y(i)))
        yol.append((X[1], y(i) + SAT / 2) if i < 12 else (X[2], y(i)))
    for i in range(len(SURE) + 1):
        o.append(f'<line x1="0" x2="560" y1="{UST0 - 8 + i * SAT}" y2="{UST0 - 8 + i * SAT}" stroke="#dbe2ea"/>')
    o.append('<polyline points="' + " ".join(f"{a},{b:.0f}" for a, b in yol) + f'" fill="none" stroke="{SOLUK}" stroke-width="2"/>')
    for i, (ad, sn) in enumerate(SURE):
        koyu = ad == "Beden tünel takma"
        o += [yaz(26, y(i) + 12, str(i + 1), 'text-anchor="end" fill="#475569"'), yaz(38, y(i) + 12, ad, KALIN if koyu else ""), yaz(304, y(i) + 12, f"{sn:.0f}", 'text-anchor="end"' + (" " + KALIN if koyu else "")), sembol(0, X[0], y(i), MAVI, MAVI)]
        if i < 12:
            o.append(sembol(1, X[1], y(i) + SAT / 2, TASIMA, TASIMA, 11))
    o += [sembol(2, X[2], y(12), KONTROL, KONTROL), f'<rect y="{son - 8}" width="560" height="44" fill="#eef1f5"/>', yaz(38, son + 20, "Toplam", KALIN), yaz(304, son + 20, "1.770", KALIN + ' text-anchor="end"')]
    o += [yaz(x, son + 20, m, KALIN + " " + ORTA) for x, m in zip(X, ("13", "12", "1", "?", "?"))]
    return svg(son + 36, o)


DURUM = [("C", "Çalışıyor", GRI, YAZI), ("A", "Ayar", "#c2410c", "#fff"), ("O", "Operatör yok", "#1f5f8b", "#fff"), ("M", "Malzeme yok", "#7a5195", "#fff"), ("T", "Tamir", "#1e293b", "#fff")]


def ciz_gozlem():
    """70 gözlem, zaman sırasıyla: duruşların günün hangi anında toplandığı görünür."""
    renk = {k: (r, y) for k, _, r, y in DURUM}
    o = [yaz(20, 28, "Günün başı", 'fill="#475569"')]
    for i, d in enumerate(GOZLEM):
        x, y = 20 + (i % 10) * 52.5, 42 + (i // 10) * 46
        o += [f'<rect x="{x:.1f}" y="{y}" width="47" height="40" rx="6" fill="{renk[d][0]}"/>']
        if d != "C":
            o.append(yaz(x + 23.5, y + 27, d, KALIN + " " + ORTA + f' fill="{renk[d][1]}"'))
    o.append(yaz(540, 384, "Günün sonu", 'fill="#475569" text-anchor="end"'))
    for i, (k, ad, r, _) in enumerate(DURUM):
        x, y = 20 + (i % 2) * 270, 408 + (i // 2) * 32
        o += [f'<rect x="{x}" y="{y}" width="20" height="20" rx="4" fill="{r}"/>', yaz(x + 30, y + 16, f"{ad}: {GOZLEM.count(k)}" + ("" if k == "C" else f" ({k})"))]
    return svg(506, o)


def ciz_aralik():
    """Duruş payının güven aralığı: 70 ve 332 gözlem."""
    p, o = 1 - GOZLEM.count("C") / len(GOZLEM), []
    x = lambda v: 20 + v * 1000          # %0–%50 → 20–520
    for v in range(0, 51, 10):
        o += [f'<line x1="{x(v / 100):.0f}" y1="20" x2="{x(v / 100):.0f}" y2="196" stroke="#e2e8f0"/>', yaz(x(v / 100), 222, f"%{v}", ORTA + ' fill="#475569"')]
    for i, (n, renk) in enumerate([(70, KIRMIZI), (332, MAVI)]):
        e, y = 1.96 * (p * (1 - p) / n) ** 0.5, 34 + i * 86
        a, b = x(p - e), x(p + e)
        o += [yaz(20, y + 14, f"{n} gözlem", KALIN), f'<rect x="{a:.1f}" y="{y + 28}" width="{b - a:.1f}" height="24" rx="12" fill="{renk}"/>', f'<circle cx="{x(p):.1f}" cy="{y + 40}" r="6" fill="#fff"/>',
              yaz(a - 8, y + 46, f"{(p - e) * 100:.1f}".replace(".", ","), 'text-anchor="end"'), yaz(b + 8, y + 46, f"{(p + e) * 100:.1f}".replace(".", ","))]
    return svg(236, o)


def ciz_dagilim():
    """Üç adımda 20'şer ölçümün kendi ortalamasına göre dağılımı."""
    o, x = [], lambda r: 280 + (r - 1) * 720    # ortalama = 280, ±%35 → 28–532
    for v in (-30, -15, 0, 15, 30):
        o += [f'<line x1="{x(1 + v / 100):.0f}" y1="14" x2="{x(1 + v / 100):.0f}" y2="344" stroke="{"#64748b" if v == 0 else "#e2e8f0"}" stroke-width="{2 if v == 0 else 1}"/>',
              yaz(x(1 + v / 100), 368, "ortalama" if v == 0 else f"{'+' if v > 0 else '−'}%{abs(v)}", ORTA + ' fill="#475569"')]
    for i, (ad, gerek, olc) in enumerate(OLCUM):
        y, ort, dolu = 18 + i * 112, sum(olc) / len(olc), {}
        renk = MAVI if gerek <= 20 else KIRMIZI
        o += [f'<text x="20" y="{y + 18}" {KALIN} stroke="#fff" stroke-width="6" paint-order="stroke">{ad}</text>',
              f'<text x="540" y="{y + 18}" {KALIN} text-anchor="end" fill="{renk}" stroke="#fff" stroke-width="6" paint-order="stroke">{gerek} ölçüm gerekli</text>']
        for v in sorted(olc):
            kova = round(x(v / ort) / 13)
            dolu[kova] = dolu.get(kova, 0) + 1
            o.append(f'<circle cx="{x(v / ort):.1f}" cy="{y + 90 - (dolu[kova] - 1) * 14}" r="6.5" fill="{renk}" fill-opacity=".8" stroke="#fff"/>')
        o.append(f'<line x1="20" y1="{y + 98}" x2="540" y2="{y + 98}" stroke="#94a3b8"/>')
    return svg(384, o)


if __name__ == "__main__":
    kok = Path(__file__).resolve().parent.parent / "public/img/rehber"
    for ad, f in {"hat-dengeleme/vaka-akis": ciz_akis, "hat-dengeleme/vaka-dikim-hatti": ciz, "hat-dengeleme/vaka-kazanc": ciz_kazanc, "5-neden/vaka-balik-kilcigi": ciz_kilcik,
                  "is-orneklemesi/vaka-70-gozlem": ciz_gozlem, "is-orneklemesi/vaka-guven-araligi": ciz_aralik, "zaman-etudu/vaka-dagilim": ciz_dagilim}.items():
        (kok / f"{ad}.svg").write_text(f(), encoding="utf-8")
        print(ad)
