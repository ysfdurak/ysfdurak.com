"""Sorgu bütçesi şablonu (Python eşi): sayaç sqlite3'ten doğru sayar, denetim N+1'i, aşımı, eksik ve gevşek bütçeyi yakalar."""
import json
import os
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sorgu_butcesi import SorguSayaci, butce_denetle, butce_oku  # noqa: E402


class Alan:
    def __init__(self, buyuk):
        self.con = sqlite3.connect(":memory:")
        self.con.executescript("CREATE TABLE kisi (id INTEGER PRIMARY KEY, ad TEXT); CREATE TABLE gorev (id INTEGER PRIMARY KEY, kisi INTEGER, ad TEXT)")
        for i in range(50 if buyuk else 2):
            kid = self.con.execute("INSERT INTO kisi (ad) VALUES (?)", (f"k{i}",)).lastrowid
            self.con.executemany("INSERT INTO gorev (kisi, ad) VALUES (?, ?)", [(kid, "a"), (kid, "b")])
        self.con.commit()

    def yavas(self):
        return [(k, self.con.execute("SELECT ad FROM gorev WHERE kisi = ?", (k[0],)).fetchall()) for k in self.con.execute("SELECT * FROM kisi").fetchall()]

    def hizli(self):
        g = {}
        for kisi, ad in self.con.execute("SELECT kisi, ad FROM gorev"):
            g.setdefault(kisi, []).append(ad)
        return [(k, g.get(k[0], [])) for k in self.con.execute("SELECT * FROM kisi")]

    def yaz(self):
        with self.con:
            self.con.execute("INSERT INTO kisi (ad) VALUES ('yeni')")


class Test(unittest.TestCase):
    def test_sqlite_yamasi_sayar_islem_sayilmaz_cikista_geri_alinir(self):
        s = SorguSayaci()
        with s.sqlite_connect_yamasi():
            a = Alan(False)
            self.assertEqual(s.olc(a.yavas), 3)
            self.assertEqual(s.olc(a.hizli), 2)
            self.assertEqual(s.olc(a.yaz), 1, "BEGIN/COMMIT sayılmaz")
        b = Alan(False)
        self.assertEqual(s.olc(b.yavas), 0, "yamanın dışında açılan bağlantı sayılmaz")
        s.sqlite_bagla(b.con)
        self.assertEqual(s.olc(b.hizli), 2)

    def test_satir_basina_sorgu_kirmizi_duzeltilmis_yesil(self):
        s = SorguSayaci()
        with s.sqlite_connect_yamasi():
            r = butce_denetle(s, lambda buyuk, _s: Alan(buyuk), {"yavas": lambda o: o.yavas(), "hizli": lambda o: o.hizli()}, {"yavas": 4, "hizli": 3})
        self.assertEqual([(o["ad"], o["kucuk"], o["buyuk"]) for o in r["olcum"]], [("yavas", 3, 51), ("hizli", 2, 2)])
        self.assertEqual(len(r["hatalar"]), 1)
        self.assertRegex(r["hatalar"][0], r"^yavas: küçük veride 3, büyük veride 51 sorgu: sayı veriyle büyüyor")
        self.assertIn("50× SELECT ad FROM gorev WHERE kisi = ?", r["hatalar"][0])

    def test_asim_eksik_olculmeyen_gevsek_gerekcesiz_pay(self):
        s = SorguSayaci()
        with s.sqlite_connect_yamasi():
            def h(uclar, butce):
                return butce_denetle(s, lambda buyuk, _s: Alan(buyuk), uclar, butce)["hatalar"]
            hz = {"hizli": lambda o: o.hizli()}
            self.assertRegex(h(hz, {"hizli": 1})[0], r"hizli: 2 sorgu, bütçe 1")
            self.assertRegex(h(hz, {})[0], r"hizli: bütçe dosyasında yok \(küçük veride 2 sorgu\)")
            self.assertRegex(h(hz, {"hizli": 3, "eski": 4})[0], r"eski: bütçe dosyasında var ama ölçülmüyor")
            self.assertRegex(h(hz, {"hizli": 9})[0], r"bütçe gevşek \(2 sorgu, bütçe 9\); bütçeyi 3 yap")
            self.assertEqual(h(hz, {"hizli": 5}), [])
            yv = {"yavas": lambda o: o.yavas()}
            self.assertEqual(h(yv, {"yavas": {"en_cok": 4, "pay": 48, "neden": "deneme"}}), [])
            self.assertRegex(h(yv, {"yavas": {"en_cok": 4, "pay": 48}})[0], "pay 48 gerekçesiz")
            self.assertEqual(h([("dizi", lambda o: o.hizli())], {"dizi": 3}), [])

    def test_sqlalchemy_varsa(self):
        try:
            import sqlalchemy as sa
        except ImportError:
            self.skipTest("SQLAlchemy kurulu değil")
        s = SorguSayaci()
        e = s.sqlalchemy_bagla(sa.create_engine("sqlite://"))
        with e.connect() as c:
            self.assertEqual(s.olc(lambda: [c.execute(sa.text("SELECT 1")), c.execute(sa.text("SELECT 2"))]), 2)
            s.kaldir()
            self.assertEqual(s.olc(lambda: c.execute(sa.text("SELECT 1"))), 0)

    def test_butce_oku(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = os.path.join(d, "a.json"), os.path.join(d, "b.json")
            json.dump({"uclar": {"GET /api/pano": 5}}, open(a, "w"))
            json.dump({"pano": 5}, open(b, "w"))
            self.assertEqual(butce_oku(a), {"GET /api/pano": 5})
            with self.assertRaisesRegex(ValueError, '"uclar" nesnesi yok'):
                butce_oku(b)


if __name__ == "__main__":
    unittest.main()
