"""Ortak çatı: zaman.py ve metin.py, JS eşleriyle aynı vakalardan geçer (vakalar.json)."""
import json
import os
import sys
import unittest
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import metin as M  # noqa: E402
import zaman as Z  # noqa: E402

V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vakalar.json'), encoding='utf-8'))


def an(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))


class OrtakCati(unittest.TestCase):
    def test_zaman(self):
        for t, b in V['trGunu']:
            self.assertEqual(Z.tr_gunu(an(t)), b, t)
            self.assertEqual(Z.tr_gunu(an(t).timestamp() * 1000), b, t)
        for v, b in V['gunOku']:
            self.assertEqual(Z.gun_oku(v), b, v)
        for g, n, b in V['gunEkle']:
            self.assertEqual(Z.gun_ekle(g, n), b)
        for a, b, n in V['gunFarki']:
            self.assertEqual(Z.gun_farki(a, b), n)
        for g, n, h, b in V['ayEkle']:
            self.assertEqual(Z.ay_ekle(g, n, h), b, g)
        for t, s, b in V['vardiyaGunu']:
            self.assertEqual(Z.vardiya_gunu(an(t), s), b, t)
        with self.assertRaises(ValueError):
            Z.tr_gunu(datetime(2026, 12, 22))

    def test_metin(self):
        for g, b in V['adAnahtari']:
            self.assertEqual(M.ad_anahtari(g), b, g)
        for g, b in V['katla']:
            self.assertEqual(M.katla(g), b, g)
        for s, a, b in V['ara']:
            self.assertEqual(M.ara(s, *a), b, s)
        for y, liste, i, o in V['adBul']:
            self.assertEqual(M.ad_bul(y, liste), (i, o), y)
        self.assertEqual(M.bulunamadi('Proje', 'Emanet', ['Emanet + Usta']), 'Proje bulunamadı: Emanet · Bunu mu demek istediniz: Emanet + Usta')


if __name__ == '__main__':
    unittest.main()
