import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(__file__))
import denetle


class Denetle(unittest.TestCase):
    def depo(self, dosyalar):
        d = tempfile.mkdtemp()
        for yol, icerik in dosyalar.items():
            os.makedirs(os.path.dirname(os.path.join(d, yol)), exist_ok=True)
            open(os.path.join(d, yol), "w", encoding="utf-8").write(icerik)
        return d

    def kurallar(self, dosyalar):
        return {b[0] for b in denetle.denetle(self.depo(dosyalar))}

    def test_kopya(self):
        kaynak = open(denetle.EVREN, encoding="utf-8").read()
        self.assertIn("evren-kopyasi-yok", self.kurallar({"src/katalog.js": "x"}))
        self.assertNotIn("evren-kopyasi-yok", self.kurallar({"evren/evren.json": kaynak}))

    def test_kisi_ve_ekipman(self):
        kaynak = open(denetle.EVREN, encoding="utf-8").read()
        temel = {"evren/evren.json": kaynak}
        self.assertEqual(set(), self.kurallar({**temel, "src/katalog.js": "const a = 'Selin Arslan'; const e = 'FL-01';"}))
        self.assertIn("evren-disi-kisi", self.kurallar({**temel, "src/katalog.js": "const a = 'Ayşe Yılmazoğlu Kaya'; const b = 'Hasan Kurt';"}))
        self.assertIn("evren-disi-ekipman", self.kurallar({**temel, "src/uretici.js": "kod: 'FL-09'"}))
        # Örnek veri dışındaki dosyalar ve çeviri katalogları denetlenmez.
        self.assertEqual(set(), self.kurallar({**temel, "src/ekran.js": "'Hasan Kurt'", "web/i18n-en.js": "'Hasan Kurt'"}))

    def test_evren_tutarli(self):
        adlar, kodlar, _, _ = denetle.evren()
        self.assertIn("Selin Arslan", adlar)
        self.assertIn("SR-01", kodlar)


if __name__ == "__main__":
    unittest.main()
