#!/usr/bin/env python3
"""Rehberlerdeki öğretici şemalar (SVG). Sayılar rehber metnindeki örneklerle aynıdır; metin değişirse burası da değişir.

Çalıştırma: python3 scripts/rehber_semalari.py
"""
from pathlib import Path

from rehber_vaka_grafigi import GRI, IKI_MAKINE, KALIN, KIRMIZI, MAVI, ORTA, YAZI, svg, yaz

YUM, SOLUK = "#e6eef5", "#475569"


GRUP = [("Ütü", [198.6], 2), ("Çizim", [112.7], 1), ("Etiket, birinci omuz", [61.29, 38.19], 1), ("Yaka biyesi, ikinci omuz, kol biyeleri", [84.5, 41.4, 110.6], 2), ("Yan kapama, etek reçme", [263.4, 60.9], 3),
        ("Tünel birleştirme", [97.4], 1), ("Beden tünel", [2 * IKI_MAKINE], 4), ("Kol ileri geri", [92.7], 1), ("Arma", [219.3], 2)]
TAKT = 450 * 60 / 220


def ciz_yamazumi():
    """Dikim hattı, dikim işleri kendi içinde dağıtılmış: çubuk = kişi başına yük, çizgi = takt. Mavi: birleştirilen işler."""
    k, o = 450 / 135, []
    for i, (ad, sure, kisi) in enumerate(GRUP):
        y, x = 52 + i * 62, 16
        o.append(yaz(16, y, ad + (f" ×{kisi}" if kisi > 1 else ""), KALIN + ' font-size="17"'))
        for n, s in enumerate(sure):
            w = s / kisi * k
            o.append(f'<rect x="{x:.1f}" y="{y + 8}" width="{w - 2:.1f}" height="28" rx="4" fill="{((MAVI, "#3f7fab")[n % 2] if len(sure) > 1 else GRI)}"/>')
            if len(sure) > 1:
                o.append(yaz(x + w / 2 - 1, y + 28, f"{s / kisi:.0f}", ORTA + ' font-size="15" fill="#fff"'))
            x += w
        o.append(yaz(16 + TAKT * k + 12, y + 29, f"{sum(sure) / kisi:.0f} sn", KALIN + ' font-size="18"'))
    xt = 16 + TAKT * k
    o += [f'<line x1="{xt:.1f}" y1="28" x2="{xt:.1f}" y2="592" stroke="{KIRMIZI}" stroke-width="2.5" stroke-dasharray="7 5"/>', yaz(xt, 20, "takt 123 sn", f'text-anchor="middle" fill="{KIRMIZI}" {KALIN} font-size="16"')]
    return svg(602, o)


def ciz_gozlem_hata():
    """Hata payı küçüldükçe gereken gözlem (p = 0,5, %95)."""
    o = []
    for i, (e, n) in enumerate([(10, 97), (5, 385), (3, 1068), (2, 2401)]):
        y, w = 20 + i * 54, n / 2401 * 350
        o += [yaz(20, y + 25, f"±{e} puan", KALIN), f'<rect x="120" y="{y}" width="{w:.1f}" height="36" rx="4" fill="{MAVI if e == 5 else GRI}"/>', yaz(128 + w, y + 25, f"{n:,}".replace(",", "."), KALIN)]
    return svg(242, o)


def ciz_5neden():
    """Taiichi Ohno'nun duran makine örneği (Toyota Production System, 1988, s. 17)."""
    ad = ["Makine durdu", "Aşırı yük, sigorta attı", "Yatak yeterince yağlanmıyor", "Yağ pompası yeterince basmıyor", "Pompa mili aşınmış", "Süzgeç yok, metal talaşı giriyor"]
    o = []
    for i, m in enumerate(ad):
        x, y, son = 20 + i * 26, 14 + i * 76, i == len(ad) - 1
        renk = KIRMIZI if i == 0 else MAVI if son else GRI
        o += [f'<rect x="{x}" y="{y}" width="390" height="46" rx="8" fill="{renk if i == 0 or son else YUM}" stroke="{renk}"/>',
              yaz(x + 195, y + 29, m, ORTA + (f' {KALIN} fill="#fff"' if i == 0 or son else ""))]
        if not son:
            o += [f'<path d="M{x + 60} {y + 48}v22m-6 -7l6 7l6 -7" fill="none" stroke="{SOLUK}" stroke-width="2.5"/>', yaz(x + 78, y + 67, "neden?", f'fill="{SOLUK}" font-size="16"')]
        if i == 0 or son:
            o.append(yaz(x + 402 if i == 0 else x - 12, y + 29, "belirti" if i == 0 else "kök neden", KALIN + f' fill="{renk}"' + ("" if i == 0 else ' text-anchor="end"')))
    return svg(454, o)


def ciz_sure():
    """Ortalamadan standart süreye: 12,39 → 13,01 → 14,78."""
    o, k = [], 26
    for i, (m, v, par) in enumerate([("Ortalama süre", "12,39", [(12.39, GRI, "ölçülen")]), ("Normal süre (tempo %105)", "13,01", [(12.39, GRI, ""), (.62, MAVI, "")]),
                                     ("Standart süre (tolerans %12)", "14,78", [(12.39, GRI, ""), (.62, MAVI, ""), (1.77, KIRMIZI, "")])]):
        y, x = 12 + i * 76, 20
        o.append(yaz(20, y + 16, m, KALIN))
        for s, r, _ in par:
            o.append(f'<rect x="{x:.1f}" y="{y + 26}" width="{s * k:.1f}" height="34" fill="{r}"/>')
            x += s * k
        o.append(yaz(x + 10, y + 50, f"{v} sn", KALIN + ' font-size="20"'))
    for x, r, m in [(20, GRI, "ölçülen"), (150, MAVI, "tempo farkı"), (310, KIRMIZI, "tolerans")]:
        o += [f'<rect x="{x}" y="246" width="18" height="18" rx="3" fill="{r}"/>', yaz(x + 26, 261, m)]
    return svg(278, o)


if __name__ == "__main__":
    kok = Path(__file__).resolve().parent.parent / "public/img/rehber"
    for ad, f in {"hat-dengeleme/vaka-yamazumi": ciz_yamazumi, "is-orneklemesi/gozlem-ve-hata": ciz_gozlem_hata,
                  "5-neden/neden-zinciri": ciz_5neden, "zaman-etudu/sure-basamaklari": ciz_sure}.items():
        (kok / f"{ad}.svg").write_text(f(), encoding="utf-8")
        print(ad)
