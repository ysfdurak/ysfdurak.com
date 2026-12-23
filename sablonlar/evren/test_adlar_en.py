"""adlar_en.py ve adlar-en.mjs: İngilizce demoda kişi adı çevirisi. python3 sablonlar/evren/test_adlar_en.py"""
import asyncio
import json
import os
import subprocess
import sys
import unittest

KLASOR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KLASOR)
from adlar_en import AdCevirici, sar  # noqa: E402

with open(os.path.join(KLASOR, "evren.json"), encoding="utf-8") as f:
    KISILER = json.load(f)["kisiler"]
C = AdCevirici(KISILER)

NODE = """
import { adCevirici, adlariSar } from './adlar-en.mjs';
import { readFileSync } from 'node:fs';
const c = adCevirici(JSON.parse(readFileSync('evren.json', 'utf8')).kisiler), dene = (url, basliklar, tur) => {
  const req = { url, headers: basliklar }; let cikti;
  const res = { getHeader: () => '', writeHead() { return this; }, end(g) { cikti = g; } };
  adlariSar(req, res, c); res.writeHead(200, { 'Content-Type': tur }); res.end('Kaan Aydemir');
  return [cikti, req.url, req.adlarTr?.('Owen Carter') ?? null];
};
console.log(JSON.stringify({ gidis: c.en(process.argv[1]), donus: c.tr(c.en(process.argv[1])),
  en: dene('/api/x?q=Owen+Carter&lang=en', {}, 'application/json'), tr: dene('/api/x?q=Owen+Carter', {}, 'application/json'),
  baslik: dene('/api/x', { 'x-dil': 'en' }, 'text/csv'), html: dene('/?lang=en', {}, 'text/html') }));
"""
METIN = "Kaan Aydemir'in işi Ayşe Karaca'ya geçti; Kaan Aydemiroğlu başka biri"


class Adlar(unittest.TestCase):
    def test_ingilizce_adlar_essiz(self):
        """Dönüş yolu (EN → TR) ancak adlar birebirse çalışır; Türkçe bir ad başka birinin İngilizce adı olamaz."""
        en = [k["ad_en"] for k in KISILER]
        self.assertEqual(len(en), len(set(en)))
        self.assertFalse(set(en) & {k["ad"] for k in KISILER})

    def test_gidis_donus(self):
        en = C.en(METIN)
        self.assertEqual(en, "Owen Carter'in işi Julia Hunt'ya geçti; Kaan Aydemiroğlu başka biri")
        self.assertEqual(C.tr(en), METIN)

    def test_node_ayni_sonucu_verir(self):
        r = json.loads(subprocess.run(["node", "--input-type=module", "-e", NODE, METIN], cwd=KLASOR, capture_output=True, text=True, check=True).stdout)
        self.assertEqual((r["gidis"], r["donus"]), (C.en(METIN), METIN))
        self.assertEqual(r["en"], ["Owen Carter", "/api/x?q=Kaan+Aydemir&lang=en", "Kaan Aydemir"])
        self.assertEqual(r["tr"], ["Kaan Aydemir", "/api/x?q=Owen+Carter", None])   # Türkçe istek: hiçbir şey değişmez
        self.assertEqual(r["baslik"][0], "Owen Carter")
        self.assertEqual(r["html"][0], "Kaan Aydemir")                               # sayfa dosyasına dokunulmaz

    def test_asgi(self):
        gelen, giden = [{"type": "http.request", "body": '{"kisi": "Owen'.encode(), "more_body": True}, {"type": "http.request", "body": b' Carter"}'}], []

        async def al():
            return gelen.pop(0)

        async def ver(m):
            giden.append(m)

        async def kos():
            s, r, w = sar({"query_string": b"q=Owen+Carter&lang=en", "headers": [(b"content-type", b"application/json")]}, al, ver, C)
            govde = json.loads((await r())["body"])
            await w({"type": "http.response.start", "status": 200, "headers": [(b"content-type", b"application/json"), (b"content-length", b"14")]})
            await w({"type": "http.response.body", "body": '"Kaan '.encode(), "more_body": True})
            await w({"type": "http.response.body", "body": 'Aydemir"'.encode()})
            return s, govde
        s, govde = asyncio.run(kos())
        self.assertEqual((s["query_string"], govde), (b"q=Kaan+Aydemir&lang=en", {"kisi": "Kaan Aydemir"}))
        self.assertEqual([m["type"] for m in giden], ["http.response.start", "http.response.body"])
        self.assertEqual(giden[1]["body"], b'"Owen Carter"')
        self.assertEqual(dict(giden[0]["headers"])[b"content-length"], b"13")


if __name__ == "__main__":
    unittest.main()
