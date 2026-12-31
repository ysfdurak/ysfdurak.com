import datetime
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_geride  # noqa: E402

SIMDI = datetime.datetime(2026, 12, 30, tzinfo=datetime.timezone.utc)


def sahte(dosyalar, gun, yayin=True):
    def oku(yol):
        if "/releases" in yol:
            return [{"tag_name": "v1.0.0"}] if yayin else []
        c = [{"commit": {"committer": {"date": f"2026-12-{gun:02d}T00:00:00Z"}}}] if dosyalar else []
        return {"commits": c, "total_commits": len(c), "files": [{"filename": d} for d in dosyalar]}
    return oku


class KitGeride(unittest.TestCase):
    def test_eski_urun_degisikligi_bulgudur(self):
        self.assertIn("8 gündür geride", kit_geride.denetle("x", sahte(["kesit.js"], 22), SIMDI))

    def test_yeni_degisiklik_bekler(self):
        self.assertIsNone(kit_geride.denetle("x", sahte(["kesit.js"], 27), SIMDI))

    def test_belge_test_is_akisi_sayilmaz(self):
        self.assertIsNone(kit_geride.denetle("x", sahte(["README.md", "tests/a.cjs", ".github/workflows/a.yml", "docs/PROJE.md", "src/a.test.ts"], 1), SIMDI))

    def test_paket_guncel_ya_da_yayin_yok(self):
        self.assertIsNone(kit_geride.denetle("x", sahte([], 1), SIMDI))
        self.assertIsNone(kit_geride.denetle("x", sahte(["a.js"], 1, yayin=False), SIMDI))

    def test_okunamayan_temiz_sayilmaz(self):
        self.assertIn("okunamadı", kit_geride.denetle("x", lambda y: None, SIMDI))


if __name__ == "__main__":
    unittest.main()
