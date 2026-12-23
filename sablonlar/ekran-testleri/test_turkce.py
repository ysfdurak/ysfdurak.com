"""turkce bölümü: İngilizce ekranda ve indirilen dosyada kalan Türkçe bulunmalı, düzgün sayfada hiçbir şey çıkmamalı (Playwright Chromium ister).

Çalıştırma: python3 -m unittest sablonlar/ekran-testleri/test_turkce.py
"""
import base64
import io
import os
import sys
import unittest
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ekran_testleri import Kosu, dosya_metinleri, sync_playwright, turkce_mi  # noqa: E402


def kitap(sayfa, hucre, formul):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        z.writestr("xl/workbook.xml", f'<workbook><sheets><sheet name="{sayfa}" sheetId="1"/></sheets></workbook>')
        z.writestr("xl/sharedStrings.xml", f"<sst><si><t>{hucre}</t></si></sst>")
        z.writestr("xl/worksheets/sheet1.xml", f'<worksheet><c r="A1" t="s"><v>0</v></c><c r="B1"><f>IF(A1=1,&quot;{formul}&quot;,1)</f><v>1</v></c></worksheet>')
    return base64.b64encode(b.getvalue()).decode()


def sayfa(govde, x):
    return (f"<!doctype html><meta charset=utf-8><title>Report</title>{govde}<a id=excel download=report.xlsx "
            f"href='data:application/octet-stream;base64,{x}'>Download</a>")


EVREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evren")
BOZUK = sayfa("<h1>Settings</h1><p>Müdürlük</p><button title='Kaydet'>Save</button><input placeholder='Gider kodu'>"
              "<select><option>All<option>Depolama</select>", kitap("Giderler", "Toplam", "Lehte"))
DUZGUN = sayfa("<h1>Settings</h1><button>Türkçe</button><p translate=no>Ayşe Yılmaz</p><p>Item plan_toplam1</p><p>Prepared by Yusuf Işık</p>"
               "<select><option>All<option>Storage</select><p hidden>Gizli yazı</p>", kitap("Costs", "Total", "Favourable"))


class Turkce(unittest.TestCase):
    def kos(self, icerik, **ek):
        with sync_playwright() as p:
            t = p.chromium.launch()
            k = Kosu(t, "http://ornek.test/", {"bekle_ms": 50, "duzen": [""], "dosya": [{"ad": "Excel", "sayfa": "", "indir": "#excel"}],
                                               "turkce": {"izin": ["Yusuf Işık"], **ek}, "_klasor": EVREN})
            eski = k.t.new_context

            def baglam(**a):
                b = eski(**a)
                b.route("**/*", lambda r: r.fulfill(body=icerik, content_type="text/html; charset=utf-8"))
                return b
            k.t = type("T", (), {"new_context": staticmethod(baglam)})()
            k.kos("turkce")
            t.close()
        return "\n".join(k.bulgu)

    def test_kalan_turkce_bulunur(self):
        cikti = self.kos(BOZUK)
        for beklenen in ("Müdürlük", "Kaydet", "Gider kodu", "Depolama", "Giderler", "Toplam", "Lehte"):
            self.assertIn(beklenen, cikti)

    def test_duzgun_sayfada_susar(self):
        self.assertEqual(self.kos(DUZGUN), "")

    def test_ingilizcede_turkce_kisi_adi_bulgudur(self):
        cikti = self.kos(sayfa("<p>Owner: Kaan Aydemir</p><p>Ben Archer</p><p>Backup: Owen Carter, İzmir</p>", kitap("Costs", "Total", "Favourable")), evren="evren.json")
        self.assertIn("Kaan Aydemir", cikti)
        self.assertNotIn("Ben Archer", cikti)
        self.assertNotIn("Owen Carter", cikti)

    def test_sozcuk_kurallari(self):
        self.assertTrue(turkce_mi("Toplam (TL)"))
        self.assertTrue(turkce_mi("giderler", sozcukler={"giderler"}))
        self.assertFalse(turkce_mi("Total cost, plan_toplam1, SKU-ve2"))
        self.assertFalse(turkce_mi("Seen by Ayşe Y.", izin=["/[A-Z][a-zçğışöü]+ [A-Z]\\./"]))
        self.assertFalse(turkce_mi("https://ysfdurak.com/ayarlar/veri"))

    def test_dosya_okuma(self):
        yol = os.path.join(os.environ.get("TMPDIR", "/tmp"), "turkce_deneme.xlsx")
        with open(yol, "wb") as f:
            f.write(base64.b64decode(kitap("Giderler", "Toplam", "Lehte")))
        self.assertEqual([m for _, m in dosya_metinleri(yol, "a.xlsx") if not m.isdigit()], ["Giderler", "Toplam", "Lehte"])


if __name__ == "__main__":
    unittest.main()
