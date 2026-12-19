"""iki_sekme bölümü: son yazan sekmenin öbürünün kaydını sildiği sayfada bulgu, birleştiren sayfada sessizlik (Playwright Chromium ister).

Çalıştırma: python3 -m unittest sablonlar/ekran-testleri/test_iki_sekme.py
"""
import functools
import http.server
import os
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ekran_testleri import Kosu, sync_playwright  # noqa: E402

# İlerleme tek anahtarda tam durum olarak tutulur (Kesit'lerdeki yapı). Bozuk sayfa bellekteki kopyayı körce yazar;
# düzgün sayfa yazmadan önce kayıttakini okuyup birleştirir ve öbür sekmenin değişikliğini dinler.
SAYFA = """<!doctype html><meta charset=utf-8><main><h1>Alıştırmalar</h1>
<button id=c1>1. soruyu çöz</button><button id=c2>2. soruyu çöz</button><p id=durum></p></main><script>
const BIRLESTIR = %s, oku = () => JSON.parse(localStorage.getItem('ilerleme') || '{"cozulen": []}');
let d = oku();
const yaz = () => { if (BIRLESTIR) d.cozulen = [...new Set([...oku().cozulen, ...d.cozulen])]; localStorage.setItem('ilerleme', JSON.stringify(d)); durum.textContent = d.cozulen.length + ' çözüldü' };
if (BIRLESTIR) addEventListener('storage', e => { if (e.key === 'ilerleme') d = oku() });
c1.onclick = () => { d.cozulen.push(1); yaz() }; c2.onclick = () => { d.cozulen.push(2); yaz() };
</script>"""
AYAR = {"bekle_ms": 100, "iki_sekme": [{"ad": "İlerleme", "a": [{"tikla": "#c1"}], "b": [{"tikla": "#c2"}],
        "kontrol": "() => { const c = JSON.parse(localStorage.getItem('ilerleme')).cozulen; return c.includes(1) && c.includes(2) || 'kayıtta ' + JSON.stringify(c) }"}]}


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class IkiSekme(unittest.TestCase):
    def bulgular(self, birlestir):
        with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(SAYFA % ("true" if birlestir else "false"))
            s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=d))
            threading.Thread(target=s.serve_forever, daemon=True).start()
            t = p.chromium.launch()
            k = Kosu(t, f"http://127.0.0.1:{s.server_port}/", AYAR)
            k.kos("iki_sekme")
            t.close()
            s.shutdown()
            s.server_close()
            return "\n".join(k.bulgu)

    def test_son_yazan_sekme_silerse_bulunur(self):
        self.assertIn('[iki_sekme] İlerleme: ilk sekmenin işi ikinci sekmenin kaydından sonra kayboldu: kayıtta [2]', self.bulgular(False))

    def test_birlestiren_sayfada_bulgu_yok(self):
        self.assertEqual(self.bulgular(True), "")


if __name__ == "__main__":
    unittest.main()
