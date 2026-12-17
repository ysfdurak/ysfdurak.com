"""Fine-Kinney rehberinin örnek tablosu: çarpımlar, sınıf adları ve matris çizimi birbirini tutuyor mu (TR ve EN)."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from rehber_risk_matrisi import ORNEK, sinif  # noqa: E402

KOK = Path(__file__).resolve().parents[1] / "src/pages"
REHBER = {"tr/rehber/fine-kinney-risk-analizi.md": (["Önemsiz", "Olası", "Önemli", "Yüksek", "Tolerans gösterilemez"], ["Katlanılabilir", "Orta", "Önemli", "Katlanılamaz"]),
          "en/guides/fine-kinney-risk-assessment.md": (["Acceptable", "Possible", "Substantial", "High", "Very high"], ["Tolerable", "Moderate", "Substantial", "Intolerable"])}


def fk_sinif(r):
    return sum(r >= s for s in (20, 70, 200, 400))


class RiskOrnegi(unittest.TestCase):
    def test_tablolar(self):
        for yol, (fk, lt) in REHBER.items():
            metin = (KOK / yol).read_text(encoding="utf-8")
            bulunan = re.findall(r"^\| \*\*([A-F])\.?\*\*.*$", metin, re.M)
            self.assertEqual(sorted(bulunan), sorted("AABBCCDDEEFF"), yol)
            for m in re.finditer(r"^\| \*\*([A-F])(\.?)\*\*(.*)$", metin, re.M):
                once, sonra, matris = ORNEK[m[1]]
                bekle = once if m[2] else sonra
                o, f, s, r, ad = re.search(r"([\d.,]+) × (\d+) × (\d+) = \*\*(\d+)\*\* ([^|]+?) \|", m[3]).groups()
                self.assertEqual((float(o.replace(",", ".")), int(f), int(s)), bekle, (yol, m[1]))
                self.assertAlmostEqual(bekle[0] * bekle[1] * bekle[2], int(r), msg=(yol, m[1]))
                self.assertEqual(ad, fk[fk_sinif(int(r))], (yol, m[1]))
                if m[2]:
                    p, s, r, ad = re.search(r"\| (\d) × (\d) = \*\*(\d+)\*\* ([^|]+?) \|$", m[3]).groups()
                    self.assertEqual((int(p), int(s)), matris, (yol, m[1]))
                    self.assertEqual((int(p) * int(s), ad), (int(r), lt[sinif(int(r))]), (yol, m[1]))


if __name__ == "__main__":
    unittest.main()
