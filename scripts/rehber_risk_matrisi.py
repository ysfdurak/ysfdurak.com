#!/usr/bin/env python3
"""Fine-Kinney rehberindeki L tipi (5×5) matris çizimi, Türkçe ve İngilizce. Harfler rehberdeki örnek tablonun satırlarıdır.

Çalıştırma: python3 scripts/rehber_risk_matrisi.py  (ORNEK, test_risk_matrisi.py ile rehber tablosuna karşı denetlenir)
"""
from pathlib import Path

from rehber_vaka_grafigi import KALIN, ORTA, svg, yaz

KOK = Path(__file__).resolve().parents[1] / "public/img/rehber"
# harf: (Fine-Kinney O, F, Ş), (önlem sonrası O, F, Ş), (matris O, Ş)
ORNEK = {
    "A": ((3, 6, 40), (0.5, 6, 40), (3, 5)),
    "B": ((6, 10, 7), (1, 6, 7), (4, 3)),
    "C": ((3, 6, 15), (0.5, 6, 15), (3, 4)),
    "D": ((3, 6, 40), (0.5, 6, 40), (3, 5)),
    "E": ((6, 6, 3), (1, 6, 3), (4, 2)),
    "F": ((3, 6, 7), (1, 6, 7), (3, 3)),
}
DIL = {"tr": ("Şiddet", "Olasılık", ["Katlanılabilir (1–6)", "Orta (8–12)", "Önemli (15–20)", "Katlanılamaz (25)"], "fine-kinney/l-tipi-matris.svg"),
       "en": ("Severity", "Probability", ["Tolerable (1–6)", "Moderate (8–12)", "Substantial (15–20)", "Intolerable (25)"], "en/risk-matrix-5x5.svg")}
RENKLER = [("#d6eadf", "#14532d"), ("#fbe7b2", "#713f12"), ("#f3b08c", "#7c2d12"), ("#b42318", "#ffffff")]


def sinif(puan):
    return 0 if puan <= 6 else 1 if puan <= 12 else 2 if puan <= 20 else 3


def ciz(dil):
    sid, ola, adlar, yol = DIL[dil]
    o, w, h, x0, y0 = [], 88, 62, 82, 62
    o += [yaz(x0 + 2.5 * w, 22, sid, ORTA + f' {KALIN}'), f'<g transform="translate(30 {y0 + 2.5 * h}) rotate(-90)">' + yaz(0, 0, ola, ORTA + f' {KALIN}') + "</g>"]
    for s in range(1, 6):
        o += [yaz(x0 + (s - .5) * w, 50, str(s), ORTA), yaz(62, y0 + (s - .5) * h + 6, str(s), ORTA)]
        for p in range(1, 6):
            zemin, yazi = RENKLER[sinif(p * s)]
            x, y = x0 + (s - 1) * w, y0 + (p - 1) * h
            o += [f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="{h - 4}" rx="6" fill="{zemin}"/>', yaz(x + 12, y + 24, str(p * s), f'fill="{yazi}" font-size="17"')]
            for n, k in enumerate(k for k, v in ORNEK.items() if v[2] == (p, s)):
                cx = x + w - 22 - n * 30  # aynı hücrede birden çok tehlike yan yana
                o += [f'<circle cx="{cx}" cy="{y + h - 22}" r="14" fill="#1e293b"/>', yaz(cx, y + h - 16, k, ORTA + f' {KALIN} fill="#fff" font-size="16"')]
    for i, ad in enumerate(adlar):
        x, y = 84 + i % 2 * 225, 396 + i // 2 * 30
        o += [f'<rect x="{x}" y="{y - 14}" width="18" height="18" rx="4" fill="{RENKLER[i][0]}"/>', yaz(x + 26, y + 1, ad, 'font-size="16"')]
    hedef = KOK / yol
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(svg(440, o), encoding="utf-8")


if __name__ == "__main__":
    for d in DIL:
        ciz(d)
